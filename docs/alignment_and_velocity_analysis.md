# Documentation alignment and development velocity analysis

Date: 2026-10-18. Scope: revised task tree, charter, coding contract, all package design
documents, agent entry instructions, and current source boundaries. The documentation
now gives an agent a much clearer route to a correct CPU reporting/comparison release.
Actual first-pass coding success and token/time savings remain unmeasured; they must be
evaluated on implementation tasks rather than inferred from document length.

## Alignment with the intended product

The project has two distinct horizons. The competition minimum is a working, reproducible
CPU measurement/reporting tool with evidence. The long-term product runs meaningful ML
workloads on explicitly chosen supported CPU/GPU/NPU targets. The charter permits a
measurement-first release, so delivering the minimum is aligned with the competition
without establishing that ML inference benchmarking is implemented.

The shortest continuation toward the ML goal is one pinned CPU inference workload with
preprocessing, output-quality checks, artifact identity, and startup/warm timing. GPU
feasibility can proceed independently when capacity permits. Requiring GPU/NPU success
before model work would delay the actual ML outcome. Building a UI or upload API first
would improve presentation/distribution without closing that workload gap.

## Before and after assessment

| Dimension | Earlier risk | Revised control | Residual risk |
| --- | --- | --- | --- |
| Next action | First unchecked item could select a submission obligation | Ready queue with dependencies and triggers | Status must be maintained against evidence |
| Work size | Hundreds of procedural checkboxes encouraged fragments or whole-milestone edits | One bounded behavior with tests and stop condition | Agents can still over-refactor unless diff is reviewed |
| R1 correctness | IDs, limits, statistics and cross-field rules left to interpretation | Explicit reader contract and fixture mapping task | Limits/tolerances need fixture and compatibility validation |
| M2 meaning | Shape variation could be rejected as incompatibility | Named varied axis and held-fixed policy | Tiny timings may remain inconclusive |
| Failures | Every case appeared to require a report even before valid execution | Rejected/write-failed/not-run manifest outcomes | Minimal manifest does not guarantee crash recovery |
| Evidence | Checked source claims mixed with native/test completion | Evidence types, revision and command records | Earlier evidence still needs reconciliation |
| Optional work | GPU rejection conflicted with completing all child tests | Success/rejection branch gates; deferred work separate | Capacity estimates remain unconfirmed |
| Context loading | README links and local files assumed available | Short Codex/Copilot entry points and missing-context handling | Ignored documents still need explicit distribution |
| Product focus | Long architecture looked like competition requirements | P0 path plus optional ML/backend continuation | CPU release must not be marketed as ML inference |

These are qualitative judgments about instruction clarity, not measured productivity scores.

## Ownership review across designs

| Authority | Alignment finding |
| --- | --- |
| Charter | Remains sole owner of priorities, official-rule summary, dates and prediction gate |
| Main design | Owns architecture and technical-goal mapping; task queue now owns execution/status |
| Discovery | Actual-host evidence first; inventory does not prove runtime or NPU support |
| Backends | Explicit device selection and completion/placement evidence; AMD feasibility is timeboxed |
| Datasets | Provenance/input identity preserved; no general catalog needed for fixed CPU sizes |
| Benchmarks | Version 1.0 preserved; W1 chooses fixed size cases and separates ML continuation |
| Experiments | W1 is a small sequential path; worker/session framework remains need-driven |
| Reports | R1 policies now resolve implementation choices; legacy CPU comparison treatment explicit |
| Presentation | Optional consumer of validated results, independent of accelerator success |
| Publishing | Deferred consumer; competition submission remains a separate user-controlled action |
| Coding conventions | Detailed type/style policy retained; task/milestone verification distinguished |

The reports and benchmark designs now hold the behavioral contracts rather than a second
parallel execution checklist. The old root reports design remains a redirect. Historical
task content is archived with its status claims preserved, not automatically imported as
current completion. Future area milestones remain planning references, not competing queues.

## Expected effect on coding velocity

The main expected gain is fewer consequential decisions made during code generation:
what constitutes a valid report, which command to implement, how a rejected case is
represented, and what a successful task must demonstrate. Narrow edit areas and explicit
non-goals should reduce unrelated changes. Focused tests provide fast feedback while full
milestone checks protect integration. This is more useful than repeatedly adding style rules.

Task-tree compression reduces default context, but moving detail to linked contracts does
not eliminate its reading cost. Load the active task and relevant contract; do not load
the archived checklist or all optional designs for a reader fix. Keep concise entry files
instead of embedding a whole handbook into every prompt. A fresh assistant still needs
the files; neither ChatGPT conversation memory nor a README link guarantees access.

Remaining costs include M0 evidence reconciliation, R1 fixture coverage, strict nested
validation, and Markdown escaping/compatibility. These are real product costs, not waste
that prompts can remove. Avoid adding a general schema framework, workflow engine, package
migration or database to satisfy a small reader task. Allow routine implementation choices
and explained adjacent fixes without turning every task into repeated approval requests.

## Evaluate the instructions on actual work

For the next three executable tasks record: task ID/revision, tool/model/environment,
first focused-check result, contract-driven rework count, unsupported assumptions,
unrelated edits, clarification requests, elapsed active work, and actual reported token
usage when available. Mark missing token data unknown; do not infer it from billing limits.
Count first-pass success only when the acceptance was not weakened and review finds no
material contract mismatch. Account for task difficulty and environment failures before
comparing tools. Three tasks are a pilot, not a general performance benchmark.

Use failures to improve one specific ambiguous contract or example. Do not add a global
rule after every local mistake. If the same fact is copied into several documents, pick
one owner and link to it. Reassess the need for more documentation after M1's usable demo.

## Remaining decisions and delivery risks

1. Existing native/check evidence needs reconciliation at M0-BASE-01; this review does not
   certify a fresh runtime baseline. That task is the next ready action.
2. The 8 MiB/32-depth reader policy is a bounded starting choice. Boundary fixtures and
   representative old output must validate it; never silently relax policy to pass a test.
3. Float summary checks use a stated tolerance; verify tests at zero, small positive values,
   and mismatch boundaries. Input consistency is not proof of truthful measurements.
4. The comparison pilot may support only an inconclusive size-response statement. Preserve
   that result; improving statistical evidence must be an explicit bounded next task.
5. Local planning documents remain ignored under the user's existing policy. Shared/cloud
   checkouts require an explicit context bundle or a later decision to track sanitized
   authorities. This pass does not silently change the ignore policy or publish documents.
6. Installed instruction discovery differs across tools. Check the actual loaded references
   before relying on automatic loading; the entry files do not guarantee every client reads
   every linked file. Plain chat needs attached/readable context.

## Review scenarios

The revised text has been checked against these scenarios: next-step selects M0-BASE-01;
future submission checks do not block M1; GPU rejection closes only the feasibility branch;
an unavailable Surface stays disclosed; shape variation is permitted; rejected configs
need no fake report; old CPU records are not labeled accelerator-verified; export does not
rerun hardware; deferring P0 cannot complete the release; ML work can start CPU-only.
These are document consistency checks, not results from executing an agent or the benchmark.

## Instruction entry references

The short entry files follow the documented repository mechanisms for
[Codex AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and
[GitHub Copilot repository instructions](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide).
The proposed instruction-quality measurement above is local evaluation policy, not a
claim that either vendor guarantees first-attempt correctness.
