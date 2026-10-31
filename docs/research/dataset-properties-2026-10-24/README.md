# Dataset properties and ML performance

Research cutoff: 24 October 2026. This priority-2 study follows the [research proposal](../dataset-properties-proposal-2026-10-24.md) and [bottleneck-transitions study](../bottleneck-transitions-2026-10-23/README.md).

Approximately 9,500 words across the report, experiment catalogue, and evidence ledger. The structured catalogue contains seven core property families plus four supporting families, 60 metric definitions, 20 proposed experiments, and 25 primary-source entries.

- [Research report](report.md): causal framework, seven required property families, additional controls, hardware implications, and dataset selection.
- [Experiment catalogue](experiments.md): matched comparisons and falsification criteria for future benchmarks.
- [Evidence ledger](evidence-ledger.md): primary sources, inspection depth, and applicability limits.
- [Property taxonomy](property-taxonomy.json): machine-readable definitions and metrics.
- [Experiment index](experiment-index.json): property and transition mappings.
- [Dataset profile schema](dataset-profile.schema.json): a JSON Schema for future property records.
- [Blank profile](dataset-profile-template.json) and [analytical example profile](example-profile.json): unknown measurements remain null; the example contains declared synthetic lengths only.
- [Source index](source-index.json): machine-readable source identifiers and links.
- [Analytical examples](analytical-examples.json): calculated examples, not measured performance.
- [Catalogue builder and checks](build_catalogue.py): standard-library script that regenerates structured artifacts and checks internal references and calculations.

This is a targeted research synthesis, not an exhaustive systematic review. No datasets or models were downloaded and no hardware benchmarks were executed. Source-reported results, analytical examples, and proposed experiments are identified separately. Dataset candidates remain unprofiled until their actual selected revisions and subsets are measured.

Start with report sections 1–2 for the causal framework, sections 3–9 for the required property families, and sections 11–15 for catalogue use and benchmark design. The cheapest initial controls preserve the exact records or decoded values: sequence regrouping, sparse-row permutation, lookup-order changes, and lossless re-encoding.

Validation covered analytical arithmetic, graph invariants, identifier mappings, JSON parsing, profile structure, and local links. A full external JSON Schema validator was not available in the bundled runtime; schema conformance was not independently certified.
