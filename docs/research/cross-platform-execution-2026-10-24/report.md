# Cross-platform execution and performance attribution

## 1 What a platform comparison can establish

The useful unit of comparison is an **execution configuration**: a workload, hardware topology, operating system, driver, runtime, compiler, kernels, numerical policy, placement policy and timing boundary. A device name alone does not identify the experiment. A laptop GPU running a generic kernel and the same GPU running a fused specialized kernel are different configurations, even though their advertised compute and bandwidth are identical.

The research question has two answers. Controlled experiments can identify the effect of changing one implementation component on a fixed platform. Cross-platform comparisons usually identify a combined system effect because the software available on each device differs. A common frontend reduces some confounding; it does not make CUDA, HIP, Metal, XPU, NPU compilers and CPU libraries execute the same machine instructions.

Consequently, build two result families:

| Track | Question answered | Main controls | Interpretation |
|---|---|---|---|
| A Controlled code | What happens to the same declared workload and execution policy on different supported routes? | Checkpoint, inputs, shape schedule, precision contract, algorithm, batch, residency boundary and common implementation policy | Performance of the common implementation on each platform |
| B Best supported backend | What useful performance can this platform deliver with its supported stack and a bounded tuning effort? | Task, quality gate, service objective, resource budget, tuning budget and evaluation set | Attainable system performance under that search budget |

These are complementary. Track A can penalize a platform whose strongest backend is unavailable through the selected frontend. Track B can reward software engineering maturity and specialization alongside hardware. Publish the difference between the tracks as implementation opportunity under the tested choices, not as a universal measure of software overhead.

The [capability matrix](capability-matrix.md) is therefore a map of candidate execution routes. Each row must be instantiated for a particular SKU and software tuple before it becomes an experimentally verified capability.

## 2 Evidence that software can change the apparent hardware result

The strongest attribution evidence comes from interventions that keep the hardware fixed. Benanza examined framework and library overhead across 30 models, three frameworks and seven GPUs. Its PyTorch 1.3 case study removed unnecessary cuDNN wrapper synchronizations and reported a 2.3× improvement for MobileNet v2 at batch one on a Tesla V100. This is historical evidence that framework overhead can dominate a particular workload; it is not a claim about current PyTorch. The paper also estimates optimization opportunity using a constructed latency reference, which should not be treated as a physical lower bound. [S01](https://arxiv.org/html/1911.06922v3)

Apple's WWDC 2024 demonstration changed KV-state handling on the same M3 Max MacBook Pro. Its Mistral 7B example ran in approximately five seconds with managed state versus eight seconds without, about 1.6×. This vendor demonstration supports testing state representation and materialization separately from hardware. It does not establish a general speedup across models or prove equal task quality beyond that demonstration. [S02](https://developer.apple.com/videos/play/wwdc2024/10161/)

Recent cross-device research also illustrates the difficulty of interpretation. A 2026 edge-inference preprint evaluates nominally four-bit versions of a Qwen model across heterogeneous devices and runtimes, but the quantization representations differ. Its energy boundaries also differ, including GPU-board and whole-system measurement. Those results describe deployment configurations; they cannot establish a hardware-only or directly comparable energy-efficiency ranking. The constrained Android configuration in the body must also be distinguished from failure statements about unconstrained execution. [S03](https://arxiv.org/html/2603.23640v2)

MultiKernelBench provides a different level of evidence: 285 tasks in 14 categories across NVIDIA, Ascend and TPU targets for evaluating generated kernels. It motivates checking correctness and coverage at the kernel level, but its abstract does not establish an end-to-end laptop/server ranking. [S04](https://arxiv.org/abs/2507.17773)

The methodological conclusion is to combine three layers: small kernels that isolate mechanisms; graph fragments that expose fusion and partitioning; full applications that expose state, preprocessing, scheduling and resource contention. A kernel winner need not remain an application winner.

## 3 Why one percentage for hardware is usually unidentified

Let latency be T(H, S, W, P), where H is hardware, S is the software stack, W is the workload and P is policy, including precision, power, placement and batching. The observation T(H1,S1) versus T(H2,S2) changes two major factors simultaneously. There is no unique hardware contribution unless additional counterfactuals are observed or strong assumptions are imposed.

Use a bridge experiment where both stacks run on both systems. For a fixed workload and policy, collect the four cells H1/S1, H1/S2, H2/S1 and H2/S2. Report hardware ratios conditional on each stack and software ratios conditional on each hardware platform. A large interaction is itself an important result: the stack exploits the two devices differently.

For illustration only, suppose these four latencies are 100, 60, 80 and 30 milliseconds respectively. Moving H1 to H2 gives 1.25× under S1 but 2× under S2. Changing S1 to S2 gives 1.67× on H1 and 2.67× on H2. The ratio of those software gains is 1.6. These are synthetic values, not measurements. They show why subtracting a fixed software percentage from a platform result is invalid.

A log-latency factorial model can estimate hardware, software and interaction terms when the design has replication and enough observed cells. Its hardware term remains conditional on the tested stacks and policy. If a stack cannot run on one platform, mark the corresponding counterfactual as missing; do not substitute another precision or backend and retain the same label. Model-based extrapolation must carry its assumptions and uncertainty.

Useful interventions include changing only the library version, switching fusion on and off, replacing one kernel, forcing a fixed execution device, changing I/O binding, or changing CPU affinity. Some apparently simple interventions change several components: a runtime upgrade can alter graph partitioning, numerical defaults and kernel heuristics simultaneously. Attribute the observed gain to that bundle unless ablations separate its effects.

## 4 Capability is a predicate over a configuration

Operator support depends on more than the operator name. Record the operator version or ONNX opset, input ranks and shapes, attributes, layout, storage dtype, accumulation dtype, output dtype, state representation, control flow, device generation and compiler version. Training additionally requires backward operators, optimizer support and acceptable numerical behavior.

For example, a backend may support convolution for a fixed layout and quantization scheme while rejecting a different channel grouping. A model that exports successfully can still partition poorly, exceed a compilation budget, or fail when a new sequence length arrives. A supported static model does not establish bounded-dynamic or arbitrary-dynamic support.

Use distinct states: documented candidate; compiled locally; placement verified; correctness passed; quality passed; performance measured. Failure states should distinguish export, compile, load, allocation, execution, quality and timeout. Unsupported and out-of-memory are meaningful outcomes, not zero throughput entries.

ONNX Runtime delegates eligible graph regions using execution-provider capabilities. Provider order affects which implementation claims work, and unsupported regions can run on CPU. Registering a provider therefore establishes availability, not complete placement. [S05](https://onnxruntime.ai/docs/execution-providers/)

Documentation can also disagree across levels. The OpenVINO 2026 summary support table describes NPU dynamic shapes conservatively, while the device-specific page describes a bounded-dynamic preview with generation, compiler, driver and workload restrictions. The catalogue should retain both references and prefer the specific conditional claim pending a local probe. A single timeless “dynamic shapes: yes” would be misleading. [S06](https://docs.openvino.ai/2026/documentation/compatibility-and-support/supported-devices.html) [S07](https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/npu-device.html)

## 5 Fallback has several different meanings

Separate these mechanisms in the record:

| Mechanism | What changed | Evidence needed |
|---|---|---|
| Unclaimed graph region | A runtime sends unsupported operations to CPU | Partition graph plus CPU execution events |
| Internal provider partition | A selected provider itself contains CPU and accelerator subgraphs | Provider-specific placement report and trace |
| Startup substitution | CPU serves requests while another device compiles | Per-request device identity over the startup interval |
| Runtime retry | A failed accelerator request is rerun elsewhere | Failure/retry log linked to request latency |
| Frontend graph break | Compiled execution returns to eager or host control | Compiler graph-break report and subsequent device events |
| Generic accelerator kernel | Work remains on device but misses a specialized path | Kernel identity, instruction or dispatch evidence |
| CPU emulation | An incompatible application ISA is translated | Process architecture and dependency architecture |
| Memory offload | Tensors move between memory tiers | Residency and transfer events; this alone is not CPU computation |
| Intentional hybrid execution | The application deliberately splits useful work | Declared partition and end-to-end measurement |

AMD's Ryzen AI documentation exposes NPU/CPU partition reports. Its installation example demonstrates why an outer execution-provider label is insufficient: the enclosing provider can include CPU work internally. [S08](https://github.com/amd/ryzen-ai-documentation/blob/main/docs/modelrun.rst) [S09](https://github.com/amd/ryzen-ai-documentation/blob/main/docs/inst.rst)

OpenVINO AUTO can initially use CPU while the target device compiles, and can retry failed inference on another device. Its execution-device property and startup/runtime fallback controls are relevant to repeatability. A warm run can therefore have a different device composition from a cold run. [S10](https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/auto-device-selection.html)

PyTorch MPS documents an opt-in CPU fallback environment variable. QNN's ONNX Runtime route documents a session setting to disable CPU execution-provider fallback. These controls are useful diagnostic interventions, but do not establish that every remaining host instruction is inappropriate. Input preparation, launch submission and some shape bookkeeping naturally require CPU participation. [S11](https://docs.pytorch.org/docs/2.14/mps_environment_variables.html) [S12](https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html)

Report CPU model work separately from CPU orchestration. High CPU utilization alone cannot distinguish them. Similarly, a high percentage of graph nodes assigned to the accelerator can conceal one dominant CPU operation. Count node placement, but accompany it with critical-path duration, tensor sizes at boundaries and an explanation of any overlapping execution. FLOP-weighted coverage is useful only for operations with a defensible FLOP estimate; it undervalues memory-heavy indexing and synchronization.

Strict accelerator-only testing is a diagnostic subtrack. A deployment with intentional hybrid execution can still be the best Track B result if it passes quality and service objectives. Label it hybrid and include its CPU resources in the system budget.

## 6 Kernels and numerical policies

Equivalent frontend expressions can use different matrix libraries, convolution algorithms, attention kernels, reduction orders and memory layouts. Track A fixes the semantic workload and permissible optimization class; it cannot require identical machine code across unrelated instruction sets. Add a narrower kernel track when the question concerns a particular operation.

Distinguish storage precision from arithmetic precision. FP32 inputs may enter reduced-precision matrix operations; low-bit weights may be unpacked into wider arithmetic; accumulation may use a wider type than multiplication. Record quantization groups, scales, zero points, calibration and dequantization location. Equal labels such as INT4 or BF16 do not establish equivalent representations or quality.

Graph optimization can change the available fusion regions and layout. ONNX Runtime separates optimization stages, including provider-specific transformations; offline optimized artifacts also depend on configuration and target compatibility. A saved optimized graph is an experimental artifact, not a universally portable model. [S13](https://onnxruntime.ai/docs/performance/model-optimizations/graph-optimizations.html)

CPU backends need the same attention. oneDNN verbose diagnostics expose implementation selection, primitive creation, execution and reorders. They can reveal whether the comparison changed an instruction-set implementation or paid layout conversion costs. Run diagnostic traces separately from clean timing because instrumentation can perturb short operations. [S14](https://uxlfoundation.github.io/oneDNN/dev_guide_verbose.html)

The quality gate from the previous study remains mandatory. Track A ordinarily requires the same numerical contract within a declared tolerance. Track B may admit quantization or other approximations only in a separately labeled quality-qualified lane. A faster output with a different stopping rule, shorter generated answer or weaker evaluation score is not automatically a useful performance improvement.

## 7 Compilation and asynchronous timing

Measure the lifecycle in phases: artifact conversion; calibration where applicable; compilation; load; first useful result; warm steady execution; and sustained operation. Record which caches exist at each phase. Process-cold, compiler-cache-cold, filesystem-cache-cold and device-cold are distinct conditions. State the reproducible cache policy rather than using “cold” without definition.

Compilation may specialize on shape, dtype, layout, state or constant values. A fixed-shape benchmark can hide repeated compilation under variable sequence lengths or resolutions. Track compile events by input signature and distinguish a legitimate cache hit from accidentally reusing an artifact built during tuning.

JAX's benchmarking guidance emphasizes waiting for asynchronous work, separating compilation and transfers, and matching dtypes. MLX's lazy evaluation means that constructing an expression need not execute it immediately. Timing only submission or graph construction can create fictitious speedups. [S15](https://docs.jax.dev/en/latest/benchmarking.html) [S16](https://ml-explore.github.io/mlx/build/html/usage/lazy_evaluation.html)

Use host wall time with completion synchronization for end-to-end latency. Device events can answer narrower kernel questions but omit host queues and sometimes transfers. Synchronizing every operator changes scheduling and can destroy overlap; synchronize at the declared request or iteration boundary instead. Preserve a separate diagnostic run if per-operation fences are needed.

Amortization is workload-specific. For setup costs C1 and C2 and steady per-request costs t1 and t2, total times are C1+Nt1 and C2+Nt2. If implementation two has higher setup but lower request cost, its break-even volume is (C2−C1)/(t1−t2), provided the denominator is positive. Include reconversion and recompilation frequency, not only a once-per-install idealization.

Compilation artifact portability is also a capability. TensorRT documents platform and compatibility-mode restrictions on serialized engines. Cache reuse across devices, drivers or operating systems must be tested rather than inferred from a shared GPU vendor. [S17](https://docs.nvidia.com/deeplearning/tensorrt/latest/getting-started/support-matrix.html)

## 8 Memory and timing boundaries

Use three explicit boundaries:

1. **Resident compute:** inputs, weights and state already reside in the intended device-accessible memory; outputs remain there.
2. **Request execution:** include required input movement, execution, synchronization and output delivery to the application boundary.
3. **Application service:** include decoding or tokenization, preprocessing, batching, queues, model work, postprocessing and serialization.

ONNX Runtime normally handles necessary movement when inputs or outputs use host memory. I/O binding allows a different residency contract. Comparing a bound resident run against an unbound host-output run confounds transfer policy with execution. [S18](https://onnxruntime.ai/docs/performance/tune-performance/iobinding.html)

Shared physical memory, a unified virtual address space and managed migration are different mechanisms. MLX describes CPU/GPU arrays sharing memory on Apple silicon. This removes certain explicit relocation requirements; it does not make DRAM traffic, cache coherence, synchronization, layout materialization or capacity contention disappear. [S19](https://ml-explore.github.io/mlx/build/html/usage/unified_memory.html)

A unified-memory system can run a model that exceeds a discrete GPU's VRAM while having lower bandwidth for another workload. Report capacity feasibility separately from speed at a common fitting size. If one discrete configuration offloads and another does not, that is a valid capacity experiment, but label the residency regimes. Do not describe the resulting ratio as an accelerator-compute ratio.

Memory accounting must avoid double counting shared allocations. Record physical system memory, device-local memory, reserved allocator capacity, committed or resident bytes where available, and peak measurements by tool. A library's allocation counter is not necessarily total system consumption. Pressure from display, browser, OS and concurrent CPU work is particularly relevant to integrated devices.

## 9 Hardware and operating-system implications

### Laptops and desktops

Record the exact GPU power configuration, firmware mode, AC or battery state, display workload, thermal history and CPU resources. “Laptop RTX” does not identify a fixed sustained performance envelope. A short burst and a long generation session can rank systems differently. Treat balanced, quiet and maximum-performance modes as different policies rather than mixing their results.

For CPU inference, pin thread count, affinity and NUMA policy in the controlled track, then tune them under the same budget in Track B. Excess threads can add contention, and spinning trades responsiveness against power. ONNX Runtime documents these controls; the default is part of the configuration, not a neutral baseline. [S20](https://onnxruntime.ai/docs/performance/tune-performance/threading.html)

### Apple GPU and Neural Engine

MPS and MLX GPU execution should not be labeled Neural Engine execution. Core ML is a separate route that can choose among supported compute units. Its compute-plan device-usage API reports preferred and supported devices, which are planning information; corroborate actual execution with profiling. Record conversion and state handling because they may differ from the common frontend. [S21](https://developer.apple.com/documentation/coreml/mlcomputeplandeviceusage)

### Intel and AMD GPUs

PyTorch XPU is a documented Intel GPU route, with its own device and operating-system validation list, eager/compiled modes and precision support. It is not the name of Intel's NPU execution path. [S22](https://docs.pytorch.org/docs/stable/notes/get_start_xpu.html)

AMD support must be checked against the ROCm compatibility tuple, including GPU architecture, operating system and framework version. Do not transfer a result from an Instinct server accelerator to every Radeon laptop or Ryzen integrated GPU. Likewise, deprecation of one ONNX Runtime provider does not mean PyTorch ROCm or a different AMD runtime is unavailable. [S23](https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html)

### NPUs

Treat NPU compilation, quantization, operator coverage and host partitions as first-class measurements. Lack of a general training path in a deployment runtime is a software-route limitation; it does not prove the silicon could never execute any training operation. Test the inference route actually exposed to the application.

Windows ML can mediate provider selection and deployment. AMD's 2026 description includes provider-driven model handling and precision transformations, reinforcing the need to pin the effective provider and compiled representation rather than only the application API. Automatic provider updates are a reproducibility variable. [S24](https://www.amd.com/en/developer/resources/technical-articles/2026/ai-model-deployment-using-windows-ml-on-amd-npu.html)

### DGX Spark and RTX Spark

These are distinct routes. The documented DGX Spark GB10 configuration combines Arm CPUs, Blackwell graphics and 128 GB coherent LPDDR5x memory at 273 GB/s. Its advertised petaflop figure uses sparse FP4 conditions, not dense FP32. Record the exact product configuration and supported Linux Arm stack. [S25](https://docs.nvidia.com/dgx/dgx-spark/hardware.html)

The RTX Spark porting guide describes Windows on Arm with integrated Blackwell graphics and coherent memory. Native Arm64 dependency availability matters: a Linux Arm build is not a Windows Arm build, and an emulated x64 process is a different execution configuration. Platform porting guidance explicitly distinguishes native and compatibility paths. [S26](https://docs.nvidia.com/rtx-spark/rtx-spark-porting-guide/latest/overview.html) [S27](https://developer.nvidia.com/topics/ai/local-ai/port-apps)

### Servers and cloud

Record CPU host resources, memory channels, NUMA placement, accelerator partitioning, interconnect, virtualization, instance type and neighboring-workload controls where available. A single-device run and a distributed run answer different questions. The scalable track additionally measures communication, host orchestration, sharding, replica counts, queue behavior and cost under a service objective.

TPU comparisons require XLA compilation and shape/padding accounting. Logical tensor FLOPs can differ from physically executed padded work; this can explain a shape-dependent result without a change in model semantics. [S28](https://docs.cloud.google.com/tpu/docs/performance-guide)

Do not convert advertised TOPS into a general platform ranking. Precision, sparsity assumptions, utilization, memory traffic and unsupported operations must match before such a comparison has even a narrow interpretation.

## 10 Useful throughput and energy

LLM output tokens per second need prompt length, generated length, batch, concurrent requests, cache state and stopping rules. Report prefill and decode separately, plus time to first token and inter-token latency distributions. Where tokenizers differ, tokens are not a universal work unit; retain same-tokenizer comparisons and add task-level completion metrics.

The llama.cpp benchmark tool distinguishes prompt processing and token generation, but excludes tokenization and sampling. Its results belong to a narrower timing boundary than an application response measurement. The backend and offload configuration also need to accompany its output. [S29](https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench) [S30](https://github.com/ggml-org/llama.cpp)

Energy must use a common boundary: accelerator board, CPU package, whole device, or wall input. Battery discharge and proxy estimates need their own uncertainty. Report gross energy and, if useful, a separately labeled idle-adjusted estimate; idle subtraction is a modeling choice and can be unstable for short runs. A CPU fallback path may reduce reported accelerator energy while increasing total energy, which makes a device-only counter misleading for system comparisons.

Useful throughput counts requests that meet both quality and latency requirements. Keep failed requests, retries and timeouts in the denominator of offered work. Faster average latency achieved by silently dropping difficult requests is not a better service.

## 11 Catalogue integration and evidence strength

Connect each execution record to the earlier bottleneck and dataset-property catalogues. Sequence-length variation can alter compiler specializations and attention kernels; sparsity and graph degree can change operator coverage; layout can introduce reorders; skew can change cache effectiveness or partition balance. Cross-platform execution is an additional explanation layer for those transitions.

Classify an attribution claim by evidence strength:

| Level | Minimum evidence | Permitted statement |
|---|---|---|
| Observed system difference | Matched task and quality, complete configuration, sound timing | Configuration A was faster than B under this workload |
| Mechanism indicated | Placement or kernel trace plus relevant counters | The trace is consistent with a transfer, dispatch or fallback bottleneck |
| Intervention supported | Controlled change, repeated timing, unchanged quality | Changing this policy or implementation caused the measured difference in this setup |
| Cross-platform interaction | Replicated bridge cells and defined analysis | The effect of this software change differed across these hardware platforms |

Avoid treating counters as causal proof. A high memory-bandwidth reading can accompany a bottleneck, but an intervention that changes data movement or arithmetic intensity gives stronger evidence. Similarly, the time spent in a CPU event need not equal the time removable from the request's critical path.

MLPerf Client's differentiated workload categories and implementation machinery are useful precedents for a practical platform track. Its available backend integrations describe that benchmark's implementation coverage, not every capability of the hardware or runtime. Retain model and tokenizer overrides in provenance where the harness permits them. [S31](https://mlcommons.org/benchmarks/client/) [S32](https://github.com/mlcommons/mlperf_client)

## 12 What to implement first

Begin with capability probes and one representative graph from each workload family, before attempting a large leaderboard. Establish a strict placement audit, correctness and quality gates, synchronization, cache policy and record validation. Then build bridge experiments on systems where multiple backends coexist.

The highest-value first set is: a dense projection and attention block; a convolutional image model with several resolutions; an embedding/gather workload with controlled skew; a dynamic-shape graph; and a stateful decoder with fixed prompt/decode contracts. Add backward and optimizer execution as separate coverage probes on training-capable routes. Unsupported probes remain visible in the matrix.

Publish per-workload results and coverage before aggregate scores. Use geometric means only across a declared common set of positive comparable ratios. Publish the omitted set and reasons alongside it. A platform that supports two easy workloads should not silently outrank one that supports the entire suite.

The [testing contracts and 16 experiments](testing-tracks.md) specify how to move from this research to an explanatory benchmark suite. Their output should let a reader answer three separate questions: what executed, why this configuration behaved as it did, and how much useful performance the complete platform delivered.
