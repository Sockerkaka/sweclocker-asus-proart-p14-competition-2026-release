# RELEASE-01 evidence index

Local date: 2026-10-25 (Europe/Stockholm). Raw command timestamps retain their original UTC values.

- [Candidate identity](candidate.json): base revision, source repair, final ZIP and hashes.
- [Command/check index](checks.json): exact arguments, expected/actual exit, duration and cwd;
  `<repo>` denotes the checkout root. Private original logs retain absolute paths.
- [Raw evidence manifest](raw-manifest.json): file sizes and SHA256 values, relative to
  `benchmark_results/release-2026-10-25/`. Virtual environments, extracted applications
  and duplicate source checkout excluded; frozen source ZIP retained.
- [Backup identity](backup.json): second local copy containing raw evidence, frozen source,
  corrected package, release materials and source repair. Not an off-device guarantee.
- [Release packet](../../../docs/releases/2026-10-25/README.md).

Native runs are functionality/reproduction checks on one development host. Command wall
times are orchestration durations, not workload metrics. Expected exit 1/2 cases are
negative acceptance tests. No fresh-browser success or complete human acceptance is implied.
Raw screenshots contain local paths; they remain in the private evidence/backup, not the
public example set. The final package includes dependency inventory and third-party notices.
