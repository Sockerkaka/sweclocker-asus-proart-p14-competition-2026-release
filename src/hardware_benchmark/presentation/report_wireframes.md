# Lifecycle and comparison report wireframes

DESIGN-REPORT-01, 2026-10-26. Design candidate; static examples, no rendered/browser
acceptance claim. [Presentation design](presentation_design.md) owns layout;
[comparison contract](../reports/comparison_contract.md) owns values and eligibility.
Tk plus offline HTML remains the interface; no new dashboard or service is proposed.

## Session overview

```text
Question: Does the same fixed CPU CNN work run faster under configuration B?
Evidence: Saved snapshot | Recipe: revision 2 | View policy: candidate v1
Planned: 6 | Completed: 6 | Valid evidence: 6 | Not run: 0
Quality: 5 pass / 1 fail / 0 unknown
Comparison: not qualified — configuration B has a failed required quality trial

[All attempts] [Quality qualification] [Comparison details] [Raw evidence]
```

Counts above are an invented illustration. A successful run says "All required trials
completed and passed this synthetic-task gate", not "Fastest computer" or "AI quality proven".
A completed low-quality run says "Finished; quality requirement not met". A late cancel
says "Cancellation requested after recorded work completed" when evidence supports that
ordering; otherwise "Cancellation requested; saved outcomes shown below".

## Workload chapter order

1. Question and claim boundary; synthetic versus natural data; exact recipe version.
2. Fixed and changed settings: intended versus resolved settings, data/model identity,
   target, numerical policy and unknown controls. Expand detailed provenance on demand.
3. Headline measurements with unit and plain-language included/excluded work. Example:
   "Training loop: 3.2 s; checks and checkpoint writes excluded"—illustrative number only.
4. Trial variation and quality. Show median/mean/range and n only when supported;
   five prediction calls never become five training trials. Link every statistic to IDs.
5. Planned coverage, failures, rejected/unknown quality and comparison reasons.
6. Raw artifact references, validation diagnostics, preservation/export actions and limits.

Each chapter preserves the same order across RF/CNN while allowing different content.
RF can show fit/tree details; CNN can show recorded epoch duration/work. Epoch-by-epoch
quality curves are unavailable in the current CNN recipe and must not be fabricated from
initial/final observations. No shared timing chart implies cross-family comparability.

## Three views

```text
ALL ATTEMPTS (diagnostic)
Trial   Work           Outcome       Timing          Quality        Evidence
A1      400/400 steps  completed     3.2 s           pass           valid
A2      112/400 steps  cancelled     partial only    unknown        checkpoint
A3      not started   not run       not measured    unknown        planned

QUALITY (absolute synthetic CNN gate)
1 pass / 0 fail / 2 unknown of 3 planned
Gate: training loss decreases AND held-out accuracy >= 75%
This is not a baseline-relative quality-preservation test.

COMPARISON
Eligible attempts: 1/3. Configuration: incomplete.
No configuration speedup: two required trials have no qualified completed result.
Completed timing remains available under All attempts.
```

Partial timing is labelled with completed work and boundary; never drawn as if it
finished the full task. Unknown values display "Not measured" plus reason, not 0, blank
bars or red failure glyphs. Negative quality outcomes display text and an icon, not color alone.

## Incompatibility and missing details

```text
Results shown side by side — no ratio calculated
Reason: input hashes differ; one run used a different held-out split.
What can be compared: each run's own time, work, quality and outcomes.
What is needed: a matched-input run under a declared comparison policy.
```

Legacy evidence reads "Legacy result; required process/placement provenance unavailable".
Unavailable telemetry reads "Energy not measured; latency remains available". Do not
ask users to install drivers, enable monitoring or change power settings merely to view
saved reports. Explain missing runtime only when executing; offline reopening is core-only.

## Interrupted work and persistence failures

Show what was saved, what is incomplete and what cannot be verified. A write error says
"Could not save the latest result; earlier validated evidence retained" only when earlier
artifacts actually validate. Otherwise say "Saved evidence could not be verified".
Provide a read-only reopen/export path, not an automatic resume button. Logs explain
errors but are not parsed into measurements. A failed export does not mean the workload
never ran. Keep export failure distinct from execution failure.

## Review checklist for later implementation

Use the [scenario walkthrough](../../../docs/lifecycle_reporting_scenarios.md) for every
renderer. Verify consistency of counts, IDs and wording against one report-owned view.
Keep coverage visible when charts are filtered. Table headers, text equivalents, focus
order, keyboard operation, disclosure labels and narrow layout need actual visible review
after implementation. This static contract does not close RELEASE-01 or prior M4 review.
