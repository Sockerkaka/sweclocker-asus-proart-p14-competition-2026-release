# US5: Understand and organize benchmark results using hardware context

Status: Draft story group
Scope: Proposed capabilities; individual release priorities remain undecided

## Purpose and relationships

Hardware information helps users interpret results, organize evidence, and prepare
future analyses. These are related stories with different outcomes, not alternative
versions of one story. Each can be refined, prioritized, and accepted separately.

| Story | Outcome                                                 | Relationship                                                                 |
| ----- | ------------------------------------------------------- | ---------------------------------------------------------------------------- |
| US5a  | Understand the hardware context of a result             | Establishes the interpretation needed by the other analysis stories          |
| US5b  | Categorize and prepare benchmark records                | Supplies traceable groupings for US5c and US5d                               |
| US5c  | Summarize comparable results by product                 | Uses US5b groupings plus explicit comparison and weighting rules             |
| US5d  | Prepare hardware features for ML analysis               | Uses selected metadata and measured outcomes; does not require US5c averages |
| US5e  | Control disclosure of hardware and personal information | Applies across the group, especially exports and any future sharing          |

Discovery provides inventory and provenance. Reporting and analysis own filtering,
comparisons, and aggregation; discovery itself does not calculate performance scores.
A detected device is not proof that the benchmark used it or can execute work on it.

These drafts do not activate a public dataset, upload service, or hardware predictor.
Implementation tasks and detailed contracts remain in the existing project documents.

## US5a: Understand the hardware context of my result

### User story

As a benchmark user,
I want to see the relevant hardware and execution information alongside my results,
so that I can understand what was tested and identify differences worth investigating.

### User context

I may recognize a CPU or GPU product name without knowing which device performed
the measured work. I need explanations that separate observed facts from possible
reasons for a performance difference.

### Acceptance criteria

1. **Relevant context**
   The report presents available CPU, GPU, system-memory, and software context
   with understandable labels and units, linked to the saved run's snapshot.
2. **Inventory versus execution**
   Detected devices are distinguished from the requested and verified execution
   target. Unknown placement and unsupported discovery are explicitly labeled.
3. **Honest gaps**
   Missing fields and failed discovery categories remain visible. An unavailable
   collector does not imply that the computer lacks the corresponding hardware.
4. **Supported interpretation**
   Comparisons identify relevant configuration differences without claiming that
   a component caused a timing change solely because its name differs.

### Possible interface choices

- A hardware summary beside the benchmark result.
- Expandable explanations of device roles and unknown fields.
- A side-by-side view of hardware and software differences.

### Outside this story

- Automatic bottleneck diagnosis or a universal hardware rating.
- Assuming all detected devices were benchmarked.

## US5b: Categorize benchmark records without losing their provenance

### User story

As a data engineer,
I want to filter, sort, and categorize benchmark records using hardware metadata,
so that I can prepare consistent datasets while retaining the original evidence.

### User context

Different collectors may describe the same product differently, and some records
may have missing or ambiguous information. Cleaning should make these differences
manageable without silently changing what was observed.

### Acceptance criteria

1. **Useful selection**
   I can filter and sort by available fields such as manufacturer, product model,
   memory capacity, or driver version, including an explicit unknown category.
2. **Traceable normalization**
   Normalized categories retain the original reported values and identify the
   mapping rules used. Ambiguous names are not silently merged into one product.
3. **Appropriate identity**
   Product categories, individual machines, and snapshot-local device IDs are
   distinguished. Snapshot-local IDs are not used as cross-machine identities.
4. **Reviewable preparation**
   Filtering, exclusions, and suspected duplicates are reported with reasons.
   Derived exports preserve links to source records without changing originals;
   repeated trials are not treated as duplicates merely because hardware matches.

### Possible interface choices

- A filterable table with original and normalized values.
- A preview of category mappings, unknowns, and excluded records.
- A saved, versioned preparation recipe for repeatable exports.

### Outside this story

- Guessing missing hardware specifications from performance results.
- Destructive cleaning of original reports or an exhaustive product catalog.

## US5c: Summarize comparable results for a hardware product

### User story

As a developer building a benchmark comparison view,
I want to summarize comparable measurements for a clearly identified product,
so that users can inspect the observed performance range for a particular workload.

### User context

Several machines can contain the same product while differing in cooling, memory,
power settings, and software. A product summary needs to make its evidence and
limitations visible rather than turning a collection of timings into a universal score.

### Acceptance criteria

1. **Explicit groups**
   The summary identifies the product and applies a documented comparability
   policy covering workload, inputs, metric, timing boundaries, and relevant
   execution settings. Matching product names alone are insufficient.
2. **Visible evidence and weighting**
   Averages identify the aggregation method and unit of observation. The summary
   reports trials and distinct systems where those counts can be established;
   unknown system identity is disclosed. Extra trials from one machine do not
   silently give it extra weight in a claimed cross-machine average.
3. **Variation and coverage**
   The summary shows sample counts and an appropriate measure of spread, not
   only a mean. Failures, exclusions, and incomplete results remain accounted for.
4. **Bounded claims**
   Users can inspect contributing records and relevant system differences.
   Sparse or unverified coverage is labeled, and the result is described as an
   observed workload-specific summary rather than guaranteed product performance.

### Possible interface choices

- Product comparison tables with counts and distribution plots.
- Expandable grouping rules and contributing records.
- Separate views for incompatible workload or runtime configurations.

### Outside this story

- Public rankings, hosting, or collection from other users.
- Guaranteed representativeness of all devices sold under a product name.

## US5d: Prepare hardware information for ML analysis

### User story

As an ML engineer,
I want to select hardware and software attributes alongside measured outcomes,
so that I can prepare a traceable dataset for investigating performance prediction.

### User context

For performance prediction, manufacturer, product model, and optional driver
version are usually input features; measured performance is the prediction target.
If the objective is instead to predict a hardware category, that category becomes
the label and requires a separately stated learning objective.

I want useful levels of detail without requiring every device's exact SKU.
However, simplifying categories must not silently merge materially different products.

### Acceptance criteria

1. **An explicit learning objective**
   The preparation recipe identifies the intended prediction target and separates
   it from input features and metadata used only for grouping or provenance.
2. **Selectable detail**
   I can select supported attributes and category granularity, including optional
   software fields. Original values and mapping rules remain traceable, and
   missing information is handled explicitly rather than invented.
3. **Traceable observations**
   Each exported observation identifies its source measurement, workload,
   configuration, units, and validity status. Failed or incomplete measurements
   are not silently converted into successful numeric targets.
4. **Preparation for independent evaluation**
   The export retains permitted grouping information needed to keep related
   trials together when splitting data. Uncertain machine identity is disclosed.
   Feature choices are reviewed for information unavailable at prediction time;
   preparation alone does not establish predictive accuracy.

### Possible interface choices

- A feature-selection table with field meanings and missing-value counts.
- A preview of the target, grouping fields, and dataset coverage.
- A versioned export recipe referencing the original measurements.

### Outside this story

- Training or deploying a hardware predictor without the separate readiness gate.
- Collecting exact device identifiers solely to create more features.
- Treating many trials on one computer as broad hardware diversity.

## US5e: Control what information leaves my computer

### User story

As a benchmark user,
I want to understand what discovery records and control what is exported or shared,
so that I can use the tool without unexpectedly disclosing personal information.

### User context

Hardware metadata can be useful for comparisons, but reports or diagnostics may
also contain identifying details. I need to distinguish private local evidence
from a copy prepared for sharing.

### Acceptance criteria

1. **Local operation**
   Discovery, benchmarking, and report viewing do not automatically transmit
   results. The application explains what information it records locally.
2. **Minimized sharing copies**
   Exports intended for sharing use an explicit field allowlist and omit usernames,
   hostnames, serial identifiers, local paths, credentials, and raw command logs
   by default. Diagnostic messages are sanitized as well as structured fields.
3. **Review and choice**
   I can inspect the actual sharing payload and the hardware metadata it retains.
   Any future send action identifies the destination and requires an explicit
   user action; creating a local export does not itself send anything.
4. **Honest privacy and analysis limits**
   The tool does not promise anonymity merely because names were removed.
   Redaction leaves the private original unchanged and discloses when removing
   metadata limits comparability, grouping, or reproducibility.

### Possible interface choices

- A plain-language explanation of local data collection.
- A preview of included and omitted export fields.
- Separate actions for saving a sharing copy and any future submission.

### Outside this story

- Automatic uploads, background synchronization, or hidden machine tracking.
- A guarantee that any hardware description is completely anonymous.
- Building a remote service or defining its retention policy.

## Related contracts

- [Discovery design](../../src/hardware_benchmark/discovery/discovery_design.md)
- [Main design and vocabulary](../../src/hardware_benchmark/main_design.md)
- [Reporting design](../../src/hardware_benchmark/reports/reports_design.md)
- [Optional publishing design](../../src/hardware_benchmark/publishing/publishing_design.md)
- [Project charter and prediction gates](../competition_rules_and_goals.md)

Interface choices above are options; acceptance criteria define the proposed outcomes.
Split individual stories into separate files if they become difficult to maintain here.
