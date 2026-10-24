# ADR-0002: consolidate shared obligations incrementally

Status: accepted documentation/design direction by Project Maintainer, 2026-10-23.
Scope: strategy and ownership; no implementation or evidence-schema migration authorized.

## Context

RF and CNN implementations exposed useful differences in training, progress and partial
evidence. Parallel supervisors, GUI branches and renderers also create maintenance costs.
The owner values discovery through new workloads and does not require immediate uniformity.
The [assessment](../alignment/consolidation_2026-10-23.md) records the inspected baseline.

## Options and decision

| Option | Tradeoff |
| --- | --- |
| Continue independent pipelines indefinitely | Fast local discovery; repeated infrastructure and drift accumulate |
| Build a universal framework first | Premature interfaces may suppress real differences and increase migration work |
| Share understood obligations and consolidate concrete duplication incrementally | Preserves discovery while requiring explicit ownership and specialization rationale |

Choose the third option. The [main design](../../src/hardware_benchmark/main_design.md#shared-obligations-and-justified-specialization)
owns the obligation table. Workloads retain their mathematics, data signatures, timing
boundaries and quality criteria. Common report structure does not imply identical charts
or statistical populations. A single-workload profile should eventually use the same
suite path, rather than a second execution engine.

## Consequences and revisit triggers

New infrastructure must identify an existing reuse candidate and any semantic mismatch.
Shared lifecycle behavior is specified before shared classes. Preserve old readers and
defaults; add explicit versioning for changed meanings. Profile composition, resource
retention and a mixed-workload session remain future implementation work.
Keep Tk and offline HTML under ADR-0001. No new UI framework or arbitrary script loader.

Revisit an extraction when the same change must be made in multiple families, a shared
contract cannot be enforced consistently, or a new workload supplies a concrete missing
requirement. Revisit the strategy if adapters become more complicated than the behavior
they share. A different model alone is not sufficient reason for a parallel GUI/renderer.
