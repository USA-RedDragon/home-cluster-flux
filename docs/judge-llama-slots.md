# judge-llama slots (sim-linux, user unit `judge-llama`)

One llama-server (Qwen3.6-35B-A3B UD-IQ4_XS, RTX 5090) serves the smart-approval judge and Open-models chats
through `ollama-priority-proxy-judge`. Unit: `-np 8 -c 786432 --kv-unified -ctk/-ctv q8_0` (since 2026-12-13 05:02 CST,
256K per chat). The previous unit is `~/.cache/hx-localqwen/judge-llama.service.orig` on sim-linux
(`-c 262144 --no-kv-unified`). The server unit is unchanged by the slot fix below.

## What got slower (2026-12-13)

Same metric before/after, gateway `Smart approval ... (stage N, X+Y ms)` lines (agent.log*), per 10 min:

| window (Z) | n | p50 | p95 |
|---|---|---|---|
| 10:40-10:59 (before) | 71 | 1.0-1.6 s | 3.2-3.7 s |
| 11:00-13:26 (after) | 167 | 2.9 s | 15 s (the verdict cap) |

llama-server per-request timing (verdict = prompt >= 2k tokens, <= 16 output tokens, ~9.6k prompt):

| | n | total p50 | p95 | prefill tok/s |
|---|---|---|---|---|
| before the restart | 59 | 0.85 s | 1.15 s | ~11.9k |
| after, judge alone on the GPU | 89 | 3.2 s | 8.8 s | ~3.1k |
| after, with a big chat prefill | 23 | 6.2 s | 13.7 s | ~3.1k |

Idle benchmark (10k-token prompt, no other load) after the change: 1.0-1.5 s, i.e. the config itself is not slower;
the slowdown is contention. The 256K change also let chats send 20k-220k-token prompts, and with 8 slots on one GPU
every concurrent prefill shares the compute (4 parallel 10k prompts: 2.1, 3.7, 5.0, 5.5 s).

## Cause and fix

llama-server fills each prompt batch in slot-id order. Chat requests were spread over all 8 slots (slot 0 got the most
big prompts), so judge reviews pinned to slots 0-7 queued behind chat prefills. Measured on sim-linux with two or
three looping 20k-token chat prefills plus a judge client (3.2k-token prompt each second):

| judge slot | chat slots | judge p50 | p95 |
|---|---|---|---|
| none (llama's choice) | 5,6 | 2.1 s | 21.6 s |
| 0 | 5,6 / 5,6,7 | 1.9-2.0 s | 2.2-2.3 s |
| 1, 2, 3 | 5,6,7 | 2.5-2.6 s | 2.6-2.8 s |
| 7 | 5,6 | n=1, 30 s | |
| 3 | 0,1 | n=1, 31 s | |

Fix: reviews use slots 0-3 (`approvals.judge_slots: 4`), chats on `local-judge` are pinned to 4-7 by the provider's
`slot_pool: [4, 5, 6, 7]` (fork 91234ba241; one chat keeps one slot, so its prompt cache survives). Parallel reviews
still run side by side (4 slots); a split into two llama-server instances does not fit the 32 GB card (28.9 GB used).
