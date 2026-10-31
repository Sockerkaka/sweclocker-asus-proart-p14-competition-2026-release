# M4A: an offline, teachable benchmark report

Selected by Project Maintainer on 2026-10-19. M4 is the user-experience milestone; M4A is the
post-benchmark viewer. First implementation is available; visual/usability acceptance
remains in review. [Evidence](../diary/sessions/2026-10-19-m4a.md) separates code tests
from browser and human review. M4B execution controls are implemented in the
[desktop contract](m4b_desktop_design.md); the [accepted ADR](decisions/ADR-0001-launch-interface.md)
retains the Tk/HTML architecture. Project Maintainer approved initial report clarity and later reported
successful manual use; the broader walkthrough below is not thereby completed.

## Purpose and first useful slice

Help a curious beginner understand what was measured, while letting an enthusiast quickly
change views and inspect technical evidence. The HTML explains and explores; Markdown
remains a permanent technical account and JSON remains authoritative machine-readable
evidence. Do not introduce a second benchmark engine or independent statistical policy.

Version 1 opens one saved M3 random-forest comparison. This provides real train/predict/
evaluate evidence immediately. M1/M2 CPU HTML, collections, repeated-run dashboards and
cross-machine browsing are future slices, not implied by the first release. No second
computer is required for this slice; the existing laptop M3 evidence is sufficient.

## Delivery decision

A self-contained `.html` file with bundled CSS, JavaScript and SVG. No Streamlit or web
server, API, CDN, external fonts, analytics, network requests or new runtime dependencies.
The user opens the file in a regular browser. Export does not launch a browser or rerun
discovery, training, prediction, or downloads. Core Python dependencies suffice; sklearn
is unnecessary. Node is used only by optional developer-side JavaScript unit tests.

Command:

```text
python -m hardware_benchmark export-rf-html COMPARISON_DIR --output NEW_REPORT.html
```

The output parent must exist and the file must be new. A collision leaves existing output
untouched. Exit 0 means all cases are valid; exit 1 includes readable partial/failure reports
or an export error; exit 2 means invalid syntax/output extension. No original report is
modified. Output is deterministic for identical saved evidence and renderer version.

## Version 1 interaction and explanation contract

- Training time: one fit per case; no implied training distribution or confidence interval.
- Prediction: selectable mean/median of five calls on one fitted model; optional sample
  dots. Batch size stays 2,048. Warmup is excluded; samples are not independent fits.
- Accuracy: forest and training-majority baseline on a fixed 0–100% axis. Differences
  are percentage points, not relative percentage changes. Valid low quality stays visible.
- Checkboxes select training sizes in the chart. Reset restores the initial view.
- Only one compatibility group can be charted at a time. The existing RF summary service
  owns compatibility rules. Different conditions must never be pooled through the UI.
- Time axes are zero-based and linear, in milliseconds; the caption discloses rescaling.
  Samples/means/medians come from authoritative validated reports; only unit conversion
  and screen geometry belong in JavaScript.
- The results table always retains every case, status, group and failure/warning message.
  Missing metrics are “Not available”, never zero. Malformed records have no metrics.
  Valid failed attempts may show their completed phases, clearly labeled as incomplete.
- Expandable sections explain rows/features, training vs prediction, held-out examples,
  baseline, mean/median, timing boundaries, and measurement limitations. These are available
  without hovering; full source/runtime metadata and raw samples are expandable separately.
- Semantic labels, fieldsets, native controls, focus outlines, SVG text/caption, and a full
  HTML table provide the accessibility foundation. Colours are not the sole identifier.
  Narrow screens scroll charts/tables instead of compressing labels to unreadable sizes.
  Without JavaScript, the table, explanations and technical details remain available.

## Evidence and input boundaries

Export calls `reports.rf_summary.summarize` on original plan/manifest/trial files. This
reuses bounded JSON parsing, exact RF validation, digest checks and safe references.
The presentation layer never trusts an arbitrary imported summary as raw evidence.
Strings are HTML-escaped; embedded JSON escapes ampersands/angle brackets and is inert.
Dynamic labels use textContent, not HTML insertion. A CSP blocks connections and external
resources and permits only the hash of the bundled executable script. No eval/model loads.
Generated output is capped at 16 MiB before writing (not a whole-process memory limit).

The standalone file contains source and machine metadata because it is a local evidence
viewer. A future public example needs deliberate sanitization. There is no share/upload
button and no automatic publication. File writing is exclusive but not crash-atomic.

## Acceptance and review

Automated: full Python regression/typing/lint/format gates; deterministic exports; source
immutability; output collisions; failed/all-failed/malformed cases; injection escaping;
no remote assets; core-only real M3 export; direct JavaScript tests for unit conversion,
bar geometry, mean/median selection, sample dots, empty selection, reset and group filtering.

Browser/manual review is a distinct gate. The automation browser rejected local file URLs
under its security policy. No alternate browser/server workaround was used. In-memory DOM
tests do not prove browser rendering, CSP behavior, keyboard/screen-reader usability,
responsive appearance or novice comprehension. Keep M4A-REVIEW-01 in review until these
checks are actually performed; do not mark the whole UX milestone complete on code tests.

Suggested walkthrough in a normal browser:

1. Open the generated real M3 HTML. Check the fit chart and complete results table agree.
2. Select prediction, switch median/mean, and show the five calls. Explain what repeats.
3. Hide one size, then all sizes; confirm the table stays complete and the empty state helps.
4. Reset, select accuracy, and explain what the grey baseline and percentage-point delta mean.
5. Expand the beginner and technical sections. Try keyboard navigation and a narrow window.
6. Ask a new reader what the test proves and what it does not. Record confusion and revise
   explanations before adding more features. Browser version/device and failures are evidence.

## Follow-up design backlog (not authorized implementation)

| Audience / need   | Candidate next slice                                                   | Entry condition                                                                                                           |
| ----------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Beginners         | Short glossary/tooltips with keyboard/touch access; guided reading     | First walkthrough identifies confusing terminology                                                                        |
| Enthusiasts       | Multiple saved invocations, distributions between fits, richer filters | Explicit repeated-trial grouping rules and review of the first chart controls                                             |
| Both              | CPU numerical-report HTML and a bounded report picker                  | M4A usability review; preserve workload separation                                                                        |
| Both              | UI iteration, localization, print/contrast/accessibility polish        | Actual browser/device and reader feedback                                                                                 |
| Benchmark users   | Further execution-interface changes beyond implemented M4B             | Demonstrated user need; accepted ADR and a scoped task                                                                    |
| Community testers | Small private/opt-in alpha and eventual SweClockers forum invitation   | Reproducible installation, supported-platform notes, sanitized example, feedback questions and user-reviewed announcement |

No forum post, public deployment, account access or result submission is authorized by
considering an alpha. Plan it after the first viewer review and RELEASE-01 preparation.
Initial feedback should ask whether someone can install, run a small preset, open the
report, identify a timing and explain its limits. More platforms require native evidence;
synthetic fixtures cannot certify desktop/Raspberry Pi/smartphone compatibility.

## Configurable RF milestone selection

Selected 2026-10-20; design/task planning only in CE-DESIGN-01.
The [milestone contract](configurable_rf_experiments_design.md) owns
the bounded profile/preview/trial/report/interface requirements and source audit.
A new RF experiment view will show fit variation across trials while retaining the existing v1 renderer.
Implementation requires separately authorized task stages; this selection is not
source, runtime, packaged or usability acceptance. The task queue owns status.
