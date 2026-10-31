# Capability matrix for cross-platform ML execution

## Reading the matrix

Rows describe execution routes, not mutually exclusive products. One computer may instantiate several rows. Every row below has status **documented candidate, not locally verified**. A candidate backend is not a claim that it is fastest. Selection requires the Track B tuning procedure.

“Controlled entry” identifies a possible common-code or common-artifact route. It does not promise full operator coverage. A common ONNX graph and common PyTorch source are different control levels; record which is used. Backend-specific compilation is permitted only under the declared policy. If no common supported route exists, keep the missing cell visible and use a narrower pairwise intersection.

## Execution routes

| ID | Execution route | Controlled entry | Best-backend candidates | Capability conditions | Placement evidence | Sources |
|---|---|---|---|---|---|---|
| CP-01 | x86 CPU | Common PyTorch or ONNX graph; fixed threads and ISA policy | oneDNN-backed execution; ORT CPU; optimized model-specific CPU engine | Inference and training depend on frontend; low precision and sparse paths require matching ISA and kernels; NUMA and layout matter | CPU primitive implementation, ISA, reorders, affinity and thread traces | S14,S20,S30 |
| CP-02 | Arm CPU | Same semantic graph or portable CPU implementation; native process | Native Arm runtime and model-specific CPU kernels | OS and ABI determine package availability; native Arm64 and translated x64 are separate configurations; vector capability varies by CPU | Process and dependency architectures, selected CPU kernels, thread placement | S27,S30 |
| CP-03 | NVIDIA discrete client GPU | PyTorch CUDA or common ONNX graph; identical math policy | CUDA libraries; TensorRT; CUDA model-specific engine | Training via suitable framework; compiled inference has separate shape and precision constraints; laptop power limits are SKU-specific | CUDA device events, kernel identities, graph partitions, host-device transfers | S05,S17,S30 |
| CP-04 | NVIDIA server GPU | Same single-device CUDA contract; distributed track separate | CUDA/TensorRT and workload-specific serving stack | Capacity, HBM bandwidth, topology and partitioning vary; multi-device results require explicit sharding and collective settings | Per-device timelines, communication, host scheduling and residency | S05,S17 |
| CP-05 | DGX Spark Linux Arm | Native Arm CUDA application with common workload contract | Supported native Arm CUDA and model-specific stack | Exact GB10 configuration and native dependencies; coherent LPDDR memory is not server HBM; compiled-artifact compatibility must be checked | Process ABI, CUDA trace, shared-memory pressure, actual kernel path | S17,S25,S30 |
| CP-06 | RTX Spark Windows Arm | Native Windows Arm application where dependencies exist | Supported Windows Arm CUDA stack; compatible inference engines | Distinct OS/ABI from Linux Arm; emulation path separately labeled; framework wheels and plugins need individual checks | Native versus emulated process, loaded dependency architectures, device trace | S26,S27 |
| CP-07 | AMD GPU through ROCm | PyTorch HIP/ROCm or supported common graph route | ROCm libraries; compatible model-specific HIP backend | Exact GPU, OS, driver and framework tuple required; Instinct, Radeon and Ryzen support cannot be inferred from brand alone | HIP/device trace, library/kernel selection, transfer and CPU partition logs | S23,S30 |
| CP-08 | Intel GPU through XPU | Common PyTorch source on XPU where supported | PyTorch XPU eager or compiled; supported optimized inference route | Listed GPU/OS combinations; documented FP32/BF16/FP16 and training/inference paths remain operation-specific | XPU events, compilation reports, selected kernels and CPU graph regions | S22 |
| CP-09 | Apple GPU through MPS or MLX | PyTorch MPS common source; MLX requires a separately validated implementation | MPS, MLX or model-specific Metal backend | GPU route; no inference of Neural Engine use; lazy execution, precision and fallback flags must be recorded | Materialized output and synchronization, Metal events, MPS fallback settings | S11,S16,S19,S30 |
| CP-10 | Apple Core ML including Neural Engine | Converted common model with explicit conversion equivalence checks | Core ML with declared compute-unit policy | Deployment-oriented route; CPU/GPU/ANE placement depends on model and OS; supported compute plan is not proof of actual placement | Compute-plan information plus execution profiling; state representation and conversion record | S02,S21 |
| CP-11 | Intel NPU through OpenVINO | Converted common graph with fixed shape first | OpenVINO NPU; AUTO only in labeled system track | General training is not established by this route; bounded-dynamic preview is restricted by generation, compiler and driver; summary docs differ | Explicit target, execution-device identity, compiler identity, startup and runtime fallback logs | S06,S07,S10 |
| CP-12 | AMD NPU through Ryzen AI | Converted/calibrated common ONNX workload | Ryzen AI provider; supported Windows ML integration | Inference graph subset; internal CPU partition possible; precision transformations require quality checks; compiler and firmware matter | Provider-internal NPU/CPU report, not only outer ORT provider labels | S08,S09,S24 |
| CP-13 | Qualcomm NPU through QNN | Supported fixed-shape ONNX graph | QNN HTP backend through ORT or supported native deployment | HTP must be selected explicitly; documented ORT route has dynamic-shape/control-flow limitations; CPU backend is a different target | Backend library identity, partition report, CPU fallback disabled for strict probe, runtime trace | S12 |
| CP-14 | Windows GPU through DirectML | Same supported ONNX graph across compatible GPUs | ORT DirectML when suitable for workload | ORT EP requires sequential execution mode and disabled memory patterns; same-session concurrent Run is restricted; not a universal GPU concurrency limit | DML graph execution, CPU fallback, copies; separate-session concurrency record | S33 |
| CP-15 | GPU through Vulkan model engine | Same model engine, artifact and offload settings | Supported Vulkan backend in model-specific engine | Portable API does not imply identical kernels, numerical behavior or operator coverage; not a general training capability claim | Selected backend, offloaded layers, device activity and CPU operators | S30 |
| CP-16 | TPU through JAX and XLA | Common JAX semantic program and numerical contract | XLA-compiled JAX workload | Shape specialization, physical padding, sharding and generation-specific matrix units; compare logical and physical work separately | Compile logs, synchronized completion, device profile, padding and communication | S15,S28 |

## Precision and shape records

Do not reduce precision to one Boolean column. Store at least input, weight-storage, multiplication, accumulator, intermediate and output dtypes. Where the runtime does not expose the effective arithmetic, mark it unknown. A compiler's accepted input type is not enough to assert native arithmetic at that precision.

Shape capability should be classified as static, bounded dynamic, arbitrary dynamic, bucketed static, or host-assisted. Record the actual supported range and the specialization key. A backend may accept a changing batch dimension but require fixed spatial dimensions, or compile each new sequence length. “Runs variable sizes” and “runs variable sizes without recompilation” are distinct properties.

For the Intel NPU bounded-dynamic preview, the inspected device-specific documentation requires NPU 40XX/Lunar Lake or later, the compiler-in-plugin path, bounded dimensions and sufficiently recent drivers; its stated validation is for a limited vision use case. Those conditions do not establish general dynamic LLM support. Compiler-in-driver fallback is a compiler-selection event, not evidence of CPU model execution. [OpenVINO NPU details](https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/npu-device.html)

Record training support separately for forward, backward, optimizer update, mixed precision, checkpointing and distributed communication. Successful forward inference never proves the rest. For deployment-oriented NPU routes, the initial catalogue value for general training is “not established by cited route,” not “impossible in hardware.”

## Capability probes before performance tests

Use small fixtures that test the dimensions likely to change dispatch: aligned and misaligned matrix sizes, transposed and contiguous layouts, reductions, gather/scatter, normalization, convolution variants, attention, state updates and an unsupported-operator sentinel. Include backward fixtures where training is in scope.

For each fixture, save the export result, compiler diagnostics, graph partitions, selected kernels, output comparison and memory behavior. Distinguish a compiler rejection from a successful CPU fallback. A strict placement mode should fail when model work escapes the declared target; a hybrid mode should describe the escape and measure it.

Add an unfamiliar input signature after the warm sequence. Check whether it triggers compilation, a different kernel, fallback or a failure. Repeat after process restart with both preserved and cleared compiler caches. These probes turn advertised support into reproducible evidence.

Version provenance must include framework build, runtime, execution-provider package, compiler, driver, firmware where available, OS build, architecture and model artifact hash. A GitHub main-branch document is useful evidence at the research cutoff but must be pinned to a commit when used to reproduce an implementation.

## Reporting support coverage

Use a progression rather than a single support tick:

| Stage | Required evidence |
|---|---|
| Documented candidate | Relevant primary documentation and configuration restrictions |
| Compiled | Artifact generated within the declared budget |
| Executed | Outputs produced with the target input schedule |
| Placement verified | Actual model work assigned to declared devices; hybrid work identified |
| Correctness passed | Output tolerances or semantic checks passed |
| Quality passed | Task-level gate passed on the held-out evaluation set |
| Measured | Valid timing, repetitions and measurement boundary recorded |

List export failure, compile failure, unsupported operation, out of memory, execution failure, quality rejection and timeout separately. Unknown is neither unsupported nor supported. Publish numerator and denominator for workload coverage, along with the common intersection used for any aggregate. This prevents a narrow fast path from looking like comprehensive platform support.
