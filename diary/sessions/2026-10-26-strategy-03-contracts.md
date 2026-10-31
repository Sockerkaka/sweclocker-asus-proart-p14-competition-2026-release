# Strategy 3 — lifecycle and reporting contracts

Date: 2026-10-26, Europe/Stockholm. Base source
`private-revision-017`; clean main, one commit ahead of origin at start.
Owner selected the lifecycle/reporting contract milestone. The prior prohibition on
remote screen/mouse/keyboard access was respected; only file and command tools were used.

## Deliverables and decisions

- [Lifecycle contract](../../src/hardware_benchmark/experiments/lifecycle_contract.md):
  audited RF/CNN paths, normalized state proposal, persistence/recovery races, resource
  ownership, cancellation boundaries and explicit unverified timeout/orphan guarantees.
- [Comparison contract](../../src/hardware_benchmark/reports/comparison_contract.md):
  current metric dictionary, diagnostic/quality/comparison views, denominator rules,
  all-required-slot configuration qualification and explicit compatibility reasons.
- [Static wireframes](../../src/hardware_benchmark/presentation/report_wireframes.md)
  explain successful, partial, low-quality and incomparable results to a beginner.
- [Fifteen synthetic scenarios](../../docs/lifecycle_reporting_scenarios.md) trace lifecycle,
  persistence, comparison and presentation. These are examples, not native runs.
- [Conditional suite draft](../../src/hardware_benchmark/experiments/session_composition_contract.md)
  describes bounded RF-then-CNN orchestration without accepting it ahead of dependencies.
- [Implementation packet](../../docs/measurement_01_implementation_packet.md) recommends
  additive metadata and a qualified CPU CNN report view, with exact scope, proposed format
  groups, bounded validation, test cases and native verification steps.

Source-local owners, documentation map, main design and the sole task tree link these
deliverables. No production Python, dependency versions, legacy schemas, numerical
recipes, human diary, research archive or frozen release artifacts were changed.

## Important findings

RF and CNN use different commit filenames and recovery paths. RF offline recovery is
more tolerant of invalid rows; CNN can reject a whole summary. Neither stop_now provides
a bounded terminate/wait guarantee. RF failure-stop behavior varies by path; CNN storage
failure can escape without a durable terminal outcome. Process exit and desktop cancel
labels cannot replace per-slot evidence. No claim that these issues were fixed is made.

CNN quality failures currently remain in completed diagnostic aggregates. The candidate
policy preserves them, adds a separate qualified view, and prevents configuration winners
being selected from only favorable seeds. Fixed synthetic quality is not relative quality
preservation or time-to-quality. The proposed strict legacy view retains unknown provenance.

## Verification and limits

[Evidence index](../artifacts/strategy-03-contracts/README.md) records source hashes,
scenario/count checks, local links/anchors and whitespace review. Audited existing code
and relevant test definitions; no fresh pytest, native workload, fault injection, browser
or GUI run is claimed. Documentation checks test internal design consistency, not the
correctness of an unimplemented companion reader or empirical hardware behavior.

## Status and next step

DESIGN-LIFECYCLE-01 and DESIGN-REPORT-01 are **review**, with concrete decisions ready
for owner acceptance. DESIGN-SUITE-01 stays backlog with preparatory draft, pending its
accepted-design dependency. MEASUREMENT-01 remains backlog with a proposed CPU CNN slice.
The task tree's rule remains: "new implementation waits for release acceptance or an
explicit protected-scope decision." No such exception was inferred here. RELEASE-01 and
CE/M4 manual review remain open; strategy 4 waits for the measurement implementation.
No commit/push/publication or source-runtime acceptance is implied. Usage totals unknown.

Final review: scoped Git diff whitespace checks and new-document whitespace checks passed.
A repository-wide Git check could not hash a concurrently changed, locked user PowerPoint.
It was excluded from milestone checks and left untouched; no claim of a clean whole checkout.
