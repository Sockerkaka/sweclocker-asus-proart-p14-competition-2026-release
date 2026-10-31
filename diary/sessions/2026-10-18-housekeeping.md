# Light repository housekeeping — 2026-10-18

User-authorized scope: archive historical material, separate old-format results, remove
obsolete remnants, simplify a brittle test, and document the current directory structure.
Starting revision: `private-revision-055`; working tree was clean before this housekeeping pass.
No commit was created. Current milestone remains M2-CASES-01; CI remains deferred.

- Moved the notebook to `docs/history/notebooks/` byte-for-byte, with a status/provenance
  README. Historical execution errors remain preserved. Ruff excludes the frozen archive.
- Moved three standalone JSON results to `benchmark_results/legacy/` without conversion.
  The local index records their original hashes. Current reports, `example-report_2.md`,
  and M1 evidence retain their paths and contents.
- Removed four obsolete `.pyc` files and their empty generated directories where possible.
- Removed prose/Git-revision assertions from the fixture test, retaining outcome validation.
- Added a README directory map and clarified archived notebooks and existing VS Code tests.

Verification: `python -m pytest -q` passed all 249 tests; strict Pyright reported zero
errors/warnings; Ruff lint and format checks passed (57 files already formatted);
`git diff --check` passed. Checked 28 local documentation links, four byte-identical
relocations, and hashes for 46 protected files (including production Python, designs,
the task tree, ignore policy, current results, and milestone evidence). No new benchmark
run, dependencies, source-code reorganization, or CI configuration was introduced.

Windows still holds these empty legacy directories open: `local-performance-test/notebooks`, `local-performance-test`. Removal was attempted without terminating another process. Their contents have been preserved elsewhere; remove the empty directories after the holding application releases them.

Review scripts, before-edit copies, Git status/revision, and guarded manifests remain in
the separate chat workspace under `scratch/housekeeping/`. Historical M1 hashes remain a
record of that milestone; they were not rewritten to disguise this subsequent test edit.
