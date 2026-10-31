# Research integration verification

Documentation-only verification on 2026-10-25, base revision
`private-revision-078`.

- [Session](../../sessions/2026-10-25-research-integrate-01.md) explains scope and limits.
- [Import manifest](../../../docs/research/import-manifest.json) identifies all 66 original files.
- [Package validation](package-validation.json) records interpreter, five exit codes and
  generated-file differences (none). Per-package stdout/stderr files are retained here.
- [Integration checks](integration-checks.json) records integrity, JSON and link/anchor checks.
- [Check implementation](verify-research-import.py.txt) is an offline standard-library
  script; run `python diary/artifacts/research-integrate-01/verify-research-import.py.txt`
  from the repository root. It writes only integration-checks.json beside itself.

The five imported research scripts were inspected before execution on a separate copy.
Their writes are confined to generated JSON beside themselves, with sibling-package reads.
No shell/network/model loading or hardware benchmarking occurs in those scripts. The
preserved imports were not regenerated in place. See the research README for reproduction.

Assertions check arithmetic and artifact consistency, not the truth or continuing validity
of publications. Byte identity preserves source identifiers and wording. Local links and
anchors are checked; external URLs are deliberately not fetched in this integration task.
The canonical bibliography groups only exact URL identities and obvious arXiv aliases;
neither package source totals nor that grouping prove a count of unique publications.

[Final gates](final-gates.json): Ruff lint and format checks passed (222 active files); Git whitespace checks passed. Imported paths have Git text conversion disabled.
