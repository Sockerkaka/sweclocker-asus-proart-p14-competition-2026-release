# A compact ML benchmark suite

Research conducted 24–25 October 2026. The directory retains the study's start date.

Approximately 10,800 words, drawing on 31 primary sources, with 17 core case groups, ten specialist packs and six distributed/topology packs.

**Start with five workload families and a shared diagnostic probe pack.** Keep separate cases for inference phases, training execution, input preparation and irregular data. Add specialist and distributed tests only when their mechanisms or deployment requirements matter.

This is a justified initial design, not an experimentally proven global minimum. The package specifies how to test whether workloads are redundant and how to revise the selection after a multi-platform pilot.

- [Research report](report.md): evidence, rationale, scope and interpretation.
- [Core suite specification](core-suite.md): six modules comprising five workload families plus probes, with 17 required case groups and concrete starting configurations.
- [Coverage map](coverage-map.md): all 32 earlier bottleneck transitions and all 11 dataset-property categories, including partial coverage and explicit gaps.
- [Specialist and distributed extensions](extensions.md): ten specialist packs, six distributed/topology packs and a learning-quality qualification track.
- [Reduction and validation protocol](selection-method.md): cost-aware selection, redundancy tests, holdouts, budgets and release criteria.
- [Evidence ledger](evidence-ledger.md): primary papers, documentation and project sources.
- Structured outputs: [suite catalogue](suite-catalogue.json), [case index](case-index.json), [coverage map](coverage-map.json), [source index](source-index.json), and [blank pilot record](pilot-record-template.json).
- [Analytical selection example](selection-example.json), [builder and validator](build_catalogue.py), and [validation summary](validation-summary.json).

The design inherits the [controlled-code and best-supported-backend tracks](../cross-platform-execution-2026-10-24/README.md), [quality gates](../quality-preserving-optimizations-2026-10-24/README.md), [dataset-property taxonomy](../dataset-properties-2026-10-24/README.md) and [bottleneck atlas](../bottleneck-transitions-2026-10-23/README.md).

No hardware benchmarks were run, and no model or dataset was downloaded. Checkpoint pins, task-quality margins, runtime costs and empirical redundancy remain pilot/release work. The analytical selector demonstrates a method on invented coverage and cost values; it does not validate the proposed core's minimality.
