# Fleet — declare before any Deep Research submit

Empty Computer document: [path]
Bound: [N named items]
Date: [YYYY-MM-DD]

Dispatch gate: every Table 2 row key and every Table 4 family has a `queued` run. All prompt files exist. No run reads another run.

| run | type | fills | seed URLs | prompt path | status |
|---|---|---|---|---|---|
| 1 | identity | Table 2 product class; distinct-from-model | | | queued |
| 2 | license | Table 2 license | | | queued |
| 3 | tools | Table 2 default tools | | | queued |
| 4 | memory | Table 2 memory file | | | queued |
| 5 | permissions | Table 2 permissions | | | queued |
| 6 | contrast (if needed) | V4 vs harness | | | queued |
| 7 | empirical bake-offs | Table 4 family A (model held fixed) | | | queued |
| 8 | empirical leaderboards | Table 4 family B | | | queued |

See `reference/orchestrator.md`.
