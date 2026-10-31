# Hardware discovery and ML benchmark exploration

A local hardware and ML benchmark project with a small NumPy CPU baseline, a fixed
random-forest training comparison, and offline reports. The Windows starting interface
runs the ML benchmark and produces HTML, Markdown and JSON together.

Latest private candidate: [2026-10-25 release packet](docs/releases/2026-10-25/README.md),
including the corrected r3 package, reproduction evidence and remaining acceptance checks.
The older preview instructions below remain available for historical bundles.


For the shared experiment terminology and a pipeline example, see the
[benchmark vocabulary guide](docs/benchmark_vocabulary.md). It describes current concepts
and clearly marked future directions; it does not assert that every feature is implemented.

## Project status and navigation

The proposed backend-first RF→CNN session is a design direction, not an implemented
feature. Existing RF and CNN workflows run separately.
For the current task and protected release review, use the
[task tree](agent-design-and-project-goals-documentations/task_tree.md). Other useful entry points:

- [Backend-first strategy](docs/balanced_backend_first_plan.md): proposed milestones and scope.
- [Documentation map](docs/documentation_map.md): where project decisions and evidence live.
- [Source and environment baseline](docs/b1_1_baseline_2026-10-30.md): recorded identities, not a new benchmark run.
- [Spring-cleaning plan](docs/spring_cleaning_plan_2026-10-30.md): evidence protection and cleanup candidates.
- [Release review](docs/releases/2026-10-25/README.md): the private candidate and outstanding checks.

## Start the desktop preview (Windows, no terminal)

These instructions describe the historical M4B preview; the latest private candidate
is linked above. The M4B preview runs the existing three-size random-forest benchmark and creates the
interactive HTML report, Markdown and JSON in one operation.

The local preview built during this milestone is in `dist/m4b-preview-v5/`:
open `HardwareBenchmark/HardwareBenchmark.exe` directly, or extract the ZIP alongside it.
Generated application bundles are ignored by Git and are not included in source checkouts.

1. Right-click the supplied `HardwareBenchmark-Windows-x64.zip` and select **Extract All**.
2. Open its `HardwareBenchmark` folder and double-click **HardwareBenchmark.exe**.
3. Click **Start benchmark**. The app shows progress and an explicit final outcome.
4. Read the automatically opened report, or use **Open report** and **Open results folder**.

Keep the EXE and `_internal` folder together. Each run gets a new dated folder under
`%USERPROFILE%/HardwareBenchmark/Results` by default. You can choose another location.
Python installation and an internet connection are unnecessary for the portable build.
Read [the complete desktop quickstart](docs/DESKTOP_QUICKSTART.txt) for stopping and
troubleshooting. This is a private unsigned Windows x64 preview, not a public release.

Developer source launch after installing `.[dev,ml]`: `python -m hardware_benchmark.desktop`.
The installed `hardware-benchmark-desktop` GUI entry point also launches it.
To build a new portable preview with a Windows x64 Python environment:

```powershell
python -m pip install -e ".[dev,ml,desktop-build]"
python tools/build_desktop.py --output dist/my-new-preview
```

Use a new output directory each time. The builder includes the runtime, source hashes,
dependency inventory, third-party notices, ZIP and SHA256.txt. It does not publish anything.
See [the desktop design](docs/m4b_desktop_design.md) for lifecycle and extension boundaries.

## Setup

For the portable Windows preview, use the steps above. Source installation requires
Python 3.12 or later. From the repository root on Windows PowerShell:

```powershell
py -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -e ".[dev,ml]"
& .\.venv\Scripts\python.exe -m hardware_benchmark.desktop
```

For Linux/macOS source installation in Bash or a similar shell:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev,ml]'
.venv/bin/python -m hardware_benchmark.desktop
```

The source GUI needs Tk and a graphical session; Linux may require a separate system Tk
package. There are currently no packaged Linux/macOS launchers, and those environments
have not been verified here. The tested ML runtime is AMD64 Python 3.14.7 on a Windows
ARM64 laptop. Availability of the pinned ML dependencies may differ on other platforms.
Headless environments can use the CLI commands below instead of launching the GUI.

Use `.[dev]` for CPU-only development without the optional ML runtime. Jupyter is not
required. In subsequent commands, `python` means your project environment's interpreter:
use `& .\.venv\Scripts\python.exe` on PowerShell or `.venv/bin/python` on Bash if you
have not activated that environment.

See [command_list.md](command_list.md) for tests, report exports, reopening saved RF
evidence, inspecting JSON and platform-specific file-opening commands.

## Run

```powershell
hardware-benchmark --rows 128 --columns 128 --seed 42 --output-dir benchmark_results
python -m hardware_benchmark --help
```

The default is a quick smoke workload. Each run saves one JSON file containing a hardware
snapshot, software versions, the requested configuration, timing samples, and validation
results. Paths are relative to the current working directory. Existing result files are
not overwritten. Results remain ignored by Git.

The workload measures float64 NumPy squaring (including its temporary allocation), sum
reduction, and Python scalar conversion. Dataset generation, warmup, and output validation
are outside the workload timing. This is not a general CPU score or an ML inference test.

The input limit defaults to 64 MiB; the estimated array working-set limit defaults to
128 MiB (input plus temporary). This estimate is not a process peak-memory guarantee.
Benchmark validation/allocation failures are recorded with a nonzero CLI exit status.
Partial hardware-discovery failures are recorded separately and do not prevent CPU work.

## Read a saved report and export Markdown

Export the included real-run example, or replace the input path with one of your own
saved schema 1.0 reports:

```powershell
hardware-benchmark export tests/data/reports/native_success.json --output benchmark_results/example-report.md
python -m hardware_benchmark export tests/data/reports/native_success.json --output benchmark_results/example-report-python.md
```

Open the resulting `.md` file in a Markdown preview. It starts with the outcome and a
plain-language timing summary, followed by settings, timing and hardware tables, and
limitations. Expand **Technical details** for individual timings, checksums, identities,
and thread settings. A viewer without expandable-section support may show those details
inline. [Read the example report](tests/data/reports/native_success.md).

To print only Markdown to the terminal, omit `--output`:

```powershell
python -m hardware_benchmark export tests/data/reports/native_success.json
python -m hardware_benchmark export --help
```

Export is offline: it does not discover hardware or rerun the benchmark. The source JSON
is unchanged; output files are created exclusively and existing files are never replaced.
Choose a new output filename when exporting again. Parent directories are created after
successful validation. An interrupted/disk-failed write can leave a partial new file.

The reader validates schema 1.0, configuration/result agreement, checksums and timing
statistics. Invalid or unsupported reports fail with an actionable message. Imported
files are limited to 8 MiB, 32 nesting levels, 10,000 items per container/timing array,
100,000 visited values, and 65,536 characters per string. These are import limits, not
new benchmark limits. UTF-8 with an optional leading BOM is supported. Old standalone
benchmark JSON and future schemas are not silently converted.

Export exits with 0 on success, 1 on read/validation/write failure, and 2 for invalid
arguments. An internally valid report describing a failed benchmark can still be
exported successfully: the Markdown clearly describes that failure.

The measurement CLI also already supports rectangular arrays and repetition settings:

```powershell
python -m hardware_benchmark --rows 128 --columns 512 --warmup-runs 3 --measured-runs 20 --seed 42 --output-dir benchmark_results
```

This performs three untimed warmups and twenty measured calls on one generated input.
It does not create twenty independent experiments or perform ML training. Each benchmark
run still saves JSON; Markdown export is a separate command so it can be repeated offline.

## Compare three CPU input sizes

```powershell
python -m hardware_benchmark compare-cpu --host-label my-computer --output-dir benchmark_results
```

This runs the same numerical operation serially at 128x128, 512x512 and 1024x1024.
The fixed `cpu-size-smoke-v2` preset uses seed 42, two untimed warmups and five measured
calls per size. Largest input: 8 MiB; largest estimated input plus temporary: 16 MiB.
These are array estimates, not a process-memory cap or hard execution timeout.

The printed comparison directory contains an immutable `plan.json`, individual schema
1.0 reports in `runs/`, a final `manifest.json`, and `summary/summary.json` plus
`summary/summary.md`. Open the Markdown for mean/median/min/max timings, raw samples,
conditions, failures and comparison groups. Nothing is uploaded or opened automatically.
Pass `--source-revision YOUR_REVISION` to record a code identity; the default is explicitly
unknown. Host labels and revisions are operator declarations; review them before sharing.

Rebuild a report offline using the actual directory printed by the command:

```powershell
python -m hardware_benchmark summarize-cpu benchmark_results/cpu-comparison-UUID --output-dir benchmark_results/rebuilt-summary
```

Replace `cpu-comparison-UUID` with your directory. The destination must not already exist.
Repeated exports from unchanged evidence have identical contents. Malformed source reports
contribute no timings; missing/invalid cases stay visible. Different software/system/CPU
conditions are placed in separate groups. Unknown thread counts remain unknown.

Both commands return 0 if every case succeeds, 1 for unsuccessful cases or I/O/import
failure, and 2 for argument errors. A return of 1 can still produce a useful failure report.
Write failures stop subsequent execution. Interrupted runs retain earlier files; when
possible a final manifest marks unfinished cases. An abrupt stop may leave only a plan
and reports, without a final manifest. There is no automatic recovery/resume; do not
interpret partial files as completed evidence or overwrite them on another attempt.

This is a size-response experiment, not ML training/inference or a machine ranking.
Fixed ascending order, background load, cache effects, thermals and power state can
affect timings. Samples within a case are repeated calls on the same generated input;
use separate comparison invocations to investigate between-run variability.

## Design and development context

Start with the [documentation map](docs/documentation_map.md) to find product intent,
release scope, tasks, architecture and evidence. [AGENTS.md](AGENTS.md) owns conditional
reading routes; [Copilot instructions](.github/copilot-instructions.md) use the same route.
The [task tree](agent-design-and-project-goals-documentations/task_tree.md) is the only
active queue. Human goals and stories are intent until reconciled into approved contracts.

Approved design files are tracked; source-local `*design.md` files remain beside their
areas. Verify file availability in the actual checkout. Links provide navigation, not
automatic context loading. The [2026-10-18 alignment analysis](docs/alignment_and_velocity_analysis.md)
is historical; [DOC-ALIGN-01](docs/alignment/doc_align_01.md) records the current alignment.

The [early notebook](docs/history/notebooks/README.md) is archived learning history.
Package development and tests do not require maintaining or executing it.

## Planned expansion

The package implements the NumPy CPU baseline, bounded CPU/RF comparisons, offline
reports and a Tk starting interface with HTML results. The [launcher decision](docs/decisions/ADR-0001-launch-interface.md)
retains that interface until a demonstrated need justifies changing it. Broader target,
workload and research designs describe future coverage, not implemented features.
Community aggregation and hardware prediction follow good benchmark data and a mature
run/report experience; they are not requirements of the current benchmark deliverable.

- [Backends and device selection](src/hardware_benchmark/backends/backends_design.md)
- [Datasets and model artifacts](src/hardware_benchmark/datasets/datasets_design.md)
- [Experiment plans and measurement](src/hardware_benchmark/experiments/experiments_design.md)
- [Reports and comparison](src/hardware_benchmark/reports/reports_design.md)
- [Presentation](src/hardware_benchmark/presentation/presentation_design.md)
- [Optional publishing](src/hardware_benchmark/publishing/publishing_design.md)

The charter defines competition priorities; the main design maps them to technical goals.
The minimum release protects the CPU CLI, validated saved-report reading, Markdown, one
bounded workload/size comparison, and a reproducible evidence-backed Swedish explanation.
GPU/model/UI work is optional; NPU and publishing must not block submission. The broader
directory architecture is a longer-term direction, not a required competition checklist.

## Repository map

| Location                                              | Responsibility / status                                                                                                         |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `src/hardware_benchmark/`                           | Installable Python package; CLI, orchestration, and JSON writing                                                                |
| `src/hardware_benchmark/discovery/`                 | Implemented hardware inventory, parsing, and validation                                                                         |
| `src/hardware_benchmark/benchmarks/`                | Implemented NumPy CPU workload and measurement policy                                                                           |
| `src/hardware_benchmark/reports/`                   | Implemented saved-report validation, reading, and Markdown export                                                               |
| `src/hardware_benchmark/backends/`, `publishing/` | Design-only areas; create Python modules when an authorized feature needs them                                                  |
| `tests/unit/`, `tests/integration/`               | Behavioral checks and small multi-component workflows                                                                           |
| `tests/support/`, `tests/data/`                   | Shared test helpers and fixtures; report examples include provenance                                                            |
| `docs/`, `docs/history/`                          | Project analysis and clearly separated historical material                                                                      |
| `docs/history/notebooks/`                           | Frozen early learning notebook, outside the production workflow                                                                 |
| `diary/`, `diary/sessions/`                       | Usage/evidence conventions and dated records, not a second task queue                                                           |
| `benchmark_results/`                                | Ignored local JSON/Markdown outputs; `legacy/` holds old-format results and `m1-evidence/` preserves verification artifacts |
| `.github/`, `.vscode/`                            | Coding-assistant instructions and editor/test configuration                                                                     |

`pyproject.toml` owns dependencies and tool configuration; the two requirements files
delegate to it. `README.md` explains use, `AGENTS.md` routes coding work, the charter owns
product priorities, `task_tree.md` owns the active queue, and area designs own contracts.
Some planning files are intentionally local/ignored under the current policy.

`.venv/`, `src/*.egg-info/`, `__pycache__/`, `.pytest_cache/`, and `.ruff_cache/` are generated
environment/install/cache data. They are not additional maintained application components.

## Code and learning material

- `src/hardware_benchmark/discovery/`: schemas, validation, OS collectors, hardware reports.
- `src/hardware_benchmark/benchmarks/cpu_baseline.py`: configuration and CPU measurement.
- `reporting.py`, `storage.py`, `cli.py`: combined reports, persistence, and execution.
- `reports/`: bounded saved-report reading, validation, human-facing Markdown, and export.
- [Archived discovery diary](docs/history/notebooks/README.md): preserved learning history,
  including earlier execution errors; not an active tutorial or production dependency.
- [Benchmark design](src/hardware_benchmark/benchmarks/benchmark_design.md): implemented behavior,
  measurement boundaries, and future milestones.
- [Coding conventions](agent-design-and-project-goals-documentations/coding_conventions_contract.md) and [test guide](tests/README.md).

Discovery and benchmarking now have one authoritative implementation in the package.
The old notebook extraction bridge and standalone scripts have been retired. Run the
package with `python -m hardware_benchmark`. Historical standalone JSON files are preserved
under `benchmark_results/legacy/`; current combined reports use schema 1.0. Existing
schema 1.0 results, user-created Markdown, and M1 evidence retain their original paths.

## Verification

```powershell
python -m pytest -q
python -m pyright
python -m ruff check .
python -m ruff format --check .
```

Tests simulate Windows/macOS/Linux command responses. Native discovery has been checked
on the development Windows machine; native Mac/Linux compatibility still needs testing.

## Optional CPU machine-learning pilot (M3)

Install the optional pinned runtime in the active project environment:

```powershell
python -m pip install -e ".[dev,ml]"
python -m hardware_benchmark compare-rf --host-label MY-PC --source-revision MY-REVISION --output-dir benchmark_results/rf-first
python -m hardware_benchmark summarize-rf benchmark_results/rf-first --output-dir benchmark_results/rf-first-export
```

Use a new output directory each time. The source revision is your declared revision;
the report also records hashes of the Python sources actually executed. The command
writes the plan, three trial reports, manifest, summary JSON and `summary.md`.
No trained model is saved or downloaded. Offline export needs only the core dependencies.

The pilot fits a new 32-tree random forest (maximum depth 8, n_jobs=1) to each of
1,024 / 4,096 / 16,384 training rows with 16 features. All cases predict the same
2,048 held-out examples. It reports separate preparation, initialization, fit, prediction
and evaluation times, accuracy, a training-majority baseline, and visible failures.
Five prediction samples reuse one model; they are not five independent training trials.

Inputs are reproducible synthetic data. Results describe this recipe on the recorded
runtime, not general ML performance or a universal CPU score. A 16 MiB managed-array
estimate excludes model/runtime allocations; there is no hard timeout. The tested host
uses an AMD64 Python interpreter on Windows ARM64 hardware. Other platforms are not
claimed native-verified. n_jobs=1 does not force all process thread pools to one thread.

Missing/incompatible ML dependencies produce unavailable outcomes with exit code 1.
Valid low-accuracy results remain visible and return 0; syntax errors return 2.
`pytest -m ml` exercises the real runtime; those tests must execute for ML acceptance.
Core-only test runs skip only those marked ML tests.

See the [M3 protocol](docs/m3_random_forest_design.md),
[acceptance and learning record](diary/sessions/2026-10-19-m3.md), and
[native example](benchmark_results/m3-evidence-20261019T102741Z/trial-1/summary.md).
Native results are private ignored local evidence; release packaging is a separate task.

## Interactive offline report (M4A first version)

Export a saved RF comparison; no ML installation, server or internet connection is needed:

```powershell
python -m hardware_benchmark export-rf-html benchmark_results/rf-first --output benchmark_results/rf-first.html
```

Open that HTML file in a normal browser. The parent folder must exist; existing files are
never overwritten. Choose training time, prediction latency or accuracy; switch prediction
mean/median, show the five calls, hide sizes or reset. Compatible groups stay separate.
The full results table always retains failures and hidden chart cases. Expand explanations
to learn the terminology, or technical details to inspect raw measurements and conditions.
JavaScript is needed only for the charts; tables and explanations work without it.

This first version covers **one saved M3 random-forest comparison**. It does not run a
benchmark, browse collections, display M2 CPU reports or upload results. The file embeds
local machine/source metadata; review it before sharing. JSON and Markdown remain unchanged.
Exit 1 can accompany a useful HTML report containing failed/malformed cases; those failures
stay visible. Syntax errors return 2; a fully valid comparison returns 0.

[Open the generated M3-based example](benchmark_results/m4a-report.html).
[Design and review checklist](docs/m4a_report_viewer_design.md) ·
[Implementation evidence](diary/sessions/2026-10-19-m4a.md).
Browser visual and beginner-usability review remain pending; automated logic tests do not
replace that review. Optional developer chart tests use Node when available; Node is not
required to install the benchmark package or open the exported HTML.

## Configurable CPU CNN experiments

The source CLI supports a small NumPy CNN trained with mini-batch gradient descent.
Copy and edit [the example plan](docs/examples/cnn-size-plan.json) to reuse an experiment.
Rows/columns are image height/width; `examples` controls the training image count.
`seed` reproduces generated data; `model_seed` controls fresh trial initialization.
Declare exactly the settings that differ between cases in `varied_axes`.

```powershell
& .venv/Scripts/python.exe -m hardware_benchmark cnn validate docs/examples/cnn-size-plan.json
& .venv/Scripts/python.exe -m hardware_benchmark cnn run docs/examples/cnn-size-plan.json --output-dir benchmark_results/cnn-first --host-label local-desktop --source-revision YOUR_REVISION
& .venv/Scripts/python.exe -m hardware_benchmark cnn summarize benchmark_results/cnn-first --output-dir benchmark_results/cnn-first-export
```

Use a new output directory each time. Read `summary.md`; JSON retains raw timings,
data/model hashes, configuration, hardware/runtime context and partial failures.
Training trials reset the model; prediction samples reuse it. Compare speed alongside
held-out quality, not as a universal hardware score. Fixed epochs at different sizes
are different work. Memory estimates are not enforced caps and no hard timeout is provided.
Full limits and timing definitions: [CNN contract](docs/cnn_experiment_design.md).
This command is not yet exposed in the desktop UI or verified in native packaged builds.
Legacy default CPU and RF commands/reports remain available.
