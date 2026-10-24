# M4B: one complete local benchmark journey

Selected and authorized by Project Maintainer, 2026-10-19. This document owns the desktop contract;
the task tree owns status and the session diary owns verification evidence.

## Acceptance and scope

Starting from the documented installation, a person can launch the application,
complete the default benchmark, find all three report formats, and understand whether
the run succeeded—without using a terminal.

The supported first distribution is a portable Windows x64 folder/ZIP containing
Python, Tk and the pinned ML runtime. Extract All, open HardwareBenchmark.exe, press
Start benchmark. No administrator access, separate Python installation, server,
dependency download at launch, account or submission service. This is a private unsigned
preview. Clean-machine and wider Windows compatibility remain separate release checks.

## Boundaries and ownership

- `desktop/app.py`: native controls, dialogs, polling and opening local results.
- `desktop/controller.py`: exactly one child per window, cancellation and exit reconciliation.
- `desktop/worker.py`: adapts the existing M3 comparison and M4A/report services.
- `desktop/session.py`: versioned session envelope, progress and explicit terminal outcomes.
- `tools/build_desktop.py`: portable bundle, source identity, dependency inventory and ZIP hash.

Keep numerical work out of Tk's event loop. The child receives one fresh session path;
the parent polls atomic progress messages every 150 ms. A progress indicator means active,
not a percentage or promised remaining time. One window cannot start overlapping jobs.
Independent app windows are not globally locked; do not run them concurrently for comparison.

The default is exactly the existing RF training-size preset: 1,024/4,096/16,384 training
rows, 16 features, common 2,048-row test set, 32 trees, depth 8, one requested model job.
It is not an overall computer score. Existing budgets, seeds, quality checks and timing
semantics remain authoritative. Progress callbacks execute outside measured stage timers.
Their overhead can still affect surrounding machine state; source identity records
desktop-progress-v1. No hardware tuning, GPU, new model, or repeated-trial study is added.

## Durable results and success semantics

Default parent: `%USERPROFILE%/HardwareBenchmark/Results`, selectable before starting.
Each run receives a UTC timestamp and unique suffix; prior sessions are never overwritten.
The report buttons open the actual latest session, independent of the launch directory.

- `session.json`: desktop_session 1.0, creation time and preset.
- `evidence/`: original M3 plan, manifest, trials and summary.
- `benchmark_results.json`: unchanged RF summary on completed comparisons.
- `report.md` and `report.html`: shared M3/M4A exporters, not duplicate interpretation.
- `progress.json`: replaceable live status, not measurement evidence.
- `outcome.json`: completed, partial, cancelled or failed plus a readable message.
- `worker.log` and `worker-details.log`: process and Python diagnostics.

Success requires exit code 0, completed outcome, all cases passing and all three reports.
Partial means the comparison finished with unsuccessful cases. Missing reports, malformed
outcomes and inconsistent exit codes are failures, never inferred successes. The supervisor
preserves an existing worker outcome and writes separate supervisor-outcome.json if needed.
If final files cannot be saved, the UI still reaches a failed terminal state and can retry.

Early failure/cancellation creates missing report files explicitly describing the failure.
Its JSON is a distinct desktop_failure 1.0 envelope with measurements null; it is not a
fabricated RF summary. Existing files are preserved, even if incomplete; the app's terminal
status and logs remain authoritative after interrupted writing. Disk failure can prevent
all three files from being saved and is displayed rather than concealed.

## Cancellation and closure

Cancel requests a cooperative stop at the next stage boundary; a native fit may finish
first. Earlier stages remain in evidence. Stop now asks confirmation and terminates only
the owned worker; the interrupted stage has no successful measurement. No hard timeout
or total-process memory cap is claimed. Close during work asks to cancel and waits while
leaving Stop now available. Parent/OS crashes can leave an incomplete session; automatic
recovery and a persistent run-history UI are future work.

## UX and verification

Defaults require no edits. Start, progress, explicit outcome, Open report and Open results
folder form the primary loop. Automatic report opening is enabled but optional. Details
live in What does this test? and the existing expandable HTML explanations. The quickstart
contains GUI-only installation, operation, stopping, troubleshooting and uninstall steps.

Test fresh/non-overwriting sessions, duplicate starts, process ownership, successful and
partial outcomes, cooperative and forced cancellation, crashes, malformed messages,
missing reports, failed launch and unwritable final files. Run a real child against the
pinned ML runtime. At the milestone gate run all pytest/Pyright/Ruff checks and a native
packaged-window walkthrough. Validate a separately extracted ZIP, not only source Python.

On 2026-10-19 Project Maintainer explicitly narrowed remaining verification: finish the working
launcher, avoid further desktop automation and extensive window testing, and provide
clear README/terminal instructions. Earlier bundles completed native GUI runs; the final
bundle receives automated checks and one packaged-worker check. Final visual acceptance
and broader platform/accessibility review were deferred for manual use. Project Maintainer later
reported "this works really well" in the main development conversation. Record that as
owner-reported successful use, not a full accessibility, clean-machine or other-platform
certification. The [accepted ADR](decisions/ADR-0001-launch-interface.md) retains this
launcher until a demonstrated need justifies changing it.

## Future extension seams (not activated)

Add named presets through explicit workload contracts; keep UI configuration separate
from benchmark implementation. Prioritize a second-device usability trial before adding
controls. Later: screen-reader/high-DPI assessment, history/reopen, verified signed builds,
clean-machine release checks, richer progress and tailored explanations. Any new workload
needs its own placement, work budget, accuracy and comparison rules. No cloud hooks,
public alpha, installer, scheduler or hardware predictor is authorized by M4B.

## Configurable RF milestone selection

Selected 2026-10-20; design/task planning only in CE-DESIGN-01.
The [milestone contract](configurable_rf_experiments_design.md) owns
the bounded profile/preview/trial/report/interface requirements and source audit.
The selected Custom experiment flow supersedes the earlier future-control ordering for this slice only; the default journey remains intact.
Implementation requires separately authorized task stages; this selection is not
source, runtime, packaged or usability acceptance. The task queue owns status.


## Source custom-profile integration

CE-DESKTOP-01 adds a modal Custom profiles window without changing the default Start
controller or worker. The [configurable RF desktop contract](configurable_rf_experiments_design.md#source-desktop-profiles-ce-desktop-01)
owns its version 2.0 request, profile persistence, preview, progress and background lifecycle.
Native source widget/controller checks pass; manual visual/keyboard acceptance remains in
review. Existing limits on extensive desktop automation still apply. Custom frozen dispatch
is a separate packaging stage. See [evidence](../diary/sessions/2026-10-20-ce-desktop-01.md).


CE-PACKAGE-01 now supplies the shared-dependency GUI/console build and saved-plan routing.
The [packaging acceptance contract](configurable_rf_experiments_design.md#implemented-packaging-and-acceptance-ce-package-01--ce-accept-01)
and [evidence](../diary/sessions/2026-10-21-ce-package-01.md) distinguish native workers from
the still-pending visible-window/browser walkthrough. Earlier source-stage packaging
deferrals are historical; existing manual-review limits remain.
