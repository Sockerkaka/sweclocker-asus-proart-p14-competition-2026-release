# Optional report publishing design

Parent: [main design](../main_design.md). Status: deferred/proposed. There is no server,
endpoint, upload code, or authorization to send data as part of local benchmark runs.

## Execution ownership

The [task tree](../../../agent-design-and-project-goals-documentations/task_tree.md) is the single active queue. Milestones below describe
capabilities, not automatically authorized tasks. Read only the selected task's contracts;
retain blocked/deferred distinctions and record native evidence separately from simulation.

## Competition submission is a separate workflow

The [charter](../../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md) does not require a benchmark API
or this uploader for entry. G7 and the milestones below remain deferred until a concrete
consumer/API agreement and task justify them. They are not dependencies of M5-M7.

Competition submission uses the organizers' official flow under participant control;
this client must not assume that flow is an API endpoint or automate submission/voting.
Preparing sanitized evidence and an offline export does not authorize sending it.
The charter owns submission dates, Swedish content, evidence, eligibility checks, and
approval. Recheck official terms before submission; preserve confirmation and the exact
submitted artifact set independently of any future server receipt mechanism.

## Purpose and boundary

Let a user explicitly submit a selected saved report to a configured API later. Own the
client-side export preview, transfer, bounded retry, and receipt. Consume validated report
exports; do not collect new hardware information, execute workloads, or alter the original
local report. The server implementation and public dataset policy are separate work.

## Submission flow

1. Select a completed or clearly labeled partial report and an explicit destination.
2. Prepare an allowlisted export with a schema version and payload digest. Omit raw
   datasets/model files, local paths, usernames, hostnames, serial identifiers, credentials,
   and raw command logs by default. Diagnostics can contain these indirectly; sanitize
   them or replace them with structured reasons. State what hardware metadata remains.
3. Show the actual payload/field summary, destination, and size before the explicit send
   action. An export can be identifying even without a username; do not promise anonymity.
4. Submit with a timeout and size limit. Persist a separate receipt including destination,
   submission ID, payload digest, timestamp, and accepted/rejected/unknown delivery state.

Routine benchmarking, report viewing, UI refresh, and application startup never upload.
Use configured credentials outside report files; never log secrets. Remote endpoints use
TLS, with local development exceptions explicitly configured. No invented default server.

## Reliability and API agreement

Before implementing a client, agree on endpoint/authentication, accepted report versions,
size limits, response/error schema, idempotency behavior, retention/deletion policy, and
handling of partial reports. A payload digest is useful for deduplication but is not
authentication. Use a stable idempotency key for retries of the same destination/payload.

Retry only bounded transient failures of that explicit submission. A timeout after sending
has unknown delivery status; query/retry using the same key rather than create a duplicate.
Validation/authentication errors need actionable messages, not endless retry. Sending a
redacted variant creates a different payload identity. Upload failure never loses local
results or changes the benchmark outcome. Server receipt does not certify measurement truth.

## Milestones and acceptance

- P1 / G7: Approved API contract and offline export/preview. Fixture tests prove disallowed
  fields and path/log leaks are excluded and the original report is unchanged.
- P2 / after P1: Optional client and receipt storage against a local mock endpoint.
  Test duplicate clicks/retries, unknown delivery, rejection, authentication failure,
  oversized payload, and offline operation. No external network in default tests.
- P3 / after explicit deployment task: Connect a real endpoint and optional UI button,
  verifying consent, destination, idempotency, and server compatibility end to end.

All are proposed. Background synchronization and automatic fleet telemetry are out of scope.

## Future suite export fidelity

Follow [suite evidence rules](../reports/reports_design.md#dataset-suite-evidence-and-interpretation)
and the [canonical vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract).
A sanitized benchmark participant label is not the human entrant or a guaranteed anonymous
device identity. Keep recipe/policy identities, timing scope, coverage failures and requested
versus effective constraints sufficient to interpret the selected export. If redaction
removes comparison-critical evidence, disclose that limitation rather than inventing values.
Retain partial/censored status; sharing must not turn an incomplete suite into a successful
one. New suite designs do not activate publishing, public rankings or automatic collection.
