# Research collection and project adoption

Integrated 2026-10-25 under RESEARCH-INTEGRATE-01. This collection preserves six local
research packages and their linked dataset-properties proposal. It is a dated evidence
collection, not a new literature search, a benchmark result set or an execution queue.

Start with the [adoption map](adoption-map.md) to see what the findings imply for this
project. The [task tree](../../agent-design-and-project-goals-documentations/task_tree.md)
alone owns selection, dependencies and implementation status. Source-local contracts
remain authoritative. Research templates are not production JSON schemas.

## Current strategic analysis

The separate [unified session MVP strategy study](session-mvp-strategies-2026-10-29.md)
compares three scope trajectories and documents the proposed smallest RF→CNN plan,
evidence and provisional time estimates. It is a 2026-10-29 analysis, outside the six
preserved research packages below; it does not activate a task or change their manifest.

## Reading routes

| Package and research window | Contents and preserved identifiers | Use for |
| --- | --- | --- |
| [Resource compendium](ml-resource-compendium-2026-10-23/README.md), October 23 | 60 proposed cases; original catalogue IDs retained; 64 URL entries | Workload/resource taxonomy, units and broad candidate inventory |
| [Bottleneck transitions](bottleneck-transitions-2026-10-23/README.md), cutoff October 23; assembled October 24 | BT-01–BT-32; 40 ledger entries | Falsifiable transition hypotheses and interventions |
| [Dataset properties](dataset-properties-2026-10-24/README.md), October 24 | DP-01–DP-11, PX-01–PX-20; 25 ledger entries | Size vectors, representation, trace and property controls |
| [Quality-preserving optimizations](quality-preserving-optimizations-2026-10-24/README.md), October 24 | QO-01–QO-24, QX-01–QX-16; 38 ledger entries | Prerequisites, correctness/quality gates, lifecycle cost and regressions |
| [Cross-platform execution](cross-platform-execution-2026-10-24/README.md), October 24 | CP-01–CP-16, CX-01–CX-16; 34 ledger entries | Conditional capability routes, controlled-code and best-supported-backend tracks |
| [Benchmark coverage](benchmark-coverage-2026-10-24/README.md), October 24–25 | BC-00–BC-05, CC-01–CC-17; 10 specialist and 6 distributed packs; 31 ledger entries | Candidate coverage, empirical reduction and explicit gaps |

The [dataset-properties proposal](dataset-properties-proposal-2026-10-24.md) is retained
as planning history. The completed dataset study supplies the later synthesis. Package
dates and wording were not rewritten to imply that their findings were refreshed today.

For near-term engineering, read adoption entries RI-01–RI-08 before the full compendium.
For an explanatory study, follow BT/PX protocols with their controls and falsification
criteria. For a new family, read coverage selection and the workload design record first.
The proposed six-module suite is a candidate, not a commitment to build all modules.

## Evidence classes and claim boundaries

| Class | Meaning | What it does not establish |
| --- | --- | --- |
| Published/source-reported evidence | Paper, preprint, official documentation or vendor material, with the original inspection depth and applicability limits | Independent replication, current runtime compatibility or transferable speedup |
| Analytical example | Arithmetic using declared assumptions; some calculations explicitly derive from published tables | Local hardware performance or a calibrated prediction |
| Proposed experiment | Protocol, taxonomy mapping, candidate route or blank measurement template | Executed workload, supported device, validated coverage or quality |
| Local measurement | A dated project artifact with code/environment identity, measured boundary and outcomes | Generalization to other hosts, real-world datasets or untested implementations |

The imported research contains the first three classes. The project's actual release
measurements remain in the [release session](../../diary/sessions/2026-10-25-release-01.md)
and its evidence index; they are not merged into the research's synthetic examples.
Passing a research validator establishes structural consistency or arithmetic only.
An unfilled template remains unmeasured. Capability entries remain candidate routes.
No model, dataset, accelerator runtime or external paper was downloaded in this milestone.

## Provenance, identifiers and bibliography

[Import manifest](import-manifest.json) records all 66 imported files, original location,
byte sizes and SHA256 hashes. All imported files are byte-identical to their local
originals, including builders, templates and pre-existing generated outputs. No caches,
credentials, models or private benchmark measurements were included. Preserve the
manifest when updating the collection; record any later amendment separately.
The local `.gitattributes` disables newline conversion for imported paths so their
mixed original LF/CRLF bytes survive future checkouts. Ruff excludes this frozen
research collection, as it already excludes historical notebooks; imported builders
are checked by the bounded artifact-validation procedure instead of being reformatted.

Source identifiers such as `S01` are **package-local**. Cite the package plus ID, never
`S01` alone. BT/DP/QO/CX/BC mappings keep the original identifiers. The compendium's
source index has URLs without source IDs: derived `url-001` keys in the bibliography
are navigation keys, not retroactively assigned original IDs.

[Derived bibliography](bibliography.json) retains each original source record where
available and maps 232 package source entries to 195 exact distinct URLs and 190
canonical URL groups. Deduplication removes fragments and joins obvious arXiv
abstract/HTML/PDF/version aliases while retaining original URLs and reference keys.
These are **URL groups, not 190 proven unique publications**: publisher mirrors,
documentation pages and other aliases have not been manually reconciled. Grouping
arXiv versions does not make their text or experimental findings interchangeable.

The bottleneck package has no original JSON source index; bibliography records for it
are derived from its ledger headings and links. Full qualifications remain in that ledger.
No external source availability or truth was rechecked during this local import.

## Validation and maintenance

[Integration evidence](../../diary/artifacts/research-integrate-01/README.md) records
the inspection, checks and limitations. Five inspected standard-library scripts were
run on a separate copy because they regenerate files beside themselves. All exited
successfully, and generated JSON matched the original bytes. The compendium has no
package validator; it received import, JSON and link checks rather than a claimed
sixth validator run. Imported local links and heading anchors are checked separately.

To repeat package validation, copy this entire research directory to a temporary
directory, preserving sibling packages and the proposal. Run each package's
`build_catalogue.py`, or `validate_analysis.py` for bottleneck transitions, with Python.
Compare outputs against the manifest before accepting amendments. Do not run builders
on the preserved collection merely to read it. Full external JSON Schema certification,
literature revalidation and hardware execution are outside these checks.

New evidence should retain its original wording and provenance. Update the adoption
map with the affected contract, missing evidence and existing task owner; use the task
tree for new work rather than creating a parallel research backlog here.
