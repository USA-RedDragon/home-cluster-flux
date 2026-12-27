# Renod monitoring

The Renod app kustomization installs a `PrometheusRule` and a dashboard ConfigMap. Both use the server's `renod_*` metrics in the `renod` namespace. Grafana loads the dashboard into the **Renod** folder. The dashboard uses the elected leader for shared job counts and keeps the last observed successful sweep through a handoff. Expand the last row for rejected webhooks, GitHub tokens waiting to be revoked, and request limits.

**Run outcomes** counts changes seen in the run counters at 30-second intervals. It adds the new counter value when a reset is visible, but cannot count runs missed before the first sample or between scrapes. Unlike the failure alert, the panel does not extrapolate.

| Alert | Fires when |
| --- | --- |
| `RenodNoLeader` | The deployment requests replicas but none reports leadership for 5 minutes, including when all Renod targets are missing. An absent or zero desired-replica count suppresses this alert, so it stays quiet before deployment, when scaled to zero, or when kube-state-metrics is unavailable. |
| `RenodSweepStale` | A leader is present and the last successful sweep is older than 90 minutes for 5 minutes. A new deployment gets 90 minutes of scrape history before it can alert. The sweep is normally hourly. |
| `RenodQueueNotDraining` | The leader reports a nonempty queue for 30 minutes. A typical sweep drains in about 20 minutes. |
| `RenodRunsFailing` | At least three estimated failures in a rolling 15-minute window for 5 minutes. The counter is evaluated per replica before summation to account for resets. |
| `RenodCredentialReleasesPending` | At least one GitHub token has been waiting to be revoked at all times for 15 minutes. |

Run the alert tests from this directory with `yq` and `promtool` on `PATH`, using an existing writable scratch directory in `$scratch`:

```sh
yq '.spec' alerts.yaml > "$scratch/rules.yml"
cp alerts.test.yml "$scratch/alerts.test.yml"
promtool test rules "$scratch/alerts.test.yml"
```

The fixture exercises each alert's firing and nonfiring states, recovery where applicable, and a normal handoff (leader gap, replaced pods, recent sweep history, and a draining queue).
