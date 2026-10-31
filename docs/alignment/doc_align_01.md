# DOC-ALIGN-01: documentation alignment record

Owner: Project Maintainer. D1 reviewed and targeted D2 approved in the main development conversation,
2026-10-19. D1 snapshot: `main` / `private-revision-001`.
D2 branch: `codex/doc-align-01`. The owner's user-story rename/new research/part-picker
drafts were already present and remain untouched. This is a docs-only reconciliation;
the [task tree](../../agent-design-and-project-goals-documentations/task_tree.md) owns status.

## D1 findings and approved remedies

O = source/file observation, D = documented decision, H = human proposal/feedback,
U = unverified. Future goals are not inconsistencies merely because they are deferred.

| ID | Finding and source | D2 remedy / remaining boundary |
| --- | --- | --- |
| D1-01 | O: 39 broken local-path references across 11 selected live documents after the move | Repair incoming/outgoing links; no mass relocation |
| D1-02 | O: AGENTS, charter and main design repeated broad reading requirements; ignored-document policy was stale | AGENTS owns conditional routes; map identifies domain owners; correct tracking policy |
| D1-03 | D: charter M5 is P0 release preparation, conflicting with informal conversational M5A/M5B labels | Preserve release scope; D1/D2 covers the review; repetitions require a separately selected task |
| D1-04 | O/D: implemented M4B and historical checks; H: owner reports successful use; U: comprehensive usability/accessibility/platform review | Update live summaries; retain historical diary and remaining limits |
| D1-05 | D: Tk worker controls plus offline HTML; H: browser-first possibility | Owner accepted retaining Tk until an observed need; ADR owns choice, M4 contracts own behavior |
| D1-06 | H: broad coverage, huge square datasets and prediction; O: bounded CPU/RF implementation | Keep intent intact; charter records benchmark-first focus and future gates |
| D1-07 | H: one authoritative JSON; O: RF HTML reads plan/manifest/trials, while early failure has a distinct envelope | Explain the canonical evidence directory; no format change |
| D1-08 | H: anonymous uploads and deduplication; O: local reports contain host/source metadata | Public payload/privacy/identity design remains gated; fingerprinting does not prove anonymity |
| D1-09 | H: stories/research drafts; D: existing H1-H5 and predictor gates | Optional input formats and links, no second queue or activated research |

## Owner decisions

1. Retain the current launcher; change it only when an observed need justifies change.
   [ADR-0001](../decisions/ADR-0001-launch-interface.md) records the options and decision.
2. Prioritize the benchmark versus the tested machine, good/useful benchmark data and
   complete UX/report deliverables. Server aggregation and a trained predictor follow
   those foundations; existing release, privacy and evaluation gates are preserved.
3. Authorize targeted D2 navigation, ownership/router and status changes, preserving the
   original goals prose, personal diary, source-local designs and historical evidence.

The goal document's `346410 x 346410` example is about 120 billion array elements, not
necessarily model parameters: approximately 480 GB as float32 before model/runtime
overhead. It remains aspirational; any actual study needs a bounded workload contract.
This clarification does not rewrite the human's goals or assert sponsor hardware support.

## Documentation handoff

The [ownership map](../documentation_map.md) identifies purpose, human owner, normative
versus historical status and reading triggers. [AGENTS](../../AGENTS.md) is the router;
Copilot is a compatible pointer. [Human input formats](../human_inputs.md) support stories,
fields/states, decision questions and review observations without auto-assigning tasks.
The original [mission](../../agent-design-and-project-goals-documentations/D1_D2_Documentation_Alignment_Mission.md)
is retained as the scoped specification. The older alignment analysis and M3/M4 evidence
remain historical, not silently rewritten as current findings.

## Verification and stop boundary

Staged and deployed checks passed: 16 documents, 156 local links/anchors, no broken
targets or anchors. Release/review-state invariants and `git diff --check` passed.
Human goals and personal diary hashes were unchanged. These are documentation checks. No application/test code,
dependencies, packaging scripts, human-authored goals/diary, native results or historical
evidence are changed. No GUI automation, benchmarks, installers or test suites are run.
Historical 424-test and packaged-worker evidence is not fresh verification of this branch.
Official competition terms were not re-audited; token savings were not measured.

DOC-ALIGN-01 completes at the documentation handoff. RELEASE-01 stays separately ready;
M4A's broader review stays open. No independent-repeat, backend, aggregation, predictor,
publication or submission task is activated.
