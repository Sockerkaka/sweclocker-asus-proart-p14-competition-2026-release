# Development evidence

Keep one dated session record under `sessions/` with task IDs, outcome, starting revision,
working-tree file hashes where relevant, commands/results, artifact paths/digests, and
known limits. Distinguish source inspection, simulated tests, and native measurements.
Do not overwrite earlier native reports or invent historical verification.

Raw M0/M1 data is retained in `benchmark_results/m1-evidence/`; the reviewed public-safe
copy is `tests/data/reports/native_success.json`. A separate working copy is retained in
the chat workspace's `m1-stage/tests/data/reports/`. This is a second location, not a
claim of an off-device backup. Preserve an independent backup before the release gate.

Record actual AI usage separately in `usage.md`; benchmark execution time is not token
usage. Unknown usage stays unknown. Earlier notebook/prototype material is historical;
this session's evidence does not establish its dates or competition eligibility.
