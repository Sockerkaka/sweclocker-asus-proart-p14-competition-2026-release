# Shared benchmark chapters and telemetry: implementation game plan

Prepared 2026-10-31 for Project Maintainer. Status: **implementation-planning proposal**, not evidence
of new runtime behavior, a second task queue or acceptance of every existing candidate.
The [task tree](../agent-design-and-project-goals-documentations/task_tree.md) remains the
only execution queue. Its DESIGN-LIFECYCLE-01 and DESIGN-REPORT-01 are in review;
DESIGN-SUITE-01 and MEASUREMENT-01 are backlog. RELEASE-01 and its protected runtime
scope remain in force. Before runtime implementation, map the first bounded packet into
the existing task and satisfy the release gate or record a protected-scope decision.
Planning and previously stated product direction do not by themselves waive that gate.

**Direction:** one run, serial RF→CNN, one report with reusable suite chapters; each
chapter owns its questions and evidence. A factual end summary covers outcome and
availability. There is no combined score, automatic cross-workload winner, causal
bottleneck diagnosis or cross-suite synthesized conclusion. Readers may inspect or
visually compare the same kind of measurement across chapters with its scope visible.

Preserve old family formats and CLI behavior. Existing [comparison](../src/hardware_benchmark/reports/comparison_contract.md),
[lifecycle](../src/hardware_benchmark/experiments/lifecycle_contract.md),
[session composition](../src/hardware_benchmark/experiments/session_composition_contract.md),
[report wireframes](../src/hardware_benchmark/presentation/report_wireframes.md),
[unified UX packet](unified_session_design_packet.md), and
[MEASUREMENT-01 packet](measurement_01_implementation_packet.md) are inputs and owners,
not automatic approval of every proposal. The older packet's CNN-qualified view does not
already implement this shared view; select/reconcile its reusable parts. These steps map
into existing tasks, not new ticket IDs.

## 1. Target report: one chapter pattern

```text
Report start: title, when, machine and profile; session outcomes and navigation
Intro: what was run and how to read scope, limits and missing observations

RF chapter: question and configuration → common views → RF details → limits
CNN chapter: question and configuration → common views → CNN details → limits
Later suites: same chapter pattern; their own measures and quality rules

End summary: factual suite outcomes, coverage and unavailable measurements
End note: reading guidance and artifact links
```

A chapter has one compact settings/coverage area: model/data identity, tested sizes,
fixed work, runtime/device/thread policy, planned/completed/failed/stopped/unstarted counts.
It is not a dump of all provenance. Each metric has one main visible home; show units,
work denominator and a short interpretation near the chart. No raw JSON or log text inside
cards or chapters. Offer JSON as a separate machine-readable download/path, retaining
raw evidence, and expose human-readable context through short labels and disclosures.

**No redundant default table + graph:** the graph is the primary HTML representation.
A collapsed, keyboard-accessible “View data table” provides exact values and a screen-reader
alternative. The alternative describes axes, units, observations, n and missing states.
Keep the table visible initially; only collapse it after graph setup succeeds, so disabled
or failed JavaScript leaves a readable table. Markdown uses the same
values in static tables rather than repeating charts. This intentional alternative is for
accessibility, exact lookup and scientific audit—not another always-visible copy. Tooltips
alone are insufficient. A large KPI should add a different insight (e.g. actual n/N or a
quality condition), not restate the same median already labeled in the chart.

### Chart and table specification

| Location / visual | Data and axes | Decision and non-duplication rule | Current input |
| --- | --- | --- | --- |
| Coverage card | Actual planned, completed, failed, stopped and unstarted counts | Counts describe status, not number of measurement samples. Show missing reasons. | Family records; no parent session yet |
| Training / fit chart | X = declared case size with units; Y = seconds or ms, linear scale; one labeled dot per completed trial; case median marker when useful | Show n/N and actual work; one attempt = one dot. No fabricated zeros or p95/p99 from 1–3 trials. RF fit and CNN epoch-loop are separate titles and boundaries. | RF fit; CNN epoch-duration sum |
| Prediction chart | X = case; Y = seconds/ms for the declared batch; each dot = the median of that trial's five timed calls | Label RF 2,048 rows / CNN 128 images in current recipe. Within-trial calls are not extra independent fits. Do not imply single-item latency. | Already recorded |
| Quality | X = case; Y = held-out accuracy in %, 0–100; show individual trials and a clearly labeled task-specific reference | RF majority baseline is a reference/warning; CNN accuracy ≥75% AND lower training loss is its existing rule. Do not imply the accuracy thresholds are equivalent across tasks. | Already recorded |
| Phase details | Separate horizontal labeled duration rows, grouped by session versus trial and including timer descriptions | Only direct, known scopes; do not stack overlapping CNN epoch sum and training wall. Shared generation appears once per session. Never infer a direct end-to-end time by summing partial durations. | Existing durations; incomplete boundaries remain unavailable |
| Run-order view | X = actual sequence/time; Y = chosen trial duration; distinguish case by text/shape | Optional disclosure, especially with few trials. Fixed order can confound changes over time; no automatic drift/throttle claim. | Order and durations already recorded |
| CPU activity | X = elapsed session time; Y = percent with declared normalization/window; worker and system toggles where supported | Same denominator only when correctly normalized; process can exceed 100% on a one-core convention. Do not subtract or label the residual as a named process. | New sampler |
| Process memory | X = elapsed time; Y = MiB; worker/verified descendant coverage and system available memory separately labeled | Working set/RSS is not model-only memory or bandwidth; sampled maximum may miss spikes; summing shared pages can double-count. | New sampler |
| Temperature or power | X = elapsed time; Y = °C or W; one graph per quantity, named sensor/device and interval; optional series controls | Only if a validated provider and adequate samples exist. Show one availability sentence instead of an empty graph; do not equate temperature with throttling. | Future provider |

The default chapter presents the **three core views**, compact settings/coverage and
workload-specific key values. Phase and run-order are accessible disclosures. Resource
views appear when captured and useful. Typically 3–8 visible views per suite, with an
upper practical limit of about 10 including workload-specific views; avoid producing
a chart for every field. Suite-specific work lives in the chapter, not a global score.

**RF unique:** tree count and realized maximum depth/node count as a concise model card;
accuracy vs majority baseline in the quality view; optional confusion counts only if they
answer an additional question. Future tree-depth or tree-count experiments are separately
versioned cases with declared fixed/varied settings. Do not claim tree structure proves a
hardware bottleneck.
**CNN unique:** input shape, 50 parameters, epochs and completed steps; initial/final loss
in a small paired graphic or two labeled values, plus epoch-duration run order if useful.
There is no current per-epoch loss series. A learning curve needs a new measurement policy
and overhead assessment. Future models provide the same common roles and may add unique
content without forcing an RF- or CNN-specific field into every chapter.

### One layout for different readers

| Reader | Default or progressive disclosure |
| --- | --- |
| Beginner | Question, one-sentence captions, units, status, concise settings and missing-data reasons; no specialist-only abbreviations unexplained. |
| Enthusiast | Individual trial dots, case selection and available process/system toggles; run-order view. |
| Engineer | Timer boundaries, scope and requested/observed thread/device settings; provider, cadence, sample windows and gaps in “Measurement details”. |
| Scientist | Exact n/N and contributing trial IDs; identity/version/hashes, quality/exclusion rules and the separate raw result artifact, without raw JSON in cards. |

This is one report with disclosure, not four modes or four reports. Use text and shapes
in addition to color; units on axes, keyboard-accessible controls, readable focus and
contrast, explicit empty/error labels, responsive layout, self-contained offline assets,
and visible static alternatives. W3C describes long text alternatives for charts in its
[complex images guidance](https://www.w3.org/WAI/tutorials/images/complex/) and discusses
[non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast).
Any mock data in wireframes or tests must be marked synthetic.

## 2. Six implementation steps

### Step 1 — Define shared chapter fields and measurement meanings

**Map:** B1.2/B1.3 and DESIGN-REPORT-01 review; [metric dictionary](../src/hardware_benchmark/reports/comparison_contract.md#2-metric-dictionary) is the owner.

1. Inventory current RF and CNN profile, result, summary and report fields against code
   and saved evidence; classify **already recorded**, **derived** or **requires new probe**.
2. Define field roles: question; suite/case/trial identity; configuration; outcome;
   training, prediction, quality, stages; optional telemetry; provenance; limitation.
   Map each role to a source field and exact time/work boundary. Use null+reason for
   unsupported/unknown; distinguish a failed trial from a quality warning.
3. Preserve RF `model.fit` and CNN epoch sum/training wall as distinct metrics. Label
   RF 2,048-row and CNN 128-image prediction batches; aggregate five calls inside one
   fit first, then show n actual trials. No cross-family speed ratio.
4. Preserve legacy quality semantics: RF quality warning is descriptive; current CNN
   summaries include all finite completed trials even if quality fails. A separately
   labelled qualification view may be proposed without silently rewriting them.
5. Write one plain-language fixed-work question for each suite; define compatible
   across-machine comparison vs unknown or context-different, and test five report
   examples: complete, one failed, low quality, unstarted and missing sensor.

**Done when:** a reviewer can trace every visible element to code/record, explain units,
work, timer boundaries and coverage, and understand what each suite does and does not
claim. No collector, dataset, schema or workload changes are required by this step.

### Step 2 — Standardize existing timings and quality presentation

**Map:** DESIGN-REPORT-01 and a selected bounded implementation packet; use existing
[RF summary reader](../src/hardware_benchmark/reports/rf_experiment_summary.py),
[CNN report](../src/hardware_benchmark/reports/torch_report.py) and
[RF HTML renderer](../src/hardware_benchmark/presentation/rf_experiment_render.py).

1. Propose a small read-only, validated internal view model for the chapter roles above;
   map existing family evidence into it without changing the source wire formats.
2. For the first vertical slice, use a saved CNN case and the relevant proposed
   MEASUREMENT-01 qualification ideas as inputs, then map RF immediately afterward.
   Keep legacy aggregation untouched. Inspect/check schemas and chosen task scope first.
3. Build the three core presentations plus status and exact-data alternative from saved
   evidence; identify overlaps/missing values and show honest coverage. Remove raw JSON
   from the new shared presentation only; preserve JSON as a separate artifact and do not
   remove or reinterpret legacy outputs.
4. Read old evidence offline without importing torch/sklearn or running workers. RF
   supervisor polling can trigger recovery/persistence; do not use it as a read-only
   report reader. Treat malformed CNN evidence as unavailable/invalid in its own section
   without discarding independently valid RF evidence. Use synthetic labeled fixtures
   for failure states and real saved evidence for factual review.
5. Add the real mixed-family parent/report only after DESIGN-SUITE-01 dependencies and
   selected session packet are satisfied. Historical RF and CNN reports from separate
   sessions are not falsely presented as one session. The selected future supervisor
   runs one child at a time, reaps before starting next; safe independent failure may
   continue, while user stop, unknown child liveness or unusable mandatory evidence
   storage stops further work.

**Done when:** the same chapter structure renders both families, valid partial results,
quality failure and no-trial cases honestly; file reads are demonstrably read-only; old
CLI/readers and offline regeneration remain intact. Mixed execution is a later subpacket,
not assumed done by a renderer prototype.

### Step 3 — Record real phase events and discover CPU/memory capability

**Map:** DESIGN-LIFECYCLE-01, selected measurement/session packet and source-local discovery.
Current [discovery](../src/hardware_benchmark/discovery/report.py) inventories devices; it
does not prove sensors are readable. Its `cpu_0`/`gpu_0` IDs are enumeration labels,
not guaranteed stable identities for joining sensors.

1. Record prospective per-trial/phase start/end events with a versioned additive record,
   real worker correlation, monotonic timestamps and a UTC anchor. Validate parent/child
   clock compatibility on each tested runtime. Preserve overlaps, incomplete phases and
   non-applicable phases; do not reverse-engineer phase timestamps from old durations.
2. Add a read-only per-metric capability result: provider/version, device identity/scope,
   unit, permissions, availability and sample method. Keep hardware inventory and
   runtime execution placement separate; detected GPU does not prove GPU execution.
3. Pilot system CPU and process CPU/memory discovery only. Declare process identity
   (PID plus lifetime), whether worker descendants or supervisor are covered, and the
   percentage denominator; never add RSS values as an exact physical total without
   addressing shared pages. Recheck capability as devices/processes can change.
4. Define bounded sample policy (cadence, time windows, max points/bytes, optional
   shutdown and per-probe error). Empty, disabled, denied, failed, partial and invalid
   states are distinct from a genuine zero. Prime CPU percentage counters and discard
   the first meaningless nonblocking value. [psutil API](https://psutil.readthedocs.io/stable/)
5. Use an optional bounded monitoring thread or process outside the timed worker path,
   with verified process/child identity and safe stop/flush. It is not a second ML
   workload worker and does not guarantee zero overhead. The sampler must not block
   worker completion or claim supervisor activity is the worker's. Exact sampling
   behavior is qualified in Step 4.

**Done when:** fake clocks/providers and targeted worker tests demonstrate timestamp
alignment, process exit/PID reuse, missing, unsupported, denied, changed capability and
partial phases; no new events appear fabricated in historical records; old schemas and
readers remain valid. Real platform results wait for native qualification.

### Step 4 — Pilot bounded sampling on the development laptop

**Map:** selected telemetry/measurement packet after the release/exception boundary.

1. Before running anything, freeze workload revision, plan, case, sample policy, clocks,
   completion criteria and a modest elapsed/space budget. Existing historical RF fits can
   be 60–190 ms and CNN trials roughly subsecond; **1-second polling is only an example**
   and may capture no representative sample. Record sample windows and coverage.
2. Run matched workload sessions with sampling off and on; repeat in a documented order
   or paired design within budget. Record raw trial points, failures, sample count/gaps,
   worker/system scope, requested/observed settings and overhead. Do not treat noisy
   differences as a statistically proven overhead or change old timers silently.
3. Test no sensor, denied access, provider loss, sampler timeout/stop, process exit and
   no/too-few samples. Optional telemetry loss leaves successful work intact; mandatory
   evidence write failure follows the session's safe stop policy.
4. Save sanitized evidence and describe host, OS, **host and process architectures**,
   Python/library/provider versions and actual execution placement if verified. Historical
   Windows ARM64 host with AMD64 runtime is not evidence of native ARM or other machines.
5. Use the owner's **provisional 5% overhead target** as a signal for investigation,
   not a guaranteed ceiling or automatic pass. Before running, choose one directly timed
   fit/training metric per case and a matched-pair method: within each paired off/on
   session, summarize the same valid completed case by its per-trial median; for a
   positive off-time, calculate `100 × (on − off) / off`. Report the pairs, their median,
   order, coverage, failures and variation separately for each workload/case/provider/
   cadence. Preserve the RF→CNN workload order within the ordinary profile.
6. A reproducible increase above 5% prompts investigation of sampler policy and cost;
   an apparent increase at or below 5% is not by itself proof that the target is met.
   Too few pairs, overlapping/noisy results, missing readings or insufficient sampling
   leave overhead **inconclusive**, with no always-on default claim. Faster on-runs may
   reflect noise or ordering and do not establish negative overhead. Set a separate
   elapsed-time/space budget before running. No untested provider becomes mandatory.

**Done when:** native saved evidence honestly shows coverage and on/off observations,
including an unavailable/partial case, with no false peak or causal claim. User-visible
performance threshold/default policy is selected from results, not guessed here.

### Step 5 — Qualify optional temperature, power and device providers

1. Select one provider/device/OS at a time using explicit dependencies, permissions,
   read-only operation, native testing and failure states. Do not assume temperature
   support from a device inventory. Psutil's temperature API documents Linux and FreeBSD;
   it is not a generic Windows sensor solution. [psutil temperature API](https://psutil.io/api/#psutil.sensors_temperatures)
2. Label a temperature sensor's actual device/scope; a Windows thermal zone is not
   automatically a CPU-die probe. Linux hwmon sensors have provider-specific labels and
   units. [Linux hwmon](https://docs.kernel.org/hwmon/sysfs-interface.html)
3. Power is watts over a named package/device/system scope. Energy must use a verified
   cumulative counter or defined integration over time with intervals/gaps; do not infer
   it from CPU percentage or sum overlapping package/system energy. Treat data as missing
   if coverage does not support the claim.
4. GPU/NPU, VRAM, utilization and transfer readings are separate provider capabilities;
   they do not imply that the current CPU workloads used an accelerator. Device and
   per-process GPU counters are not necessarily equivalent or subtractable.
5. Test no provider, unreadable/denied, intermittent failure, unit conversion and sensor
   changes. Successful trials remain successful when optional telemetry is unavailable.

**Done when:** each included provider has a documented real native run on its target
configuration, correct source/scope/units and honest fallback. Untested devices and
operating systems remain unavailable/unknown; no universal sensor promise.

### Step 6 — Build offline report controls and finish the user journey

1. Implement keyboard-accessible checkboxes/legend toggles for **already recorded**
   worker/system/sensor series. Display filtering never changes collection policy, saved
   evidence, trial status or future results. There is no need for a GUI settings editor.
2. Show scoped device labels, phase markers only where actual events exist, sample gaps,
   optional-data status and n/N. For inadequate sampling show “insufficient samples”,
   not a false exact peak or interpolated trial attribution. Never label a device-wide
   sensor as process-specific.
3. Implement progressive-disclosure table alternatives, keyboard and no-JS fallback,
   readable units, text/shape cues beyond color, and compact small-screen behavior.
   Self-contained HTML works offline with no CDN; escape all untrusted fields.
4. Render Markdown with compact static data/availability, and retain the separate JSON
   artifact without placing JSON snippets in report cards. Test completed, partial,
   failed, unstarted and no-sensor report states; use ordinary browser/manual review
   separately from automated rendering checks.
5. Connect the shared report to the actual parent session after its selected
   DESIGN-SUITE-01 work. Retain one launch → one runtime → one consolidated report.
   Normal stop precedes immediate-stop option; safe continuation/reaping and error
   boundaries follow the session contract. No screen/mouse control without the owner's
   previously requested explicit written permission.

**Done when:** HTML can be reopened offline, filters are reversible and do not modify
saved data, keyboard/no-JS alternatives reveal exact values, and the user can follow
both complete and partial runs. Automated tests alone do not establish human usability.

## 3. Decisions and dependencies to resolve at selection time

- **Protected release sequencing:** finish RELEASE-01 or record the applicable protected
  scope decision before activating runtime work. Existing gate remains open.
- **Default telemetry policy:** the existing balanced plan keeps periodic sensors off
  unless a profile requests them. The owner wants useful CPU/system/temperature data,
  but has not chosen a default. Recommend a timing-only baseline plus a bounded opt-in
  CPU/memory pilot; set a default only after overhead/coverage evidence. Display
  checkboxes never determine recording. No need to decide temperature support up front.
- **Overhead target:** the owner selected a provisional **5%** increase in the matched
  case's directly timed fit/training duration as the investigation threshold. It is not
  a guaranteed upper bound or automatic pass. If observed effects cannot be distinguished
  from variation, evidence is insufficient or coverage is incomplete, report uncertainty
  and defer an always-on default. The pilot's separate time/space budget is still chosen
  before execution; these future choices do not block implementation preparation.
- **Any additional metric or provider:** choose only when its question, units, availability,
  costs and acceptance checks are concrete. Future LLM, data downloads, GPU/NPU and
  general scripting remain separate scope; they do not block the RF/CNN shared template.

Routine layout choices above are proposed defaults, not blocking questions. The owner has
already directed suite-local evidence, no raw JSON in cards, a factual end summary, optional
telemetry degradation and process/system display filters; no need to re-ask those choices.

## 4. Suggested immediately actionable packets

1. **B1.2/B1.3 review:** finish the shared metric/phase/quality inventory and two
   predeclared workload questions, using current code and historical records. Mark what
   exists versus what needs implementation. No new benchmark run.
2. **Select one bounded read-only chapter slice:** reconcile the existing CNN-oriented
   MEASUREMENT-01 proposal with the shared chapter; define exact source fields, output
   view and acceptance tests; respect RELEASE-01 before runtime implementation.
3. **Extend to RF and session composition:** map RF without changing legacy data; select
   DESIGN-SUITE-01 only after its dependencies. A real combined run must be a genuine
   shared session, not two unrelated historical reports presented as one.
4. **Then phase/capability and bounded sampler:** use the step 3–4 tests above; no sensor
   availability claim until native verification. Keep the GUI last.

This plan is a proposed design and implementation sequence. It neither implements these
steps nor changes the status of existing review or release tasks.
