# Testing tracks and attribution experiments

## Common admission contract

Before timing, freeze the model checkpoint and tokenizer where relevant, the dataset split and input schedule, preprocessing, output requirements, correctness tolerance and task-quality threshold. Record the earlier quality study's preservation class where applicable: bitwise, numerical, distributional, empirical noninferiority, or time to quality. Decide the noninferiority margin before examining candidate results.

Use a held-out evaluation set for the final quality gate. Tuning may use a separate calibration/development set. Record calibration and tuning costs and every rejected candidate. For stochastic tasks, use paired inputs and multiple seeds or task-level repetitions; do not rely on identical seeds producing identical sequences across backends.

For timed runs, save the exact artifact, configuration and input hashes. A measurement record without its timing boundary, quality outcome, device placement and cache policy is incomplete.

## Track A Controlled code

The purpose is to compare implementations under a common contract with as few discretionary changes as possible. This still measures each platform's implementation of that contract.

| Contract field | Track A rule |
|---|---|
| Model and data | Same checkpoint, tokenizer, inputs, preprocessing and evaluation set |
| Semantic work | Same logical operations, state semantics, batch and shape schedule |
| Numerical policy | Same permitted storage and arithmetic contract; unsupported precision creates a separate stratum |
| Frontend | Same source when supported; otherwise a common exported graph with conversion equivalence checks |
| Compilation | Fixed policy; report eager and compiled as separate lanes rather than silently mixing |
| Optimizations | Same declared class allowed; record actual fusions, kernels and layout conversions |
| Placement | Explicit target; strict and intentional-hybrid results separated |
| Memory boundary | Resident, request and application timings separated |
| Resources | Declared CPU resources, power mode and concurrency; common fitting-size subset plus capacity tests |
| Failure | Preserve unsupported/OOM/quality-failed cells; never substitute a smaller model under the same label |

Run three levels. A1 measures isolated primitives or blocks; A2 measures the complete model graph; A3 measures the complete application using the same boundary definition. The difference between levels helps locate overhead but is not generally additive because overlap and fusion differ.

Choose common routes pairwise or by meaningful platform groups. Forcing every device into the smallest global intersection can produce an unrepresentative suite. Publish each intersection explicitly and retain a broader coverage table.

Strict placement does not prohibit ordinary host submission or preprocessing. It prohibits undeclared CPU execution of model regions that the test contract assigns to the accelerator. A CPU baseline naturally assigns model work to CPU.

## Track B Best supported backend

The purpose is to estimate useful performance available through a realistic supported route, with equal opportunity to tune. “Best” means best found under the published search budget, not a proof of global optimality.

| Contract field | Track B rule |
|---|---|
| Task and quality | Fixed task and quality gate; every candidate must pass before ranking |
| B0 lane | Same checkpoint and numerical contract; backend-specific implementation and layout allowed |
| B1 lane | Quality-qualified quantization or approximation allowed; label transformed artifacts and quality effects |
| Model substitution | Different model sizes or architectures require an additional task-equivalent comparison, not a hidden replacement |
| Search budget | Same declared engineer time or automated trials and compute budget; record exceptions |
| Candidate selection | Select on development workload, freeze configuration, then evaluate held-out inputs |
| Objective | Predeclare latency, SLO-constrained throughput, energy, memory feasibility or cost |
| System execution | Hybrid placement allowed when disclosed; include all consumed resources |
| Lifecycle | Include conversion/calibration/compile costs and cold, warm and sustained results |
| Reproducibility | Preserve chosen versions, artifacts, flags, cache policy and complete tuning log |

A practical initial budget is a fixed number of candidate configurations per route and a fixed wall-clock tuning limit, both published before testing. The actual numbers should match available hardware and project time. If one route needs substantially more setup engineering, record that burden as an outcome rather than silently extending its budget.

For service tests, fix the arrival process and request mix. Measure offered load, completed useful requests, queue latency, retries, timeouts and quality-qualified throughput. Batch size may be tuned in Track B, but the latency objective remains fixed. For single-user devices, include interactive latency and sustained behavior rather than only maximum batch throughput.

## Experimental index

All experiments below are proposed protocols. They are not measured results. Source references motivate the mechanism or controls; they do not validate the proposed experiment's outcome.

| ID | Experiment | Tracks | Intervention | Primary observable | Sources |
|---|---|---|---|---|---|
| CX-01 | Capability and placement audit | A,B | Run operator fixtures and complete graph; compare strict and permissive placement | Compilation status, output validity, CPU regions, boundary tensors | S05,S08,S09,S12,S34 |
| CX-02 | Hardware by stack bridge | A,B0 | Two hardware systems crossed with two supported stacks | Four latency cells, within-device stack effects and interaction | S01 |
| CX-03 | Primitive to graph gap | A | Compare isolated kernels, block and full graph at identical shapes | Kernel path, dispatch gaps, fusion and materialization | S01,S04,S14 |
| CX-04 | Compilation lifecycle | A,B | Clear/preserve caches; restart process; vary first-seen shapes | Conversion, compile, first-result and warm costs; break-even volume | S07,S15,S16,S17 |
| CX-05 | Shape and layout dispatch | A,B | Sweep alignment, strides, resolution and length around boundaries | Kernel changes, padding, reorders, recompilation and rejection | S13,S14,S28 |
| CX-06 | Precision implementation audit | A,B1 | Fix semantic task; vary numerical policy explicitly | Effective arithmetic, quality, unpack costs and throughput | S07,S11,S22,S24 |
| CX-07 | Transfer and residency | A,B | Host I/O versus device-bound I/O; shared-memory pressure sweep | Request versus resident time, bytes moved, peak residency | S18,S19 |
| CX-08 | Fallback sensitivity | A,B | Replace or force one model region; compare fixed target and fallback | Critical-path CPU work, transfer amplification, retry behavior | S05,S08,S10,S12 |
| CX-09 | Native and emulated process | A,B | Native Arm64 versus supported translated path on same system | Process ABI, dependency path, host overhead and end-to-end latency | S26,S27 |
| CX-10 | CPU resource interference | A,B | Sweep threads/affinity; introduce declared CPU background load | Accelerator feed gaps, CPU model time, tail latency and energy | S14,S20 |
| CX-11 | Stateful decoder boundary | A,B | Same context/decode schedule; change state representation and offload | Prefill, first token, inter-token latency, state movement | S02,S29,S30 |
| CX-12 | Sustained power and thermal behavior | A,B | Short burst versus stable long run; AC/battery and power modes separated | Throughput trajectory, power, temperature, throttling and quality | S03,S25 |
| CX-13 | Coverage and failure accounting | A,B | Run complete predeclared workload grid including boundary cases | Supported intersection, failure classes and selection bias | S04,S05,S31,S32 |
| CX-14 | Concurrency and service objective | B | Sweep arrival rate, batches, streams and supported session count | Useful throughput at latency target; queues and retry rate | S10,S20,S33 |
| CX-15 | Training and distributed extension | A,B | Probe forward/backward/update separately; scale replicas or shards | Time to quality, unsupported stages, communication and memory | S22,S23,S28 |
| CX-16 | Stack upgrade regression | A,B | Pin old and new full environments on same hardware | Quality/placement/latency changes and artifact portability | S13,S17,S23,S32 |

## Execution details for the experiments

**CX-01:** Build fixtures around likely support boundaries rather than only large matrix multiplies. Include one operation known to be unsupported in the specific tested configuration as a sentinel, after verifying that limitation. A successful strict run and a permissive run with identical output are different placement outcomes. Save raw reports; normalize them only after preserving vendor-specific detail.

**CX-02:** Prefer bridge systems where both stacks are mature enough to satisfy the same contract. Randomize run order within comparable thermal/cache blocks, repeat each cell, and estimate intervals for ratios and interactions. If only three cells are executable, report three cells; do not fit a saturated interaction and pretend the fourth is known.

**CX-03:** Use the same tensor values, dtype and shapes at all levels. Prevent dead-code elimination by validating and consuming outputs. An isolated microkernel can enjoy cache reuse absent in the graph, so test both controlled cache residency and representative streaming. Treat graph fusion as an explicit difference.

**CX-04:** Define cache-reset scope precisely and avoid deleting unrelated caches. Use a run-owned cache directory where the runtime supports it. Record whether compilation is offline, first invocation, per shape, or background. Count requests served by temporary devices during compilation separately. Calculate break-even volume from total costs only when the steady-state model fits the observed workload.

**CX-05:** Use paired shape neighborhoods around tile and compiler boundaries, not just powers of two. Hold logical content properties constant where possible. Record logical and padded dimensions, storage layout and physical bytes. If padding changes the actual model input semantics, it requires a separate quality check rather than being treated as free execution padding.

**CX-06:** Compare the same representation first. Then admit backend-specific representations in B1. Record calibration data, per-channel/group settings and accumulator policy. Inspect kernel or compiler evidence of actual arithmetic. A precision advertised by the device is not sufficient evidence that the selected kernel uses it.

**CX-07:** Measure resident and request boundaries on every platform, even where explicit copies appear absent. Add CPU memory pressure on shared-memory systems as a separately labeled contention test. For discrete GPUs, track pinned/pageable host buffers and overlap. Do not sum overlapping copy and compute durations into a fake end-to-end latency.

**CX-08:** Choose a graph region whose placement can be changed without altering semantics. Compare placement reports before timing and quality afterward. Estimate sensitivity using controlled region size and tensor-boundary size. If a graph rewrite changes fusion elsewhere, attribute the result to the complete rewrite unless further ablations isolate it.

**CX-09:** Ensure both native and translated runs use the same workload and disclose dependency differences. Translation may affect host libraries while GPU execution remains native device code. Report host submission and device durations separately. If a native dependency is unavailable, that is a deployment capability result, not an invitation to compare a different workload.

**CX-10:** Fix the background process and its CPU/memory demand. Repeat the baseline after each interference block to detect drift. Thread count and affinity can change both performance and power. Separate host orchestration starvation from actual CPU fallback with placement evidence.

**CX-11:** Fix prompt token IDs, output budget, batch, context depth and stopping policy in the controlled lane. Record state allocation, cache dtype and offloaded layers. Measure tokenization and sampling in the application lane even when the engine's microbenchmark excludes them. Evaluate quality on natural stopping behavior separately if the timing test forces output length.

**CX-12:** Plot latency or throughput against elapsed time, not only one aggregate. Define a stability criterion and maximum run length beforehand; report failure to stabilize. Keep AC and battery results separate. Use the same energy boundary across devices and annotate missing sensors rather than substituting incomparable power counters.

**CX-13:** Include small and large workloads, supported and difficult shape regimes, and non-dense operations. Publish every failure category and coverage denominator. A common-subset score must identify its exact members. Also publish full-suite feasibility so users can see what the common subset hides.

**CX-14:** Match the offered workload, not merely the number of worker threads. Test only concurrency patterns supported by the runtime. A session restriction does not imply a device-wide restriction. Preserve request IDs through queueing, execution and retry so useful completions and tail latency remain attributable.

**CX-15:** Keep training distinct from inference. Compare effective global batch and optimization schedule, then use time to a fixed validation-quality threshold. Short step-time tests diagnose execution but cannot establish training efficiency when convergence changes. Distributed tests require topology, collective algorithms, sharding and host resources in the record.

**CX-16:** Freeze model and input artifacts. Rebuild compiled artifacts when required and include that cost. Compare placement and quality before interpreting speed. A regression can be a changed default, lost specialized kernel, new fallback, cache invalidation or altered precision; investigate those mechanisms in that order before assigning it to hardware.

## Statistics and reproducibility

Use independent process runs or sessions as the main replication unit when within-process iterations share caches and thermal state. Retain individual iteration/request data. Use paired workloads and blocked run order to reduce drift. Report medians and tail quantiles with uncertainty appropriate to the sample size; do not publish a precise p99 from a tiny sample.

Measure clean timing separately from heavily profiled diagnostics. ONNX Runtime's profiling facility supplies execution traces, but enabling it changes the measurement configuration. Link each diagnostic trace to a matching unprofiled configuration. [ORT profiling](https://onnxruntime.ai/docs/performance/tune-performance/profiling-tools.html)

Predeclare outlier handling. Preserve failures and interruptions in raw records. Report confidence intervals and practical effect sizes instead of equating a small statistically detectable difference with a meaningful improvement. For quality gates, use the prior study's noninferiority procedure rather than “no statistically significant difference” as evidence of equivalence.

Store a run manifest, software lock or image digest, artifact hashes, normalized record, raw traces, quality outputs, environment notes and tuning history. The provided blank record intentionally leaves all observations null. Fill it only from actual probes or measurements.
