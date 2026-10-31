# Benchmark vocabulary and pipeline guide

Status: explanatory guide aligned with Project Maintainer's 2026-10-28 terminology direction. The
[main design](../src/hardware_benchmark/main_design.md#experiment-vocabulary-and-ownership-contract)
is the canonical vocabulary and owns cross-area boundaries. The
[task tree](../agent-design-and-project-goals-documentations/task_tree.md) owns execution
status. Examples below describe a possible future common session; they do not claim that a
general profile language, shared dataset manager or mixed-workload scheduler is implemented.
Existing schemas, API names and historical evidence retain their original meaning.

## A plain-language map

A **dataset** is the input. A **model** is an algorithm or architecture. A **workload**
describes what operations are performed and measured. A **case** resolves a workload,
dataset and execution conditions into one precise configuration. A **trial** is one
attempt to execute that case; a **stage** is a named part of the work. A **worker** is an
execution process, and a **supervisor** coordinates the plan and worker lifecycle.

A **suite** groups cases around a question and comparison policy. A **session** is one
execution of a resolved plan, which can include one or more suites. A **task** is work the
supervisor schedules, such as preparing a dataset or executing a trial. A task is not
necessarily its own process. A **sample** is one explicitly defined timing measurement
within a trial: samples are not independent trials.

| Use this term | What it identifies | Avoid conflating it with |
| --- | --- | --- |
| Dataset recipe | Versioned instructions to generate, resolve or acquire inputs, including preparation and target semantics | The actual data |
| Dataset instance | Actual materialized inputs and their identity, shape, dtype, provenance and split | A recipe or an unrelated instance from the same seed |
| Dataset family / series | Related instances selected for a declared question or axis | A training minibatch, which is examples consumed together in one model step |
| Model specification | Architecture, initialization/hyperparameters or a pinned trained artifact | An entire train/evaluate workload |
| Workload recipe | Model/operations, input contract, stages, work limits, quality rules and timed regions | A worker process or a score |
| Benchmark profile | Versioned selection of suites/workloads, inputs, defaults, editability and policies | A settings preset, an executable extension or a hardware challenge alone |
| Settings preset | Saved choices allowed by a matching profile version | The immutable resolved plan |
| Challenge profile | Requested targets, thread/concurrency policy, budgets and related conditions | The overall benchmark profile |
| Requested plan | What the profile and user ask for | Evidence that settings were applied |
| Resolved plan | Explicit validated cases, order, dependencies and policies frozen for the session | A finished result or proof of execution placement |
| Case | One resolved combination of workload, input, participant, conditions and measurement policy | An independent trial or a model family |
| Trial / attempt | One attempt to run a case, including interrupted or failed work | A sample, retry or full session |
| Stage | Named part of preparation, computation, evaluation or persistence | A whole trial unless explicitly scoped that way |
| Worker | Process assigned schedulable work | A workload, suite or permanent dataset-family owner |
| Supervisor | Parent coordinating execution, worker lifetime and session resource decisions | The model being measured |
| Suite | Versioned question, cases, metrics and comparison rules | A worker process, ordered execution plan or universal ranking |
| Pipeline | Sequence or dependency graph of preparation and work | Evidence that work was executed |
| Session | One execution of a resolved plan | A reusable suite definition |
| Telemetry policy | Requested sensors, scope and collection frequency, plus recorded effective availability | Per-trial duration or guaranteed sensor support |
| Result | Outcome and associated measurements/evidence, including failure and missingness | A score or an unsupported inference |

A result's **participant** means the system/runtime being benchmarked. This is different
from a human competition entrant. A requested setting and an effective observed setting
are different; if the latter cannot be verified, record it as unknown.

## Example pipeline

```mermaid
flowchart TD
    A["Benchmark profile + user settings"] --> B["Supervisor resolves a session plan"]
    B --> C["Prepare dataset family"]
    C --> D["Dataset instances + identities"]
    D --> E["Case A: CNN with smaller images"]
    D --> F["Case B: CNN with larger images"]
    E --> G["Trial A1: stages → outcome"]
    E --> H["Trial A2: stages → outcome"]
    F --> I["Trial B1: stages → outcome"]
    F --> J["Trial B2: stages → outcome"]
    G --> K["Saved evidence and reports"]
    H --> K
    I --> K
    J --> K
```

The suite's question might be: “How does image size affect this fixed-work CNN training
procedure?” Each case uses the correctly sized instance. The arrows express dependencies,
not simultaneous execution or one process per box. A trial might include model setup,
training and evaluation; the workload contract declares which stages are timed.

One worker at a time is the initial scheduling direction. The worker may use numerical
libraries with their own threads: worker concurrency and compute threads are separate
settings. Request a single-thread baseline where supported, and record the actual effective
setting or unknown. Other thread counts and parallel workers can later be explicit comparison
cases. Do not silently change work or claim one thread from a requested setting alone.

## Dataset lifecycle and handoffs

The future supervisor is responsible for the session-level decision about which dataset
instances are prepared, which tasks may use them, how long they are retained and when
benchmark-owned temporary resources can be released. A worker may perform the actual
preparation and can own process-local memory. A handoff may be a validated artifact path
and manifest rather than copying large arrays between workers. Matching shape or dtype alone
does not prove two workloads have compatible targets, preprocessing or semantics.

Declare reuse, cache/residency and timed preparation boundaries in the plan. Reuse can
answer “how long is model work with prepared data?” A fresh-start case can include dataset
creation/loading and transfers when those are the intended measurement. Both are useful;
their results answer different questions. Clean up only known application-owned resources
under the selected retention policy after the final consumer and worker exit. Never delete a
user's input or unrelated/shared cache. Keep identity/provenance even after permitted cleanup.
The current RF and CNN family implementations manage their own existing resources; no common
supervisor-owned data manager is implemented by this document.

## Profiles, hooks and headless use

The long-term profile can be a human- and machine-readable declarative document selecting
registered workload and dataset hooks, their order, default and editable/locked settings,
measurement/telemetry policy, execution policy and report options. A common baseline may
be supplemented by validated workload/case-specific metrics, timing boundaries and telemetry
overrides; record the effective policy and comparison compatibility. A preset stores allowed
choices for a matching profile. Validation resolves the exact immutable session plan.

A GUI and a future headless workflow should use the same validated semantics. A profile is
not necessarily executable code: preview should not launch work or execute arbitrary code.
Extension code for new workloads is a separately reviewed future mechanism. The illustrative
example below is a design sketch, **not current syntax**:

```yaml
profile: local-ml-basics
version: 1
workloads:
  - id: random-forest-training
    dataset: tabular-small
    settings: { trials: 2 }
    editable: [trials]
  - id: cnn-training
    dataset: synthetic-lines
    settings: { trials: 2 }
    editable: [trials]
measurement: { timing: standard, telemetry: off }
execution: { order: listed, max_active_workers: 1 }
```

Default order is explicit and visible. Only an explicitly selected ordering policy may
shuffle/counterbalance cases; record the resolved order. Ordering can affect cache, thermal
and other conditions, but such effects require controlled evidence. Locked fields support
standardization, while hashes identify artifacts: neither a lock nor a client-reported hash
alone proves an honest run. A later upload requires separate privacy, provenance and
validation design.

## Inputs, telemetry and reports

Use synthetic data to probe reproducible operation costs. Learnable synthetic tasks support
quality claims only for their declared task; fixed-work arbitrary noise can measure execution
but does not establish real-world learning. Real labeled data can provide a separate,
application-oriented track with version, rights, split, preprocessing and quality criteria.
For example, [Oxford-IIIT Pet](https://robots.ox.ac.uk/~vgg/data/pets/) provides cats and
dogs and [torchvision's dataset interface](https://docs.pytorch.org/vision/main/generated/torchvision.datasets.OxfordIIITPet.html)
can explicitly download it. This is a candidate, not an adopted dependency or proof of the
owner's remembered source. Confirm terms, size, attribution and source-image rights before
use; provide offline/local acquisition. No download should occur during profile preview.

For future comparable baselines, begin with required timing/evidence and optional periodic
telemetry off. Instrumented runs declare collector/version, sensor, device/scope, units,
interval, clock, missing values and policy. Sampling has cost and may change behavior;
compare overhead with controlled pilots. Turning it off does not by itself restore identical
conditions. Missing sensors stay unavailable or unknown, never zero. Data and telemetry
collection must not silently change the workload or its timed boundaries.

JSON or other authoritative evidence records the actual plan, outcomes, raw observations,
work and provenance; concise Markdown and accessible interactive HTML derive from validated
report services. Mean and standard deviation must identify observations, units and count;
independent trials differ from within-trial samples. Heatmaps/3D/fitted curves are future
options with labeled axes and coverage. A fitted curve is descriptive over its tested range,
not proof of causation or a universal hardware score. A detailed JSON report is not assumed
anonymous; future sharing needs an explicit preview and allowlisted payload.

For implementation status, read the [current source assessment](../src/hardware_benchmark/main_design.md#current-source-assessment)
and [task-tree control panel](../agent-design-and-project-goals-documentations/task_tree.md#control-panel).
