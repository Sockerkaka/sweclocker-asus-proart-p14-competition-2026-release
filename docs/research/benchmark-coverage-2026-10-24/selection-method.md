# Reducing and validating benchmark coverage

## 1 State the optimization problem

There is no context-free smallest suite. The minimum depends on the mechanism set, required evidence, hardware population, quality claims, cost budget and tolerance for missed failures. Define those before selecting workloads.

Let candidate configuration i have measured marginal cost c_i, including repeat execution and setup that cannot be shared. Let a_ij indicate whether it provides validated evidence for mechanism j at the required level. Let x_i indicate selection. A basic coverage formulation is:

    minimize sum_i c_i x_i
    subject to sum_i a_ij x_i >= k_j for every required mechanism j
    x_i in {0,1}

For crucial mechanisms, k_j can require independent evidence from both an application and a discriminating probe. These are different evidence roles; duplicating one run does not satisfy them. Add explicit family, training, pipeline and platform-support constraints where the scope requires them.

This simple model omits shared setup and interactions. For implementation, use a group cost for downloading/loading one model and incremental costs for its cases. Some mechanisms need a pair of contrasting configurations; represent the pair as a candidate bundle or add dependency constraints. Coverage belongs to the contrast, not either endpoint alone.

If the budget cannot cover the required scope, report the unmet requirements. An optional maximum-coverage formulation can prioritize remaining work, but it must not relabel an incomplete suite as complete. Equal weights are a transparent starting assumption; deployment weights should come from actual use and consequences, not from how many similar workloads happen to be available.

## 2 Build a pilot matrix

Pilot the core and plausible alternatives before reducing them. Include meaningfully different hardware/backend combinations where available: CPU, a discrete GPU, a shared-memory GPU, an NPU inference route, and a larger-memory/server route. These are suggested strata, not a claim that one representative covers every device in its class. Test both controlled-code and best-supported-backend tracks.

The pilot needs at least three kinds of alternatives:

- A close model variant, such as a second dense transformer or CNN, to test whether it adds anything beyond scale.
- A mechanism-sharing alternative, such as sparse matrix multiplication versus graph sampling/aggregation, to test whether the simpler surrogate is adequate.
- An omitted application, such as diffusion, retrieval or audio, to reveal failures the core might miss.

Record unsupported cases rather than forcing all platforms into the smallest shared subset. A support vector is part of the signature. If an accelerator cannot execute graphs or trees, that is a useful coverage distinction; it does not make those workloads irrelevant to the complete computer.

## 3 Construct execution and response signatures

For each candidate, collect a compact signature with these categories:

| Category | Example features | Caution |
|---|---|---|
| Execution structure | Operator families, kernel count, average kernel duration, graph partitions | Fusion changes the meaning of operator counts |
| Compute and memory | Logical work, measured traffic, reuse, peak memory, working-set scale | Estimates and counters must be distinguished |
| Host and pipeline | CPU model work, orchestration, input preparation, transfer and gaps | Overlapping durations are not additive |
| Dynamic behavior | Compile signatures, shape rejection, context growth, routing or degree skew | One fixed shape cannot characterize this category |
| Sensitivity | Response to batch, locality, layout, precision and residency changes | Use matched interventions where possible |
| Reliability and quality | Failures, tolerance failures, quality loss and convergence outcomes | Missing observations are not passing results |
| Sustained behavior | Drift with elapsed time, power mode and pressure | Do not confuse thermal drift with workload growth |

Use robust scaling or physically meaningful normalization before distance-based clustering. Keep categorical support/failure features separate from continuous timing features. Do not let raw model size dominate all other dimensions. PCA can help visualize a signature matrix, but low-variance features can contain rare, important failures; retain mandatory mechanism constraints outside any dimensionality reduction.

A useful response feature is a log latency ratio between an intervention and its baseline on the same platform. It reduces domination by overall platform speed. Collect the same intervention on several platforms to expose interactions. Treat unknown or unsupported pairs as missing with an explicit reason, not as zero response.

## 4 Test redundancy rather than assuming it

Use clustering to suggest candidates for removal, then perform a deletion test. Refit any surrogate or selection model without the candidate and evaluate the resulting suite against held-out configurations. A candidate is redundant only relative to a declared purpose and tolerance.

For an initial pilot, the following are **proposed decision tolerances**, not research-established constants:

| Criterion | Initial rule | Why it is needed |
|---|---|---|
| Mandatory mechanism | No required mechanism loses its evidence role | Prevents a statistically convenient omission |
| Severe failure detection | No known held-out unsupported/OOM/quality-failure class is missed | Average error can hide decisive failures |
| Predictive timing error | Median absolute relative error at most 10%, 90th percentile at most 25% | Makes approximate substitution testable |
| Platform ordering | No confident reversal for differences above a predeclared practical margin | Protects decisions without overinterpreting noise |
| Cost reduction | Positive measured total saving after shared setup and validation | Fewer model names do not guarantee less work |
| Stability | Decision remains acceptable across reasonable coverage weights and held-out platforms | Limits overfitting to one test population |

These tolerances must be tightened or relaxed to match the use case before examining final results. A correlation above 0.95 may nominate a pair for investigation, but is never sufficient evidence for deletion. Ratios and correlations with wide uncertainty do not justify a precise redundancy claim.

Split holdouts by platform/backend and input regime, not just random iterations from the same run. Where possible, leave an entire hardware/backend combination out. Hold out difficult shape neighborhoods, long contexts and skewed inputs separately. Repeatedly checking the same holdout during tuning turns it into development data; keep a final audit set.

## 5 Choose the subset and verify it

For a small candidate pool, enumerate subsets or use an exact integer solver after costs and coverage have been measured. For a larger pool, a greedy gain-per-cost procedure can produce a useful candidate, followed by deletion and swap tests. It is a heuristic unless optimality is actually established under the stated model.

After selection, rerun the chosen subset from a clean harness state. Verify that shared setup, cache reuse or order effects have not changed its cost or behavior. Compare with the full pilot set on the held-out systems. Report the selected set, excluded set, total measured savings, uncovered mechanisms, uncertainty and any prediction model used.

The attached analytical example deliberately uses invented costs and coverage. An exact enumeration checks the minimum under that small constructed model, while a greedy procedure is compared with it. This validates arithmetic and implementation behavior only. It says nothing about whether the proposed five-family core is empirically minimal.

## 6 Keep the sweep count practical

Avoid multiplying every size, precision, backend, input property and power mode into one full factorial. Begin with a common baseline, then use paired contrasts around the mechanism of interest. Expand only where an interaction is plausible or observed.

For a scalar size axis, begin with approximately five geometrically spaced feasible points. Refine a suspected transition with at most four additional points during screening. That is a scheduling proposal; a narrow discontinuity may require a targeted dense sweep later. If the transition cannot be located within the budget, report an interval or “not established,” rather than a point estimate.

Use the previous dataset-property study's matched controls: fixed lookup count when changing locality; matched node/edge counts when changing degree; the same images when changing storage encoding; the same update semantics when comparing accumulation. A broad size sweep and a property-isolation contrast answer different questions.

Separate parameter search from final replication. The pilot can use coarse measurements to locate regimes; published results need independent repetitions at the chosen points and boundaries. Reusing noisy pilot extrema as final results introduces selection bias.

## 7 Budget profiles

These are administrative caps for planning, not predictions of execution time or guarantees of statistical adequacy:

| Profile | Initial cap | Included work | Permitted conclusion |
|---|---|---|---|
| Smoke | 15 minutes of execution per route after artifact preparation | One feasible case per module, correctness and placement sanity checks | Basic execution/support only |
| Diagnostic screening | 90 minutes of execution per route after preparation | Prioritized 17 groups, coarse contrasts and initial repetitions | Provisional mechanism evidence with explicit incomplete cells |
| Qualified comparison | Budget estimated from pilot variance and quality cost | Complete declared cases, final quality gates, replication and sustained checks | Claims supported by the completed scope |
| Specialist/distributed | Separate pack-specific budget | Required additional mechanism and task checks | Only the relevant extended claims |

Track download, setup, conversion, compilation and quality-evaluation costs separately and include them in total project cost. The execution cap cannot hide these expenses. Compilation that consumes the cap leaves a censored case, not a fast warm result with setup discarded.

After the pilot, replace provisional caps with a cost model. If c_i is median setup plus repeat cost and r_i is the required independent repetition count, estimate the selected suite's wall time using shared-setup groups and actual sequential/parallel scheduling. Include tail cost and failure retries where the harness permits them. Do not claim a fixed “one-hour suite” across arbitrary CPUs, laptops, NPUs and servers.

## 8 Quality, statistics and unsupported cases

Task anchors need both numerical validation and the relevant held-out task metric. Synthetic probes need reference correctness; they cannot be given a fabricated task-quality score. Short training traces need gradient and update checks, while time-to-quality belongs to BQ-01. Preserve these result types in the record.

Use process/session-level replication when caches or thermal state correlate iterations. Keep raw request/iteration measurements. Estimate uncertainty for comparisons and avoid precise tail quantiles from insufficient observations. Profile separately from clean timing when instrumentation materially changes the workload.

Maintain distinct statuses: not attempted, unsupported, export failure, compile failure, OOM, runtime failure, correctness failure, task-quality failure, time-budget censored, and measured. A result can be measured without passing the task-quality gate; it must then remain excluded from useful-performance ranking.

Unknown fields remain null. Missing coverage is visible in both the mechanism map and support matrix. Never reward a platform for silently omitting its hardest cases.

## 9 Release gates and maintenance

Before a benchmark implementation is released, require:

1. Exact artifact, source and data pins, with reproducible preparation and appropriate dataset terms.
2. Correctness fixtures, task-quality thresholds and documented synthetic-versus-natural roles.
3. Timing boundaries, actual placement evidence and cache/power policies.
4. Measured pilot cost and variance, plus failure behavior on the intended platforms.
5. A completed deletion/holdout analysis or an explicit statement that the suite remains a candidate.
6. Versioned case manifests, raw results and a changelog for any coverage or scoring change.

Reassess when kernels, compilers, hardware, workloads or deployment priorities change. A new backend can make formerly distinct cases converge, or expose a new failure in a retired case. Keep a small rotating audit set drawn from omitted candidates. Rotate by declared coverage risk rather than choosing only tests expected to pass.

This yields a practical stopping rule: stop adding routine cases when every required mechanism has adequate evidence and new candidates fail to change a decision or expose a new failure on held-out tests. Continue periodic audits so that the stopping rule remains testable.
