# Dataset-suite documentation alignment: 2026-10-18

Timezone: Europe/Stockholm. Scope: user-requested review of AGENTS, coding conventions,
competition charter, task tree, main design and every repository `*design.md` document.
This is documentation work, not completion of an implementation milestone.

## Context and decision

The user clarified dataset, workload, challenge, participant, suite and trial terminology,
and requested preservation of detailed H1-H5 intent for human and LLM contributors. Existing
documents used case/attempt/session and protected a bounded competition release.

Decision: retain that release and its current W1 next task, map trial to attempt, and give
the five suites an explicit future contract and activation path. Keep one owner per topic:
[main vocabulary](../../src/hardware_benchmark/main_design.md#experiment-vocabulary-and-ownership-contract),
[suite protocols](../../src/hardware_benchmark/experiments/suites_design.md),
[dataset recipes](../../src/hardware_benchmark/datasets/datasets_design.md),
[workload lifecycle](../../src/hardware_benchmark/benchmarks/benchmark_design.md),
[experiment policy](../../src/hardware_benchmark/experiments/experiments_design.md), and
[report interpretation](../../src/hardware_benchmark/reports/reports_design.md).

Alternatives not selected: replace case/attempt APIs, require all suites for competition,
or leave training intent only in chat. Those would introduce compatibility drift, expand
release scope, or lose the long-term goal. No runtime behavior or schema changes are made.

## Substantive corrections

- Square-size doubling is four times the entries, not elapsed time squared.
- Equal-entry rectangles are different from (n-i)*(n+i), which reduces entry count.
- Same-job concurrency is distinct from many-small versus one-large partitioning.
- Sparse storage and access patterns are distinct from dense zeros and transfer churn.
- Source datatypes differ from prepared input and compute/accumulation precision.
- Labeled synthetic tasks can support task-specific learning evidence, but not real-world
  quality or hardware-predictor accuracy without appropriate independent evidence.
- Training, evaluation, prediction, offloading and resource release have distinct meanings.
- Per-trial timeout, session budget and estimated/enforced/observed memory are separate.
- Largest-tested capacity and censored/partial outcomes must not become exact maxima or
  successful timing samples. Expected trends are not correctness acceptance requirements.

## Inspection and verification evidence

Read all ten pre-existing design documents, including the reports redirect, plus the four
root contracts. Enumerated ignored designs using `rg --files --hidden --no-ignore` with
Git/virtual-environment exclusions. Inspected README and CPU/reporting source identifiers
and boundaries; this is source inspection, not fresh runtime validation.

Git reported branch `main`; repeated `git status --short`, including explicit git-dir and
work-tree arguments, failed with "this operation must be run in a work tree". No repository
configuration repair, reset, staging or commit was attempted. A trustworthy working-tree
diff/revision assessment could not be established through status in this execution context.
Before/after SHA-256 guards and complete pre-edit file copies protect against overwriting
concurrent changes; they do not replace Git history.

Local review tooling and evidence are retained in the separate chat workspace under
`scratch/dataset-design-alignment/`: `before/`, `files/`, `manifest.json`, and `changes.diff`.
The preparation/check/apply scripts reside in that workspace's `scratch/` directory.
`check_dataset_designs.py` validates staged hashes and local Markdown targets/anchors;
`apply_dataset_designs.py` checks all original hashes before writing and verifies installed
bytes against the reviewed manifest. Tool outputs record executed checks and counts.

Manual consistency review retained schema/workload 1.0, exact W1 preset/manifest contracts,
existing milestone statuses, P0 gates and separate predictor/inference branches. All H1-H5
implementation gates remain deferred. Exact model, framework, size/budget defaults and
quality thresholds remain documented activation inputs, not invented settled decisions.

No Python application files, tests or dependencies changed. No pytest, Pyright, Ruff,
benchmark, accelerator/native measurement or external competition-rules recheck was run.
Existing rules verification dates are preserved, not renewed. No token usage total is
asserted. AI assistance produced the reviewed contract updates; the user's discussion is
the source of the project-direction clarification.

## Handoff

Next ready implementation task remains M2-CASES-01. The new research gates in
[task_tree.md](../../agent-design-and-project-goals-documentations/task_tree.md#dataset-suite-research-gates-2026-10-18-clarification)
preserve subsequent work without activating it. Revisit the release boundary only on an
explicit scope decision; revisit suite parameters when the corresponding branch is selected.
Designs, charter and task tree are locally ignored under current policy: preserve the
reviewed files in backed-up evidence and supply them to other clones/agents. This session
does not change ignore rules or claim that a durable off-machine backup was created.
