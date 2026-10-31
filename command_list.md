# Command reference

Run these commands from the repository root after source installation. The portable
Windows application needs none of these commands for normal use. Its guide is
[DESKTOP_QUICKSTART.txt](docs/DESKTOP_QUICKSTART.txt).

## Install and choose Python

Python 3.12+ is required. The verified ML environment is Windows, AMD64 Python 3.14.7
on a Windows ARM64 laptop. Linux/macOS source execution has not been verified here;
availability of the pinned ML wheels and hardware discovery capabilities may vary.

Windows PowerShell, initial setup:

```powershell
py -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -e ".[dev,ml]"
```

Linux/macOS, Bash or a similar shell, initial setup:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev,ml]'
```

Use `.[dev]` instead if you only need the NumPy CPU benchmark and development checks.
The random-forest benchmark requires the optional `ml` dependencies. Installing extras
downloads dependencies; already-installed benchmarks and saved HTML reports work offline.

The commands below use `python` as shorthand for the project interpreter. You can
activate the environment (`. .venv/bin/activate` in Bash) or replace `python` with its
explicit path. In PowerShell that replacement is `& .\.venv\Scripts\python.exe`;
in Bash it is `.venv/bin/python`. Activation is optional.

## Launch the starting interface

```text
python -m hardware_benchmark.desktop
```

Then press **Start benchmark**. The GUI runs the three RF cases, saves HTML, Markdown
and JSON, and opens the report. Default results: `~/HardwareBenchmark/Results` (on
Windows, `%USERPROFILE%\HardwareBenchmark\Results`). Each run gets a new dated folder.
The installed `hardware-benchmark-desktop` command is another source-launch entry point.

The source GUI uses Tk. It needs a graphical session and an available `tkinter` module.
On Linux, Tk may be a separate operating-system package. On headless systems, use the
CLI below. There is currently no packaged Linux/macOS launcher or browser Start page.

## Run the default RF benchmark from a terminal

```text
python -m hardware_benchmark compare-rf --host-label MY-PC --source-revision MY-REVISION --output-dir benchmark_results/rf-first
```

Replace the two labels with your own machine/code identifiers. The output directory
must be new. This is the same fixed M3 workload used by the GUI: three training sizes,
one model fit per size and five measured prediction calls per fitted model.

The comparison directory contains `plan.json`, `manifest.json`, trial files and a
`summary` subdirectory with `summary.json` and `summary.md`. A direct CLI comparison
does not automatically open a report. Build the HTML separately:

```text
python -m hardware_benchmark export-rf-html benchmark_results/rf-first --output benchmark_results/rf-first.html
```

Open the resulting file in a browser. The parent directory must exist, and the output
file must be new. No server is needed.

## Recreate reports from saved results

Rebuild JSON/Markdown summaries without rerunning the benchmark:

```text
python -m hardware_benchmark summarize-rf benchmark_results/rf-first --output-dir benchmark_results/rf-first-rebuilt
```

For a desktop run, point these commands at its **evidence** folder, not its top-level
`benchmark_results.json`. For example, replace `YOUR-RUN` with the dated folder name:

```text
python -m hardware_benchmark export-rf-html "C:/Users/YOUR-NAME/HardwareBenchmark/Results/YOUR-RUN/evidence" --output benchmark_results/reopened.html
```

The HTML exporter needs the complete RF comparison directory (plan, manifest and trial
JSON files). It cannot turn arbitrary JSON or an isolated RF summary into this viewer.
Keep the whole run directory. For a successful desktop run the ready-made `report.html`
already contains the interactive report and can be reopened directly.

## Run the NumPy CPU baseline

One small numerical workload, saved as a single schema 1.0 JSON report:

```text
python -m hardware_benchmark --rows 128 --columns 128 --seed 42 --output-dir benchmark_results
```

Three fixed sizes with a comparison summary:

```text
python -m hardware_benchmark compare-cpu --host-label MY-PC --output-dir benchmark_results
```

The command prints its new comparison directory. Substitute that directory below:

```text
python -m hardware_benchmark summarize-cpu benchmark_results/cpu-comparison-UUID --output-dir benchmark_results/cpu-rebuilt
```

Export one CPU schema 1.0 JSON to Markdown, using the included example:

```text
python -m hardware_benchmark export tests/data/reports/native_success.json --output benchmark_results/cpu-example.md
```

The `benchmark_results` parent will be created by the CPU export command. CPU reports
currently have Markdown export; the interactive HTML exporter is for RF comparisons.
The NumPy workload measures numerical squaring/reduction rather than model training.

## Inspect JSON and open files

Pretty-print any valid JSON without a separate JSON application:

```text
python -m json.tool path/to/result.json
```

Windows PowerShell examples:

```powershell
Get-Content .\path\to\result.json -Raw | ConvertFrom-Json
Invoke-Item .\benchmark_results\rf-first.html
Get-ChildItem .\benchmark_results
```

Linux desktop (if `xdg-open` is installed), or macOS:

```bash
xdg-open benchmark_results/rf-first.html  # Linux desktop
open benchmark_results/rf-first.html      # macOS
ls benchmark_results
```

On a headless system, copy the HTML to a computer with a browser or read the Markdown.

## Tests and checks

Full milestone gate:

```text
python -m pytest -q
python -m pyright
python -m ruff check .
python -m ruff format --check .
```

Desktop lifecycle/report tests:

```text
python -m pytest tests/unit/test_desktop_session.py tests/unit/test_desktop_controller.py tests/integration/test_desktop_worker.py -q
```

HTML report checks:

```text
python -m pytest tests/integration/test_rf_html.py -q
```

Real ML-runtime checks, or a run excluding those marked checks:

```text
python -m pytest -m ml -q
python -m pytest -m "not ml" -q
```

Excluding ML checks does not verify real model execution. Test fixtures and simulated
models do not establish support on another device or operating system.

## Discover command options

```text
python -m hardware_benchmark --help
python -m hardware_benchmark compare-rf --help
python -m hardware_benchmark summarize-rf --help
python -m hardware_benchmark export-rf-html --help
python -m hardware_benchmark compare-cpu --help
python -m hardware_benchmark summarize-cpu --help
python -m hardware_benchmark export --help
```

Top-level help describes the CPU baseline; ask each subcommand for its own options.
Execution/export exit code 0 means all relevant cases succeeded, 1 means a failure or
unsuccessful cases, and 2 means invalid command arguments. A nonzero result may still
leave useful failure reports; read the outcome rather than assuming an empty directory.

## Build a portable Windows preview (maintainers)

With a Windows x64 project interpreter:

```text
python -m pip install -e ".[dev,ml,desktop-build]"
python tools/build_desktop.py --output dist/my-new-preview
```

Choose a new build directory. It contains the application folder, ZIP, SHA256.txt,
build log, source hashes and dependency inventory. Distribute the whole folder/ZIP;
the EXE needs its `_internal` folder. Other-platform installers are not implemented.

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

## Custom profiles and scripted workflows

These are **source-install** commands for the configurable RF format. They do not
change `compare-rf`, the default desktop benchmark, or legacy saved reports.
The packaged Windows companion is now verified; see Packaged configurable RF commands below.

PowerShell, from the repository root using the existing project environment:

```powershell
& .\.venv\Scripts\python.exe -m hardware_benchmark rf-profile list
& .\.venv\Scripts\python.exe -m hardware_benchmark rf-profile export-preset repeatability --output "$HOME/HardwareBenchmark/Profiles/repeatability.json"
& .\.venv\Scripts\python.exe -m hardware_benchmark rf-profile validate "$HOME/HardwareBenchmark/Profiles/repeatability.json"
& .\.venv\Scripts\python.exe -m hardware_benchmark rf-experiment preview "$HOME/HardwareBenchmark/Profiles/repeatability.json"
& .\.venv\Scripts\python.exe -m hardware_benchmark rf-experiment run "$HOME/HardwareBenchmark/Profiles/repeatability.json" --output-dir "$HOME/HardwareBenchmark/Results/custom-first" --host-label MY-PC --source-revision MY-REVISION
& .\.venv\Scripts\python.exe -m hardware_benchmark rf-experiment export "$HOME/HardwareBenchmark/Results/custom-first/evidence" --output-dir "$HOME/HardwareBenchmark/Results/custom-rebuilt"
Invoke-Item "$HOME/HardwareBenchmark/Results/custom-first/reports/report.html"
```

For a chosen subset instead of a preset, create a new profile:

```text
python -m hardware_benchmark rf-profile create --name "Size repeatability" --sizes 1024 4096 --trials 3 --output "my profile.json"
```

`default` selects 1024/4096/16384 rows and one trial each; `repeatability` selects
1024/4096 and three trials each. Export writes the complete versioned fixed recipe.
Edit only `name`, `training_sizes` (unique subset of 1024, 4096, 16384), and
`trials_per_size` (1–3), then validate and preview again. Other fields are explicit
but fixed in this version. Unknown fields and incompatible recipes are rejected.
Profiles are data, not executable code. Keep them outside installed bundles.
All output paths are explicit; relative paths resolve against your working directory.
Profile files and run/export directories must be new; collisions never overwrite them.

Bash source-install equivalents (not verified on a native Bash/Linux/macOS shell here):

```bash
.venv/bin/python -m hardware_benchmark rf-profile list
.venv/bin/python -m hardware_benchmark rf-profile export-preset repeatability --output "$HOME/HardwareBenchmark/Profiles/repeatability.json"
.venv/bin/python -m hardware_benchmark rf-profile validate "$HOME/HardwareBenchmark/Profiles/repeatability.json"
.venv/bin/python -m hardware_benchmark rf-experiment preview "$HOME/HardwareBenchmark/Profiles/repeatability.json"
.venv/bin/python -m hardware_benchmark rf-experiment run "$HOME/HardwareBenchmark/Profiles/repeatability.json" --output-dir "$HOME/HardwareBenchmark/Results/custom-first" --host-label MY-PC --source-revision MY-REVISION
.venv/bin/python -m hardware_benchmark rf-experiment export "$HOME/HardwareBenchmark/Results/custom-first/evidence" --output-dir "$HOME/HardwareBenchmark/Results/custom-rebuilt"
# Linux desktop, if available:
xdg-open "$HOME/HardwareBenchmark/Results/custom-first/reports/report.html"
# macOS alternative: open "$HOME/HardwareBenchmark/Results/custom-first/reports/report.html"
```

Validation/preview do not fit models or probe the installed ML runtime. Run resolves
one immutable snapshot and rechecks capability in its owned worker. A run contains
`evidence/` and `reports/`; retain the complete evidence folder. Export reads saved
evidence without hardware discovery or fitting and produces `summary.json`,
`report.md`, and self-contained `report.html`. Open HTML directly; no server is needed.
Reports show every planned outcome, including unsuccessful work. Six independent
trials produce six rows; the five prediction calls within each trial are separate samples.

Each parsed command prints one `rf_command_result` version `1.0` JSON object to
stdout, with `command`, `status`, `exit_code` and operation-specific fields. Run/export
include absolute artifact paths and coverage. Diagnostics/progress go to stderr.
Help and argument-parser errors use ordinary argparse output (no JSON envelope).
Exit codes: **0** valid/all successful, **1** storage/runtime failure or incomplete
evidence, **2** invalid arguments/profile/evidence, **130** user interruption.
Low-quality warnings alone do not change successful status. An error can leave useful
evidence or partial output; inspect it and choose a new destination for the next attempt.
First Ctrl+C requests cooperative cancellation; another forces termination and reaping
of the owned child. Completed evidence is retained. No hard timeout or memory limit
is promised; a fit can finish before cooperative cancellation takes effect.

External sequential orchestration examples:
[PowerShell](docs/examples/rf-workflow.ps1) and [Bash](docs/examples/rf-workflow.sh).
These call public commands and check each exit status; they are never interpreted
inside a profile. They stop on a nonzero result so you can inspect partial evidence.

```powershell
.\docs\examples\rf-workflow.ps1 -Python "$PWD/.venv/Scripts/python.exe" -OutputRoot "$HOME/HardwareBenchmark/Results/script-first" -HostLabel MY-PC -SourceRevision MY-REVISION
```

```bash
bash docs/examples/rf-workflow.sh "$PWD/.venv/bin/python" "$HOME/HardwareBenchmark/Results/script-first" MY-PC MY-REVISION
```

The PowerShell sequence is verified with a native source six-trial run; Bash and
the desktop file-opening commands are not native-shell/browser verification.
See the [CLI evidence](diary/sessions/2026-10-20-ce-cli-01.md).


## Custom profiles in the source desktop

Run `python -m hardware_benchmark.desktop` in the source environment. Start benchmark
still runs the built-in default without configuration. Choose **Custom profiles…** for
the separate editor: Duplicate default, choose supported sizes and independent trials,
Save custom, then Validate and preview before Run previewed experiment.

Load saved / Import and Export use versioned JSON profiles. Save custom always creates
a new file under `~/HardwareBenchmark/Profiles`; Open profile folder opens that location.
Existing files are never overwritten. Results use the selected parent folder, with a
new `custom-UUID/evidence` and `custom-UUID/reports` folder for each run. Open report
reopens the local HTML. Return to default restores the unchanged beginner flow.

Cancel waits for a stage boundary; Stop now interrupts the owned child and retains
completed evidence. Final status shows successful/total trials and all outcome counts.
This feature is included in the CE-PACKAGE-01 dual-launcher build; older bundles remain unchanged. Native Tk widget checks passed; manual visual/keyboard review remains outstanding.


## Packaged configurable RF commands

The CE-PACKAGE-01 Windows x64 distribution includes `HardwareBenchmark.exe` (GUI)
and `HardwareBenchmarkCLI.exe` (console), sharing `_internal`. Keep the entire extracted
folder together. Neither executable requires an external Python or a source checkout.
These commands were tested from an unrelated working directory with Python absent from
PATH, on the development machine. This does not establish clean-machine/platform support.

PowerShell; set `$cli` to the actual extracted executable path and choose new output paths:

```powershell
$cli = "C:/Your extracted folder/HardwareBenchmark/HardwareBenchmarkCLI.exe"
& $cli rf-profile list
& $cli rf-profile export-preset repeatability --output "$HOME/HardwareBenchmark/Profiles/repeatability.json"
& $cli rf-profile validate "$HOME/HardwareBenchmark/Profiles/repeatability.json"
& $cli rf-experiment preview "$HOME/HardwareBenchmark/Profiles/repeatability.json"
& $cli rf-experiment run "$HOME/HardwareBenchmark/Profiles/repeatability.json" --output-dir "$HOME/HardwareBenchmark/Results/custom-first" --host-label MY-PC --source-revision MY-BUILD
& $cli rf-experiment export "$HOME/HardwareBenchmark/Results/custom-first/evidence" --output-dir "$HOME/HardwareBenchmark/Results/custom-rebuilt"
$LASTEXITCODE
```

`rf-profile create` also uses the source syntax above. Results retain JSON stdout,
stderr diagnostics and exit codes 0/1/2/130. The default GUI benchmark and flag-only
CPU CLI remain available. External PowerShell workflow scripts may use this EXE in
place of `python -m hardware_benchmark`; do not pass `-m hardware_benchmark` to the EXE.
Bash-on-Windows is not verified; Linux/macOS packages are not provided.

Keep profiles/results outside the extracted application. Update by extracting a new
folder, validating an existing profile there, and retaining the old application until
satisfied. Replacement was checked without altering prior profiles/evidence. Offline
regeneration produced byte-identical JSON/Markdown/HTML; opening the resulting HTML
in a normal browser still needs the outstanding manual review.

Build and acceptance details: [packaging evidence](diary/sessions/2026-10-21-ce-package-01.md).

## Optional synthetic CPU CNN workflows

The new `cnn-profile` and `cnn-experiment` commands use the same profile â†’ preview â†’
owned child â†’ saved evidence â†’ offline report workflow as RF. CNN has its own strict
settings and metrics. Legacy `cnn` commands still select the earlier NumPy workload;
they are not aliases for this PyTorch workload. The default CPU/RF journey is unchanged.

The qualified optional runtime is `torch==2.14.1+cpu` with NumPy 2.5.4. Install it in a
separate environment, using the official CPU index for torch; do not alter an existing
working RF environment to force compatibility. The project extra `cnn` pins the runtime
but does not configure a package index. Only Windows AMD64 Python 3.14.7 on the current
ARM64 development host has native evidence. No accelerator execution is implemented.

Tested PowerShell source workflow, from the checkout (the qualification environment
already contains this project installed editable and its optional runtime):

```powershell
$python = '.\.venv-cnn-qualification\Scripts\python.exe'
& $python -m hardware_benchmark cnn-profile list
& $python -m hardware_benchmark cnn-profile export-preset --output 'my cnn profile.json'
& $python -m hardware_benchmark cnn-profile validate 'my cnn profile.json'
& $python -m hardware_benchmark cnn-experiment preview 'my cnn profile.json'
& $python -m hardware_benchmark cnn-experiment run 'my cnn profile.json' --output 'cnn run 01'
if ($LASTEXITCODE -ne 0) { throw 'CNN run failed or was cancelled; inspect its evidence' }
& $python -m hardware_benchmark cnn-experiment export 'cnn run 01\evidence' --output 'cnn reopened 01'
Start-Process 'cnn reopened 01\report.html'
```

CLI execution/export with spaces was verified; opening HTML via `Start-Process` is a
manual instruction, not a completed visual/browser acceptance check. Export also works
in the core environment without torch and never discovers current hardware or reruns training.
Source environment setup, when needed, is an external installation operation:

```powershell
py -3.14 -m venv .venv-cnn
& .\.venv-cnn\Scripts\python.exe -m pip install --index-url https://download.pytorch.org/whl/cpu 'torch==2.14.1+cpu'
& .\.venv-cnn\Scripts\python.exe -m pip install -e '.[cnn,ml]'
```

The equivalent Bash invocation pattern is shown for scripting, but **not verified on
a native Bash/Linux/macOS host**; runtime compatibility on those platforms is unverified:

```bash
python=.venv-cnn/bin/python
"$python" -m hardware_benchmark cnn-profile validate 'my cnn profile.json' || exit "$?"
"$python" -m hardware_benchmark cnn-experiment preview 'my cnn profile.json' || exit "$?"
"$python" -m hardware_benchmark cnn-experiment run 'my cnn profile.json' --output 'cnn run 01'
status=$?
if [ "$status" -ne 0 ]; then exit "$status"; fi
"$python" -m hardware_benchmark cnn-experiment export 'cnn run 01/evidence' --output 'cnn reopened 01'
```

Edit only the exported profile's question, training_sizes (unique subset of 128/256),
trials_per_case (1â€“3), dataset_seed and model_seed (0â€“2147483647). Other keys, including
RF methods, device and optimizer overrides, are rejected. CNN revision two fixes 100
epochs, batch 32, 50 parameters, float32 CPU and SGD 0.1. The original 20-epoch proposal
failed its quality gate and was explicitly revised; historical evidence is retained.
Six trials means six fresh training attempts, not 600 independent epoch observations or
30 independent prediction trials. Synthetic accuracy is not real-world ML performance.

Commands emit JSON on stdout and diagnostics on stderr. Status 0 means requested work
completed (quality warnings remain visible); 1 means incomplete/failed execution; 2 means
invalid input or output access/collision; 130 means user cancellation. First Ctrl+C asks
for cancellation at a batch boundary; second stops/reaps the worker. Existing outputs
and profiles are never overwritten. There is no hard RAM or wall-time guarantee.
These shell examples orchestrate separate invocations; no script/code runs inside a profile.

Desktop: run `python -m hardware_benchmark.desktop` from the optional environment and
choose **Synthetic CPU CNN profilesâ€¦**. The bounded window supports sizes, trials, seeds,
import/export, saved-profile persistence and preview. The beginner default stays RF.
Visible-window/keyboard acceptance remains separate from the withdrawn-widget and
native-controller checks. Developer packaging uses `tools/build_desktop.py --cnn
--output NEW_DIRECTORY`; omit `--cnn` to retain the RF-only dependency bundle.


### Verified optional CNN package commands

The separate `dist/cnn-package-2026-10-22/HardwareBenchmark-Windows-x64.zip` was extracted
and verified on this development machine. From its extracted application folder:

```powershell
& .\HardwareBenchmarkCLI.exe cnn-profile list
& .\HardwareBenchmarkCLI.exe cnn-experiment preview 'C:\profiles\my cnn profile.json'
& .\HardwareBenchmarkCLI.exe cnn-experiment run 'C:\profiles\my cnn profile.json' --output 'C:\results\new cnn run'
& .\HardwareBenchmarkCLI.exe cnn-experiment export 'C:\results\new cnn run\evidence' --output 'C:\results\new cnn report'
```

Substitute your actual writable paths; those illustrative directories are not created
automatically by preview. Equivalent commands with actual paths containing spaces were
tested from an unrelated cwd with no external Python in PATH. The same archive also
passed the original CPU baseline and fixed RF benchmark. GUI executable worker dispatch
passed separately; visible application/browser review remains outstanding. This archive
is approximately 248 MiB compressed / 599 MiB extracted, materially larger than RF-only.
It is not published and does not establish clean-machine, ARM64-native or other-OS support.
