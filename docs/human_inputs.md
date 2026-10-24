# Lightweight human inputs

These optional formats help Project Maintainer communicate needs and observations. Use them within
the existing [user stories](../agent-design-and-project-goals-documentations/user-stories/)
or local research notes under `agent-design-and-project-goals-documentations/research-intents-and-goals/`.
Incomplete drafts are welcome. Do not replace the human's prose merely to impose a format.
The [task tree](../agent-design-and-project-goals-documentations/task_tree.md) remains
the only execution queue; the [documentation map](documentation_map.md) identifies owners.

## Journey and acceptance scenario

```markdown
ID / status: US-... / draft
As a ..., I want ..., so that ...
Starting conditions: installation, available data, device/environment.
Journey: start -> action -> visible result.
Acceptance: Given ..., when ..., then I can observe ...
Failure/cancel case: what should remain visible and recoverable?
Source/owner: ...
Accepted contract / task: not yet accepted, or links after approval.
```

## UI or report fields and states

```markdown
ID / status / linked story: ... / draft / ...
Field or control | User purpose | Evidence source / unit | Missing/error state
...
Default view: ...
Expandable technical details: ...
Running / success / partial / cancelled / failed behavior: ...
What must the user avoid concluding from this view? ...
Accepted contract / task: not yet accepted, or links after approval.
```

## Product-decision question

```markdown
ID / status / owner: ... / proposed / Project Maintainer
Observed need and its source: ...
Question: ...
Options and practical tradeoffs: ...
Recommendation (proposed): ...
Decision / date / affected contract: pending.
Revisit trigger: ...
```

## Human review observation or to-do

```markdown
Linked story / task / build or report: ...
Review state: suggested / performed (choose honestly).
- [ ] Suggested check: ...  (leave unchecked until actually performed)
Expected: ...
Observed: ...  (omit until observed)
Why it matters / severity: ...
Environment and evidence reference: ...
Unverified questions / proposed improvement: ...
```

Suggestions are not assignments or completed reviews. An optional future human checklist
should link these IDs rather than create a second task system. Do not automatically write
personal reflections into [the human diary](../human_diary_and_self_report.md).

For a research idea, capture the question, varied/fixed axes and unknowns, then link the
existing [suite protocols](../src/hardware_benchmark/experiments/suites_design.md) and
activation gate. Size/capacity maps to H1, same-job concurrency to H2, shape to H3, sparsity
to H4, types/precision to H5. Partitioned versus monolithic data is a separate question
from equal-job concurrency; define its workload and equality assumptions before a study.
Backend/bottleneck studies and API aggregation remain proposals until separately selected.

## Implementation discovery record

Use in an existing workload design or dated evidence record; this is not another queue.

```markdown
Observation and evidence: ...
Classification: workload-local / candidate shared / evidenced shared / research question
Existing facility and semantic mismatch: ...
Affected contract owner: ...
Proposed disposition and tradeoff: ...
Decision/status: unresolved, or accepted decision with date/link
Implementation task and verification: pending, or links
```

Link a story's acceptance criterion to the owning contract and selected task, then to
actual evidence. A story being accepted does not establish implementation or verification.
Keep original human drafts intact. Suggested next artifacts and their intended locations
are in [the consolidation review](alignment/consolidation_2026-10-23.md#next-design-artifacts).
