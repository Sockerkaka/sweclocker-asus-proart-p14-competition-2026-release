# DOC-ALIGN-01 — D1/D2 documentation ownership and architecture-alignment mission

**Status:** D1 reviewed; G1 owner decisions and targeted D2 edits authorized on 2026-10-19.
**Repository:** `sweclocker-asus-proart-p14-competition-2026`  
**Starting reference:** Inspect the actual `main` HEAD and working tree at execution; do not assume the snapshot below is still current.  
**Mission outcome:** Make the intended product, actual implementation, current priorities and AI-agent reading path agree, without changing application behavior.  
**Scope:** Two bounded passes: D1 (reconcile facts and decisions) and D2 (organize documentation authority and navigation).
**Execution record:** [DOC-ALIGN-01 audit](../docs/alignment/doc_align_01.md); the
[task tree](task_tree.md) owns status. The workflow/invocation below is retained as the
mission specification, not a new queue or authorization to rerun it unprompted.

## Why this mission exists

The repository has a working M4B Windows Tk launcher, a separately rendered offline HTML results view, a documented RF benchmark, and a growing suite of long-term research goals. The owner's new `project_design_and_spec_goals.md` and `human_diary_and_self_report.md` add valuable human-origin context. Agent instructions currently point broadly to several lengthy documents. Before adding more code or a new UI stack, make the distinction between **vision**, **approved product requirements**, **architecture decisions**, **execution tasks**, **research ideas**, **human reflections**, and **verified evidence** explicit.

The objective is **less total wasted work**, not minimal document bytes. Preserve scientific, reproducibility, privacy and release constraints that prevent costly errors.

## Authority and protection rules

1. Treat `project_design_and_spec_goals.md` as **human-authored intent**, with proposed requirements and ideas until reconciled/approved. Preserve the author's voice and original meaning; do not silently turn speculative features into mandatory scope.
2. Treat `human_diary_and_self_report.md` as a **human-owned reflection record**. Read only for context relevant to D1/D2; do not rewrite, normalize or invent personal experiences.
3. `competition_rules_and_goals.md` owns the bounded competition release and rule summary (official terms remain external authority); `task_tree.md` owns active tasks/status; `src/hardware_benchmark/main_design.md` owns cross-area architecture and vocabulary; area `*design.md` files own detailed system contracts; `coding_conventions_contract.md` owns programming practices; diaries/evidence own historical verification.
4. Code, tests, packaged artifacts and executed checks determine what is implemented, not what a plan says. A completed agent task is not evidence of a complete human usability review.
5. Preserve existing work, schema/workload 1.0, M3/M4 evidence, competition eligibility/submission obligations, privacy protections, and approved releases. No unrequested publication or API transmission.
6. **No application code, test code, dependencies, generated benchmark artifacts, packaging scripts or GUI implementation changes in this mission.** Do not launch window automation, rebuild installers, install packages, or run native benchmark suites.
7. No global rewrite, mass rename, framework migration, automatic elevation of future ideas to tasks, or new competing roadmap. Do not edit `main` directly unless explicitly instructed; prefer a reviewable documentation-only branch/PR when edits are authorized.

## Working approach: two bounded passes

### Pass D1 — Reconcile present reality and resolve architecture uncertainty

**D1.1 — Source inventory (read only)**

Read only what is relevant: `AGENTS.md`, `.github/copilot-instructions.md`, `task_tree.md` control panel and M4 sections, the charter's product/release sections, `project_design_and_spec_goals.md`, `human_diary_and_self_report.md`, `src/hardware_benchmark/main_design.md`, `src/hardware_benchmark/presentation/presentation_design.md`, `docs/m4a_report_viewer_design.md`, `docs/m4b_desktop_design.md`, recent M4 evidence, and the affected `desktop/`, `presentation/` and `reports/` entry points. Consult extra documents only to resolve a named conflict. Record actual HEAD, branch, status, missing files and precise source paths.

**D1.2 — Create a small alignment matrix**

For each material issue, capture:

| ID | Human intent / source | Existing design decision | Observed implementation / evidence | Gap or uncertainty | Proposed remedy | Requires owner decision? |
|---|---|---|---|---|---|---|
| D1-UX | Browser-first preference from current user discussion | M4B contract: Tk launcher + HTML report | Tk setup controls; offline HTML report | Product preference versus accepted interim architecture | Preserve M4B; record a future-platform ADR | Yes |

Also check current release priority, M4B completion versus deferred manual review, H1–H5 versus competition P0, current root `AGENTS.md` instructions versus tracked files, and potentially conflicting claims in the new human-written goals. Label statements **observed**, **documented decision**, **human proposal**, **assumption**, or **unverified**. Do not call something an inconsistency when it is an explicitly deferred goal.

**D1.3 — Present UX architecture options; do not choose for the user**

Compare at least: (A) retain Tk as a thin launcher with the existing HTML results; (B) migrate later to a browser-first localhost interface with a secured backend; (C) use a minimal launch-only mechanism and static HTML reports. Assess user value, two-UI maintenance, cross-platform implications, local security/lifecycle, test cost, migration cost, and competition schedule. Explicitly note that a static HTML file cannot directly execute Python. Preserve the already accepted M4B code while the decision is pending. Recommend an option, but mark it **proposed** pending human approval.

**D1 deliverable:** a concise audit and proposed ADR in the mission report; no implementation or architectural migration. Include no more than 10 material alignment issues unless there is a specific correctness reason.

### Human gate G1 — Confirm intent before changing authorities

Request approval only for materially consequential issues:

- Is the existing Tk launcher an acceptable competition-stage implementation, a temporary adapter, or an architecture to replace later?
- Which parts of `project_design_and_spec_goals.md` are current product principles, versus research/wishlist aspirations?
- May the agent restructure documentation references and wording while preserving the original history and diary?

A lack of approval does not block writing a factual audit. Mark decisions `proposed` and stop before committing a purportedly approved architecture.

### Pass D2 — Ownership, progressive disclosure and readable task interfaces

**D2.1 — Make an ownership map (one source of truth per concern)**

Produce a one-page `docs/documentation_map.md` or a similarly compact section of an existing document. It should identify for each existing authority: its purpose, human owner, when an agent needs it, what it does not own, and whether it is normative versus historical. Prefer the existing `project_design_and_spec_goals.md` as the long-term product-intent source; **do not create a competing `product_vision.md` merely because it was previously suggested**. The competition charter remains authoritative for P0/release scope.

**D2.2 — Propose smaller, conditional context routes**

Suggest a short `AGENTS.md` reading router rather than unconditional reading of the full charter, task tree, main design and coding contract for every tiny fix. Examples:

- Small localized bug: affected source/test + applicable invariant.
- New or reinterpreted user experience: human goal document + relevant presentation design + accepted ADR.
- Data/workload semantics: main vocabulary + relevant datasets/benchmarks/experiments design.
- Release/submission: competition charter + task tree release gate + evidence.
- Coding style issue: coding contract and tool configuration.

Keep strict core protections (no invented results, silent fallback, weakened validation, unauthorized uploads) concise and always visible. Do not duplicate lengthy area specifications in agent entry files. Keep `.github/copilot-instructions.md` as a thin compatible pointer; pilot path-specific Copilot instructions only if real work demonstrates a need. Retain area `*design.md` documents beside source directories; they are explicit references, not automatic Codex entry points.

**D2.3 — Reconcile duplicates selectively**

Make a targeted move/link proposal for the highest-cost duplicated rules or stale status statements. Preserve H1–H5 scientific detail and historical source records. Do not reduce precision to achieve arbitrary document size limits. Keep task status succinct in the live `task_tree.md` and send closed-task detail to already existing diary/history artifacts; no second queue.

**D2.4 — Define lightweight human-to-agent inputs**

Propose reusable Markdown templates for: (a) a user journey/acceptance scenario, (b) a UI/report field-and-state specification, (c) a product-decision question, and (d) a human review to-do. Prefer one `human_todo_tasks/active.md` containing short checkboxes linked to task IDs, **not** a new competing task-management system. Agent suggestions are draft tasks until the owner approves them. Do not automatically update the personal diary.

**D2.5 — Leave future ideas dormant**

Record ideas that would otherwise be lost (partitioned-vs-monolithic datasets, bottleneck studies, cross-backend benchmarks, website API aggregation) as proposed research/wishlist entries with links to H1–H5 where overlapping. A wishlist entry neither authorizes coding nor changes the competition release. Flag the goal document's approximate `346410 × 346410` example as ~120 billion **array elements**, not necessarily 120 billion model parameters, and as infeasible on typical local RAM at conventional dense dtypes; keep it aspirational unless bounded by an explicit experiment contract. Flag that anonymous community upload and duplicate prevention require a separately reviewed privacy/trust model; a stable machine fingerprint is not automatically anonymous.

**D2 deliverable:** a targeted documentation ownership plan plus reviewable docs-only edits only after G1 approval. Prefer fewer changed files to a sweeping restructure.

## Proposed deliverables and review points

| Artifact | Location | Requirement |
|---|---|---|
| Alignment audit | `docs/alignment/d1_d2_audit.md` or mission response | 5–10 prioritized issues, sources, and impact |
| Documentation ownership map | `docs/documentation_map.md` (if approved) | One-page ownership and conditional reading routes |
| UX architecture decision | `docs/decisions/ADR-0001-launch-interface.md` (if approved) | Options, decision/status, rationale, revisit trigger |
| Updated entry instructions | Existing `AGENTS.md` and `.github/copilot-instructions.md` (if approved) | Short contextual routing; preserved safety invariants |
| Goal alignment proposal | Existing `project_design_and_spec_goals.md` (changes require owner approval) | Separate near-term commitment, future ambition and assumptions without erasing intent |
| Human task suggestions | `human_todo_tasks/active.md` (optional and approved) | User-owned checkboxes tied to task/evidence IDs |
| Handoff | End-of-task summary | Files changed, decisions outstanding, checks run, next step |

## Human owner: highest-impact review inputs

- [ ] Read the proposed one-paragraph product outcome and mark inaccuracies.
- [ ] Decide whether Tk is accepted as a competition launcher and whether browser-first is a future architectural preference.
- [ ] Write one beginner user journey: start → run → understand result, including confusion/error cases.
- [ ] Rank essential result fields for the HTML report and note what should be behind expandable details.
- [ ] Mark future ambitions in the goals file as desired / undecided / out of competition scope.
- [ ] Decide whether proposed documentation authority changes correctly preserve your meaning.

These are suggestions, not automatically assigned work or proof of task completion. The personal diary remains a separate voluntary reflection record.

## Acceptance criteria and stop conditions

The documentation work is accepted only when:

1. A new human or agent can find **product intent**, **competition release scope**, **current task**, **architecture**, **area contracts**, and **verification evidence** from a short map.
2. M4A/M4B accepted implementation, pending manual visual review, and possible future browser-first redesign are distinguished; no unapproved claim that Tk must be removed or retained forever.
3. Each significant requirement has one authority; cross-references replace conflicting duplicates.
4. H1–H5 and the hardware predictor/community API remain preserved as future research goals without being activated.
5. There are no app-code changes, new dependencies, GUI automation, packaging runs or native performance tests; doc-only validation includes path/link review, cross-document status review and `git diff --check` when available.
6. Proposed decisions and actual approvals are labeled distinctly; no human-authored diary entries have been rewritten.
7. The final handoff is compact: changes, affected authority, evidence, unresolved owner decisions, next task. Do not claim measured token savings without real counters.

**Stop after D1's audit if the owner has not approved consequential D2 edits.** If authorized, complete only the agreed documentation changes, not a frontend rewrite or future-feature work.

## Coding-agent invocation (paste into Codex)

> Execute mission `DOC-ALIGN-01` as a **read-only D1 audit first**. Inspect the actual current main branch/working tree and the mission's referenced documents. Produce a short, source-grounded alignment matrix, proposed doc-ownership map and UI architecture decision options. Treat the human-authored goals as intent rather than automatic implementation scope; do not rewrite the personal diary. Do not change application code, dependencies, tests, GUI, packaging, or benchmark evidence. Explicitly identify the few decisions requiring owner approval, and stop before D2 file changes. Do not load unrelated design documents or run GUI/native benchmark suites. After I approve D1, perform only the agreed docs-only D2 edits in a reviewable diff with link/status checks and a concise handoff.
