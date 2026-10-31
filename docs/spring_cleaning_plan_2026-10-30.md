# Project spring-cleaning audit and proposed plan — 2026-10-30

**Later update:** The owner requested execution after this audit. See the dated
[cleanup execution record](spring_cleaning_execution_2026-10-30.md) for what was removed
and retained. The statements below describe the earlier planning snapshot.

Status: **inventory and proposal only**. No candidate was deleted, moved, compressed,
or approved for disposal by this document. Project Maintainer requested that backend work pause after
B0 and B1.1 while the project is reviewed and a cleanup is planned. This does not close
release review or activate code work. The [task tree](../agent-design-and-project-goals-documentations/task_tree.md)
remains the execution queue.

## 1. Goal and guiding rules

Make the project easier to navigate, reduce redundant local generated material and preserve
reproducibility. Keep user-authored work, active code and supported readers, evidence needed
to substantiate historical results, release materials and the human diary. An old date or
an ignore rule does not prove an item is unnecessary. Git history is not a backup for
untracked or ignored files; changing Git history is outside this proposal.

B0 decisions live in the [session candidate](../src/hardware_benchmark/experiments/session_composition_contract.md).
The [B1.1 baseline](b1_1_baseline_2026-10-30.md) identifies the pre-documentation-change
source and inspected environment. Pause the remaining B1 metric/questions work and any
backend implementation while the cleanup approach is reviewed and selected.

## 2. What was observed and limits

Before documentation work, `main` was at `private-revision-058`,
one commit ahead of `origin/main`. Normal status showed no changed or untracked entries;
staged and unstaged diff summaries were empty. Git's full untracked/ignored traversal
reported Windows filename-too-long warnings in extracted package trees. Thus the output
is not proof of an exhaustive listing or a full backup. The document edits from this task
are later changes and are not represented by that pre-work snapshot.

Git ignore suppresses normal status; it does not prevent direct inspection of accessible
files and does not mean a tracked file is untracked. `.gitignore` covers `dist/`,
`benchmark_results/`, virtual environments, caches and `*.log`, among others. Locally
accessible ignored logs also occur under tracked `diary/artifacts/` and can be evidence.
Ignored/untracked files may not exist in a fresh clone, on another machine or in Git history.
OneDrive placeholders and local sandbox permissions can limit reads; inventorying does
not guarantee a file is fully available offline or backed up.

A metadata scan estimated these **logical sizes**, not allocated local disk savings.
OneDrive hydration, reparse points, long paths and filesystem allocation limit precision:

| Area | Approximate logical size | Initial classification |
| --- | ---: | --- |
| `dist/` | 7,397 MiB | Generated distributions/builds; classify each version first |
| `benchmark_results/` | 3,952 MiB | Mixed raw evidence, results, reports, logs and extracted copies |
| `.venv-cnn-qualification/` | 864 MiB | Specialized runtime; current utility not yet resolved |
| `.venv/` | 378 MiB | Active project environment; preserve until replacement is verified |
| `.pytest_cache/` | 16 MiB | Usually regenerable cache, subject to review |
| `docs/` | 3.5 MiB | Navigation/maintenance issue more than a disk-space issue |
| `diary/` | 18.9 MiB | Evidence and human context; not a blanket cleanup target |

Metadata counts are a planning aid, not proof all files can be read. A different Git scan
reported long-path warnings; use a verified long-path-capable inventory before making
candidate-level deletion claims. `diary/artifacts/` includes roughly 1,150 tracked files
out of 1,491 tracked repository files, plus ignored items. Counts are not a value judgment.

## 3. Concrete candidates and retention concerns

| Candidate | What we know | Proposed treatment |
| --- | --- | --- |
| `dist/m4b-preview-v1/` through `v5/` | About 308 MiB each, generated previews. Root README links v5. | Classify versions and references; older builds may be archive/delete candidates only after replacement and evidence checks. |
| `dist/cnn-package-2026-10-22/`, `dist/release-2026-10-25/`, `-r2/`, `-r3/` | Around 1,095 MiB each including unpacked/build components. | Identify archives, extracted copies, hashes, build metadata and references separately. Do not delete a whole version just because it is old. |
| `dist/release-2026-10-25-r3/HardwareBenchmark-Windows-x64.zip` | The [release review](releases/2026-10-25/README.md) identifies r3 as the final candidate; the ZIP has logical length 259,844,411 bytes. | Preserve and verify the candidate ZIP and SHA256, or a tested replacement archival location, before considering redundant extracted copies. |
| `benchmark_results/release-2026-10-25/` | About 2,747 MiB: evidence, final RF/CNN reports, clean environments, several extracted packages and source archive. Release documents link to some of it. | Separate raw evidence, reports, logs, environment records and package copies; preserve final evidence and all paths needed for review/reproduction until a verified migration is agreed. |
| `benchmark_results/cnn-implementation-2026-10-22/` | About 1,204 MiB, including extracted package material. | Map its evidence to the CNN implementation record and build archives before deciding if copies are redundant. |
| `.pytest_cache/`, `.ruff_cache/`, `__pycache__/`, `*.egg-info/` | Generated metadata; some processes or editable installations may use it. | Candidate low-risk batch only after inspecting contents, confirming no active process relies on it and obtaining approval for exact paths. |
| `.venv/`, `.venv-cnn-qualification/` | The first is the inspected editable project runtime; the other is a specialized CNN environment. | Keep while active; capture exact dependencies, installation steps and a verified alternative before considering removal. Do not assume Torch is available in the first environment. |
| `docs/history/`, `docs/alignment/`, `docs/research/`, milestone design documents and task tree | Dated records, provenance, existing contracts and task status. Old material may remain referenced. | First improve index/status and identify duplication. Preserve stable links, historical claims, human-authored content and the sole authoritative queue. Propose consolidation file by file. |
| `src/`, `tests/`, `tools/` and legacy readers | No source file has been established as unused. Existing CLI and saved-format readers are protected. | Map imports, entry points, tests and compatibility before identifying any individual removal candidate. No blanket code deletion. |
| `diary/` and ignored `*.log` under `diary/artifacts/` | Mix of historical evidence and personal material. | Preserve the human diary; check the evidence index and references per file. Never infer logs are disposable from `.gitignore`. |

The [human release review](releases/2026-10-25/human-release-review.md) and release README
refer to ignored final reports and the candidate package. The root [README](../README.md)
also points to generated outputs. Moving them can break links even when Git status stays
clean. A compact summary is not a substitute for raw evidence required to reproduce or
substantiate a claim.

## 4. Proposed cleanup sequence

1. **Protect and inventory.** Recheck status, branch, active processes, OneDrive/offline
   availability and long-path enumeration. Create a candidate list with exact absolute and
   repo-relative paths, tracked/ignored status, size, owner, dependency/reference, retention
   reason and a proposed action. Treat incomplete enumeration as unresolved.
2. **Map the current product and records.** Mark current contracts, current command/GUI
   paths, historical but necessary evidence, future ideas and owner-authored drafts. Use
   [documentation map](documentation_map.md) and task tree; identify contradictions and
   duplicates, not just age. Do not rewrite the human diary.
3. **Secure evidence before reducing copies.** Select what must remain available: raw
   inputs/results, plans, source/build identity and hashes, user review, relevant logs,
   package ZIP and reports. For any proposed relocation or archive, establish a destination,
   backup, hash manifest, readable extraction and replacement links; verify before removing
   originals. A second copy on the same synced location is not necessarily an independent backup.
4. **Review exact batches.** Present keep / archive / regenerate / delete candidates with
   risks and estimated logical savings. The user can choose batches and retention location.
   Deletion is not authorized by this planning document. Do not use blanket `git clean`.
5. **Consolidate documentation deliberately.** Create a concise current-start-here path and
   stable ownership/status notes; merge only content whose provenance and links can be retained.
   Keep source-local design contracts and the task tree's role; distinguish superseded history
   from invalid facts. Test all affected links and anchors before and after any approved change.
6. **Clean approved generated candidates in small batches.** Verify exact resolved paths,
   backup status and no active use first. Compare retained files/hashes and documentation links
   afterward. Keep a log of moved/deleted items and where retained evidence now lives.
7. **Review code separately.** Prove no active imports, CLI entry points, tests, release tools
   or old-result readers need a proposed removal; preserve compatibility and run relevant
   checks. Code removal needs its own exact scope and review.
8. **Resume backend planning.** Record the resulting checkout and environment baseline,
   update navigation/task status, then continue B1.2/B1.3 and choose the first coordinator
   task. Do not claim cleanup proves runtime, platform or release acceptance.

## 5. First recommended cleanup packet

Start with a **read-only candidate manifest and evidence/reference map** for the two large
areas `dist/` and `benchmark_results/`. Include the current r3 ZIP and final RF/CNN outputs
as protected anchors; examine older `m4b-preview` and extracted package copies individually.
Finish by presenting a small exact-path batch and the savings estimate for owner review.
This packet does not delete files, change Git history or modify the benchmark.
