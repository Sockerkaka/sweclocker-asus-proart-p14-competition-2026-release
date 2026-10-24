# CNN CPU implementation acceptance — 2026-10-22

Scope: implement the accepted bounded CNN on the configurable experiment foundation,
including separately authorized recipe revision. Branch `codex/doc-align-01`; resumed
baseline `private-revision-042` (the prior design/package changes had
been committed during the interruption). No commit/reset/publication/upload was performed
in this stage. The working RF environment and prior distribution were preserved.

The [owning contract](../../docs/cnn_training_foundation_design.md) and
[command list](../../command_list.md) describe implemented behavior. This record is
supported by [native package acceptance](../artifacts/cnn-implementation-01/package-acceptance.json),
[native integration](../artifacts/cnn-implementation-01/native-integration.json),
[numerical/instrumentation checks](../artifacts/cnn-implementation-01/numeric-instrumentation.json),
and [bounded widget checks](../artifacts/cnn-implementation-01/gui-check.json).

## Runtime and recipe qualification

Created `.venv-cnn-qualification` using the existing Python 3.14.7 AMD64 interpreter.
Resolved/installed `torch==2.14.1+cpu` from its official CPU index, with NumPy 2.5.4.
The isolated environment later received the existing pinned RF dependencies and
PyInstaller 6.22.3; hooks-contrib resolved to 2026.9. `pip check` passed. Exact versions,
resolver wheel hashes/metadata and source/build hashes are retained in the artifact folder.
The original `.venv` still has no torch installation. No interpreter downgrade or
accelerator fallback was used. Native CPU forward/backward, SGD, NumPy interchange,
determinism controls and effective thread getters worked on this host.

The original 20-epoch recipe failed in two of six trials: 0.140625 accuracy at size 128
and 0.6015625 at size 256, both ordinal 2. Repetition reproduced those observations.
The owner explicitly approved revision using separate development and new acceptance data.
100 epochs were calibrated on split 2; all six development trials passed. The frozen
revision was then evaluated on previously unused split 3: all six passed. Source and
packaged application runs also passed, with held-out accuracy 0.984375–1.0 and decreasing
training loss. Data and workload IDs advance to revision two. Split 1 remains historical;
no favorable-seed selection or per-run adaptive stopping is implemented.

## Verification classes

- **Automated contracts:** strict profiles/plans, malformed inputs, deterministic resolution,
  reproducible data and shared prefixes, failed/interrupted/unstarted outcomes, immutable
  evidence hashes, known aggregation fixtures, source CLI JSON/status/path/collision checks,
  optional-import isolation, and simulated transient checkpoint locking. Test simulation
  does not establish runtime support.
- **Native source:** six fresh training trials, 400/800 optimizer steps, 100 epoch records
  and five prediction timing samples each; fresh initial parameter identities differ by
  trial and match paired sizes. Cancellation retains partial data and five unstarted slots;
  forced stop retains interrupted/unstarted outcomes. The desktop controller completed
  six native trials using the same plan services. No visible-window acceptance is implied.
- **Numerical fixture:** finite differences checked all 50 parameters; maximum absolute
  error was 0.00034892186522483826 with tolerance 0.001. No speed assertion was made.
- **Instrumentation:** one ordered pair compared memory-only and durable checkpoints;
  final model hashes matched. Stage wall time includes persistence overhead, while epoch
  sums exclude it. Concurrent packaging and order effects prevent a causal overhead estimate;
  no measured time was corrected/subtracted and no overhead guarantee is claimed.
- **Offline:** core environment without torch regenerated JSON/Markdown/HTML byte-for-byte
  from saved source evidence. Extracted package exports also matched byte-for-byte. Neither
  report path runs workloads or discovers current hardware.
- **GUI integration:** one bounded withdrawn-Tk check verified equivalent profile/recipe/
  slot settings, edit invalidation, profile roundtrip and collision preservation. JSON
  whitespace changes source-byte identity, so settings equivalence is tested separately.
- **Extracted package:** both launchers share one dependency bundle. Six CNN trials, saved
  plan preview, offline reopen, invalid requests (2), collision (2), original CPU and RF
  benchmarks (0), and the GUI executable's private worker route passed. Child PATH contained
  only Windows paths, and launch cwd was unrelated. Re-extraction preserved external
  profiles/evidence. These are development-machine tests, not clean-machine acceptance.

An actual Windows/OneDrive file-sharing error interrupted an early checkpoint replacement.
Its evidence is retained separately. The implementation now retries PermissionError a
bounded six attempts outside epoch timing. Persistent failure remains explicit worker failure
with traceback; the last valid checkpoint and committed trials remain recoverable. No hard
memory, timeout, storage-success or interruption-latency guarantee is made.

## Packaging and remaining acceptance

The tested archive is `dist/cnn-package-2026-10-22/HardwareBenchmark-Windows-x64.zip`,
259,841,567 bytes, SHA256
`2972388720feab61238353f43c02c4c8928ccf715d88a8053d3dd3bf629495d4`.
Extracted application size was 628,072,157 bytes. The optional runtime materially increases
distribution size. No build was published. A documentation-only final ZIP, if produced,
is identified in `final-delivery.json`; binary/source identity is checked against this build.

Visible GUI/keyboard/accessibility and HTML browser-rendering acceptance remain manual.
HTML source/static structure was inspected; details disclosures/meter plots were not
verified in a browser. Existing local-file browser-tool restrictions were not bypassed.
Only Windows AMD64 Python on this ARM64 Windows 11 development host is evidenced.
No native ARM64, clean-machine, other OS, accelerator or general real-world ML performance
claim is made. The synthetic benchmark measures this tiny controlled workload only.

CNN runtime/profile/workload/lifecycle/report/CLI tasks are done; desktop and package
acceptance remain `review` for the stated manual gaps. Prior CE/M4 reviews and RELEASE-01
remain open. Stop at this implementation stage; no new roadmap work or publication.

Final full-check command outputs and exit codes are stored in `checks.json` and its logs
under [the evidence folder](../artifacts/cnn-implementation-01/).
