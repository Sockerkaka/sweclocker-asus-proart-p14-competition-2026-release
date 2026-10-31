# Discovery design

Parent: [main design](../main_design.md). Shared style and validation conventions remain
in the [coding contract](../../../agent-design-and-project-goals-documentations/coding_conventions_contract.md).

## Execution ownership

The [task tree](../../../agent-design-and-project-goals-documentations/task_tree.md) is the single active queue. Milestones below describe
capabilities, not automatically authorized tasks. Read only the selected task's contracts;
retain blocked/deferred distinctions and record native evidence separately from simulation.

## Competition gate: M0 and release evidence

The [charter](../../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md) prioritizes inventory of the actual
hosts before broad collector expansion. The desktop is user-reported as a 12th-generation
Core i9 with Radeon RX 6900 XT; exact CPU SKU, RAM, OS, driver, and usable runtime targets
remain to be verified. The Surface model/architecture and GPU/NPU capabilities are unknown.
Do not assume an NPU or claim these machines were tested by this documentation review.

Save a native snapshot linked to revision/date for each available host; use sanitized
copies for public evidence and preserve raw originals privately. If a second host is
unavailable, disclose it. D2/D4-D6 remain capability-driven extensions; native validation
on foreign OSes and NPU discovery must not block the P0 CPU release.

## Purpose and ownership

Describe OS-visible CPU, GPU, and system memory with explicit provenance and unknowns.
Own `models.py`, `validation.py`, `devices.py`, `commands.py`, `cpu.py`, `gpu.py`,
`memory.py`, and `report.py` in this directory. The hardware snapshot is input to run
reporting; discovery must not depend on workload execution or presentation.

## Current contracts

- Hardware schema is `0.1`; exact fields and categories live in `models.py` and are
  enforced by device/report validators. Avoid a second handwritten schema in prose.
- Parse external values separately from command execution. Commands use explicit
  arguments, timeouts, and decoding. Parsers can be tested with supplied responses.
- CPU scope distinguishes a processor package from an OS system summary. System-wide
  core counts must not be presented as counts for an invented processor package.
- Memory describes the OS-visible system pool in bytes, not RAM modules or GPU VRAM.
- Preserve unknown values as `None`, source labels, and optional GPU driver information.
  Fallback fields apply to absent/None primary values, not malformed primary values.
- Category outcomes are `ok`, `error`, or `unsupported`. An empty successful device list
  differs from a failed or unsupported query. Expected collection failures can coexist
  with successful categories; unrelated programming failures surface.
- Assembly copies supplied records and assigns unique IDs within the snapshot. These
  IDs are not a cross-run physical-device identity guarantee. Validate relationships,
  UTC timestamps, and strict JSON safety before returning an assembled report.

## Scope boundaries

Do not infer benchmark throughput, CUDA/NPU availability, supported ML operations, or
quantization capability from a device name. Runtime capability probing belongs to a
future explicitly scoped runtime/backend responsibility. Discovery does not run a
benchmark, write result files, generate rankings, or require a notebook.

## Verification and milestones

Current evidence: parser/collector/validation tests simulate Windows, Linux, and macOS;
the README records native checks on the development Windows machine only.

| Milestone                                                   | State       | Acceptance evidence                                                                                                       |
| ----------------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------- |
| D1: Typed snapshots and partial collection outcomes         | Implemented | Existing unit and discovery integration tests                                                                             |
| D2: Validate native Linux/macOS collection                  | Proposed    | Captured representative responses, native runs, and regression fixtures with sensitive details removed                    |
| D3: Extend identity fields or device categories when needed | Proposed    | Concrete consumer need, updated types/validators, explicit unknown rules, schema compatibility decision, and parser tests |

For changes, cover malformed values, fallback behavior, missing commands, unsupported
OS dispatch, empty success, partial failures, and input mutation isolation as applicable.
Default tests must not depend on live hardware or foreign OS tools. A simulated branch
passing does not establish native compatibility. Only mark milestones complete with
recorded evidence; adding fields speculatively is outside current scope.

## Expansion for CPU/GPU/NPU experiments

The following is proposed, not part of schema 0.1. Inventory remains separate from
[runtime targets](../backends/backends_design.md). Add NPU identity only with an actual
collector and a deliberate hardware schema update; current validators accept exactly
CPU/GPU/memory. Do not reclassify an NPU as a GPU to avoid changing the schema.

Inventory should distinguish multiple physical GPUs, integrated/discrete classification
when observable, memory pools, and stable identifiers available from the OS. Unknown
classification/memory remains unknown. Local PCI or vendor identifiers can help runtime
mapping but are not guaranteed stable across boots/machines. Store provenance and mapping
confidence rather than joining on names alone. Discovery's existing positional IDs are
only snapshot-local identifiers.

Runtime-only devices can appear even when the OS collector is incomplete. Permit backend
targets with no matched inventory record and a reason; do not fabricate an OS record.
Conversely, a listed device may have no usable runtime. The UI/report must preserve both
facts. A missing NPU collector means unknown/unsupported discovery, not proof of no NPU.

Keep OS-specific code in current device modules until additional collectors make them
hard to navigate; then consider `discovery/platforms/` with parser fixtures moved alongside
the affected tests. Do not split by OS just to create directories. Live utilization,
power, and temperatures are experiment telemetry, not immutable device identity.

## Additional proposed milestones

- D4 / G3: Map runtime GPU targets to inventory where identifiers support it. Test two
  GPUs with similar names, multiple runtimes on one GPU, ambiguous/missing matches, and
  drivers that expose different device ordering.
- D5 / G5: Add one native NPU identity path and schema migration/reader fixtures, including
  absent hardware, unavailable collector, and malformed response outcomes.
- D6 / throughout: Maintain an OS/architecture evidence matrix with native validation
  date and sample provenance. Current simulated Windows/Linux/macOS branches are not
  proof of native support for every platform or device category.

Before claiming completion, provide a native snapshot and regression fixtures for each
new collector, with identifying details removed where appropriate. Discovery is useful
even without accelerator libraries installed; importing it must not initialize runtimes.

## Inventory contribution to benchmark participants

The [canonical vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract)
defines a benchmark participant as a hardware/software execution configuration. Discovery
contributes inventory and provenance; backends contribute runtime targets and observed
capabilities; experiments resolves the participant and requested challenge. Do not add a
second participant registry or infer effective thread counts from logical core inventory.

For the [suite protocols](../experiments/suites_design.md), memory capacity is context, not
an enforceable allocation cap or proof a workload fits. Shared RAM/accelerator pools need
explicit relationships where known. Hardware names, caches and core counts do not prove
performance scaling, sparse support, placement or trainability. Unknown remains unknown.
