# Repository working instructions

Build a credible local-first hardware and ML benchmarker. Current user instructions
define scope. Preserve user changes, the working CPU path, explicit measurement
semantics and saved evidence. Confirm the repository, branch/status and environment;
do not mistake a scratch workspace for the project checkout.

## Select context for the task

Use the [documentation map](docs/documentation_map.md) when ownership is unclear.
The [task tree](agent-design-and-project-goals-documentations/task_tree.md) is the only
execution queue: read its control panel and the named task, not the entire roadmap.
If no task is named, select ready work with satisfied dependencies and stop at its boundary.
Reuse unchanged context already read in the session.

| Task | Additional context to read |
| --- | --- |
| Localized fix | Affected source/tests and applicable area contract; consult adjacent designs only when crossing their boundary |
| UX or product interpretation | Relevant human story, [product intent](project_design_and_spec_goals.md), [presentation design](src/hardware_benchmark/presentation/presentation_design.md), applicable M4 contract and [launcher ADR](docs/decisions/ADR-0001-launch-interface.md) |
| Dataset/workload/comparison semantics | [Canonical vocabulary](src/hardware_benchmark/main_design.md#experiment-vocabulary-and-ownership-contract), affected area designs and [suite protocols](src/hardware_benchmark/experiments/suites_design.md) where applicable |
| Cross-area architecture | [Main design](src/hardware_benchmark/main_design.md) and the affected area contracts |
| Release, submission or scope/priority change | [Competition charter](agent-design-and-project-goals-documentations/competition_rules_and_goals.md), task-tree release gate and relevant evidence |
| Python or style work | Relevant [coding conventions](agent-design-and-project-goals-documentations/coding_conventions_contract.md), tool configuration and tests |
| Documentation only | Owners of the changed requirements, relevant links and status evidence |

If required guidance is missing, locate it or ask for that specific context; never invent
contracts from an archive. Human stories and research notes are proposals until approved.
The personal diary is human-owned; do not rewrite it or invent experiences.

## Always preserve

- No invented results, native support, execution placement, history or token totals;
  no silent fallback, weakened validation, schema drift or unlabelled simulations.
- Keep workload/schema 1.0 and existing CLI behavior intact unless an explicit scoped
  change authorizes otherwise. Unknown values remain unknown; unfinished cases stay visible.
- Trial means attempt; samples within it are not independent trials. Preserve varied
  axes, fixed conditions, work/quality rules, effective versus requested constraints and
  failure coverage. Never silently shrink, densify, change precision/model or hide failures.
- H1-H5, community APIs and prediction remain gated future work. Inventory does not prove
  runtime support. Roadmaps do not authorize uploads, publication, messages, deployment,
  spending, hardware tuning or broad refactoring. Routine choices within scope need no
  renewed approval. Documentation approval is not native or usability verification.
- Update the owning contract/task when semantics change; link rather than duplicate it.
  Keep source-local designs in place. Do not copy production logic into notebooks.

## Verify proportionately

Use Python 3.12+, strict Pyright and Ruff conventions. For Python changes run focused
tests, Pyright and Ruff lint/format. At milestone gates run `python -m pytest -q`,
`python -m pyright`, `python -m ruff check .`, `python -m ruff format --check .` and the
relevant bounded demo using the project environment. Windows may use `.venv/Scripts/python.exe`.
For docs-only changes check links/anchors, status, dependencies and `git diff --check`;
do not rerun benchmarks for prose. Record what was actually checked and relevant limits,
separating source inspection, automated tests, native runs and human review.

## New workloads and shared infrastructure

For workload additions or lifecycle/report/interface changes, read the main design's
[shared obligations](src/hardware_benchmark/main_design.md#shared-obligations-and-justified-specialization)
and affected area contracts. Inspect existing facilities before creating parallel ones;
record a concrete semantic mismatch when specialization is necessary. Follow the
task-tree task packet and workload design record. Classify newly discovered needs and
update their owner; a discovery does not automatically authorize broad consolidation.
