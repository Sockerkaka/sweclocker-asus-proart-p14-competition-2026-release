# Evidence ledger

Research cutoff: 24 October 2026. Sources are primary papers, official documentation, vendor technical material or project repositories. “Page” means relevant page sections were inspected, not that every linked document was audited. “Indexed” means a detailed search extraction was inspected where full rendering was unavailable or impractical. Mutable documentation must be pinned again when implementing a benchmark.

Evidence types are deliberately separated. A support document establishes a claimed route or restriction; it does not measure performance. A vendor demonstration is narrower than an independently replicated experiment. A proposed protocol is this study's synthesis rather than a published result.

| ID | Source | Kind | Inspection | Use and limit |
|---|---|---|---|---|
| S01 | [Benanza](https://arxiv.org/html/1911.06922v3) | Research paper | Relevant full-text methods and results | Historical controlled software intervention; versions and model-specific effects matter |
| S02 | [Apple WWDC 2024 deployment session](https://developer.apple.com/videos/play/wwdc2024/10161/) | Vendor demonstration | Transcript | State-management example; not a general cross-platform comparison |
| S03 | [Edge inference study](https://arxiv.org/html/2603.23640v2) | Research preprint | Relevant full-text methods and results | Heterogeneous runtimes and measurement boundaries; do not derive a hardware-only ranking |
| S04 | [MultiKernelBench](https://arxiv.org/abs/2507.17773) | Research preprint | Abstract | Kernel coverage motivation; no detailed result claims drawn from abstract |
| S05 | [ORT execution providers](https://onnxruntime.ai/docs/execution-providers/) | Official documentation | Page | Partitioning and provider selection; availability does not prove placement |
| S06 | [OpenVINO supported devices](https://docs.openvino.ai/2026/documentation/compatibility-and-support/supported-devices.html) | Official documentation | Indexed table | Broad support summary; conflict with more specific preview documentation retained |
| S07 | [OpenVINO NPU device](https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/npu-device.html) | Official documentation | Detailed indexed sections | Conditional compiler, shape and lifecycle support; preview scope matters |
| S08 | [Ryzen AI model execution](https://github.com/amd/ryzen-ai-documentation/blob/main/docs/modelrun.rst) | Official project documentation | Page | Internal partition-report mechanism; main branch is mutable |
| S09 | [Ryzen AI installation example](https://github.com/amd/ryzen-ai-documentation/blob/main/docs/inst.rst) | Official project documentation | Indexed example logs | Demonstrates nested placement reporting; example counts are not universal |
| S10 | [OpenVINO AUTO](https://docs.openvino.ai/2026/openvino-workflow/running-inference/inference-devices-and-modes/auto-device-selection.html) | Official documentation | Relevant page sections | Startup, target identity and retry policy; explicit configuration required |
| S11 | [PyTorch MPS environment variables](https://docs.pytorch.org/docs/2.14/mps_environment_variables.html) | Official documentation | Indexed content and page | Numerical/fallback flags; version-specific interface |
| S12 | [ORT QNN provider](https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html) | Official documentation | Relevant page sections | HTP route and strict fallback controls; not all QNN capabilities in every integration |
| S13 | [ORT graph optimizations](https://onnxruntime.ai/docs/performance/model-optimizations/graph-optimizations.html) | Official documentation | Detailed indexed sections | Transformation stages and artifact assumptions; inspect effective configuration |
| S14 | [oneDNN verbose diagnostics](https://uxlfoundation.github.io/oneDNN/dev_guide_verbose.html) | Official project documentation | Detailed indexed sections | Implementation and reorder visibility; diagnostics are not clean timing |
| S15 | [JAX benchmarking](https://docs.jax.dev/en/latest/benchmarking.html) | Official documentation | Page | Timing methodology; tutorial numbers are not used as current hardware results |
| S16 | [MLX lazy evaluation](https://ml-explore.github.io/mlx/build/html/usage/lazy_evaluation.html) | Official project documentation | Indexed page | Materialization semantics only; no inference about absence of compilation |
| S17 | [TensorRT support matrix](https://docs.nvidia.com/deeplearning/tensorrt/latest/getting-started/support-matrix.html) | Official documentation | Relevant page sections | Engine portability and support tuple; mutable latest version |
| S18 | [ORT I/O binding](https://onnxruntime.ai/docs/performance/tune-performance/iobinding.html) | Official documentation | Page | Residency and transfer boundary; not proof of zero transfer everywhere |
| S19 | [MLX unified memory](https://ml-explore.github.io/mlx/build/html/usage/unified_memory.html) | Official project documentation | Page and source text | Shared-array memory model; no claim that physical traffic vanishes |
| S20 | [ORT threading](https://onnxruntime.ai/docs/performance/tune-performance/threading.html) | Official documentation | Detailed indexed sections | Threading, spinning and affinity controls; defaults may change |
| S21 | [Core ML compute-plan device usage](https://developer.apple.com/documentation/coreml/mlcomputeplandeviceusage) | Official API documentation | Indexed API description | Planned device use; corroborate actual execution separately |
| S22 | [PyTorch Intel GPU guide](https://docs.pytorch.org/docs/stable/notes/get_start_xpu.html) | Official documentation | Detailed indexed guide | GPU route and validation list; not an Intel NPU claim |
| S23 | [ROCm compatibility matrix](https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html) | Official documentation | Relevant page sections | Exact support tuple; latest is mutable and not all AMD products qualify |
| S24 | [Windows ML on AMD NPU](https://www.amd.com/en/developer/resources/technical-articles/2026/ai-model-deployment-using-windows-ml-on-amd-npu.html) | Vendor technical article | Detailed indexed article | Integration and transformation behavior; model-specific applicability |
| S25 | [DGX Spark hardware](https://docs.nvidia.com/dgx/dgx-spark/hardware.html) | Official specification | Page | Named configuration and metric conditions; no measured benchmark claim |
| S26 | [RTX Spark porting overview](https://docs.nvidia.com/rtx-spark/rtx-spark-porting-guide/latest/overview.html) | Official documentation | Page | Windows Arm route; distinct from DGX Spark |
| S27 | [NVIDIA local AI porting](https://developer.nvidia.com/topics/ai/local-ai/port-apps) | Vendor developer guidance | Indexed page | Native and compatibility deployment paths; dependency probes still required |
| S28 | [TPU performance guide](https://docs.cloud.google.com/tpu/docs/performance-guide) | Official documentation | Detailed indexed sections | Padding and compiler mechanisms; generation-specific tuning rules |
| S29 | [llama-bench](https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench) | Official project documentation | Page | Benchmark boundary and controls; mutable tool defaults |
| S30 | [llama.cpp](https://github.com/ggml-org/llama.cpp) | Official project repository | Indexed README | Candidate backends and hybrid routes; not complete operator parity |
| S31 | [MLPerf Client](https://mlcommons.org/benchmarks/client/) | Benchmark organization | Indexed current page | Practical benchmark structure; not a hardware-only methodology |
| S32 | [MLPerf Client repository](https://github.com/mlcommons/mlperf_client) | Benchmark implementation | Indexed documentation/configuration description | Harness integration and overrides; integration absence does not prove hardware absence |
| S33 | [ORT DirectML provider](https://onnxruntime.ai/docs/execution-providers/DirectML-ExecutionProvider.html) | Official documentation | Detailed indexed page | Provider-specific execution constraints; not device-wide limitations |
| S34 | [ORT profiling](https://onnxruntime.ai/docs/performance/tune-performance/profiling-tools.html) | Official documentation | Page | Trace collection route; instrumentation can alter timings |

## Evidence reconciliation

**Documentation hierarchy:** Prefer the exact device/runtime version and feature-specific page over a general summary when they conflict, but preserve the conflict. Preview support is conditional. Resolve it experimentally before changing a capability from documented candidate to verified.

**Nested runtimes:** A frontend, execution provider and vendor compiler can each have their own partitioning. A single outer label is insufficient evidence for complete accelerator execution. Keep raw vendor reports because normalization can discard this distinction.

**Changing repositories:** URLs targeting main, master, stable or latest are research references. A benchmark release needs commit hashes or versioned snapshots, downloaded package hashes and the actual effective configuration. The research access date is not a reproducible software pin.

**Performance evidence:** The report uses narrowly scoped historical and vendor examples to establish mechanisms. It does not pool incompatible speedups into an average or extrapolate them to modern hardware. The synthetic attribution and amortization examples have their own machine-readable file and are not literature measurements.

## Remaining research boundaries

This first matrix concentrates on commonly accessible client, workstation and cloud routes. It does not exhaust Ascend, Habana/Gaudi, Trainium/Inferentia, DSPs, FPGAs, browser WebGPU or every mobile accelerator. Those can be added with the same capability and timing contracts; they should not inherit support claims from superficially similar devices.

Closed compiler internals may prevent exact instruction-level attribution. In that case, report observed graph placement, quality and end-to-end behavior, with unknown internal arithmetic or kernel details. Lack of visibility is a measurement limitation, not evidence that the backend is inefficient.
