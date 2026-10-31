# RESEARCH-INTEGRATE-01 — preserved research and adoption decisions

Date: 2026-10-25. Base: `private-revision-078`, clean main at start.
Owner selected the next milestone and explicitly prohibited remote screen/mouse/keyboard
access while doing other work. This task used file/command tools only.

## Delivered

- [Research index](../../docs/research/README.md) links six complete dated packages and
  their historical dataset-properties proposal. All 66 source files retain their bytes,
  original stable IDs, references, caveats, generated artifacts and templates.
- [Manifest](../../docs/research/import-manifest.json) records original location, size and
  SHA256 for every file. No credentials, caches, models or private measurement data imported.
- [Bibliography](../../docs/research/bibliography.json) gives package-qualified source
  references: 232 entries, 195 exact URLs, 190 canonical URL groups. This is explicitly
  not a deduplicated publication count; arXiv aliases coalesce, other aliases remain uncertain.
- [Adoption map](../../docs/research/adoption-map.md) supplies ten decisions, current source
  evidence, missing evidence, contract owners, task IDs and revisit conditions. Existing
  requirements are reaffirmed; proposed comparison/schema/runtime behavior stays gated.
- Documentation map, six source-local contract references and task tree link the collection.
  The human diary, runtime code, dependency configuration and old release evidence are unchanged.
- Preserved imported newline bytes with a research-local Git attribute rule. Extended
  Ruff's existing archival exclusion to this frozen research collection; production
  source/test checking remains enabled. No dependency versions changed.

## Inspection and verification

Inspected package READMEs, indices, relevant protocol/narrative/ledger sections and all five
builder/validator implementations for imports, writes and execution scope. Builders use
the standard library, regenerate JSON beside their scripts and perform structural or
analytical assertions; therefore ran them on a separate sibling-preserving copy.
All five exited zero and all generated JSON was byte-identical to the original files.
The broad compendium supplies no builder; no sixth execution is claimed.

Reviewed current report aggregation, CNN execution/context, existing contracts and the
trial-versus-sample regression fixture. Source inspection confirms CNN aggregates select
completed `ok` outcomes even if quality fails; future eligibility must not erase them.
This inspection does not claim fresh unit tests, native benchmark results or usability review.

[Validation evidence](../artifacts/research-integrate-01/README.md) retains outputs and
integration checks: file hashes, JSON parsing, local Markdown links/heading anchors,
preserved IDs through byte identity, task/contract routing and Git whitespace validation.
No external URL truth/availability audit, full JSON Schema certification, scientific
replication or hardware capability validation was performed. No benchmarks rerun for prose.

## Completion and next boundary

RESEARCH-INTEGRATE-01 meets its documentation acceptance and is done. No publication,
submission or commit is implied. RELEASE-01/CE/M4 manual review stays open. All work was
performed without screen capture or remote input. Usage token/cost totals remain unknown.

Next is strategy 3: select DESIGN-LIFECYCLE-01 and DESIGN-REPORT-01 to resolve state/event
mapping, resource ownership, timing dictionary and comparison eligibility. DESIGN-SUITE-01
depends on accepted decisions; MEASUREMENT-01 still needs its scoped selection and release
gate or explicit protected exception. None was started by this milestone.

Final tooling verification: Ruff lint passed; Ruff format reported 222 files already formatted. Git diff whitespace checks passed, and Git confirmed newline conversion is disabled for imported research paths. No runtime suite rerun was needed for this documentation import.
