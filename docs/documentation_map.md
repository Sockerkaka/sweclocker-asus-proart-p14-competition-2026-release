# Documentation ownership map

Owner: Project Maintainer. Approved DOC-ALIGN-01 reconciliation, 2026-10-19. Current user instructions
define authorized work. Each concern below has one authority; this map provides navigation,
not another specification or queue. [AGENTS.md](../AGENTS.md) owns task-specific reading routes.

| Concern / authority | Human owner and status | Read when / does not own |
| --- | --- | --- |
| [Product intent](../project_design_and_spec_goals.md) | Project Maintainer; human-authored intent with proposals | Product interpretation; not automatic implementation authorization |
| [Competition charter](../agent-design-and-project-goals-documentations/competition_rules_and_goals.md) | Project Maintainer; approved release scope and product-priority decisions | Scope, release, submission or priority decisions; official terms remain external authority |
| [Task tree](../agent-design-and-project-goals-documentations/task_tree.md) | Project Maintainer approves selection; contributors maintain evidenced status | Control panel and selected task; sole execution queue, not architecture or a second rule summary |
| [Main design](../src/hardware_benchmark/main_design.md) | Project Maintainer approves consequential boundaries; contributors maintain contracts | Cross-area architecture and canonical vocabulary; not task status or proof of implementation |
| [Illustrated benchmark vocabulary](benchmark_vocabulary.md) | Explanatory guide aligned with canonical main-design definitions | Human/GUI design, pipeline example, profile and telemetry discussion; not a second authority or runtime claim |
| [Unified benchmark session design packet](unified_session_design_packet.md) | Owner-directed UX packet and step-2 proposals for discussion | One launch/run/report journey and RF→CNN example; does not replace area contracts or activate code |
| [Balanced backend-first plan](balanced_backend_first_plan.md) | Proposed milestones for the balanced MVP | Backend-first strategy, measurement and later report/GUI work; planning labels do not replace the task tree |
| [Shared chapter and telemetry game plan](shared_chapter_telemetry_game_plan.md) | Proposed six-step implementation plan | Reusable RF/CNN report layout, metric meanings, telemetry qualification and accessible controls; task tree remains the queue |
| [B1.1 source and environment baseline](b1_1_baseline_2026-10-30.md) | Dated pre-cleanup inventory | Source/environment and family-profile identity; not a new benchmark result |
| [Spring-cleaning audit and plan](spring_cleaning_plan_2026-10-30.md) | Read-only inventory and proposed cleanup | Evidence preservation, exact-path review and pause before continuing backend work |
| [Spring-cleaning execution record](spring_cleaning_execution_2026-10-30.md) | Dated cleanup batches | Removed verified duplicates and caches, retained archives and remaining review |
| Source-local area designs, reached through the main design | Same owner; technical contracts with future sections labelled | The affected area's behavior and invariants; not automatic activation of proposed modules |
| [M3](m3_random_forest_design.md), [M4A](m4a_report_viewer_design.md), [M4B](m4b_desktop_design.md) contracts | Project Maintainer; accepted feature scope with separate review limits | These bounded features; area indexes link here instead of copying their full contracts |
| [Configurable RF milestone](configurable_rf_experiments_design.md) | Implemented bounded RF services/interfaces/package workers; manual UI/browser acceptance remains open | RF profiles, resolved plans, repeated trials, report/interface contracts; queue owns activation and evidence |
| Architecture decisions: [launcher](decisions/ADR-0001-launch-interface.md), [incremental consolidation](decisions/ADR-0002-incremental-workload-consolidation.md) | Project Maintainer accepts decisions; contributors record rationale | A consequential choice/revisit; not duplicate workload or lifecycle specifications |
| Strategy 3: [lifecycle](../src/hardware_benchmark/experiments/lifecycle_contract.md), [comparison](../src/hardware_benchmark/reports/comparison_contract.md), [wireframes](../src/hardware_benchmark/presentation/report_wireframes.md) | Design review candidates, 2026-10-26; Project Maintainer owns acceptance | RF/CNN state/persistence mapping, metric dictionary and qualification rules; not implemented behavior |
| [Coding contract](../agent-design-and-project-goals-documentations/coding_conventions_contract.md) and [tool configuration](../pyproject.toml) | Project Maintainer; engineering requirements | Relevant programming practice; not product priorities |
| [Session records](../diary/sessions/) and [artifacts](../diary/artifacts/) | Contributors record actual evidence; Project Maintainer reviews acceptance | Historical checks/native runs with revision and limits; not fresh verification of current source |
| [User stories](../agent-design-and-project-goals-documentations/user-stories/) | Project Maintainer; draft unless explicitly accepted | User needs, journeys and review observations; not another execution queue |
| [Imported research and adoption map](research/README.md) | Dated evidence imported under RESEARCH-INTEGRATE-01, 2026-10-25 | Six preserved packages, provenance and project implications; not runtime support or a second queue |
| Human research notes and part-picker intent | Project Maintainer; local future proposals | Capture ambitions and link existing gates; not approved benchmark work |
| [Human diary](../human_diary_and_self_report.md) | Project Maintainer exclusively; personal reflection | Relevant voluntary context; agents do not rewrite it or turn it into task status |

[README](../README.md) and [command reference](../command_list.md) explain actual use;
they link to requirement owners. The mission specification and
[alignment record](alignment/doc_align_01.md) explain this reconciliation, not a second roadmap.

## Current approved interpretation

The charter owns the approved focus: approachable local use, understandable measurements,
inspectable evidence, and HTML/Markdown/JSON deliverables. First mature the benchmark
against the tested machine and its run/report experience. The
[launcher ADR](decisions/ADR-0001-launch-interface.md) retains Tk plus offline HTML until
an observed need justifies change. Owner-reported success is distinct from full usability,
accessibility and other-platform verification.

Community aggregation and hardware prediction are later products, after adequate useful
benchmark data and a mature UX/report deliverable, with the charter's existing readiness
gates. H1-H5 remain governed by [suite protocols](../src/hardware_benchmark/experiments/suites_design.md)
and the task tree. A directory, draft story or future research note activates no milestone.
Research/part-picker drafts currently live under
`agent-design-and-project-goals-documentations/research-intents-and-goals/` and
`agent-design-and-project-goals-documentations/the-ml-part-picker/`; they were untracked
at this audit and may be absent from a fresh checkout. Missing optional drafts do not
replace or invalidate the tracked charter/protocols. No owner draft is staged by this mission.

M5 keeps its charter meaning: release preparation. The conversational M5A/M5B proposal
does not rename it; any repetition study needs a separately selected task.

## Human input and maintenance

Use the optional [human-input formats](human_inputs.md) inside existing story/research
documents when useful. An accepted requirement belongs in its owning contract and is
linked from one task; keep the original human intent intact. Historical records remain
dated, and live status belongs in the task tree. No alternate product-vision file is needed.

Approved designs remain beside source or in the existing feature-contract locations.
The current ignore rules do not exclude `*design.md`; verify actual tracked availability
when handing off a checkout. Links alone do not guarantee automatic agent context loading.

## Consolidation routing — 2026-10-23

The [dated assessment/review](alignment/consolidation_2026-10-23.md) inventories findings
and proposed follow-ups; it is not another specification or queue. The
[main design](../src/hardware_benchmark/main_design.md#shared-obligations-and-justified-specialization)
owns shared obligations and discovery workflow. Experiments owns minimum execution records;
datasets owns reuse/retention metadata; reports owns common content/comparability;
presentation owns visual structure. Benchmarks owns the workload design record outline.
The task tree owns task packets and selection. Human stories remain source intent.

The [NumPy CNN contract](cnn_experiment_design.md) covers the bounded source experiment;
the [PyTorch CNN contract](cnn_training_foundation_design.md) covers the later CPU runtime,
desktop and packaged-worker path with separate review gaps. Do not merge their claims.
Live status summaries distinguish implemented, verified, accepted/unimplemented and open
questions; dated historical activation notes do not supersede current contracts.
