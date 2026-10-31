# Unified benchmark session design packet

Status: **design packet for discussion**, prepared 2026-10-29 from Project Maintainer's human review,
PowerPoint prototype and subsequent direction. The single launch, running view and report
structure express the owner's product intent. Detailed boundaries and policy choices below
are proposals for step 2; this packet does not approve every earlier candidate, activate code,
change schema 1.0, waive a release gate or claim that mixed-workload sessions already work.
The [task tree](../agent-design-and-project-goals-documentations/task_tree.md) remains the
execution queue. Canonical meanings are in the [benchmark vocabulary](benchmark_vocabulary.md).

## 1. Purpose and source observations

Make one recognizable benchmark journey regardless of the chosen profile:

1. One **Run benchmark** action starts a resolved session.
2. One running view shows the session and its constituent work.
3. One report opens into the same navigable structure, populated with relevant sections.

Project Maintainer's [review](releases/2026-10-25/human-release-review.md) found separate RF/CNN
configuration paths confusing, repeated explanatory text and raw JSON distracting, and
some shared graph controls unnecessary. The earlier default report's concise title and
small overview summaries were useful. The owner's [PowerPoint prototype](../agent-design-and-project-goals-documentations/the-benchmarking-tool/benchmark-report-design-and-ux/benchmark_.gui_prototype.pptx)
illustrates a launcher and running view; its details are a working concept, not a finalized
pixel specification. Preserve these human-owned files.

The present [source assessment](../src/hardware_benchmark/main_design.md#current-source-assessment)
has per-family RF and CPU CNN workflows and offline reports. It does not establish one
common mixed-workload session, shared dataset manager or arbitrary profile engine. This
packet describes that desired direction and a bounded first example.

## 2. Product principles

- The same user-facing journey applies to one suite or several, different settings and
  success/partial/failure outcomes. One shell does not imply identical metrics for every model.
- The session introduction identifies what was run and its overall coverage. Questions,
  hypotheses, interpretations, relevant limitations and evidence live beside the suite,
  workload, dataset or trial they describe, not as one global research question.
- Show concise results first. Offer setup, method, context, detailed evidence and deeper
  learning material progressively, without duplicating lengthy caveats in every area.
- Keep important facts visible where needed: synthetic versus real input, actual device,
  missing results and quality failures cannot be reduced to a generic “beta” badge.
- A shared visual template can contain workload-specific graphs, metrics and explanations.
  Do not combine incompatible RF/CNN values into a universal score or imply comparable
  quality, timing boundaries or evidence merely because they are in one session.
- Raw JSON remains a separate machine-readable artifact. Do not display long JSON excerpts
  in the human-facing report. Escape profile-provided text and bound offline data loading. An offline HTML implementation may still embed data internally
  for interactivity if it is not presented as raw JSON and respects size/security limits.
- Display grouping by dataset size can aid reading without changing the recorded execution
  order. A different execution order is an explicit, versioned experiment policy.

## 3. One user journey

### A. Ready and preview

The launcher shows the selected profile/preset, discovered hardware and selected execution
targets, workload/suite and dataset summaries, and a supervisor plan overview. The owner
can open advanced settings where the profile permits. One prominent **Run benchmark**
action starts the whole session; changing a setting invalidates a previous resolved preview.

Before start, communicate the resolved order, number of suites/cases/trials, requested
versus verified capability, relevant data and resource policies, output location, and
unsupported or unavailable requirements. Unknown duration or memory stays unknown. No
preview should launch measurements, download data or execute arbitrary extension code.
A long/short window must keep the run action discoverable and keyboard accessible.

### B. Running

The running view shows session status, current suite/case/trial/stage, completed/total
coverage where known, elapsed time, and available stop controls. A scalable supervisor
switchboard or list can expand groups; each indicator must have a defined unit and use
text/icons in addition to color. Distinguish the active stage from an item selected for
inspection. Do not present a precise percentage unless its denominator and meaning are known.

Logs and technical details are available without dominating the default view. Per-device
telemetry is optional and explicitly unavailable/unknown when not collected. Existing
workers have different stop and persistence boundaries; the interface cannot promise instant
cancellation or a hard deadline that the execution layer does not establish.

### C. Completion and reopening

Use one session landing/report for success, partial completion, failure, unavailable or
cancelled work. Offer **Open report** and **Open results folder**; automatic opening is a
preference to resolve. Keep completed data and state what did not run or could not be read.
Reopening saved evidence is read-only and offline: it must not start another benchmark.

## 4. One report structure, repeated per suite

The suggested reading order follows Project Maintainer's [eight report questions](releases/2026-10-25/human-release-review.md):

```text
BENCHMARK SESSION                                      [status / coverage]
What ran? Profile, machine/target and a short section index

SUITE 1 — Random forest
  Results first: relevant graph(s), key values, counts and outcomes
  What this suite investigates / associated dataset or workload questions
  Relevant settings, trial details, explanations and evidence [expand]

SUITE 2 — Synthetic CNN
  Results first: its own applicable graphs, values, counts and outcomes
  What this suite investigates / associated dataset or workload questions
  Relevant settings, trial details, explanations and evidence [expand]

PROCEDURE, VALIDITY AND EVIDENCE                         [expand]
  Session-wide provenance and links; suite-specific method, quality and evidence remain
  with their sections
```

Owner direction, 2026-10-30: the MVP does not require a cross-suite analytical summary,
combined graph, automated winner or bottleneck conclusion. Each suite owns its own section
and supported interpretations; a failed or aborted suite shows its evidence-supported
status and a short known reason. The session header/index may show factual coverage.
A later script-driven or cross-suite summary needs a separately designed contract, including
missing-data and comparability rules; no summary system is implied by this packet.

This is an information hierarchy, not prescribed styling or chart selection. A profile
with one suite uses the same structure with one section; a missing/unavailable suite still
gets an honest status rather than a zero or an empty success graph. A suite or workload may
have no formal question: do not invent one. More specific questions can live with the relevant
case/trial/dataset detail. Interpretations must be bounded by the actual data and method.

Graph controls belong beside the graph they affect and appear only when useful. Group
related rows for readability; preserve actual chronological order in evidence and offer it
when needed. Show units, number of independent trials and within-trial samples distinctly.
Large collections need bounded, accessible tables/controls rather than assuming 2–3 sizes;
limits and pagination behavior are step-2 decisions. Preserve a text/table alternative and
visible keyboard focus. Do not fabricate values, percentiles, intervals or causal conclusions.

## 5. First bounded RF → CNN example

Use an application-provided profile naming the existing RF and PyTorch CPU CNN recipes in
that order. Each can retain its own validated settings, data generator, measurements,
quality criteria and evidence. A small one-trial-per-case smoke run tests plumbing; a
comparison example needs sufficient declared cases and repetitions. RF tabular pools and
CNN image arrays are different datasets; a common session does not imply data sharing.

A prospective session report has a RF section and a CNN section under one landing page.
Different session profiles may select either one alone yet use the same shell. Include
Markdown and machine-readable output from the same validated evidence. The user's existing
GUI, CLI, family reports and legacy formats must remain usable unless a separate scoped
migration decision explicitly changes them.

The [composition candidate](../src/hardware_benchmark/experiments/session_composition_contract.md)
now records the owner direction: **one report containing suite sections**, with each suite's
interpretations supported by its own evidence. The candidate remains conditional overall.

## 6. Step 2: boundaries to resolve

### A. Profile and plan

**Proposed:** a built-in declarative profile selects registered workloads, dataset recipes,
permitted settings, measurement policy and declared order. One validation/resolution service
creates a frozen plan used by both GUI and future headless entry points. Generic user-written
hooks, arbitrary code, downloaded datasets and a complete profile language are later work.

**Discuss:** which settings must appear in the first preview, and which should remain fixed
until the common session is proven?

### B. Supervisor, workers and datasets

**Proposed:** one parent session supervisor manages the plan, cancellation, child lifetimes,
resource-lifecycle decisions and output locations. Reuse the existing RF and CNN family
adapters; launch at most one child at a time and start the next only after confirmed exit.
Compute threads are a separate requested/observed policy. The parent coordinates data
lifetime; existing workers may physically prepare/own their local data in the first slice.
No unimplemented common cache, shared datasets or enforced hard timeout is implied.

**Owner direction:** a user-facing Stop action requests a cooperative stop and reveals an
immediate-stop option while waiting. Force termination can lose the active stage; preserve
completed evidence and label incomplete work. Pause/skip remain uncommitted concepts.

### C. Session evidence and reporting

**Proposed:** a versioned parent session manifest references the frozen plan and separate
family-owned evidence; adapters validate/read those records and produce a common report
view with workload-specific section data. Render one HTML report plus Markdown and a
machine-readable session overview from that view. Keep raw RF/CNN schemas and validators,
legacy reports and independently useful evidence. The exact fields, storage layout, atomicity
and format version require a scoped contract; this is not an implemented JSON schema.

The common view records planned/observed outcomes, missingness, counts, metric definitions,
units, quality and measurement policy. Process exit code alone is not a reliable trial result.
Derive session wall time only if directly measured and label its boundaries. Do not let HTML
recompute comparison policy or claim more precision than the evidence supports.

### D. Incomplete and failed work

**Owner direction:** retain successful earlier suites and show unavailable, failed,
cancelled, interrupted or not-started work as supported by evidence, with a concise known
reason. After a local failure or crash, run later independent work when the previous child
is confirmed exited/reaped, mandatory shared evidence storage/integrity is usable and its
prerequisites are independent. User stop, uncertain child liveness and unusable mandatory
shared evidence storage stop new work. Invalid plans fail before workers start. Never invent
a zero, trial start or reason. Storage failure can prevent reliable recording without
contaminating already validated independent results; a corrupt shared dependency affects all
results that depend on it. When evidence or destination is inaccessible, a durable report
may be impossible. See the [session policy and scenarios](../src/hardware_benchmark/experiments/session_composition_contract.md#outer-stop-policy-distinct-from-legacy-worker-behavior).

### E. Dataset and telemetry policy

**Proposed:** supervisor-coordinated lifecycle and explicit generation/reuse/retention;
optional periodic telemetry off for the baseline unless the profile requests it. Requested
and effective settings, source, interval and missingness remain visible. Routine process
cleanup differs from opt-in deletion of stored application-owned dataset files. Neither
telemetry nor dataset availability should be silently fabricated.

**Discuss:** whether the first slice needs any optional telemetry at all, or should record
only existing timing and environment evidence before adding collectors.

## 7. Proposed acceptance scenarios

These are future acceptance targets, not completed checks:

1. RF and CNN complete: one launch, one running view, one report with two named sections,
   correct counts/units and separate suite-scoped questions and evidence.
2. A single-family profile: the same report shell shows only its applicable section.
3. RF completes and CNN is unavailable: RF evidence remains; CNN has a visible reason and
   no invented measurement. No claim of both succeeding.
4. User stops during CNN: completed RF and any committed CNN outcomes remain, while active
   and not-started work are distinguished to the extent evidence supports.
5. Missing/corrupt child evidence or report export failure: retain valid original evidence;
   surface limitations, do not present partial records as complete or overwrite raw files.
6. Reopen saved evidence offline without running models or requiring their ML runtimes.
7. Profile edit after preview: invalidate the preview, and a new session uses a newly
   resolved plan. One action must not start duplicate workers.
8. Readable keyboard/narrow-window views and bounded long lists; user review records actual
   observations separately from automated tests. No particular visual design is presumed.
9. Compare compatible cases only; group the display without rewriting actual execution order.
   Distinguish trial repetitions from within-trial prediction calls.

## 8. Decisions and next work

Owner-stated direction: one launch, one runtime view, one standardized report shell, local
section-owned questions/evidence, serial first, safe continuation and the two-stage stop.
The exact UI toolkit, report details, profile schema, implementation of stop/continuation
and common evidence contract remain open. Current [launcher ADR](decisions/ADR-0001-launch-interface.md) retains
Tk + offline HTML; observed fragmentation justifies reviewing the interface, not silently
choosing a new toolkit. A redesigned Tk layout may be enough, or a separately approved ADR
can record why another approach is necessary.

Review this packet together with [lifecycle](../src/hardware_benchmark/experiments/lifecycle_contract.md),
[comparison](../src/hardware_benchmark/reports/comparison_contract.md),
[report wireframes](../src/hardware_benchmark/presentation/report_wireframes.md) and the
[session candidate](../src/hardware_benchmark/experiments/session_composition_contract.md).
Resolve the decisions in the area owners and select a bounded implementation task in the
existing queue. This packet itself does not authorize a broad rewrite, close release review,
or establish cross-platform/accelerator support.
