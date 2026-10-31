# CPU benchmark report

**Completed successfully.** The recorded output agrees with its reference calculation.

The median time was **11.9 µs** per call across **5 measured calls**, using a **128 × 128** array on the CPU.

This is a small NumPy numerical baseline, not an ML training or inference test, and not an overall computer performance score.

## What this run measured

The workload squares every number in a float64 array and sums the results. Timing includes allocating the temporary squared array and converting the sum to a Python number. Input generation, warmup, and correctness checks are outside the workload timing.

| Setting | Value |
| --- | --- |
| Input shape (rows × columns) | 128 × 128 |
| Warmup calls (not measured) | 2 |
| Requested measured calls on the same input | 5 |
| Random seed | 42 |
| Input memory budget | 64.000 MiB (67,108,864 bytes) |
| Estimated array memory budget | 128.000 MiB (134,217,728 bytes) |

## Timing results

| Measure | Time per call |
| --- | --- |
| Median (middle measurement) | 11.9 µs |
| Mean (arithmetic average) | 12.44 µs |
| Fastest recorded call | 9.3 µs |
| Slowest recorded call | 17.1 µs |

These are repeated calls within one run, not independent experiments. Small differences can reflect measurement noise or background activity; this report does not establish a statistically significant speed difference.

Units: s = seconds; ms = milliseconds; µs = microseconds; ns = nanoseconds. Displayed summaries are rounded for readability; source JSON retains the recorded values.

Input generation took **206.4 ms** (one separately timed observation).

Input array: **128.000 KiB (131,072 bytes)**. Estimated input plus temporary array: **256.000 KiB (262,144 bytes)**. This estimate is not measured peak process memory.

## Computer and software

| Item | Recorded value |
| --- | --- |
| Operating system | Windows 11 |
| Architecture | ARM64 |
| Physical CPU cores | 12 |
| Logical processors | 12 |
| Benchmark application | 0.1.0 |
| Python (benchmark) | 3.14.7 |
| Python (hardware snapshot) | 3.14.7 |
| NumPy | 2.5.4 |
| Effective runtime thread count | Unknown |

### Detected devices

Detection does not establish that a device was used by this benchmark.

| Type | Name | Manufacturer | Snapshot ID |
| --- | --- | --- | --- |
| CPU | Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz | Qualcomm Technologies Inc | cpu&#95;0 |
| GPU | Qualcomm(R) Adreno(TM) X1-85 GPU | Qualcomm Incorporated | gpu&#95;0 |
| MEMORY | System memory | Unknown | memory&#95;0 |

### Hardware discovery coverage

| Category | Status | Details |
| --- | --- | --- |
| CPU | ok | No additional details |
| GPU | ok | No additional details |
| MEMORY | ok | No additional details |

## Notes and limitations

- This workload is a NumPy float64 baseline, not a general CPU/ML score.
- Thread environment variables are recorded; effective runtime thread counts are unknown.
- Thread environment settings are requests, not proof of the threads used.
- Validation checks the saved report's consistency; it does not independently prove hardware placement or that the measurement occurred.

## Technical details

<details>
<summary>Run identity, correctness, hardware details, and individual measurements</summary>

| Field | Recorded value |
| --- | --- |
| Run ID | 8c624cab-9680-457d-951a-7b31b34aaac9 |
| Started (UTC) | 2026-10-24T22:48:05.324341+00:00 |
| Finished (UTC) | 2026-10-24T22:48:08.757186+00:00 |
| Hardware collected (UTC) | 2026-10-24T22:48:05.324390+00:00 |
| Report schema | 1.0 |
| Hardware schema | 0.1 |
| Markdown renderer | 1 |

| Workload detail | Recorded value |
| --- | --- |
| Name / version | numpy&#95;cpu&#95;sum&#95;of&#95;squares / 1.0 |
| Backend | numpy |
| Requested device | cpu |
| Recorded actual device | cpu |
| Precision | float64 |
| Random generator | PCG64 |
| Checksum | 5440.1114812383857 |
| Reference checksum | 5440.1114812383848 |
| Relative correctness tolerance | 1e-12 |
| Absolute correctness tolerance | 1e-12 |

### Individual workload measurements

| Call | Time (seconds) |
| --- | --- |
| 1 | 1.390004763379693e-05 |
| 2 | 1.190003240481019e-05 |
| 3 | 1.7100013792514801e-05 |
| 4 | 1.0000017937272787e-05 |
| 5 | 9.2999543994665146e-06 |

### Thread environment

| Variable | Recorded value |
| --- | --- |
| MKL&#95;NUM&#95;THREADS | Not set |
| NUMEXPR&#95;NUM&#95;THREADS | Not set |
| OMP&#95;NUM&#95;THREADS | Not set |
| OPENBLAS&#95;NUM&#95;THREADS | Not set |

### Device attributes and sources

**cpu&#95;0 — Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz**

| Attribute | Recorded value |
| --- | --- |
| logical&#95;processor&#95;count | 12 |
| physical&#95;core&#95;count | 12 |
| scope | package |

Sources: windows&#95;cim

**gpu&#95;0 — Qualcomm(R) Adreno(TM) X1-85 GPU**

| Attribute | Recorded value |
| --- | --- |
| driver&#95;name | Unknown |
| driver&#95;version | 31.0.133.1 |
| integrated | Unknown |
| pci&#95;address | Unknown |

Sources: windows&#95;cim

**memory&#95;0 — System memory**

| Attribute | Recorded value |
| --- | --- |
| memory&#95;role | system |
| total&#95;bytes | 16757260288 |

Sources: psutil.virtual&#95;memory

</details>

Derived from a saved JSON report. JSON remains the authoritative record.
