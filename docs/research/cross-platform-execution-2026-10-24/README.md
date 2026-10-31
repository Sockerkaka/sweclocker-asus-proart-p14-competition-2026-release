# Cross-platform ML execution

Research cutoff: 24 October 2026.

Approximately 8,900 words across the report, matrix, protocols and evidence ledger, covering 16 execution routes, 16 proposed experiments and 34 primary sources.

**A measured platform difference is a difference between complete execution configurations.** Hardware, kernel selection, graph transformations, numerical policies, transfers and fallback interact. This study establishes two complementary testing tracks and the evidence needed to attribute particular differences.

- [Research report](report.md): causal interpretation, empirical evidence, execution boundaries, hardware classes and reporting rules.
- [Capability matrix](capability-matrix.md): 16 execution routes, with conditions and placement checks rather than unconditional support checkmarks.
- [Testing tracks and experiments](testing-tracks.md): controlled-code and best-supported-backend contracts, plus 16 attribution experiments.
- [Evidence ledger](evidence-ledger.md): primary sources, inspection depth and limitations.
- [Structured capability matrix](capability-matrix.json), [track contracts](track-contracts.json), [experiment index](experiment-index.json) and [source index](source-index.json).
- [Blank execution record](execution-record-template.json): provenance, precision, execution placement, timing boundaries, quality and failure status.
- [Analytical examples](analytical-examples.json), [builder and validator](build_catalogue.py), and [validation results](validation-summary.json).

Track A holds the workload and declared execution policy constant wherever a common implementation exists. Track B measures the best supported implementation within a fixed quality and tuning contract. Publish both results, their workload coverage, and cold, warm and sustained behavior. Neither track licenses a universal percentage split into hardware and software contributions.

This is a targeted literature and documentation synthesis, not a systematic review or new hardware evaluation. Capability entries are documented candidate routes awaiting local probes. Numerical illustrations are synthetic. No models, datasets or accelerator runtimes were installed or benchmarked.

The package extends [bottleneck transitions](../bottleneck-transitions-2026-10-23/README.md), [dataset properties](../dataset-properties-2026-10-24/README.md), and [quality-preserving optimizations](../quality-preserving-optimizations-2026-10-24/README.md). Quality gates from the last study apply before any performance ranking here.

The standard-library builder regenerates JSON from the editable tables and validates identifiers, source references, local links and example arithmetic. It does not validate external claims or establish hardware support.
