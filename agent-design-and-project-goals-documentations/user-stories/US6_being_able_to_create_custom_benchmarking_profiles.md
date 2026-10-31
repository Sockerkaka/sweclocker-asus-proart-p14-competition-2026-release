
# US6: Define and reuse custom benchmark experiments

Status: Bounded RF milestone selected; broader story group remains draft
Scope: bounded RF services, source CLI and desktop profile controls implemented; native dual-launcher package verified locally; manual desktop/HTML review and full acceptance pending

## Main user story

As a power user, developer, or researcher,
I want to define, save, and execute a reusable benchmark plan,
so that I can investigate specific performance questions without
modifying the application's source code.

## User context

I may want to compare supported workloads across dataset sizes,
execution targets, thread settings, or repeated trials.

I want to start with a built-in profile and progressively customize it.
For more advanced work, I may prefer invoking the tool from a terminal
or an external automation script.

The same experiment definition should be usable through supported
interfaces, including packaged application distributions.

## Related stories

### US6a: Customize an existing benchmark

As a power user, I want to save supported settings as a named profile,
so that I can repeat an experiment without configuring it again.

### US6b: Compose a bounded experiment plan

As a researcher, I want to combine supported datasets, workloads,
execution configurations, and repetition policies into an explicit plan,
so that I can systematically investigate a performance question.

### US6c: Invoke experiments from external tools

As a developer or engineer, I want a documented command-line interface
for validating and running saved plans and locating their results,
so that I can integrate the benchmarker into my own workflows.

## Shared acceptance criteria

1. **A preserved starting point**
   The built-in default remains available. Customization creates a
   separate profile rather than silently changing the baseline.
2. **An explicit experiment**
   The plan identifies the selected workloads, data preparation,
   varied settings, fixed conditions, execution order, and repetitions.
   Training trials and repeated prediction measurements are distinct.
3. **Compatibility checks**
   Before measurement begins, the tool checks the requested combinations
   against supported capabilities and explains invalid or unavailable
   configurations. It does not silently substitute another workload,
   dataset, precision, or execution target.
4. **A bounded preview**
   Users can inspect the resolved cases, trial counts, and applicable
   limits before execution. Resource estimates are labeled as estimates.
5. **Reproducible evidence**
   Each execution preserves its resolved plan, relevant versions,
   dataset identities and seeds, requested and effective settings,
   measurements, and outcomes.
6. **Consistent interfaces**
   GUI and command-line execution use the same validation and
   measurement rules. Compatible packaged builds can execute saved
   plans without requiring users to edit application source code.
7. **Useful automation behavior**
   The command-line interface provides documented arguments, machine-
   readable outcomes, and meaningful exit statuses. Result locations
   are explicit, allowing external scripts to locate saved evidence.
8. **Visible incomplete work**
   Cancellation, failures, unsupported cases, and unstarted cases remain
   visible. Completed evidence is retained.

## Design direction, not a committed implementation

- Separate experiment definitions from their execution.
- Keep benchmark services callable from both GUI and CLI entry points.
- Prefer declarative configuration for supported capabilities.
- Allow external scripts to orchestrate documented application commands.
- Version saved definitions and handle incompatibility explicitly.

## Outside the initial scope

- Designing a new general-purpose scripting language.
- Executing arbitrary code embedded in ordinary profiles.
- Supporting every combination of datasets, models, and devices.
- Dynamically installing dependencies or adding new algorithms.
- Distributed execution or unlimited parameter sweeps.

User-written workload extensions may become a separate future story.

## CNN-EXPERIMENT-01 activation

On 2026-10-20 the owner authorized a bounded configurable CPU CNN stage.
The [CNN contract](../../docs/cnn_experiment_design.md) owns its plans, generated images, SGD workload,
evidence and comparison limits. The task tree owns acceptance status.
Legacy defaults and formats remain unchanged. Desktop/package integration,
accelerators and the remainder of US6/H1-H5 are not activated by this stage.

## Configurable RF milestone selection

Selected 2026-10-20; design/task planning only in CE-DESIGN-01.
The [milestone contract](../../docs/configurable_rf_experiments_design.md) owns
the bounded profile/preview/trial/report/interface requirements and source audit.
US6a-c now have a selected bounded RF delivery slice; broader composition and the separate CNN feature retain their own status.
Implementation requires separately authorized task stages; this selection is not
source, runtime, packaged or usability acceptance. The task queue owns status.

## CNN foundation design selection

CNN-FOUNDATION-DESIGN-01 (2026-10-21) selects a separate typed PyTorch CPU
[training design](../../docs/cnn_training_foundation_design.md). It owns proposed
runtime qualification, synthetic data, fixed training/timing semantics and foundation
integration. This is design only: legacy NumPy CNN, RF defaults and their saved
formats remain unchanged. Implementation requires separately authorized stages.

### CNN CPU revision two implementation

The separately authorized implementation is recorded in the
[owning CNN contract](../../docs/cnn_training_foundation_design.md) and
[acceptance evidence](../../diary/sessions/2026-10-22-cnn-implementation-01.md).
The earlier design-only note is historical. Native source and extracted dual-launcher
workers are verified on this development machine; visible GUI/browser review remains.
Legacy RF/NumPy CNN semantics and release obligations are preserved.
