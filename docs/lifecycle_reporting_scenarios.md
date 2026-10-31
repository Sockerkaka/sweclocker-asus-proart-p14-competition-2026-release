# Lifecycle and reporting scenario walkthrough

DESIGN-LIFECYCLE-01 and DESIGN-REPORT-01, 2026-10-26. All examples below are invented
design fixtures. They do not represent native runs, validate existing production code,
or establish hardware performance. The [JSON fixtures](examples/lifecycle-reporting-scenarios.json)
are the single source for these walkthrough rows. Each row traces lifecycle, persistence,
qualification/comparison and beginner-facing wording.

Owners: [lifecycle](../src/hardware_benchmark/experiments/lifecycle_contract.md),
[reporting](../src/hardware_benchmark/reports/comparison_contract.md), and
[wireframes](../src/hardware_benchmark/presentation/report_wireframes.md).

Quality counts partition planned slots into pass/fail/unknown. Eligible attempts do
not automatically make a configuration qualified: every required slot must qualify.
Compatibility here is for the declared comparison; side-by-side diagnostics remain
available even when the comparison is incompatible.

## S3-01 — All required trials pass

- Lifecycle: All three trials complete; child reaped.
- Persistence/reopen: Valid plan and committed outcomes; no raw changes on reopen.
- Quality pass/fail/unknown: 3/0/0; eligible 3 of 3 planned; configuration **qualified**.
- Presentation: 3/3 eligible under this absolute synthetic-task gate; no generalization claim.

## S3-02 — Partial epochs and cancellation

- Lifecycle: Second trial acknowledges cancellation at a batch boundary; third does not start.
- Persistence/reopen: Keep first commit and partial checkpoint with 112/400 illustrative steps; no model resume.
- Quality pass/fail/unknown: 1/0/2; eligible 1 of 3 planned; configuration **incomplete**.
- Presentation: 1/3 eligible; partial duration is not full training time; configuration comparison unavailable.

## S3-03 — Runtime unavailable

- Lifecycle: Runtime preflight fails; no training starts.
- Persistence/reopen: Retain validated plan/context and unavailable outcomes where writes succeeded.
- Quality pass/fail/unknown: 0/0/3; eligible 0 of 3 planned; configuration **incomplete**.
- Presentation: 0/3 completed; required runtime unavailable. Saved reports can still be reopened without it.

## S3-04 — Optional telemetry absent

- Lifecycle: Complete valid latency trials; no energy collector.
- Persistence/reopen: Timings/quality retained; energy null with not_collected.
- Quality pass/fail/unknown: 3/0/0; eligible 3 of 3 planned; configuration **qualified**.
- Presentation: 3/3 latency eligible; energy not measured, so no energy comparison.

## S3-05 — Finite low-quality completion

- Lifecycle: All work completes and commits; one trial fails the absolute quality gate.
- Persistence/reopen: Preserve all three diagnostic timings, including the failed-quality result.
- Quality pass/fail/unknown: 2/1/0; eligible 2 of 3 planned; configuration **disqualified**.
- Presentation: Finished with a quality failure; 2/3 attempt-eligible, no qualified configuration speedup.

## S3-06 — Evidence write failure

- Lifecycle: Stop scheduling after persistence failure. Explicit write_failed is RF evidence or parent observation, not a guaranteed CNN status.
- Persistence/reopen: Retain earlier commit; latest outcome may not be durable when disk writes fail.
- Quality pass/fail/unknown: 1/0/2; eligible 1 of 3 planned; configuration **incomplete**.
- Presentation: Could not save latest result; 1/3 eligible from validated earlier evidence.

## S3-07 — Changed dataset identity

- Lifecycle: All attempts completed but a requested matched-input comparison has unequal input hashes.
- Persistence/reopen: Retain each valid source; report mismatch rather than rewriting either hash.
- Quality pass/fail/unknown: 3/0/0; eligible 0 of 3 planned; configuration **incompatible**.
- Presentation: Show results side by side; no matched-work ratio because inputs differ.

## S3-08 — Changed seed population

- Lifecycle: All attempts complete; declared paired seed schedule differs.
- Persistence/reopen: Retain original seeds/order and separate populations.
- Quality pass/fail/unknown: 3/0/0; eligible 0 of 3 planned; configuration **incompatible**.
- Presentation: No paired comparison; matching labels do not establish paired initialization.

## S3-09 — Legacy provenance incomplete

- Lifecycle: Legacy completion and absolute quality are established; required new placement/process evidence is absent.
- Persistence/reopen: Read original format; missing companion does not mutate or invalidate raw files.
- Quality pass/fail/unknown: 3/0/0; eligible 0 of 3 planned; configuration **unknown**.
- Presentation: Legacy diagnostic results available; strict comparison eligibility unknown.

## S3-10 — Corrupt committed trial

- Lifecycle: A commit exists but its digest/body is invalid; execution outcome cannot be trusted for that slot.
- Persistence/reopen: Proposed reader isolates invalid slot and preserves siblings; current CNN may reject whole summary.
- Quality pass/fail/unknown: 2/0/1; eligible 2 of 3 planned; configuration **incomplete**.
- Presentation: 2/3 eligible; one saved result could not be verified; no configuration speedup.

## S3-11 — Late cancellation request

- Lifecycle: All outcomes committed before a cancellation request; ordering is stipulated in this example.
- Persistence/reopen: Valid commits take precedence; retain request and exit warning separately.
- Quality pass/fail/unknown: 3/0/0; eligible 3 of 3 planned; configuration **qualified**.
- Presentation: Cancellation requested after recorded work completed; saved outcomes remain 3/3 eligible.

## S3-12 — All trials fail quality

- Lifecycle: All trials finish validly; none meets the quality requirement.
- Persistence/reopen: All timings retained for diagnosis; qualified population empty.
- Quality pass/fail/unknown: 0/3/0; eligible 0 of 3 planned; configuration **disqualified**.
- Presentation: 0/3 qualify; qualified mean is not measured, not zero.

## S3-13 — Timing boundaries differ

- Lifecycle: Resident prediction and load-plus-predict are separately completed measurements.
- Persistence/reopen: Keep both boundary descriptors and values.
- Quality pass/fail/unknown: 3/0/0; eligible 0 of 3 planned; configuration **incompatible**.
- Presentation: Different included work; show separate timings without a hardware speedup ratio.

## S3-14 — Invalid plan

- Lifecycle: Reject configuration before creating a trustworthy session.
- Persistence/reopen: Preserve any partial files, but do not invent slot counts from invalid input.
- Quality pass/fail/unknown: None/None/None; eligible 0 of None planned; configuration **invalid_plan**.
- Presentation: Configuration invalid; no benchmark started or authoritative denominator established.

## S3-15 — Unsupported runtime policy

- Lifecycle: Runtime exists but cannot establish required thread/numerical policy; no workload substitution.
- Persistence/reopen: Retain reason and plan; do not fabricate timings.
- Quality pass/fail/unknown: 0/0/3; eligible 0 of 3 planned; configuration **incomplete**.
- Presentation: Required policy unsupported; CPU availability alone does not make this configuration executable.

## Validation limits

The offline design checker verifies identifiers, count partitions, eligibility decisions
and consistency with these candidate rules. It does not call benchmark code or simulate
worker crashes. Production tests and bounded native verification belong to the
[implementation packet](measurement_01_implementation_packet.md). The legacy/invalid cases
are deliberate evidence gaps, not permission to relax validation.
