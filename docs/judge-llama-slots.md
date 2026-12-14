# judge-llama slots (sim-linux, user unit `judge-llama`)

One llama-server (Qwen3.6-35B-A3B UD-IQ4_XS, RTX 5090) serves the smart-approval judge and Open-models chats
through `ollama-priority-proxy-judge`. Unit: `-np 16 -c 786432 --kv-unified -ctk/-ctv q8_0` (since 2026-12-14 ~23:02 CST;
`-np 8` from 2026-12-13 05:02 CST; 256K per slot either way). Backup of the 8-slot unit:
`~/.config/systemd/user/judge-llama.service.bak-20261213-np8` on sim-linux. The previous unit is `~/.cache/hx-localqwen/judge-llama.service.orig` on sim-linux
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

## Timeouts with 4 review slots, and the real limit (2026-12-13 afternoon)

`judge_slots: 4` (Flux 08b73ef13, 09:04 CST) was reverted to 8 (71fb8f9d0, rolled ~13:51 CST). Same metrics as above,
Jacob's gateway (`Smart approval ... (stage N, X+Y ms)`) and the judge-llama journal and proxy log (times CST):

| window | slots | gateway n | p50 | p95 | timeouts | reviews (server) | prompt tokens evaluated p50 | queue p95 (proxy - server) |
|---|---|---|---|---|---|---|---|---|
| 05:02-09:05 | 8, crc32 home | 155 | 3.3 s | 15.0 s | 18 | 374 | 20,193 (cache lost: 259 of 374) | 15.2 s |
| 09:05-13:49 | 4 + chats 4-7 | 330 | 1.4 s | 7.9 s | 10 | 365 | 9,324 | 5.3 s |
| 13:30-13:49 | 4 + chats 4-7 | 94 | 2.9 s | 14.7 s | 10 | 117 | 9,578 | 14.9 s |

The limit is GPU prefill, not the slot count. Every review is ~21k tokens: the ~11k-token rules prefix is cached in
every slot, but the ~9.5k-token transcript part was evaluated in full on every call, because the review transcript
(`bound_transcript`, used past 24,000 characters) was rebuilt newest-first and differed from its first entries on
(offline replay of a 200-step chat: consecutive reviews shared 1-7% of the user prompt). The whole server prefills
~5-8k tokens/s, so each review costs 1.3-2 GPU-seconds and stage-2 reviews add 300-2,000 output tokens (p95 1,225) at
8-11 ms/token alone, 30+ ms/token next to a prefill. Load test (direct, synthetic reviews of the live shape, 25% stage 2
with 600 output tokens, slots pinned like the fork does):

| concurrent reviews | slots | long chat prefill | p50 | p95 |
|---|---|---|---|---|
| 1 | 8 | none | 2.0 s | 2.0 s |
| 4 | 8 | none | 8.7 s | 16.6 s |
| 8 | 8 | none | 20.8 s | 38.7 s |
| 4 | 8 | 60k tokens, slot 7 | 8.5 s | 16.5 s |

(The test was stopped there: its rounds made six live reviews time out on Jacob's instance at 19:56 and
20:13-20:14 UTC.) More slots cannot raise this: 12 or 16 slots split the same prefill throughput further.

Resident KV: a controlled probe (one review alone, warm rules prefix) gave 5.4k tokens/s with 129k tokens held by the
other slots and 5.0-5.2k with 211k. The journal's 11.7k vs 3.1k tokens/s split (little vs 300k+ resident) compares
different hours and prompt shapes, so it is not evidence against `--kv-unified`. A non-unified pool at 256K per
slot would need 8 x 256K = 2M cells, which does not fit; measuring it needs a judge-llama restart window.

## Prompt cache, measured live (t88, 16:36-17:07 CST) and fixed (2026-12-13 evening)

talaria-agent 2239d171d2 (review transcript keeps its order; its start moves in steps of 8 entries, the earlier calls
that name the action's paths come last) and 3eb4f212b8 (a chat's review goes back to the slot that served it last
while idle, else the least recently used idle slot) were live from ~14:45. Journal and gateway, same 32 minutes:

| | before the cache fix (t88, 16:36-17:07 CST) | after (t90, 19:21-19:51 CST = 01:21-01:51Z, 2026-12-13) |
|---|---|---|
| reviews (server tasks) | 108 (gateway: 102, p50 1.7 s, p95 5.4 s, 2 timeouts) | 95 (gateway: 95, p50 1.5 s, p95 4.0 s, 0 timeouts) |
| prompt tokens evaluated per review | p50 9,009, mean 9,424 (the offline prediction was ~3k) | p50 7,381, mean 6,914 (p95 9,657) |
| reviews that reused more than the rules prefix (cached > 12k tokens) | 24 of 108; the rest reused exactly the 11,246-token rules prefix or nothing | 25 of 95 (the cache hit rate did not move) |
| stage changes on one slot that re-read the full prompt | 16 of 17 | 9 of 14 (between reviews on one slot: 53 of 73 same-stage pairs also re-read) |
| stage 1 / stage 2 | 88 / 20; stage 2 evaluated 15.3k tokens on average | 85 / 10 |
| slots used | 7: 42, 6: 31, 2: 13, 0: 10, 3: 5, 4: 5, 1: 2 (two slots took 68%) | 1: 30, 2: 26, 4: 18, 6: 5, 3: 5, 5: 4, 0: 4, 7: 3 (three slots took 78%) |

The t90 window is a read-only check (no load test): timeouts and latency improved and tokens evaluated fell ~18%, but
the share of reviews that reused more than the rules prefix is unchanged at 25 of 95, so the cache fix has not shown
the predicted ~1-1.5k tokens per review yet. Why: see "Hybrid model: the slot resumes only at a checkpoint" below.

Two causes, both in how the prompt was built, neither in the server:

1. **The stage line closed the system prompt.** The rules ended with a different instruction for stage 1 and stage 2,
   so the two prompts of one review diverged ~11k tokens in, before the transcript. A review's stage 2 re-read the
   whole transcript its stage 1 had just cached, and the next review's stage 1 re-read what stage 2 had left: of
   the 17 stage changes on one slot in the window, 16 evaluated 20k+ tokens (the full prompt). Offline replay of a
   200-step chat (stage-2 share 15%): stage 2 after its own stage 1 re-reads 4,007 tokens of 15,171 before, 73
   after; stage 1 after a stage 2 re-reads 4,063 before, 1,252 after (these are upper bounds on cache reuse: the
   longest common prefix of the two prompts).
2. **Subagents shared their chat's slot key.** A chat's subagents run with the chat's session key but each has its
   own transcript, so their reviews were all "the chat's" and alternated on one or two slots, evicting each other's
   cache while the other slots idled.

Fix (talaria-agent 4eb823a964): the system prompt is the same for both stages and each stage's line ends the user
turn (`tools/approval_judge_stage.py`, `staged()`); the slot owner is the chat plus, for a subagent, its delegated
goal (`approval_judge_slots.slot_key`). The server flags are unchanged. A ~20k-token review that hits the cache
evaluates ~1-1.5k tokens (the new transcript tail), one that moves the transcript's start (every 8th entry) or
changes the approval chains ahead of it evaluates ~9k.

## Hybrid model: the slot resumes only at a checkpoint (t90, found 2026-12-13 evening)

The fixes above made consecutive prompts share ~90%, but llama-server could not use it. Qwen3.6-35B-A3B is
`qwen35moe`, a hybrid recurrent model: its recurrent state cannot be cut back to the first differing token, so a
slot resumes only from a saved context checkpoint at or before it (`tools/server/server-context.cpp` at the unit's
build 39febd2ad). The server saves checkpoints at the start of the last user message, at other user-message starts
at least `--checkpoint-min-step` (8,192) tokens apart, and 4 + n_ubatch (1,028) and 4 tokens before the prompt's end.
A review was one system and one user message, so the only checkpoints were the rules (the user message's start,
11,155 tokens) and two near the previous prompt's end. The next review diverges where the transcript ends (the
earlier calls naming the action's paths, the action and the stage line follow, more than 1,028 tokens), so it
resumed at the rules.

Per-request reuse, judge-llama journal 19:21-19:52 CST (cached = prompt tokens - evaluated; prompt tokens =
`n_tokens` at release - generated):

| cached tokens | requests | what it is |
|---|---|---|
| 11,155 | 66 | the rules: start of the user message, the whole transcript read again |
| previous prompt - 1,028 or - 4 (18,414 x15, 17,473 x5, 17,338 x2, ...) | 26 | the end-of-prompt checkpoints: a stage-2 call after its own stage 1, or a review whose tail was short |
| 0 | 3 | first request on a slot |
| 10,432-10,558 | 3 | not explained (other rules text) |
| (prompt < 5k tokens) | 7 | not reviews |

99 of 102 requests match a checkpoint position exactly; none resumed at the common prefix. Slot 1 shows both: 16
reviews in a row resumed at 18,414 (one chat, stage 1 with short tails), then 10 in a row at 11,155. No server flag
fixes this: `--cache-reuse` does not apply to recurrent memory, `--swa-full` is for SWA models, and more or closer
checkpoints (`-ctxcp`, `-cms`) only add user-message starts and end-of-prompt positions.

Fix (talaria-agent e0549a76ef, `tools/approval_automode.py` `user_turns`): a self-hosted review sends its user turn
as consecutive user messages, a new one at the first transcript line 2,000 or more characters after the previous
start, up to the earlier calls listed after the recent entries. Each cut depends only on the text before it, so the
next review cuts at the same places and the server's checkpoint at this review's last user message is inside the
shared transcript. The text is unchanged (the messages concatenate to the old user turn; the template trims each
message's trailing newline). Hosted judges get one user message as before. Offline replay of the server's checkpoint
rule on a 200-step chat, each review's action being the chat's next call: reviews that resumed at the rules 131 of
327 before, 20 after (the transcript's start moving every 8th entry). Test:
`tests/tools/approval_automode/test_judge_checkpoints.py`. Live check after the roll: cached tokens should no longer
sit at 11,155 for most reviews.

## Exact checkpoint rule, simulator, and t91 live (2026-12-13 night)

**The rule** (llama.cpp 39febd2ad, `tools/server/server-context.cpp`, read in full):

- Resume (4189-4320): the slot keeps the common prefix only if its recurrent state can be cut there, which a hybrid
  model's cannot. It restores the newest checkpoint at or before the common prefix, and reads from 0 if there is
  none. Checkpoints past the resume point are erased.
- New checkpoints while reading a prompt (4502-4588). A batch ends before a user message's start when that start is
  the **last user message's (always)**, when the slot has no checkpoint, or when the start lies more than
  `--checkpoint-min-step` (8,192) past the newest checkpoint. Batches also end at 4 + n_ubatch (1,028) and 4 tokens
  before the end. A checkpoint (the state before the batch) is saved under those same conditions.
- Checkpoint list (2724-2787): up to `--ctx-checkpoints` (32). When the list is full, older tasks' checkpoints
  within 8,192 of an earlier one go first, then the oldest.
- Slot choice (1797-1904, `server-task.cpp` 1756-1913). A slot another client used saves its judge prompt, with its
  checkpoints, to the `-cram` prompt cache. The next review loads it back when it keeps at least 25 % of it. That is
  why the rules (11,155) come back after a chat request on the slot.

So the last user message's start is always a checkpoint. Middle user starts count only past 8,192.
`user_turns` (e0549a76ef) relies on the first, so its ~600-token chunks need no spacing.

**Simulator:** talaria-agent `tests/tools/approval_automode/llama_slot_sim.py` models the rules above token by token
(fork 1df72097d4). `test_llama_slot_sim.py` holds the journal patterns as known answers. Replayed from prompt
lengths alone, the journals are explained except for 1 and 2 cache-loads:

| journal | requests | rules 11,155 | prev - 1,028 / - 4 | older checkpoint carried | last user start (split) | first on slot | unexplained |
|---|---|---|---|---|---|---|---|
| t90 window (19:21-19:52 CST) | 98 | 64 | 7 | 19 | - | 7 | 1 |
| 02:58-03:52Z (Jacob t90 + kittykat t91) | 228 | 181 | 7 | 29 | 2 | 7 | 2 |
| 04:13-04:43Z (Jacob t91) | 92 | 43 | 6 | 18 | 21 | 4 | 0 |

The 02:58Z window was not a t91 test. Jacob's instance still ran t90 until 04:12Z. It made 208 reviews (prompt p50
29k chars) and produced the 11,155s. Kittykat's t91 made 41 small reviews (p50 1.1k chars).

**t91 live, Jacob's instance, 04:13-04:43Z** (read only; it rolled to t92 at ~04:46Z, which this window excludes):
92 judge requests. 47 resumed at the rules (eval ~6-10k), 45 past them, mostly at the previous review's last user
start. All 92: eval p50 6,070, mean 5,239. The 45 past the rules: eval p50 2,375, and runs like slot 3 at
04:34Z evaluated 270-840 tokens.

**Offline, the same layout** (200-step chat, real fork prompt builders, one chat per slot): t90 resumed at the
rules 95-100 % of the time, eval p50 ~6.5k. t91 resumed there 0 %, eval p50 ~2.5k, p90 ~5.9k (a transcript-start
move every 8 entries). With several chats sharing the 8 slots (real `approval_judge_slots.claim`): 8 chats 15 %
at the rules, 10 chats 31 %, 12 chats 40 %, 16 chats 52 %. With 16 slots, 12-16 chats stay at 15 %. Jacob had 6
chats reviewing in the window, plus subagents (each its own key), so slot churn explains a part of the 47. Head
changes (approval chains, pinned lines) may explain more: they cannot be told apart without the prompt text.

**What is left** above the 1-1.5k criterion: the per-action tail (the earlier calls naming the action's paths, up to
a quarter of the 24,000-char budget, ~1.7k tokens, then the action and the stage line) comes after the last
checkpoint, so every hit re-reads it. Tested offline: halving that block (`bound_transcript` reserve budget/8)
gives eval p50 ~1.5k. Every-line messages: 2.2k. A separate last message for the tail breaks reuse (91-95 % at the
rules, because the checkpoint lands on the tail's start, which the next review does not share). The server flags
`-cms 2048/512` and more `-ctxcp` change nothing: the last-user checkpoint is already made, and the end ones are
fixed. No restart proposed. Halving the block gives the judge less context, so that is a policy call; not shipped.

## 16 slots (2026-12-13 23:02 CST, Jacob's call)

**Fit** (computed from the GGUF, then measured). 40 layers: 10 full attention (2 KV heads x 256, q8_0), 30 DeltaNet.
The unified KV is 786,432 cells = 8,160 MiB whatever `-np` is. Recurrent state is 62.8 MiB per sequence, so 8 -> 16
slots adds ~503 MiB; compute buffers depend on `-ub`, not on the slot count. Measured: 28,951 -> 29,321 MiB of 32,607
right after the restart (29,453 MiB after 30 minutes of traffic). Per-slot context is unchanged: with `--kv-unified`,
`n_ctx_slot()` = min(`llama_n_ctx_seq` = the whole 786,432, `n_ctx_train` 262,144), and the log says
`n_slots = 16, n_ctx_slot = 262144`. Checkpoints (up to 32 per slot, ~63 MiB each) live in host RAM, not VRAM: worst
case 31 GiB at 16 slots, 16 GiB at 8 (60 GiB host; no slot has reached 32 since 05:02). `-cram 4096` is a fixed 4 GiB.

**Split:** `approvals.judge_slots: 16` on both instances, and the `local-judge` chats' `slot_pool` moved to [12-15]
(Jacob's values; Katelyn has no such provider). Since 05:02 local-judge chats sent 47 prompts over 40k tokens, all
between 14:08 and 14:12, and none since 18:00. A fenced-off review range would leave reviews fewer slots than the
16 the replay needs, and 4 review slots timed out before. Each instance picks slots on its own, so both use all 16.

**Replay** (fork `llama_slot_sim.py` with each instance's own `approval_judge_slots.claim`, Jacob's t91 review
timings plus Katelyn's, owners dealt to K keys; calibrated so 8 slots give 46-60 % at the rules against the 51 %
measured): 12 slots 35-51 %, 16 slots 25-40 % at the rules. Eval p50 falls from 4.3-6.0k to 2.5-2.7k; on reuse it
stays ~2.35k.

**Restart:** waited for no request in flight and none in the last 30 s, then `systemctl --user restart`. `/health`
was ok 3.9 s later and `/slots` listed 16. The next request came 23 s later, so no review hit the gap. Flux
113a32d9e (Katelyn) and 89bbabf79 (Jacob): both values rolls clean (Katelyn 107 health samples, 0 failed, held path
max 0.04 s; Jacob 70 samples, 1 failed at the takeover second, held path max 2.5 s, none over 3 s).

**Live, Jacob's instance, 30 minutes, read only** (judge journal times corrected for sim-linux's clock, 139 s
behind the cluster's; the same matching reproduces the t91 numbers exactly):

| | t91, 8 slots (04:13-04:43Z) | 16 slots (05:08-05:38Z) |
|---|---|---|
| gateway reviews | 92 | 115 |
| review timeouts | 0 | 0 |
| gateway p50 / p95 | 1.4 s / 6.2 s | 0.9 s / 3.9 s |
| judge review requests | 92 | 118 (117 Jacob, Katelyn 0) |
| prompt tokens evaluated, p50 (mean) | 6,070 (5,240) | 6,835 (5,762) |
| evaluated on reuse (cached > rules), p50 | 2,375 (n=45) | 2,461 (n=37) |
| resumed at the rules (11,155) | 47 of 92 (51 %) | 80 of 118 (68 %) |
| slots used | 1: 3, 2: 32, 3: 35, 4: 22 | 2: 53, 3: 61, 15: 4 |

No cache gain in this window, and the cause is not slots. Only two keys reviewed (plus one subagent briefly on
slot 15), each alone on its slot, so no other chat evicted anything. With one chat per slot the 80 rules resumes
come from the prompt itself: the transcript's start or the head moving ahead of the last checkpoint (these reviews
carry 110-120 transcript lines, so the start moves often). Slot churn, which 16 slots fixes, matters only once more
chats review at once than there are slots (the replay's 12+ keys). This window was light, so the table shows that
16 slots fit and cost nothing, not the gain. Latency is lower, which matches a lighter window with no contention.
