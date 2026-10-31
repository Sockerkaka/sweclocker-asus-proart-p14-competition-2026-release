# Backend and execution-target design

Parent: [main design](../main_design.md). General adapters remain proposed. Current
workloads execute through NumPy, sklearn and optional PyTorch CPU; no general accelerator
probe/adapter exists. Recorded native evidence is development-host specific.

## Execution ownership

The [task tree](../../../agent-design-and-project-goals-documentations/task_tree.md) is the single active queue. Milestones below describe
capabilities, not automatically authorized tasks. Read only the selected task's contracts;
retain blocked/deferred distinctions and record native evidence separately from simulation.

## Competition gate: feasible hardware before adapter breadth

The [charter](../../../agent-design-and-project-goals-documentations/competition_rules_and_goals.md) makes GPU work M3/P1 and NPU work
conditional on actual access. Start from the reported Radeon RX 6900 XT desktop and the
as-yet-uninventoried Surface, not a CUDA-only example or an assumed NPU. Verify current
OS/architecture/Python/driver/runtime compatibility on the actual host before choosing
an adapter; candidate libraries above are not support guarantees or installation approval.

Timebox the feasibility spike after one or two focused sessions without a working probe.
Retain commands, versions, native evidence, and rejection reasons. A documented deferral
with a usable CPU path is an acceptable M3 outcome; B1 itself is complete only with the
native acceptance evidence below. Do not require two new runtime libraries: one verified
runtime may serve both computation and inference if suitable. B2 may begin on CPU without
GPU success. B3 remains deferred without hardware access and never blocks submission.

## Responsibility

Translate a declared workload into runtime operations on an explicit target. Own runtime
availability checks, device enumeration, capabilities, preparation, invocation,
completion/synchronization, placement evidence, and resource cleanup. Do not choose
the fastest target, schedule a suite, serialize a complete report, or download assets.

## Target and capability contracts

Identify a target by runtime/provider plus runtime-specific device identifier, device
type, runtime version, and optional inventory device references. Runtime index zero is
not necessarily discovery's `gpu_0`; map using actual identifiers and retain unknown or
ambiguous linkage. One physical GPU exposed through two runtimes is two execution paths,
not two physical GPUs. A CPU target initially means the runtime's CPU resource pool;
per-socket/core affinity requires a separately implemented policy.

Probe in stages: installed/importable runtime, visible target, supported case, successful
preparation, verified execution. Availability alone does not prove operator, dtype,
shape, model, or memory support. Capabilities describe a specific workload signature and
artifact under a runtime version, with reasons for rejection and unknown evidence.
Probe failures must not prevent a CPU-only listing or unrelated target from working.

The eventual minimal adapter contract covers enumerate/probe, prepare, execute, wait
for completion, validate/expose output, collect placement evidence, and release resources.
Method names are not frozen before two implementations exist. Keep raw vendor objects
inside workers/adapters and expose typed neutral metadata to other layers.

## Placement and fallback

Strict target mode is the comparison default: no silent runtime fallback. Verify compute
placement with supported runtime evidence. Normal host orchestration does not itself
mean a model ran partly on CPU; distinguish it from CPU execution of model operators.
Record compute placement as verified target, mixed, or unknown, plus evidence and method.
If exclusive execution cannot be established, retain diagnostics but exclude the result
from strict device comparisons. Never fabricate a device assertion from the requested name.

An explicitly requested mixed/automatic experiment may run and record partitions and
fallback reasons. Keep it in a distinct comparison group. Disabling session retry fallback
does not by itself establish that no graph operators were assigned to another provider.

## Runtime selection strategy

NumPy remains the baseline. Evaluate one optional tensor runtime for the first GPU slice
and one inference runtime for model portability. PyTorch and ONNX Runtime are candidates,
not mandatory dependencies. For NPU work, select a vendor/runtime path only after checking
the hardware available for native testing, OS/Python/driver support, model restrictions,
placement observability, and installation cost. OpenVINO's Intel NPU plugin is one vendor
path; it is not a universal NPU solution. Other vendor SDKs require their own evaluation.

Maintain a tested matrix of OS, architecture, Python, runtime/build, driver, target,
workload version, restrictions, evidence, and validation date as adapters land. Separate
unit-simulated, native-tested, experimental, and unsupported states. Missing optional
dependencies should yield actionable unavailable outcomes, not imports that break the CLI.

## Timing and failures

Separate loading, compilation, transfer, execution, and readback. A measured host latency
must wait for completion; enqueue time alone is not execution latency. Device events can
be a separate metric with clock/method recorded. Do not sum overlapping phases and call
the result wall time. Quantized/optimized model variants disclose conversion and actual
precision. Release resources even after errors. A future parent supervisor owns enforced
hard deadlines and termination; a Python exception handler cannot reliably interrupt a
hung native runtime. Current paths do not yet guarantee enforced deadlines.

## Milestones and acceptance

- B1 / G3: NumPy path plus one optional accelerator adapter. Fake-adapter tests verify
  explicit selection, completion ordering, missing runtime, and cleanup; a native run
  verifies placement and correctness against a CPU reference.
- B2 / G4: One inference runtime, pinned model, supported shapes, cold/warm metrics,
  and observable fallback policy. Incorrect outputs never become successful samples.
- B3 / G5: One NPU implementation on actual available hardware, with rejected shapes,
  unavailable device, mixed execution, and compilation failure represented honestly.

All are proposed. Do not build a dynamic third-party plugin system before these slices.

## Primary references checked 2026-10-18

- [ONNX Runtime architecture](https://onnxruntime.ai/docs/reference/high-level-design.html):
  provider-based graph partitioning and fallback motivate placement evidence.
- [ONNX Runtime Python API](https://onnxruntime.ai/docs/api/python/api_summary.html):
  provider/session configuration must be checked for the installed version.
- [PyTorch benchmark utilities](https://docs.pytorch.org/docs/stable/benchmark_utils.html):
  accelerator completion and timing overhead require deliberate measurement policy.
- [OpenVINO Intel NPU plugin](https://github.com/openvinotoolkit/openvino/blob/master/src/plugins/intel_npu/README.md):
  a concrete vendor-specific NPU path, not a cross-vendor support guarantee.

## Challenge enforcement and lifecycle evidence

Use [main vocabulary](../main_design.md#experiment-vocabulary-and-ownership-contract) and
[suite protocols](../experiments/suites_design.md). A participant combines hardware and its
software execution path; discovery labels are not runnable participant definitions. Report
requested versus effective thread settings for each supported pool, affinity, precision,
target placement, and concurrency restrictions. Unsupported/unknown controls remain visible.
"Acceleration on/off" resolves to explicit execution paths, not a universal boolean promise.

Expose supported lifecycle operations with synchronization and stage evidence. Sparse
format/operator support, dtype conversion, densification, host copies and fallback must be
observable or reported unknown. An explicit conversion workload may be valid; it must not
be labeled sparse device compute without evidence. Feature/shape changes can select different
kernels, so shape effects need not be monotonic. Keep actual precision separate from requests.

Training support needs its own backward/update/optimizer capability evidence; inference
support alone does not imply training support. Resource release does not guarantee immediate
OS-visible memory reclamation; record allocator policy and what can be verified. Backend
cleanup applies to success, cancellation and failure; the supervisor owns hard termination.
No H1-H5 design text establishes native support or authorizes installing another runtime.

## Configurable RF milestone selection

Historical selection: CE-DESIGN-01, 2026-10-20. Bounded RF implementation now exists;
the task queue owns remaining review status.
The [milestone contract](../../../docs/configurable_rf_experiments_design.md) owns
the bounded profile/preview/trial/report/interface requirements and source audit.
Only the pinned CPU RF runtime is requested; unavailable/unsupported capabilities never cause fallback.
The selection itself was planning-only; later implementation and evidence are linked
from the task queue. Native worker evidence does not close usability review.

## Research integration references — 2026-10-25

The [research adoption map](../../../docs/research/adoption-map.md) records evidence and unresolved decisions. RI-03/04/10 reinforce the distinction between physical inventory, process/runtime architecture and observed placement. GPU-SPIKE-01 owns any native probe. The imported capability matrix is dated research with unverified candidate routes; no adapter or supported-device claim is activated.

## Strategy 3 contract review — 2026-10-26

The [measurement packet](../../../docs/measurement_01_implementation_packet.md)
proposes explicit CPU residency and process/OS provenance for the first CNN companion.
Unknown placement or translation remains unknown; this is not accelerator support.
Runtime probes and typed observations must be verified when that slice is selected.
