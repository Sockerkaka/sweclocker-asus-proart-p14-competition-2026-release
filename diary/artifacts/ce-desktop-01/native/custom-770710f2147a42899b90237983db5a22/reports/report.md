# Configurable random-forest experiment

How do training size and repeated fresh fits affect RF training time, prediction time and held-out quality?

Profile: Desktop reusable pilot

Session: 6296ae3b-4c3b-4de7-adaa-b8fa7c686e15

Selected training rows: 1024, 4096. Requested trials per size: 3. Varied: Training rows (nested prefixes); Independent fresh-fit repetition.

Fixed: 16 float32 features, PCG64 seeds 42/43, 2048 held-out rows, 32 trees, depth <= 8, model seed 314159, n_jobs=1, one untimed prediction warmup and five timed prediction calls per trial.

Recorded host: development-host; evidence: native; CPU: Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz.
Recorded runtime: Python 3.14.7, NumPy 2.5.4, scikit-learn 1.9.1; architecture: ARM64.
Source revision: source-desktop. Full source hashes and runtime thread metadata are in the evidence details.
n_jobs=1 is the forest setting, not a verified whole-process thread limit. GPU inventory does not indicate GPU execution.

Fit timing measures model.fit, excluding data generation, preparation, initialization and external checks. Prediction timing measures one predict_proba call on all 2048 held-out rows, including its output allocation. Warmup, external validation and checkpoint writes are excluded. Shared generation time is session evidence, not a per-trial observation.

## Coverage and individual observations

Times are milliseconds. A trial is one attempted fresh fit. Prediction median summarizes calls within that trial. Non-success measurements are partial evidence, excluded from aggregates.

| Trial | Rows | Repeat | Status | Included | Fit ms | Prediction median ms | Calls | Accuracy % | Baseline % | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1024 | 1 | ok | True | 83.73 | 5.535 | 5 | 94.29 | 50.63 | — |
| 2 | 4096 | 1 | ok | True | 239.6 | 6.328 | 5 | 94.87 | 50.63 | — |
| 3 | 1024 | 2 | ok | True | 77.5 | 4.814 | 5 | 94.29 | 50.63 | — |
| 4 | 4096 | 2 | ok | True | 235.6 | 6.667 | 5 | 94.87 | 50.63 | — |
| 5 | 1024 | 3 | ok | True | 75.96 | 5.74 | 5 | 94.29 | 50.63 | — |
| 6 | 4096 | 3 | ok | True | 238.4 | 6.764 | 5 | 94.87 | 50.63 | — |

## Compatible-case summaries

n/N is successful trials in this group / all requested trials at that size. Mean, median, range and sample SD summarize only the listed trial indices. Prediction aggregates use one median per trial, never all calls pooled together.

| Group | Rows | Trials n/N | Indices | Measure | Mean | Median | Min | Max | Sample SD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6b5ddad20281 | 1024 | 3/3 | 1, 3, 5 | Fit ms | 79.06 | 77.5 | 75.96 | 83.73 | 4.113 |
| 6b5ddad20281 | 1024 | 3/3 | 1, 3, 5 | Per-trial prediction median ms | 5.363 | 5.535 | 4.814 | 5.74 | 0.4864 |
| 6b5ddad20281 | 1024 | 3/3 | 1, 3, 5 | Accuracy % | 94.29 | 94.29 | 94.29 | 94.29 | 0 |
| 6b5ddad20281 | 1024 | 3/3 | 1, 3, 5 | Baseline % | 50.63 | 50.63 | 50.63 | 50.63 | 0 |
| 6b5ddad20281 | 1024 | 3/3 | 1, 3, 5 | Accuracy delta percentage points | 43.65 | 43.65 | 43.65 | 43.65 | 0 |
| 6b5ddad20281 | 4096 | 3/3 | 2, 4, 6 | Fit ms | 237.9 | 238.4 | 235.6 | 239.6 | 2.017 |
| 6b5ddad20281 | 4096 | 3/3 | 2, 4, 6 | Per-trial prediction median ms | 6.586 | 6.667 | 6.328 | 6.764 | 0.2287 |
| 6b5ddad20281 | 4096 | 3/3 | 2, 4, 6 | Accuracy % | 94.87 | 94.87 | 94.87 | 94.87 | 0 |
| 6b5ddad20281 | 4096 | 3/3 | 2, 4, 6 | Baseline % | 50.63 | 50.63 | 50.63 | 50.63 | 0 |
| 6b5ddad20281 | 4096 | 3/3 | 2, 4, 6 | Accuracy delta percentage points | 44.24 | 44.24 | 44.24 | 44.24 | 0 |

## Limits and diagnostics

- Trials are independent executions with fixed data and model seeds, not independent datasets.
- Prediction calls within one fitted model are timing samples, not independent training trials.
- Only successful compatible trials enter aggregates; partial measurements remain visible separately.
- Sample standard deviation describes observed spread, not a confidence interval; it is unknown for n &lt; 2.
- No overall score, ranking, statistical significance or automatic bottleneck diagnosis is inferred.
- Effective power, thermals, background load and thread counts may be unknown; recorded context is not proof of identical conditions.
- Training sizes use nested prefixes; held-out data is reused, never used for training.
- Serial round-major ordering is not randomized counterbalancing. No hard memory limit or deadline is enforced.

## Raw evidence and fixed context

Includes hardware, versions, source identities, dataset hashes, exact recipe, raw timings, per-trial quality and comparison-group conditions. Missing values remain null.

```json
{
  "format": "rf_experiment_summary",
  "version": "1.0",
  "renderer": "rf-experiment-report-1.0",
  "session_id": "6296ae3b-4c3b-4de7-adaa-b8fa7c686e15",
  "question": "How do training size and repeated fresh fits affect RF training time, prediction time and held-out quality?",
  "plan": {
    "format": "rf_experiment_plan",
    "version": "1.0",
    "profile": {
      "format": "rf_experiment_profile",
      "version": "1.0",
      "name": "Desktop reusable pilot",
      "training_sizes": [
        1024,
        4096
      ],
      "trials_per_size": 3,
      "fixed_recipe": {
        "dtype": "float32",
        "layout": "C",
        "max_slots": 9,
        "max_trials_per_size": 3,
        "measurement": {
          "dataset": "rf-linear-labels-v1",
          "evaluation_rows": 2048,
          "evaluation_seed": 43,
          "features": 16,
          "fits": 1,
          "hard_timeout_seconds": null,
          "managed_array_budget": 16777216,
          "managed_array_estimate": {
            "master_and_evaluation": 1198080,
            "prepared_training": 1064960,
            "validation_hash_sort_and_output_scratch": 4194304
          },
          "parameters": {
            "bootstrap": true,
            "ccp_alpha": 0.0,
            "class_weight": null,
            "criterion": "gini",
            "max_depth": 8,
            "max_features": "sqrt",
            "max_leaf_nodes": null,
            "max_samples": null,
            "min_impurity_decrease": 0.0,
            "min_samples_leaf": 1,
            "min_samples_split": 2,
            "min_weight_fraction_leaf": 0.0,
            "monotonic_cst": null,
            "n_estimators": 32,
            "n_jobs": 1,
            "oob_score": false,
            "random_state": 314159,
            "verbose": 0,
            "warm_start": false
          },
          "policy": "rf-training-size-v1",
          "prediction_samples": 5,
          "prediction_warmups": 1,
          "requested_device": "cpu",
          "train_seed": 42,
          "training_rows": [
            1024,
            4096,
            16384
          ],
          "workload": "sklearn_random_forest_classifier:1.0"
        },
        "model": "RandomForestClassifier",
        "order": "serial-round-major",
        "policy": "rf-configurable-size-repeat-v1",
        "required_runtime": {
          "joblib": "1.6.0",
          "scikit-learn": "1.9.1",
          "scipy": "1.18.1",
          "threadpoolctl": "3.7.0"
        }
      }
    },
    "profile_sha256": "22318024ff92fbcf0ad9b32e67b399eb3f38f982d88e3d24980d580b831219da",
    "semantic_sha256": "f131ea25dd832ee55175dae4f9f1a7006fca6e6d75e9a1056eb39fb7ec6dab30",
    "slots": [
      {
        "index": 1,
        "rows": 1024,
        "repetition": 1,
        "case_key": "91f6073dca337ed5425ebee790139190af0c0309e3bef4242e67a3fbb4b9d4eb"
      },
      {
        "index": 2,
        "rows": 4096,
        "repetition": 1,
        "case_key": "1651b4e1d0343faf726932c20c0b3d9b510da00cc82b0802dd91aecdf846e2f0"
      },
      {
        "index": 3,
        "rows": 1024,
        "repetition": 2,
        "case_key": "91f6073dca337ed5425ebee790139190af0c0309e3bef4242e67a3fbb4b9d4eb"
      },
      {
        "index": 4,
        "rows": 4096,
        "repetition": 2,
        "case_key": "1651b4e1d0343faf726932c20c0b3d9b510da00cc82b0802dd91aecdf846e2f0"
      },
      {
        "index": 5,
        "rows": 1024,
        "repetition": 3,
        "case_key": "91f6073dca337ed5425ebee790139190af0c0309e3bef4242e67a3fbb4b9d4eb"
      },
      {
        "index": 6,
        "rows": 4096,
        "repetition": 3,
        "case_key": "1651b4e1d0343faf726932c20c0b3d9b510da00cc82b0802dd91aecdf846e2f0"
      }
    ],
    "capability": {
      "requested_target": "cpu",
      "required_runtime": {
        "scikit-learn": "1.9.1",
        "scipy": "1.18.1",
        "joblib": "1.6.0",
        "threadpoolctl": "3.7.0"
      },
      "status": "not_probed",
      "reason": "Runtime rechecked in worker"
    },
    "estimates": {
      "fits": 6,
      "prediction_calls": 30,
      "warmup_calls": 6,
      "managed_array_bytes": 6457344,
      "managed_array_budget": 16777216,
      "process_memory_limit": null,
      "hard_timeout_seconds": null
    }
  },
  "context": {
    "host_label": "development-host",
    "source_revision": "source-desktop",
    "source_hashes": {
      "hardware_benchmark/__init__.py": "03f8424a32fd231f867381366ca53bad142fb9f6fbf1c7018b736a001e28d329",
      "hardware_benchmark/__main__.py": "ca82e8c5ab6ba899719864de4bb52b0a9e7320e822327e00a9c8b7d2e63478d7",
      "hardware_benchmark/benchmarks/__init__.py": "4e9d9fc8ab9c8c5f4f487ab06f24399fd73d07951cf155eabcf239c1e9a2baf6",
      "hardware_benchmark/benchmarks/cnn.py": "ab25c4c6c47d01e78ffb9c0e65a876e435cddf76d6ecc955274eeaae68d89b62",
      "hardware_benchmark/benchmarks/cnn_config.py": "0a652cf0ec34cb7eaae45645a801801d7ffb7c9c8f74aeff5e9a0e149b76812b",
      "hardware_benchmark/benchmarks/cpu_baseline.py": "55b21c4ca6a4711a5f413961d5f4057d9abc19c62f7436a7109f145a83831301",
      "hardware_benchmark/benchmarks/ml_runtime.py": "7a286fce873940db7dfc76a31d847f085a00369a64ae07dc5180f2cb828ec845",
      "hardware_benchmark/benchmarks/random_forest.py": "836d59d5e4fc1abde8f34f7c1fe9501e438579e07d0ddc066d0bfeba102dcf2d",
      "hardware_benchmark/cli.py": "be807f33fcc3c7fb2cdc355d3caf1b0cad9302d14be7af39ded85ea0d0568a31",
      "hardware_benchmark/cnn_cli.py": "fa31499fa86cb053ebbf99c337330b4a1dccea35be0591bc82e55a0aa508ed4f",
      "hardware_benchmark/comparison_cli.py": "59ab5b10ec0b1f61b458ddbe6f419093fd5e378fcf1fdf0fbdcdb068117f756e",
      "hardware_benchmark/datasets/__init__.py": "5e55fcd49edcc4fc1c378e77cbb0071652b0ad1bd6b11626f2cc6988d7287f91",
      "hardware_benchmark/datasets/cnn.py": "2dd4e9d3d940046f6b8ba8c0cb22e832dda2ce7e944fea5447bdf3a9b8c2fe30",
      "hardware_benchmark/datasets/random_forest.py": "219c42fb5c7e92af6e44eb0eb8ee8e92aee0e837460db382a98011cb05330e37",
      "hardware_benchmark/desktop/__init__.py": "893b31e4cc766731638f6470db276747971ab129fbaab71e3349e38747a70f9f",
      "hardware_benchmark/desktop/__main__.py": "9a00bb36f9da183a052384e91b1c13be3e44239ff4657d08b4a6948efea2f18c",
      "hardware_benchmark/desktop/app.py": "51e0d3f6dfc6dc903b2b622f8d6f0b8e205833b163c0407e1c9214a0d2727a9b",
      "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
      "hardware_benchmark/desktop/custom_controller.py": "250711665cb42e1ced933e435a70c435312b757194be6737e8a237c2fc974ce3",
      "hardware_benchmark/desktop/custom_window.py": "0d214e0fb1ee05c531c6ad2a06d99ffa5534465dc2446311d3ef6e105b41e060",
      "hardware_benchmark/desktop/profiles.py": "f064d51b4b3ff24ae055f7ce185ef3839acf0fa4279dce9c7540f5eeb7c1877e",
      "hardware_benchmark/desktop/session.py": "9fb7c50e2d72dcc6d351fdb8639293a9379e3e35cecef77086600c0af7e553b3",
      "hardware_benchmark/desktop/worker.py": "e84815c6e5cde0a6e8860ed86a80846dec4342018239f1be885c88b7e245447c",
      "hardware_benchmark/discovery/__init__.py": "1cd4ed2a3029ded984c3bad9ace3b618ceee89d9bebb79330dc5f85224d9efaf",
      "hardware_benchmark/discovery/commands.py": "e866c55c7b89ef2a169274972fcc30459f7ecf99513183f05dea918410316e38",
      "hardware_benchmark/discovery/cpu.py": "b093917dca2362f990337b51c10b525bb1fdc4e78730e1065825a777c947bf5c",
      "hardware_benchmark/discovery/devices.py": "18f2b8b9a8ed6ed1d9b29b7f29703ba38e978114e6f27d3fe99ebd1646465d86",
      "hardware_benchmark/discovery/gpu.py": "6e33f375b7c187af92ac43da553a6528ed1b2fcac97665e3956cb9a25884150c",
      "hardware_benchmark/discovery/memory.py": "6ce58a1d8c0f9a4d28f045f1fc7cfc593a00f18f97400d5c8ea8695938363af7",
      "hardware_benchmark/discovery/models.py": "ecea83c8689e511e9d9ec7836763fa75550fd2a0fc604353af821a4e691b0b4f",
      "hardware_benchmark/discovery/report.py": "3efa36c805ac8ba0fe836bd57b176a5d06820cf69af95f30ebbee7261bdd1aff",
      "hardware_benchmark/discovery/validation.py": "f37645fc08ee16493a47020514862b0a056083a1039890876025c6882760fd55",
      "hardware_benchmark/experiments/__init__.py": "c36d0cfbc5ec5e8ad2a8cbfbcb5d6bf15e37f7a6abeaedcb5d35110648d67d25",
      "hardware_benchmark/experiments/cnn.py": "89d1573c23a5995ea86fe8dfc9cfd063179babc34caa796cffa8ce64732d8473",
      "hardware_benchmark/experiments/cnn_plan.py": "c2b7d0da042b0ec1878f9add08f60f44ee51d3244c859038feb04b673bf0a730",
      "hardware_benchmark/experiments/comparison_cases.py": "b9be48abc126c8ac4422fcfc97575278dd7d8f68fddf62fd375f8705f7197b24",
      "hardware_benchmark/experiments/cpu_comparison.py": "9db7d4f4377092d95162e0ccfa7ff4a119f5a68f3112bc0f5e1b32022a179dc2",
      "hardware_benchmark/experiments/rf_comparison.py": "e94a67f0fb8dbac045cd2b7a1b40d94a307bcc6e28f0b0f669a5f479cb122035",
      "hardware_benchmark/experiments/rf_execution.py": "86c1559bb5fb25992cf690e47857d27106b4782c4fca9d6c9d4061d684d1e9d4",
      "hardware_benchmark/experiments/rf_presets.py": "59bbb39979af6b2bade497eaa2f40e52e2744a771d64bcb1c5f0792a3ae016aa",
      "hardware_benchmark/experiments/rf_profiles.py": "8c5c6baf2708ff086baad639baf551117e6e39f08db0ad96b9450d4f73268f0a",
      "hardware_benchmark/experiments/rf_supervisor.py": "661022a0af215cefa7f2179e8ebb69f4b09f8b123f4bfdce63379f189453b574",
      "hardware_benchmark/experiments/rf_worker.py": "3651fe7c8c178494a62f66d6b5f752971b3e3f7387c3546e2502648b4a4c2c3f",
      "hardware_benchmark/presentation/__init__.py": "bb800724c7504045f10cdc7ee739342bca9c65367bf3f32c9e712f8e09509061",
      "hardware_benchmark/presentation/rf_assets.py": "df835b90d5bcd2f1370ca99004383c323d3c0869b0eac8936cb4f9f8d6d90985",
      "hardware_benchmark/presentation/rf_experiment_render.py": "5b2125b480c9543186a5633132b71b0a470987663b40bb7b999c5a1196366df9",
      "hardware_benchmark/presentation/rf_html.py": "be0ab452eff7174ebba7fb3cecb64b84c739a99d37c5b45a08e6097d0fafe4fb",
      "hardware_benchmark/reporting.py": "dea0f2e7ed245b0e5735f312b4239dfcc7c09b470562cebad9c68a3c70a4e12d",
      "hardware_benchmark/reports/__init__.py": "f800dff65db81442fedf1b1a9ec81dcbe348e5e5f5cf358af9de74c268b7f8d9",
      "hardware_benchmark/reports/cnn.py": "b8496c19afbac4e5624a476fcb32c33a81bf8ae636312168f2084813ca4c19f7",
      "hardware_benchmark/reports/comparison.py": "031c1a133559bc6db9ade600cfbf012df0c75ad33feaab5853f47ed90918005b",
      "hardware_benchmark/reports/export.py": "4e6e6e8df08a60420cb2491ab141c75fae8dc2decd2ac6f9d10743b792cd5278",
      "hardware_benchmark/reports/markdown.py": "7a1fc018ebfb64399d5768109ceb9bc683c8cd0a765d34aa66e89bfbf915930f",
      "hardware_benchmark/reports/reader.py": "69e84f17a051a890aa83ddb72c2a58473a8d9fb0023c6e097b8f9eeb1771b1e5",
      "hardware_benchmark/reports/rf_experiment_evidence.py": "169eb1e07a821043351318c69cf9aa5d1298b7be72a1ed8e3ff45329817d5cee",
      "hardware_benchmark/reports/rf_experiment_summary.py": "7f36e969264ca073371f22c45e1f88b020bffc263a5566af04bc56c176ce83c0",
      "hardware_benchmark/reports/rf_summary.py": "246a29b618b16ca9b8a264f29cc411cfe234560315b970ebb8d4ffe258a3814e",
      "hardware_benchmark/reports/rf_validation.py": "469b057ac29fd438bb957b47b0c1e4766b6fce65e4e5bf780773b32359ebc7bd",
      "hardware_benchmark/reports/validation.py": "cab38cfba181837f37c71f33ab53b79ea31151fe05d933b07305771e80cc1663",
      "hardware_benchmark/rf_cli.py": "098680dca1460f4c63b5d4675d5c7ead07687fb1348f84fcb2fca1c71a3e36d5",
      "hardware_benchmark/rf_experiment_cli.py": "1dc2744d47e8ea2fcbcc62f3549b8c497fb68ee975689eabb33bf8ce00ddd641",
      "hardware_benchmark/storage.py": "e32a44544b28ff604cf622db81faf4829c79dc66a301e3714ada08b4b64d9dbe"
    },
    "provenance": "native",
    "hardware": {
      "schema_version": "0.1",
      "collected_at": "2026-10-20T18:07:34.529518+00:00",
      "system": {
        "operating_system": "Windows",
        "os_release": "11",
        "architecture": "ARM64",
        "python_version": "3.14.7",
        "physical_cpu_core_count": 12,
        "logical_cpu_count": 12
      },
      "devices": [
        {
          "device_id": "cpu_0",
          "name": "Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz",
          "manufacturer": "Qualcomm Technologies Inc",
          "sources": [
            "windows_cim"
          ],
          "device_type": "cpu",
          "attributes": {
            "scope": "package",
            "physical_core_count": 12,
            "logical_processor_count": 12
          }
        },
        {
          "device_id": "gpu_0",
          "name": "Qualcomm(R) Adreno(TM) X1-85 GPU",
          "manufacturer": "Qualcomm Incorporated",
          "sources": [
            "windows_cim"
          ],
          "device_type": "gpu",
          "attributes": {
            "integrated": null,
            "driver_name": null,
            "driver_version": "31.0.133.1",
            "pci_address": null
          }
        },
        {
          "device_id": "memory_0",
          "name": "System memory",
          "manufacturer": null,
          "sources": [
            "psutil.virtual_memory"
          ],
          "device_type": "memory",
          "attributes": {
            "memory_role": "system",
            "total_bytes": 16757260288
          }
        }
      ],
      "collection_results": {
        "cpu": {
          "status": "ok",
          "message": null
        },
        "gpu": {
          "status": "ok",
          "message": null
        },
        "memory": {
          "status": "ok",
          "message": null
        }
      }
    },
    "runtime": {
      "versions": {
        "application": "0.1.0",
        "python": "3.14.7",
        "interpreter": "MSC v.1944 64 bit (AMD64)",
        "architecture": "ARM64",
        "numpy": "2.5.4",
        "scikit-learn": "1.9.1",
        "scipy": "1.18.1",
        "joblib": "1.6.0",
        "threadpoolctl": "3.7.0",
        "narwhals": "2.27.1",
        "cloudpickle": "3.1.2"
      },
      "thread_environment": {
        "OMP_NUM_THREADS": null,
        "OPENBLAS_NUM_THREADS": null,
        "MKL_NUM_THREADS": null,
        "NUMEXPR_NUM_THREADS": null
      },
      "threadpools": [
        {
          "user_api": "blas",
          "internal_api": "openblas",
          "num_threads": 12,
          "prefix": "libscipy_openblas",
          "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
          "version": "0.3.34.106.0",
          "threading_layer": "pthreads",
          "architecture": "Haswell"
        },
        {
          "user_api": "openmp",
          "internal_api": "openmp",
          "num_threads": 12,
          "prefix": "vcomp",
          "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\sklearn\\.libs\\vcomp140.dll",
          "version": null
        },
        {
          "user_api": "blas",
          "internal_api": "openblas",
          "num_threads": 12,
          "prefix": "libscipy_openblas",
          "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
          "version": "0.3.31.dev",
          "threading_layer": "pthreads",
          "architecture": "Haswell"
        }
      ]
    },
    "recipe": {
      "policy": "rf-training-size-v1",
      "workload": "sklearn_random_forest_classifier:1.0",
      "dataset": "rf-linear-labels-v1",
      "training_rows": [
        1024,
        4096,
        16384
      ],
      "features": 16,
      "evaluation_rows": 2048,
      "train_seed": 42,
      "evaluation_seed": 43,
      "parameters": {
        "n_estimators": 32,
        "criterion": "gini",
        "max_depth": 8,
        "min_samples_split": 2,
        "min_samples_leaf": 1,
        "min_weight_fraction_leaf": 0.0,
        "max_features": "sqrt",
        "max_leaf_nodes": null,
        "min_impurity_decrease": 0.0,
        "bootstrap": true,
        "oob_score": false,
        "n_jobs": 1,
        "random_state": 314159,
        "verbose": 0,
        "warm_start": false,
        "class_weight": null,
        "ccp_alpha": 0.0,
        "max_samples": null,
        "monotonic_cst": null
      },
      "prediction_warmups": 1,
      "prediction_samples": 5,
      "fits": 1,
      "managed_array_budget": 16777216,
      "managed_array_estimate": {
        "master_and_evaluation": 1198080,
        "prepared_training": 1064960,
        "validation_hash_sort_and_output_scratch": 4194304
      },
      "requested_device": "cpu",
      "hard_timeout_seconds": null
    }
  },
  "datasets": {
    "generation_seconds": 0.002023900000494905,
    "training": {
      "1024": {
        "recipe": "rf-linear-labels-v1",
        "rng": "PCG64",
        "seed": 42,
        "numpy": "2.5.4",
        "rows": 1024,
        "features": 16,
        "x_dtype": "<f4",
        "y_dtype": "|u1",
        "layout": "C",
        "x_sha256": "a106de53bc8f4fb45dc3b283453cd0824fd0d25a268ede80f3dd1dfd42053966",
        "y_sha256": "de521d347597eae388f092f09866efc54c9511a8813fad283981894f38cc60c3",
        "class_counts": [
          527,
          497
        ]
      },
      "4096": {
        "recipe": "rf-linear-labels-v1",
        "rng": "PCG64",
        "seed": 42,
        "numpy": "2.5.4",
        "rows": 4096,
        "features": 16,
        "x_dtype": "<f4",
        "y_dtype": "|u1",
        "layout": "C",
        "x_sha256": "6b88d9e9e4cb6331a07afdf9505f17e9812e2b5ba136e69ae66fc0febcc6f329",
        "y_sha256": "9276eed91816052785bd79d12f8871f5ba17d21b10e6d06956ece5e917e44ed6",
        "class_counts": [
          2091,
          2005
        ]
      }
    },
    "evaluation": {
      "recipe": "rf-linear-labels-v1",
      "rng": "PCG64",
      "seed": 43,
      "numpy": "2.5.4",
      "rows": 2048,
      "features": 16,
      "x_dtype": "<f4",
      "y_dtype": "|u1",
      "layout": "C",
      "x_sha256": "06e520ae82824ea39f4645c3d74b09e0f2677d5e7a019a18b382fd88fc71e40f",
      "y_sha256": "80f7bf6b7f1406ae005b55fdf663f6d600aeeb0ec74f6fdf3348e69ad708916f",
      "class_counts": [
        1037,
        1011
      ]
    }
  },
  "varied": [
    "Training rows (nested prefixes)",
    "Independent fresh-fit repetition"
  ],
  "limitations": [
    "Trials are independent executions with fixed data and model seeds, not independent datasets.",
    "Prediction calls within one fitted model are timing samples, not independent training trials.",
    "Only successful compatible trials enter aggregates; partial measurements remain visible separately.",
    "Sample standard deviation describes observed spread, not a confidence interval; it is unknown for n < 2.",
    "No overall score, ranking, statistical significance or automatic bottleneck diagnosis is inferred.",
    "Effective power, thermals, background load and thread counts may be unknown; recorded context is not proof of identical conditions.",
    "Training sizes use nested prefixes; held-out data is reused, never used for training.",
    "Serial round-major ordering is not randomized counterbalancing. No hard memory limit or deadline is enforced."
  ],
  "warnings": [],
  "trials": [
    {
      "index": 1,
      "rows": 1024,
      "repetition": 1,
      "case_key": "91f6073dca337ed5425ebee790139190af0c0309e3bef4242e67a3fbb4b9d4eb",
      "attempt_id": "3b692732-3272-48d9-9f40-672280b17727",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-1.json",
      "sha256": "e0c290b055702128effbc5dd6a0500a1329c02162c0a35dafffc9772cd503e12",
      "group": "6b5ddad202811c6fb56c609089f505f3ca01f51fd97fc7950fcfdae574b2af9e",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "6296ae3b-4c3b-4de7-adaa-b8fa7c686e15",
        "case_id": "train-1024",
        "trial_id": "9999ce1f-d667-48e1-9437-20823ed4550b",
        "rows": 1024,
        "started_at": "2026-10-20T18:07:39.308123+00:00",
        "finished_at": "2026-10-20T18:07:39.440169+00:00",
        "context": {
          "host_label": "development-host",
          "source_revision": "source-desktop",
          "source_hashes": {
            "hardware_benchmark/__init__.py": "03f8424a32fd231f867381366ca53bad142fb9f6fbf1c7018b736a001e28d329",
            "hardware_benchmark/__main__.py": "ca82e8c5ab6ba899719864de4bb52b0a9e7320e822327e00a9c8b7d2e63478d7",
            "hardware_benchmark/benchmarks/__init__.py": "4e9d9fc8ab9c8c5f4f487ab06f24399fd73d07951cf155eabcf239c1e9a2baf6",
            "hardware_benchmark/benchmarks/cnn.py": "ab25c4c6c47d01e78ffb9c0e65a876e435cddf76d6ecc955274eeaae68d89b62",
            "hardware_benchmark/benchmarks/cnn_config.py": "0a652cf0ec34cb7eaae45645a801801d7ffb7c9c8f74aeff5e9a0e149b76812b",
            "hardware_benchmark/benchmarks/cpu_baseline.py": "55b21c4ca6a4711a5f413961d5f4057d9abc19c62f7436a7109f145a83831301",
            "hardware_benchmark/benchmarks/ml_runtime.py": "7a286fce873940db7dfc76a31d847f085a00369a64ae07dc5180f2cb828ec845",
            "hardware_benchmark/benchmarks/random_forest.py": "836d59d5e4fc1abde8f34f7c1fe9501e438579e07d0ddc066d0bfeba102dcf2d",
            "hardware_benchmark/cli.py": "be807f33fcc3c7fb2cdc355d3caf1b0cad9302d14be7af39ded85ea0d0568a31",
            "hardware_benchmark/cnn_cli.py": "fa31499fa86cb053ebbf99c337330b4a1dccea35be0591bc82e55a0aa508ed4f",
            "hardware_benchmark/comparison_cli.py": "59ab5b10ec0b1f61b458ddbe6f419093fd5e378fcf1fdf0fbdcdb068117f756e",
            "hardware_benchmark/datasets/__init__.py": "5e55fcd49edcc4fc1c378e77cbb0071652b0ad1bd6b11626f2cc6988d7287f91",
            "hardware_benchmark/datasets/cnn.py": "2dd4e9d3d940046f6b8ba8c0cb22e832dda2ce7e944fea5447bdf3a9b8c2fe30",
            "hardware_benchmark/datasets/random_forest.py": "219c42fb5c7e92af6e44eb0eb8ee8e92aee0e837460db382a98011cb05330e37",
            "hardware_benchmark/desktop/__init__.py": "893b31e4cc766731638f6470db276747971ab129fbaab71e3349e38747a70f9f",
            "hardware_benchmark/desktop/__main__.py": "9a00bb36f9da183a052384e91b1c13be3e44239ff4657d08b4a6948efea2f18c",
            "hardware_benchmark/desktop/app.py": "51e0d3f6dfc6dc903b2b622f8d6f0b8e205833b163c0407e1c9214a0d2727a9b",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "250711665cb42e1ced933e435a70c435312b757194be6737e8a237c2fc974ce3",
            "hardware_benchmark/desktop/custom_window.py": "0d214e0fb1ee05c531c6ad2a06d99ffa5534465dc2446311d3ef6e105b41e060",
            "hardware_benchmark/desktop/profiles.py": "f064d51b4b3ff24ae055f7ce185ef3839acf0fa4279dce9c7540f5eeb7c1877e",
            "hardware_benchmark/desktop/session.py": "9fb7c50e2d72dcc6d351fdb8639293a9379e3e35cecef77086600c0af7e553b3",
            "hardware_benchmark/desktop/worker.py": "e84815c6e5cde0a6e8860ed86a80846dec4342018239f1be885c88b7e245447c",
            "hardware_benchmark/discovery/__init__.py": "1cd4ed2a3029ded984c3bad9ace3b618ceee89d9bebb79330dc5f85224d9efaf",
            "hardware_benchmark/discovery/commands.py": "e866c55c7b89ef2a169274972fcc30459f7ecf99513183f05dea918410316e38",
            "hardware_benchmark/discovery/cpu.py": "b093917dca2362f990337b51c10b525bb1fdc4e78730e1065825a777c947bf5c",
            "hardware_benchmark/discovery/devices.py": "18f2b8b9a8ed6ed1d9b29b7f29703ba38e978114e6f27d3fe99ebd1646465d86",
            "hardware_benchmark/discovery/gpu.py": "6e33f375b7c187af92ac43da553a6528ed1b2fcac97665e3956cb9a25884150c",
            "hardware_benchmark/discovery/memory.py": "6ce58a1d8c0f9a4d28f045f1fc7cfc593a00f18f97400d5c8ea8695938363af7",
            "hardware_benchmark/discovery/models.py": "ecea83c8689e511e9d9ec7836763fa75550fd2a0fc604353af821a4e691b0b4f",
            "hardware_benchmark/discovery/report.py": "3efa36c805ac8ba0fe836bd57b176a5d06820cf69af95f30ebbee7261bdd1aff",
            "hardware_benchmark/discovery/validation.py": "f37645fc08ee16493a47020514862b0a056083a1039890876025c6882760fd55",
            "hardware_benchmark/experiments/__init__.py": "c36d0cfbc5ec5e8ad2a8cbfbcb5d6bf15e37f7a6abeaedcb5d35110648d67d25",
            "hardware_benchmark/experiments/cnn.py": "89d1573c23a5995ea86fe8dfc9cfd063179babc34caa796cffa8ce64732d8473",
            "hardware_benchmark/experiments/cnn_plan.py": "c2b7d0da042b0ec1878f9add08f60f44ee51d3244c859038feb04b673bf0a730",
            "hardware_benchmark/experiments/comparison_cases.py": "b9be48abc126c8ac4422fcfc97575278dd7d8f68fddf62fd375f8705f7197b24",
            "hardware_benchmark/experiments/cpu_comparison.py": "9db7d4f4377092d95162e0ccfa7ff4a119f5a68f3112bc0f5e1b32022a179dc2",
            "hardware_benchmark/experiments/rf_comparison.py": "e94a67f0fb8dbac045cd2b7a1b40d94a307bcc6e28f0b0f669a5f479cb122035",
            "hardware_benchmark/experiments/rf_execution.py": "86c1559bb5fb25992cf690e47857d27106b4782c4fca9d6c9d4061d684d1e9d4",
            "hardware_benchmark/experiments/rf_presets.py": "59bbb39979af6b2bade497eaa2f40e52e2744a771d64bcb1c5f0792a3ae016aa",
            "hardware_benchmark/experiments/rf_profiles.py": "8c5c6baf2708ff086baad639baf551117e6e39f08db0ad96b9450d4f73268f0a",
            "hardware_benchmark/experiments/rf_supervisor.py": "661022a0af215cefa7f2179e8ebb69f4b09f8b123f4bfdce63379f189453b574",
            "hardware_benchmark/experiments/rf_worker.py": "3651fe7c8c178494a62f66d6b5f752971b3e3f7387c3546e2502648b4a4c2c3f",
            "hardware_benchmark/presentation/__init__.py": "bb800724c7504045f10cdc7ee739342bca9c65367bf3f32c9e712f8e09509061",
            "hardware_benchmark/presentation/rf_assets.py": "df835b90d5bcd2f1370ca99004383c323d3c0869b0eac8936cb4f9f8d6d90985",
            "hardware_benchmark/presentation/rf_experiment_render.py": "5b2125b480c9543186a5633132b71b0a470987663b40bb7b999c5a1196366df9",
            "hardware_benchmark/presentation/rf_html.py": "be0ab452eff7174ebba7fb3cecb64b84c739a99d37c5b45a08e6097d0fafe4fb",
            "hardware_benchmark/reporting.py": "dea0f2e7ed245b0e5735f312b4239dfcc7c09b470562cebad9c68a3c70a4e12d",
            "hardware_benchmark/reports/__init__.py": "f800dff65db81442fedf1b1a9ec81dcbe348e5e5f5cf358af9de74c268b7f8d9",
            "hardware_benchmark/reports/cnn.py": "b8496c19afbac4e5624a476fcb32c33a81bf8ae636312168f2084813ca4c19f7",
            "hardware_benchmark/reports/comparison.py": "031c1a133559bc6db9ade600cfbf012df0c75ad33feaab5853f47ed90918005b",
            "hardware_benchmark/reports/export.py": "4e6e6e8df08a60420cb2491ab141c75fae8dc2decd2ac6f9d10743b792cd5278",
            "hardware_benchmark/reports/markdown.py": "7a1fc018ebfb64399d5768109ceb9bc683c8cd0a765d34aa66e89bfbf915930f",
            "hardware_benchmark/reports/reader.py": "69e84f17a051a890aa83ddb72c2a58473a8d9fb0023c6e097b8f9eeb1771b1e5",
            "hardware_benchmark/reports/rf_experiment_evidence.py": "169eb1e07a821043351318c69cf9aa5d1298b7be72a1ed8e3ff45329817d5cee",
            "hardware_benchmark/reports/rf_experiment_summary.py": "7f36e969264ca073371f22c45e1f88b020bffc263a5566af04bc56c176ce83c0",
            "hardware_benchmark/reports/rf_summary.py": "246a29b618b16ca9b8a264f29cc411cfe234560315b970ebb8d4ffe258a3814e",
            "hardware_benchmark/reports/rf_validation.py": "469b057ac29fd438bb957b47b0c1e4766b6fce65e4e5bf780773b32359ebc7bd",
            "hardware_benchmark/reports/validation.py": "cab38cfba181837f37c71f33ab53b79ea31151fe05d933b07305771e80cc1663",
            "hardware_benchmark/rf_cli.py": "098680dca1460f4c63b5d4675d5c7ead07687fb1348f84fcb2fca1c71a3e36d5",
            "hardware_benchmark/rf_experiment_cli.py": "1dc2744d47e8ea2fcbcc62f3549b8c497fb68ee975689eabb33bf8ce00ddd641",
            "hardware_benchmark/storage.py": "e32a44544b28ff604cf622db81faf4829c79dc66a301e3714ada08b4b64d9dbe"
          },
          "provenance": "native",
          "hardware": {
            "schema_version": "0.1",
            "collected_at": "2026-10-20T18:07:34.529518+00:00",
            "system": {
              "operating_system": "Windows",
              "os_release": "11",
              "architecture": "ARM64",
              "python_version": "3.14.7",
              "physical_cpu_core_count": 12,
              "logical_cpu_count": 12
            },
            "devices": [
              {
                "device_id": "cpu_0",
                "name": "Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz",
                "manufacturer": "Qualcomm Technologies Inc",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "cpu",
                "attributes": {
                  "scope": "package",
                  "physical_core_count": 12,
                  "logical_processor_count": 12
                }
              },
              {
                "device_id": "gpu_0",
                "name": "Qualcomm(R) Adreno(TM) X1-85 GPU",
                "manufacturer": "Qualcomm Incorporated",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "gpu",
                "attributes": {
                  "integrated": null,
                  "driver_name": null,
                  "driver_version": "31.0.133.1",
                  "pci_address": null
                }
              },
              {
                "device_id": "memory_0",
                "name": "System memory",
                "manufacturer": null,
                "sources": [
                  "psutil.virtual_memory"
                ],
                "device_type": "memory",
                "attributes": {
                  "memory_role": "system",
                  "total_bytes": 16757260288
                }
              }
            ],
            "collection_results": {
              "cpu": {
                "status": "ok",
                "message": null
              },
              "gpu": {
                "status": "ok",
                "message": null
              },
              "memory": {
                "status": "ok",
                "message": null
              }
            }
          },
          "runtime": {
            "versions": {
              "application": "0.1.0",
              "python": "3.14.7",
              "interpreter": "MSC v.1944 64 bit (AMD64)",
              "architecture": "ARM64",
              "numpy": "2.5.4",
              "scikit-learn": "1.9.1",
              "scipy": "1.18.1",
              "joblib": "1.6.0",
              "threadpoolctl": "3.7.0",
              "narwhals": "2.27.1",
              "cloudpickle": "3.1.2"
            },
            "thread_environment": {
              "OMP_NUM_THREADS": null,
              "OPENBLAS_NUM_THREADS": null,
              "MKL_NUM_THREADS": null,
              "NUMEXPR_NUM_THREADS": null
            },
            "threadpools": [
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
                "version": "0.3.31.dev",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              }
            ]
          },
          "recipe": {
            "policy": "rf-training-size-v1",
            "workload": "sklearn_random_forest_classifier:1.0",
            "dataset": "rf-linear-labels-v1",
            "training_rows": [
              1024,
              4096,
              16384
            ],
            "features": 16,
            "evaluation_rows": 2048,
            "train_seed": 42,
            "evaluation_seed": 43,
            "parameters": {
              "n_estimators": 32,
              "criterion": "gini",
              "max_depth": 8,
              "min_samples_split": 2,
              "min_samples_leaf": 1,
              "min_weight_fraction_leaf": 0.0,
              "max_features": "sqrt",
              "max_leaf_nodes": null,
              "min_impurity_decrease": 0.0,
              "bootstrap": true,
              "oob_score": false,
              "n_jobs": 1,
              "random_state": 314159,
              "verbose": 0,
              "warm_start": false,
              "class_weight": null,
              "ccp_alpha": 0.0,
              "max_samples": null,
              "monotonic_cst": null
            },
            "prediction_warmups": 1,
            "prediction_samples": 5,
            "fits": 1,
            "managed_array_budget": 16777216,
            "managed_array_estimate": {
              "master_and_evaluation": 1198080,
              "prepared_training": 1064960,
              "validation_hash_sort_and_output_scratch": 4194304
            },
            "requested_device": "cpu",
            "hard_timeout_seconds": null
          }
        },
        "status": "ok",
        "phase": "complete",
        "reason": null,
        "warnings": [],
        "training": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 42,
          "numpy": "2.5.4",
          "rows": 1024,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "a106de53bc8f4fb45dc3b283453cd0824fd0d25a268ede80f3dd1dfd42053966",
          "y_sha256": "de521d347597eae388f092f09866efc54c9511a8813fad283981894f38cc60c3",
          "class_counts": [
            527,
            497
          ]
        },
        "evaluation": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 43,
          "numpy": "2.5.4",
          "rows": 2048,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "06e520ae82824ea39f4645c3d74b09e0f2677d5e7a019a18b382fd88fc71e40f",
          "y_sha256": "80f7bf6b7f1406ae005b55fdf663f6d600aeeb0ec74f6fdf3348e69ad708916f",
          "class_counts": [
            1037,
            1011
          ]
        },
        "parameters": {
          "bootstrap": true,
          "ccp_alpha": 0.0,
          "class_weight": null,
          "criterion": "gini",
          "max_depth": 8,
          "max_features": "sqrt",
          "max_leaf_nodes": null,
          "max_samples": null,
          "min_impurity_decrease": 0.0,
          "min_samples_leaf": 1,
          "min_samples_split": 2,
          "min_weight_fraction_leaf": 0.0,
          "monotonic_cst": null,
          "n_estimators": 32,
          "n_jobs": 1,
          "oob_score": false,
          "random_state": 314159,
          "verbose": 0,
          "warm_start": false
        },
        "structure": {
          "classes": [
            0,
            1
          ],
          "trees": 32,
          "nodes": 3766,
          "max_depth": 8
        },
        "stages": {
          "preparation": {
            "samples_seconds": [
              1.85999961104244e-05
            ],
            "mean_seconds": 1.85999961104244e-05,
            "median_seconds": 1.85999961104244e-05,
            "minimum_seconds": 1.85999961104244e-05,
            "maximum_seconds": 1.85999961104244e-05
          },
          "initialization": {
            "samples_seconds": [
              3.399999695830047e-05
            ],
            "mean_seconds": 3.399999695830047e-05,
            "median_seconds": 3.399999695830047e-05,
            "minimum_seconds": 3.399999695830047e-05,
            "maximum_seconds": 3.399999695830047e-05
          },
          "training": {
            "samples_seconds": [
              0.08372540000709705
            ],
            "mean_seconds": 0.08372540000709705,
            "median_seconds": 0.08372540000709705,
            "minimum_seconds": 0.08372540000709705,
            "maximum_seconds": 0.08372540000709705
          },
          "prediction": {
            "samples_seconds": [
              0.006348099996102974,
              0.004967499990016222,
              0.005534599986276589,
              0.005849999986821786,
              0.0052254000038374215
            ],
            "mean_seconds": 0.005585119992610998,
            "median_seconds": 0.005534599986276589,
            "minimum_seconds": 0.004967499990016222,
            "maximum_seconds": 0.006348099996102974
          },
          "evaluation": {
            "samples_seconds": [
              0.0002710999979171902
            ],
            "mean_seconds": 0.0002710999979171902,
            "median_seconds": 0.0002710999979171902,
            "minimum_seconds": 0.0002710999979171902,
            "maximum_seconds": 0.0002710999979171902
          }
        },
        "quality": {
          "correct": 1931,
          "evaluated": 2048,
          "confusion": [
            [
              993,
              44
            ],
            [
              73,
              938
            ]
          ],
          "accuracy": 0.94287109375,
          "baseline_class": 0,
          "baseline_correct": 1037,
          "baseline_accuracy": 0.50634765625,
          "accuracy_delta": 0.4365234375
        },
        "output_sha256": "3dacb45d3e69bc73e2bff2e428f5304cb2d7402b52238ec2781586ee3c42c3f6",
        "validated_outputs": 6
      }
    },
    {
      "index": 2,
      "rows": 4096,
      "repetition": 1,
      "case_key": "1651b4e1d0343faf726932c20c0b3d9b510da00cc82b0802dd91aecdf846e2f0",
      "attempt_id": "6bb8f336-40c7-4dfe-8789-fd99a7bc0b66",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-2.json",
      "sha256": "12038582551a6733a0d738bbfa139114c2274c3048c141eddfb6e79d9197c571",
      "group": "6b5ddad202811c6fb56c609089f505f3ca01f51fd97fc7950fcfdae574b2af9e",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "6296ae3b-4c3b-4de7-adaa-b8fa7c686e15",
        "case_id": "train-4096",
        "trial_id": "50cf42d1-1263-434c-ae5d-c4e5058519e2",
        "rows": 4096,
        "started_at": "2026-10-20T18:07:39.458156+00:00",
        "finished_at": "2026-10-20T18:07:39.750851+00:00",
        "context": {
          "host_label": "development-host",
          "source_revision": "source-desktop",
          "source_hashes": {
            "hardware_benchmark/__init__.py": "03f8424a32fd231f867381366ca53bad142fb9f6fbf1c7018b736a001e28d329",
            "hardware_benchmark/__main__.py": "ca82e8c5ab6ba899719864de4bb52b0a9e7320e822327e00a9c8b7d2e63478d7",
            "hardware_benchmark/benchmarks/__init__.py": "4e9d9fc8ab9c8c5f4f487ab06f24399fd73d07951cf155eabcf239c1e9a2baf6",
            "hardware_benchmark/benchmarks/cnn.py": "ab25c4c6c47d01e78ffb9c0e65a876e435cddf76d6ecc955274eeaae68d89b62",
            "hardware_benchmark/benchmarks/cnn_config.py": "0a652cf0ec34cb7eaae45645a801801d7ffb7c9c8f74aeff5e9a0e149b76812b",
            "hardware_benchmark/benchmarks/cpu_baseline.py": "55b21c4ca6a4711a5f413961d5f4057d9abc19c62f7436a7109f145a83831301",
            "hardware_benchmark/benchmarks/ml_runtime.py": "7a286fce873940db7dfc76a31d847f085a00369a64ae07dc5180f2cb828ec845",
            "hardware_benchmark/benchmarks/random_forest.py": "836d59d5e4fc1abde8f34f7c1fe9501e438579e07d0ddc066d0bfeba102dcf2d",
            "hardware_benchmark/cli.py": "be807f33fcc3c7fb2cdc355d3caf1b0cad9302d14be7af39ded85ea0d0568a31",
            "hardware_benchmark/cnn_cli.py": "fa31499fa86cb053ebbf99c337330b4a1dccea35be0591bc82e55a0aa508ed4f",
            "hardware_benchmark/comparison_cli.py": "59ab5b10ec0b1f61b458ddbe6f419093fd5e378fcf1fdf0fbdcdb068117f756e",
            "hardware_benchmark/datasets/__init__.py": "5e55fcd49edcc4fc1c378e77cbb0071652b0ad1bd6b11626f2cc6988d7287f91",
            "hardware_benchmark/datasets/cnn.py": "2dd4e9d3d940046f6b8ba8c0cb22e832dda2ce7e944fea5447bdf3a9b8c2fe30",
            "hardware_benchmark/datasets/random_forest.py": "219c42fb5c7e92af6e44eb0eb8ee8e92aee0e837460db382a98011cb05330e37",
            "hardware_benchmark/desktop/__init__.py": "893b31e4cc766731638f6470db276747971ab129fbaab71e3349e38747a70f9f",
            "hardware_benchmark/desktop/__main__.py": "9a00bb36f9da183a052384e91b1c13be3e44239ff4657d08b4a6948efea2f18c",
            "hardware_benchmark/desktop/app.py": "51e0d3f6dfc6dc903b2b622f8d6f0b8e205833b163c0407e1c9214a0d2727a9b",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "250711665cb42e1ced933e435a70c435312b757194be6737e8a237c2fc974ce3",
            "hardware_benchmark/desktop/custom_window.py": "0d214e0fb1ee05c531c6ad2a06d99ffa5534465dc2446311d3ef6e105b41e060",
            "hardware_benchmark/desktop/profiles.py": "f064d51b4b3ff24ae055f7ce185ef3839acf0fa4279dce9c7540f5eeb7c1877e",
            "hardware_benchmark/desktop/session.py": "9fb7c50e2d72dcc6d351fdb8639293a9379e3e35cecef77086600c0af7e553b3",
            "hardware_benchmark/desktop/worker.py": "e84815c6e5cde0a6e8860ed86a80846dec4342018239f1be885c88b7e245447c",
            "hardware_benchmark/discovery/__init__.py": "1cd4ed2a3029ded984c3bad9ace3b618ceee89d9bebb79330dc5f85224d9efaf",
            "hardware_benchmark/discovery/commands.py": "e866c55c7b89ef2a169274972fcc30459f7ecf99513183f05dea918410316e38",
            "hardware_benchmark/discovery/cpu.py": "b093917dca2362f990337b51c10b525bb1fdc4e78730e1065825a777c947bf5c",
            "hardware_benchmark/discovery/devices.py": "18f2b8b9a8ed6ed1d9b29b7f29703ba38e978114e6f27d3fe99ebd1646465d86",
            "hardware_benchmark/discovery/gpu.py": "6e33f375b7c187af92ac43da553a6528ed1b2fcac97665e3956cb9a25884150c",
            "hardware_benchmark/discovery/memory.py": "6ce58a1d8c0f9a4d28f045f1fc7cfc593a00f18f97400d5c8ea8695938363af7",
            "hardware_benchmark/discovery/models.py": "ecea83c8689e511e9d9ec7836763fa75550fd2a0fc604353af821a4e691b0b4f",
            "hardware_benchmark/discovery/report.py": "3efa36c805ac8ba0fe836bd57b176a5d06820cf69af95f30ebbee7261bdd1aff",
            "hardware_benchmark/discovery/validation.py": "f37645fc08ee16493a47020514862b0a056083a1039890876025c6882760fd55",
            "hardware_benchmark/experiments/__init__.py": "c36d0cfbc5ec5e8ad2a8cbfbcb5d6bf15e37f7a6abeaedcb5d35110648d67d25",
            "hardware_benchmark/experiments/cnn.py": "89d1573c23a5995ea86fe8dfc9cfd063179babc34caa796cffa8ce64732d8473",
            "hardware_benchmark/experiments/cnn_plan.py": "c2b7d0da042b0ec1878f9add08f60f44ee51d3244c859038feb04b673bf0a730",
            "hardware_benchmark/experiments/comparison_cases.py": "b9be48abc126c8ac4422fcfc97575278dd7d8f68fddf62fd375f8705f7197b24",
            "hardware_benchmark/experiments/cpu_comparison.py": "9db7d4f4377092d95162e0ccfa7ff4a119f5a68f3112bc0f5e1b32022a179dc2",
            "hardware_benchmark/experiments/rf_comparison.py": "e94a67f0fb8dbac045cd2b7a1b40d94a307bcc6e28f0b0f669a5f479cb122035",
            "hardware_benchmark/experiments/rf_execution.py": "86c1559bb5fb25992cf690e47857d27106b4782c4fca9d6c9d4061d684d1e9d4",
            "hardware_benchmark/experiments/rf_presets.py": "59bbb39979af6b2bade497eaa2f40e52e2744a771d64bcb1c5f0792a3ae016aa",
            "hardware_benchmark/experiments/rf_profiles.py": "8c5c6baf2708ff086baad639baf551117e6e39f08db0ad96b9450d4f73268f0a",
            "hardware_benchmark/experiments/rf_supervisor.py": "661022a0af215cefa7f2179e8ebb69f4b09f8b123f4bfdce63379f189453b574",
            "hardware_benchmark/experiments/rf_worker.py": "3651fe7c8c178494a62f66d6b5f752971b3e3f7387c3546e2502648b4a4c2c3f",
            "hardware_benchmark/presentation/__init__.py": "bb800724c7504045f10cdc7ee739342bca9c65367bf3f32c9e712f8e09509061",
            "hardware_benchmark/presentation/rf_assets.py": "df835b90d5bcd2f1370ca99004383c323d3c0869b0eac8936cb4f9f8d6d90985",
            "hardware_benchmark/presentation/rf_experiment_render.py": "5b2125b480c9543186a5633132b71b0a470987663b40bb7b999c5a1196366df9",
            "hardware_benchmark/presentation/rf_html.py": "be0ab452eff7174ebba7fb3cecb64b84c739a99d37c5b45a08e6097d0fafe4fb",
            "hardware_benchmark/reporting.py": "dea0f2e7ed245b0e5735f312b4239dfcc7c09b470562cebad9c68a3c70a4e12d",
            "hardware_benchmark/reports/__init__.py": "f800dff65db81442fedf1b1a9ec81dcbe348e5e5f5cf358af9de74c268b7f8d9",
            "hardware_benchmark/reports/cnn.py": "b8496c19afbac4e5624a476fcb32c33a81bf8ae636312168f2084813ca4c19f7",
            "hardware_benchmark/reports/comparison.py": "031c1a133559bc6db9ade600cfbf012df0c75ad33feaab5853f47ed90918005b",
            "hardware_benchmark/reports/export.py": "4e6e6e8df08a60420cb2491ab141c75fae8dc2decd2ac6f9d10743b792cd5278",
            "hardware_benchmark/reports/markdown.py": "7a1fc018ebfb64399d5768109ceb9bc683c8cd0a765d34aa66e89bfbf915930f",
            "hardware_benchmark/reports/reader.py": "69e84f17a051a890aa83ddb72c2a58473a8d9fb0023c6e097b8f9eeb1771b1e5",
            "hardware_benchmark/reports/rf_experiment_evidence.py": "169eb1e07a821043351318c69cf9aa5d1298b7be72a1ed8e3ff45329817d5cee",
            "hardware_benchmark/reports/rf_experiment_summary.py": "7f36e969264ca073371f22c45e1f88b020bffc263a5566af04bc56c176ce83c0",
            "hardware_benchmark/reports/rf_summary.py": "246a29b618b16ca9b8a264f29cc411cfe234560315b970ebb8d4ffe258a3814e",
            "hardware_benchmark/reports/rf_validation.py": "469b057ac29fd438bb957b47b0c1e4766b6fce65e4e5bf780773b32359ebc7bd",
            "hardware_benchmark/reports/validation.py": "cab38cfba181837f37c71f33ab53b79ea31151fe05d933b07305771e80cc1663",
            "hardware_benchmark/rf_cli.py": "098680dca1460f4c63b5d4675d5c7ead07687fb1348f84fcb2fca1c71a3e36d5",
            "hardware_benchmark/rf_experiment_cli.py": "1dc2744d47e8ea2fcbcc62f3549b8c497fb68ee975689eabb33bf8ce00ddd641",
            "hardware_benchmark/storage.py": "e32a44544b28ff604cf622db81faf4829c79dc66a301e3714ada08b4b64d9dbe"
          },
          "provenance": "native",
          "hardware": {
            "schema_version": "0.1",
            "collected_at": "2026-10-20T18:07:34.529518+00:00",
            "system": {
              "operating_system": "Windows",
              "os_release": "11",
              "architecture": "ARM64",
              "python_version": "3.14.7",
              "physical_cpu_core_count": 12,
              "logical_cpu_count": 12
            },
            "devices": [
              {
                "device_id": "cpu_0",
                "name": "Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz",
                "manufacturer": "Qualcomm Technologies Inc",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "cpu",
                "attributes": {
                  "scope": "package",
                  "physical_core_count": 12,
                  "logical_processor_count": 12
                }
              },
              {
                "device_id": "gpu_0",
                "name": "Qualcomm(R) Adreno(TM) X1-85 GPU",
                "manufacturer": "Qualcomm Incorporated",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "gpu",
                "attributes": {
                  "integrated": null,
                  "driver_name": null,
                  "driver_version": "31.0.133.1",
                  "pci_address": null
                }
              },
              {
                "device_id": "memory_0",
                "name": "System memory",
                "manufacturer": null,
                "sources": [
                  "psutil.virtual_memory"
                ],
                "device_type": "memory",
                "attributes": {
                  "memory_role": "system",
                  "total_bytes": 16757260288
                }
              }
            ],
            "collection_results": {
              "cpu": {
                "status": "ok",
                "message": null
              },
              "gpu": {
                "status": "ok",
                "message": null
              },
              "memory": {
                "status": "ok",
                "message": null
              }
            }
          },
          "runtime": {
            "versions": {
              "application": "0.1.0",
              "python": "3.14.7",
              "interpreter": "MSC v.1944 64 bit (AMD64)",
              "architecture": "ARM64",
              "numpy": "2.5.4",
              "scikit-learn": "1.9.1",
              "scipy": "1.18.1",
              "joblib": "1.6.0",
              "threadpoolctl": "3.7.0",
              "narwhals": "2.27.1",
              "cloudpickle": "3.1.2"
            },
            "thread_environment": {
              "OMP_NUM_THREADS": null,
              "OPENBLAS_NUM_THREADS": null,
              "MKL_NUM_THREADS": null,
              "NUMEXPR_NUM_THREADS": null
            },
            "threadpools": [
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
                "version": "0.3.31.dev",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              }
            ]
          },
          "recipe": {
            "policy": "rf-training-size-v1",
            "workload": "sklearn_random_forest_classifier:1.0",
            "dataset": "rf-linear-labels-v1",
            "training_rows": [
              1024,
              4096,
              16384
            ],
            "features": 16,
            "evaluation_rows": 2048,
            "train_seed": 42,
            "evaluation_seed": 43,
            "parameters": {
              "n_estimators": 32,
              "criterion": "gini",
              "max_depth": 8,
              "min_samples_split": 2,
              "min_samples_leaf": 1,
              "min_weight_fraction_leaf": 0.0,
              "max_features": "sqrt",
              "max_leaf_nodes": null,
              "min_impurity_decrease": 0.0,
              "bootstrap": true,
              "oob_score": false,
              "n_jobs": 1,
              "random_state": 314159,
              "verbose": 0,
              "warm_start": false,
              "class_weight": null,
              "ccp_alpha": 0.0,
              "max_samples": null,
              "monotonic_cst": null
            },
            "prediction_warmups": 1,
            "prediction_samples": 5,
            "fits": 1,
            "managed_array_budget": 16777216,
            "managed_array_estimate": {
              "master_and_evaluation": 1198080,
              "prepared_training": 1064960,
              "validation_hash_sort_and_output_scratch": 4194304
            },
            "requested_device": "cpu",
            "hard_timeout_seconds": null
          }
        },
        "status": "ok",
        "phase": "complete",
        "reason": null,
        "warnings": [],
        "training": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 42,
          "numpy": "2.5.4",
          "rows": 4096,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "6b88d9e9e4cb6331a07afdf9505f17e9812e2b5ba136e69ae66fc0febcc6f329",
          "y_sha256": "9276eed91816052785bd79d12f8871f5ba17d21b10e6d06956ece5e917e44ed6",
          "class_counts": [
            2091,
            2005
          ]
        },
        "evaluation": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 43,
          "numpy": "2.5.4",
          "rows": 2048,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "06e520ae82824ea39f4645c3d74b09e0f2677d5e7a019a18b382fd88fc71e40f",
          "y_sha256": "80f7bf6b7f1406ae005b55fdf663f6d600aeeb0ec74f6fdf3348e69ad708916f",
          "class_counts": [
            1037,
            1011
          ]
        },
        "parameters": {
          "bootstrap": true,
          "ccp_alpha": 0.0,
          "class_weight": null,
          "criterion": "gini",
          "max_depth": 8,
          "max_features": "sqrt",
          "max_leaf_nodes": null,
          "max_samples": null,
          "min_impurity_decrease": 0.0,
          "min_samples_leaf": 1,
          "min_samples_split": 2,
          "min_weight_fraction_leaf": 0.0,
          "monotonic_cst": null,
          "n_estimators": 32,
          "n_jobs": 1,
          "oob_score": false,
          "random_state": 314159,
          "verbose": 0,
          "warm_start": false
        },
        "structure": {
          "classes": [
            0,
            1
          ],
          "trees": 32,
          "nodes": 6462,
          "max_depth": 8
        },
        "stages": {
          "preparation": {
            "samples_seconds": [
              4.6299988753162324e-05
            ],
            "mean_seconds": 4.6299988753162324e-05,
            "median_seconds": 4.6299988753162324e-05,
            "minimum_seconds": 4.6299988753162324e-05,
            "maximum_seconds": 4.6299988753162324e-05
          },
          "initialization": {
            "samples_seconds": [
              2.9000002541579306e-05
            ],
            "mean_seconds": 2.9000002541579306e-05,
            "median_seconds": 2.9000002541579306e-05,
            "minimum_seconds": 2.9000002541579306e-05,
            "maximum_seconds": 2.9000002541579306e-05
          },
          "training": {
            "samples_seconds": [
              0.23955910000950098
            ],
            "mean_seconds": 0.23955910000950098,
            "median_seconds": 0.23955910000950098,
            "minimum_seconds": 0.23955910000950098,
            "maximum_seconds": 0.23955910000950098
          },
          "prediction": {
            "samples_seconds": [
              0.006328200004645623,
              0.0073333999898750335,
              0.0051297000027261674,
              0.00660129998868797,
              0.005986900010611862
            ],
            "mean_seconds": 0.006275899999309331,
            "median_seconds": 0.006328200004645623,
            "minimum_seconds": 0.0051297000027261674,
            "maximum_seconds": 0.0073333999898750335
          },
          "evaluation": {
            "samples_seconds": [
              0.00010309999925084412
            ],
            "mean_seconds": 0.00010309999925084412,
            "median_seconds": 0.00010309999925084412,
            "minimum_seconds": 0.00010309999925084412,
            "maximum_seconds": 0.00010309999925084412
          }
        },
        "quality": {
          "correct": 1943,
          "evaluated": 2048,
          "confusion": [
            [
              986,
              51
            ],
            [
              54,
              957
            ]
          ],
          "accuracy": 0.94873046875,
          "baseline_class": 0,
          "baseline_correct": 1037,
          "baseline_accuracy": 0.50634765625,
          "accuracy_delta": 0.4423828125
        },
        "output_sha256": "90c852ad31ba6253101679c7cde15d742e4450af842264c728aa2114628d6337",
        "validated_outputs": 6
      }
    },
    {
      "index": 3,
      "rows": 1024,
      "repetition": 2,
      "case_key": "91f6073dca337ed5425ebee790139190af0c0309e3bef4242e67a3fbb4b9d4eb",
      "attempt_id": "ee35c425-0a90-4af9-b9a0-53aa2ff4e0ba",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-3.json",
      "sha256": "2a4346919ca8eed744f605f8c78c4f3845bde11ec2abfd03f357ceed9cc63917",
      "group": "6b5ddad202811c6fb56c609089f505f3ca01f51fd97fc7950fcfdae574b2af9e",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "6296ae3b-4c3b-4de7-adaa-b8fa7c686e15",
        "case_id": "train-1024",
        "trial_id": "0d093342-4a27-49f0-91a6-47ac6c4fa1d7",
        "rows": 1024,
        "started_at": "2026-10-20T18:07:39.769303+00:00",
        "finished_at": "2026-10-20T18:07:39.892835+00:00",
        "context": {
          "host_label": "development-host",
          "source_revision": "source-desktop",
          "source_hashes": {
            "hardware_benchmark/__init__.py": "03f8424a32fd231f867381366ca53bad142fb9f6fbf1c7018b736a001e28d329",
            "hardware_benchmark/__main__.py": "ca82e8c5ab6ba899719864de4bb52b0a9e7320e822327e00a9c8b7d2e63478d7",
            "hardware_benchmark/benchmarks/__init__.py": "4e9d9fc8ab9c8c5f4f487ab06f24399fd73d07951cf155eabcf239c1e9a2baf6",
            "hardware_benchmark/benchmarks/cnn.py": "ab25c4c6c47d01e78ffb9c0e65a876e435cddf76d6ecc955274eeaae68d89b62",
            "hardware_benchmark/benchmarks/cnn_config.py": "0a652cf0ec34cb7eaae45645a801801d7ffb7c9c8f74aeff5e9a0e149b76812b",
            "hardware_benchmark/benchmarks/cpu_baseline.py": "55b21c4ca6a4711a5f413961d5f4057d9abc19c62f7436a7109f145a83831301",
            "hardware_benchmark/benchmarks/ml_runtime.py": "7a286fce873940db7dfc76a31d847f085a00369a64ae07dc5180f2cb828ec845",
            "hardware_benchmark/benchmarks/random_forest.py": "836d59d5e4fc1abde8f34f7c1fe9501e438579e07d0ddc066d0bfeba102dcf2d",
            "hardware_benchmark/cli.py": "be807f33fcc3c7fb2cdc355d3caf1b0cad9302d14be7af39ded85ea0d0568a31",
            "hardware_benchmark/cnn_cli.py": "fa31499fa86cb053ebbf99c337330b4a1dccea35be0591bc82e55a0aa508ed4f",
            "hardware_benchmark/comparison_cli.py": "59ab5b10ec0b1f61b458ddbe6f419093fd5e378fcf1fdf0fbdcdb068117f756e",
            "hardware_benchmark/datasets/__init__.py": "5e55fcd49edcc4fc1c378e77cbb0071652b0ad1bd6b11626f2cc6988d7287f91",
            "hardware_benchmark/datasets/cnn.py": "2dd4e9d3d940046f6b8ba8c0cb22e832dda2ce7e944fea5447bdf3a9b8c2fe30",
            "hardware_benchmark/datasets/random_forest.py": "219c42fb5c7e92af6e44eb0eb8ee8e92aee0e837460db382a98011cb05330e37",
            "hardware_benchmark/desktop/__init__.py": "893b31e4cc766731638f6470db276747971ab129fbaab71e3349e38747a70f9f",
            "hardware_benchmark/desktop/__main__.py": "9a00bb36f9da183a052384e91b1c13be3e44239ff4657d08b4a6948efea2f18c",
            "hardware_benchmark/desktop/app.py": "51e0d3f6dfc6dc903b2b622f8d6f0b8e205833b163c0407e1c9214a0d2727a9b",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "250711665cb42e1ced933e435a70c435312b757194be6737e8a237c2fc974ce3",
            "hardware_benchmark/desktop/custom_window.py": "0d214e0fb1ee05c531c6ad2a06d99ffa5534465dc2446311d3ef6e105b41e060",
            "hardware_benchmark/desktop/profiles.py": "f064d51b4b3ff24ae055f7ce185ef3839acf0fa4279dce9c7540f5eeb7c1877e",
            "hardware_benchmark/desktop/session.py": "9fb7c50e2d72dcc6d351fdb8639293a9379e3e35cecef77086600c0af7e553b3",
            "hardware_benchmark/desktop/worker.py": "e84815c6e5cde0a6e8860ed86a80846dec4342018239f1be885c88b7e245447c",
            "hardware_benchmark/discovery/__init__.py": "1cd4ed2a3029ded984c3bad9ace3b618ceee89d9bebb79330dc5f85224d9efaf",
            "hardware_benchmark/discovery/commands.py": "e866c55c7b89ef2a169274972fcc30459f7ecf99513183f05dea918410316e38",
            "hardware_benchmark/discovery/cpu.py": "b093917dca2362f990337b51c10b525bb1fdc4e78730e1065825a777c947bf5c",
            "hardware_benchmark/discovery/devices.py": "18f2b8b9a8ed6ed1d9b29b7f29703ba38e978114e6f27d3fe99ebd1646465d86",
            "hardware_benchmark/discovery/gpu.py": "6e33f375b7c187af92ac43da553a6528ed1b2fcac97665e3956cb9a25884150c",
            "hardware_benchmark/discovery/memory.py": "6ce58a1d8c0f9a4d28f045f1fc7cfc593a00f18f97400d5c8ea8695938363af7",
            "hardware_benchmark/discovery/models.py": "ecea83c8689e511e9d9ec7836763fa75550fd2a0fc604353af821a4e691b0b4f",
            "hardware_benchmark/discovery/report.py": "3efa36c805ac8ba0fe836bd57b176a5d06820cf69af95f30ebbee7261bdd1aff",
            "hardware_benchmark/discovery/validation.py": "f37645fc08ee16493a47020514862b0a056083a1039890876025c6882760fd55",
            "hardware_benchmark/experiments/__init__.py": "c36d0cfbc5ec5e8ad2a8cbfbcb5d6bf15e37f7a6abeaedcb5d35110648d67d25",
            "hardware_benchmark/experiments/cnn.py": "89d1573c23a5995ea86fe8dfc9cfd063179babc34caa796cffa8ce64732d8473",
            "hardware_benchmark/experiments/cnn_plan.py": "c2b7d0da042b0ec1878f9add08f60f44ee51d3244c859038feb04b673bf0a730",
            "hardware_benchmark/experiments/comparison_cases.py": "b9be48abc126c8ac4422fcfc97575278dd7d8f68fddf62fd375f8705f7197b24",
            "hardware_benchmark/experiments/cpu_comparison.py": "9db7d4f4377092d95162e0ccfa7ff4a119f5a68f3112bc0f5e1b32022a179dc2",
            "hardware_benchmark/experiments/rf_comparison.py": "e94a67f0fb8dbac045cd2b7a1b40d94a307bcc6e28f0b0f669a5f479cb122035",
            "hardware_benchmark/experiments/rf_execution.py": "86c1559bb5fb25992cf690e47857d27106b4782c4fca9d6c9d4061d684d1e9d4",
            "hardware_benchmark/experiments/rf_presets.py": "59bbb39979af6b2bade497eaa2f40e52e2744a771d64bcb1c5f0792a3ae016aa",
            "hardware_benchmark/experiments/rf_profiles.py": "8c5c6baf2708ff086baad639baf551117e6e39f08db0ad96b9450d4f73268f0a",
            "hardware_benchmark/experiments/rf_supervisor.py": "661022a0af215cefa7f2179e8ebb69f4b09f8b123f4bfdce63379f189453b574",
            "hardware_benchmark/experiments/rf_worker.py": "3651fe7c8c178494a62f66d6b5f752971b3e3f7387c3546e2502648b4a4c2c3f",
            "hardware_benchmark/presentation/__init__.py": "bb800724c7504045f10cdc7ee739342bca9c65367bf3f32c9e712f8e09509061",
            "hardware_benchmark/presentation/rf_assets.py": "df835b90d5bcd2f1370ca99004383c323d3c0869b0eac8936cb4f9f8d6d90985",
            "hardware_benchmark/presentation/rf_experiment_render.py": "5b2125b480c9543186a5633132b71b0a470987663b40bb7b999c5a1196366df9",
            "hardware_benchmark/presentation/rf_html.py": "be0ab452eff7174ebba7fb3cecb64b84c739a99d37c5b45a08e6097d0fafe4fb",
            "hardware_benchmark/reporting.py": "dea0f2e7ed245b0e5735f312b4239dfcc7c09b470562cebad9c68a3c70a4e12d",
            "hardware_benchmark/reports/__init__.py": "f800dff65db81442fedf1b1a9ec81dcbe348e5e5f5cf358af9de74c268b7f8d9",
            "hardware_benchmark/reports/cnn.py": "b8496c19afbac4e5624a476fcb32c33a81bf8ae636312168f2084813ca4c19f7",
            "hardware_benchmark/reports/comparison.py": "031c1a133559bc6db9ade600cfbf012df0c75ad33feaab5853f47ed90918005b",
            "hardware_benchmark/reports/export.py": "4e6e6e8df08a60420cb2491ab141c75fae8dc2decd2ac6f9d10743b792cd5278",
            "hardware_benchmark/reports/markdown.py": "7a1fc018ebfb64399d5768109ceb9bc683c8cd0a765d34aa66e89bfbf915930f",
            "hardware_benchmark/reports/reader.py": "69e84f17a051a890aa83ddb72c2a58473a8d9fb0023c6e097b8f9eeb1771b1e5",
            "hardware_benchmark/reports/rf_experiment_evidence.py": "169eb1e07a821043351318c69cf9aa5d1298b7be72a1ed8e3ff45329817d5cee",
            "hardware_benchmark/reports/rf_experiment_summary.py": "7f36e969264ca073371f22c45e1f88b020bffc263a5566af04bc56c176ce83c0",
            "hardware_benchmark/reports/rf_summary.py": "246a29b618b16ca9b8a264f29cc411cfe234560315b970ebb8d4ffe258a3814e",
            "hardware_benchmark/reports/rf_validation.py": "469b057ac29fd438bb957b47b0c1e4766b6fce65e4e5bf780773b32359ebc7bd",
            "hardware_benchmark/reports/validation.py": "cab38cfba181837f37c71f33ab53b79ea31151fe05d933b07305771e80cc1663",
            "hardware_benchmark/rf_cli.py": "098680dca1460f4c63b5d4675d5c7ead07687fb1348f84fcb2fca1c71a3e36d5",
            "hardware_benchmark/rf_experiment_cli.py": "1dc2744d47e8ea2fcbcc62f3549b8c497fb68ee975689eabb33bf8ce00ddd641",
            "hardware_benchmark/storage.py": "e32a44544b28ff604cf622db81faf4829c79dc66a301e3714ada08b4b64d9dbe"
          },
          "provenance": "native",
          "hardware": {
            "schema_version": "0.1",
            "collected_at": "2026-10-20T18:07:34.529518+00:00",
            "system": {
              "operating_system": "Windows",
              "os_release": "11",
              "architecture": "ARM64",
              "python_version": "3.14.7",
              "physical_cpu_core_count": 12,
              "logical_cpu_count": 12
            },
            "devices": [
              {
                "device_id": "cpu_0",
                "name": "Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz",
                "manufacturer": "Qualcomm Technologies Inc",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "cpu",
                "attributes": {
                  "scope": "package",
                  "physical_core_count": 12,
                  "logical_processor_count": 12
                }
              },
              {
                "device_id": "gpu_0",
                "name": "Qualcomm(R) Adreno(TM) X1-85 GPU",
                "manufacturer": "Qualcomm Incorporated",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "gpu",
                "attributes": {
                  "integrated": null,
                  "driver_name": null,
                  "driver_version": "31.0.133.1",
                  "pci_address": null
                }
              },
              {
                "device_id": "memory_0",
                "name": "System memory",
                "manufacturer": null,
                "sources": [
                  "psutil.virtual_memory"
                ],
                "device_type": "memory",
                "attributes": {
                  "memory_role": "system",
                  "total_bytes": 16757260288
                }
              }
            ],
            "collection_results": {
              "cpu": {
                "status": "ok",
                "message": null
              },
              "gpu": {
                "status": "ok",
                "message": null
              },
              "memory": {
                "status": "ok",
                "message": null
              }
            }
          },
          "runtime": {
            "versions": {
              "application": "0.1.0",
              "python": "3.14.7",
              "interpreter": "MSC v.1944 64 bit (AMD64)",
              "architecture": "ARM64",
              "numpy": "2.5.4",
              "scikit-learn": "1.9.1",
              "scipy": "1.18.1",
              "joblib": "1.6.0",
              "threadpoolctl": "3.7.0",
              "narwhals": "2.27.1",
              "cloudpickle": "3.1.2"
            },
            "thread_environment": {
              "OMP_NUM_THREADS": null,
              "OPENBLAS_NUM_THREADS": null,
              "MKL_NUM_THREADS": null,
              "NUMEXPR_NUM_THREADS": null
            },
            "threadpools": [
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
                "version": "0.3.31.dev",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              }
            ]
          },
          "recipe": {
            "policy": "rf-training-size-v1",
            "workload": "sklearn_random_forest_classifier:1.0",
            "dataset": "rf-linear-labels-v1",
            "training_rows": [
              1024,
              4096,
              16384
            ],
            "features": 16,
            "evaluation_rows": 2048,
            "train_seed": 42,
            "evaluation_seed": 43,
            "parameters": {
              "n_estimators": 32,
              "criterion": "gini",
              "max_depth": 8,
              "min_samples_split": 2,
              "min_samples_leaf": 1,
              "min_weight_fraction_leaf": 0.0,
              "max_features": "sqrt",
              "max_leaf_nodes": null,
              "min_impurity_decrease": 0.0,
              "bootstrap": true,
              "oob_score": false,
              "n_jobs": 1,
              "random_state": 314159,
              "verbose": 0,
              "warm_start": false,
              "class_weight": null,
              "ccp_alpha": 0.0,
              "max_samples": null,
              "monotonic_cst": null
            },
            "prediction_warmups": 1,
            "prediction_samples": 5,
            "fits": 1,
            "managed_array_budget": 16777216,
            "managed_array_estimate": {
              "master_and_evaluation": 1198080,
              "prepared_training": 1064960,
              "validation_hash_sort_and_output_scratch": 4194304
            },
            "requested_device": "cpu",
            "hard_timeout_seconds": null
          }
        },
        "status": "ok",
        "phase": "complete",
        "reason": null,
        "warnings": [],
        "training": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 42,
          "numpy": "2.5.4",
          "rows": 1024,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "a106de53bc8f4fb45dc3b283453cd0824fd0d25a268ede80f3dd1dfd42053966",
          "y_sha256": "de521d347597eae388f092f09866efc54c9511a8813fad283981894f38cc60c3",
          "class_counts": [
            527,
            497
          ]
        },
        "evaluation": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 43,
          "numpy": "2.5.4",
          "rows": 2048,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "06e520ae82824ea39f4645c3d74b09e0f2677d5e7a019a18b382fd88fc71e40f",
          "y_sha256": "80f7bf6b7f1406ae005b55fdf663f6d600aeeb0ec74f6fdf3348e69ad708916f",
          "class_counts": [
            1037,
            1011
          ]
        },
        "parameters": {
          "bootstrap": true,
          "ccp_alpha": 0.0,
          "class_weight": null,
          "criterion": "gini",
          "max_depth": 8,
          "max_features": "sqrt",
          "max_leaf_nodes": null,
          "max_samples": null,
          "min_impurity_decrease": 0.0,
          "min_samples_leaf": 1,
          "min_samples_split": 2,
          "min_weight_fraction_leaf": 0.0,
          "monotonic_cst": null,
          "n_estimators": 32,
          "n_jobs": 1,
          "oob_score": false,
          "random_state": 314159,
          "verbose": 0,
          "warm_start": false
        },
        "structure": {
          "classes": [
            0,
            1
          ],
          "trees": 32,
          "nodes": 3766,
          "max_depth": 8
        },
        "stages": {
          "preparation": {
            "samples_seconds": [
              3.609999839682132e-05
            ],
            "mean_seconds": 3.609999839682132e-05,
            "median_seconds": 3.609999839682132e-05,
            "minimum_seconds": 3.609999839682132e-05,
            "maximum_seconds": 3.609999839682132e-05
          },
          "initialization": {
            "samples_seconds": [
              1.4999997802078724e-05
            ],
            "mean_seconds": 1.4999997802078724e-05,
            "median_seconds": 1.4999997802078724e-05,
            "minimum_seconds": 1.4999997802078724e-05,
            "maximum_seconds": 1.4999997802078724e-05
          },
          "training": {
            "samples_seconds": [
              0.07749750000948552
            ],
            "mean_seconds": 0.07749750000948552,
            "median_seconds": 0.07749750000948552,
            "minimum_seconds": 0.07749750000948552,
            "maximum_seconds": 0.07749750000948552
          },
          "prediction": {
            "samples_seconds": [
              0.005459899999550544,
              0.004701400001067668,
              0.0052980000036768615,
              0.004813599996850826,
              0.004702000005636364
            ],
            "mean_seconds": 0.004994980001356453,
            "median_seconds": 0.004813599996850826,
            "minimum_seconds": 0.004701400001067668,
            "maximum_seconds": 0.005459899999550544
          },
          "evaluation": {
            "samples_seconds": [
              0.00011449999874457717
            ],
            "mean_seconds": 0.00011449999874457717,
            "median_seconds": 0.00011449999874457717,
            "minimum_seconds": 0.00011449999874457717,
            "maximum_seconds": 0.00011449999874457717
          }
        },
        "quality": {
          "correct": 1931,
          "evaluated": 2048,
          "confusion": [
            [
              993,
              44
            ],
            [
              73,
              938
            ]
          ],
          "accuracy": 0.94287109375,
          "baseline_class": 0,
          "baseline_correct": 1037,
          "baseline_accuracy": 0.50634765625,
          "accuracy_delta": 0.4365234375
        },
        "output_sha256": "3dacb45d3e69bc73e2bff2e428f5304cb2d7402b52238ec2781586ee3c42c3f6",
        "validated_outputs": 6
      }
    },
    {
      "index": 4,
      "rows": 4096,
      "repetition": 2,
      "case_key": "1651b4e1d0343faf726932c20c0b3d9b510da00cc82b0802dd91aecdf846e2f0",
      "attempt_id": "5b1bae57-4207-4645-a216-92adf492172f",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-4.json",
      "sha256": "324cab6ac0c461153e7e0a3e8a32994ce0dba7b46b308998cb99ae193e2c4dd2",
      "group": "6b5ddad202811c6fb56c609089f505f3ca01f51fd97fc7950fcfdae574b2af9e",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "6296ae3b-4c3b-4de7-adaa-b8fa7c686e15",
        "case_id": "train-4096",
        "trial_id": "962af457-ffae-403a-976b-c634eb3fb4e0",
        "rows": 4096,
        "started_at": "2026-10-20T18:07:39.913275+00:00",
        "finished_at": "2026-10-20T18:07:40.203567+00:00",
        "context": {
          "host_label": "development-host",
          "source_revision": "source-desktop",
          "source_hashes": {
            "hardware_benchmark/__init__.py": "03f8424a32fd231f867381366ca53bad142fb9f6fbf1c7018b736a001e28d329",
            "hardware_benchmark/__main__.py": "ca82e8c5ab6ba899719864de4bb52b0a9e7320e822327e00a9c8b7d2e63478d7",
            "hardware_benchmark/benchmarks/__init__.py": "4e9d9fc8ab9c8c5f4f487ab06f24399fd73d07951cf155eabcf239c1e9a2baf6",
            "hardware_benchmark/benchmarks/cnn.py": "ab25c4c6c47d01e78ffb9c0e65a876e435cddf76d6ecc955274eeaae68d89b62",
            "hardware_benchmark/benchmarks/cnn_config.py": "0a652cf0ec34cb7eaae45645a801801d7ffb7c9c8f74aeff5e9a0e149b76812b",
            "hardware_benchmark/benchmarks/cpu_baseline.py": "55b21c4ca6a4711a5f413961d5f4057d9abc19c62f7436a7109f145a83831301",
            "hardware_benchmark/benchmarks/ml_runtime.py": "7a286fce873940db7dfc76a31d847f085a00369a64ae07dc5180f2cb828ec845",
            "hardware_benchmark/benchmarks/random_forest.py": "836d59d5e4fc1abde8f34f7c1fe9501e438579e07d0ddc066d0bfeba102dcf2d",
            "hardware_benchmark/cli.py": "be807f33fcc3c7fb2cdc355d3caf1b0cad9302d14be7af39ded85ea0d0568a31",
            "hardware_benchmark/cnn_cli.py": "fa31499fa86cb053ebbf99c337330b4a1dccea35be0591bc82e55a0aa508ed4f",
            "hardware_benchmark/comparison_cli.py": "59ab5b10ec0b1f61b458ddbe6f419093fd5e378fcf1fdf0fbdcdb068117f756e",
            "hardware_benchmark/datasets/__init__.py": "5e55fcd49edcc4fc1c378e77cbb0071652b0ad1bd6b11626f2cc6988d7287f91",
            "hardware_benchmark/datasets/cnn.py": "2dd4e9d3d940046f6b8ba8c0cb22e832dda2ce7e944fea5447bdf3a9b8c2fe30",
            "hardware_benchmark/datasets/random_forest.py": "219c42fb5c7e92af6e44eb0eb8ee8e92aee0e837460db382a98011cb05330e37",
            "hardware_benchmark/desktop/__init__.py": "893b31e4cc766731638f6470db276747971ab129fbaab71e3349e38747a70f9f",
            "hardware_benchmark/desktop/__main__.py": "9a00bb36f9da183a052384e91b1c13be3e44239ff4657d08b4a6948efea2f18c",
            "hardware_benchmark/desktop/app.py": "51e0d3f6dfc6dc903b2b622f8d6f0b8e205833b163c0407e1c9214a0d2727a9b",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "250711665cb42e1ced933e435a70c435312b757194be6737e8a237c2fc974ce3",
            "hardware_benchmark/desktop/custom_window.py": "0d214e0fb1ee05c531c6ad2a06d99ffa5534465dc2446311d3ef6e105b41e060",
            "hardware_benchmark/desktop/profiles.py": "f064d51b4b3ff24ae055f7ce185ef3839acf0fa4279dce9c7540f5eeb7c1877e",
            "hardware_benchmark/desktop/session.py": "9fb7c50e2d72dcc6d351fdb8639293a9379e3e35cecef77086600c0af7e553b3",
            "hardware_benchmark/desktop/worker.py": "e84815c6e5cde0a6e8860ed86a80846dec4342018239f1be885c88b7e245447c",
            "hardware_benchmark/discovery/__init__.py": "1cd4ed2a3029ded984c3bad9ace3b618ceee89d9bebb79330dc5f85224d9efaf",
            "hardware_benchmark/discovery/commands.py": "e866c55c7b89ef2a169274972fcc30459f7ecf99513183f05dea918410316e38",
            "hardware_benchmark/discovery/cpu.py": "b093917dca2362f990337b51c10b525bb1fdc4e78730e1065825a777c947bf5c",
            "hardware_benchmark/discovery/devices.py": "18f2b8b9a8ed6ed1d9b29b7f29703ba38e978114e6f27d3fe99ebd1646465d86",
            "hardware_benchmark/discovery/gpu.py": "6e33f375b7c187af92ac43da553a6528ed1b2fcac97665e3956cb9a25884150c",
            "hardware_benchmark/discovery/memory.py": "6ce58a1d8c0f9a4d28f045f1fc7cfc593a00f18f97400d5c8ea8695938363af7",
            "hardware_benchmark/discovery/models.py": "ecea83c8689e511e9d9ec7836763fa75550fd2a0fc604353af821a4e691b0b4f",
            "hardware_benchmark/discovery/report.py": "3efa36c805ac8ba0fe836bd57b176a5d06820cf69af95f30ebbee7261bdd1aff",
            "hardware_benchmark/discovery/validation.py": "f37645fc08ee16493a47020514862b0a056083a1039890876025c6882760fd55",
            "hardware_benchmark/experiments/__init__.py": "c36d0cfbc5ec5e8ad2a8cbfbcb5d6bf15e37f7a6abeaedcb5d35110648d67d25",
            "hardware_benchmark/experiments/cnn.py": "89d1573c23a5995ea86fe8dfc9cfd063179babc34caa796cffa8ce64732d8473",
            "hardware_benchmark/experiments/cnn_plan.py": "c2b7d0da042b0ec1878f9add08f60f44ee51d3244c859038feb04b673bf0a730",
            "hardware_benchmark/experiments/comparison_cases.py": "b9be48abc126c8ac4422fcfc97575278dd7d8f68fddf62fd375f8705f7197b24",
            "hardware_benchmark/experiments/cpu_comparison.py": "9db7d4f4377092d95162e0ccfa7ff4a119f5a68f3112bc0f5e1b32022a179dc2",
            "hardware_benchmark/experiments/rf_comparison.py": "e94a67f0fb8dbac045cd2b7a1b40d94a307bcc6e28f0b0f669a5f479cb122035",
            "hardware_benchmark/experiments/rf_execution.py": "86c1559bb5fb25992cf690e47857d27106b4782c4fca9d6c9d4061d684d1e9d4",
            "hardware_benchmark/experiments/rf_presets.py": "59bbb39979af6b2bade497eaa2f40e52e2744a771d64bcb1c5f0792a3ae016aa",
            "hardware_benchmark/experiments/rf_profiles.py": "8c5c6baf2708ff086baad639baf551117e6e39f08db0ad96b9450d4f73268f0a",
            "hardware_benchmark/experiments/rf_supervisor.py": "661022a0af215cefa7f2179e8ebb69f4b09f8b123f4bfdce63379f189453b574",
            "hardware_benchmark/experiments/rf_worker.py": "3651fe7c8c178494a62f66d6b5f752971b3e3f7387c3546e2502648b4a4c2c3f",
            "hardware_benchmark/presentation/__init__.py": "bb800724c7504045f10cdc7ee739342bca9c65367bf3f32c9e712f8e09509061",
            "hardware_benchmark/presentation/rf_assets.py": "df835b90d5bcd2f1370ca99004383c323d3c0869b0eac8936cb4f9f8d6d90985",
            "hardware_benchmark/presentation/rf_experiment_render.py": "5b2125b480c9543186a5633132b71b0a470987663b40bb7b999c5a1196366df9",
            "hardware_benchmark/presentation/rf_html.py": "be0ab452eff7174ebba7fb3cecb64b84c739a99d37c5b45a08e6097d0fafe4fb",
            "hardware_benchmark/reporting.py": "dea0f2e7ed245b0e5735f312b4239dfcc7c09b470562cebad9c68a3c70a4e12d",
            "hardware_benchmark/reports/__init__.py": "f800dff65db81442fedf1b1a9ec81dcbe348e5e5f5cf358af9de74c268b7f8d9",
            "hardware_benchmark/reports/cnn.py": "b8496c19afbac4e5624a476fcb32c33a81bf8ae636312168f2084813ca4c19f7",
            "hardware_benchmark/reports/comparison.py": "031c1a133559bc6db9ade600cfbf012df0c75ad33feaab5853f47ed90918005b",
            "hardware_benchmark/reports/export.py": "4e6e6e8df08a60420cb2491ab141c75fae8dc2decd2ac6f9d10743b792cd5278",
            "hardware_benchmark/reports/markdown.py": "7a1fc018ebfb64399d5768109ceb9bc683c8cd0a765d34aa66e89bfbf915930f",
            "hardware_benchmark/reports/reader.py": "69e84f17a051a890aa83ddb72c2a58473a8d9fb0023c6e097b8f9eeb1771b1e5",
            "hardware_benchmark/reports/rf_experiment_evidence.py": "169eb1e07a821043351318c69cf9aa5d1298b7be72a1ed8e3ff45329817d5cee",
            "hardware_benchmark/reports/rf_experiment_summary.py": "7f36e969264ca073371f22c45e1f88b020bffc263a5566af04bc56c176ce83c0",
            "hardware_benchmark/reports/rf_summary.py": "246a29b618b16ca9b8a264f29cc411cfe234560315b970ebb8d4ffe258a3814e",
            "hardware_benchmark/reports/rf_validation.py": "469b057ac29fd438bb957b47b0c1e4766b6fce65e4e5bf780773b32359ebc7bd",
            "hardware_benchmark/reports/validation.py": "cab38cfba181837f37c71f33ab53b79ea31151fe05d933b07305771e80cc1663",
            "hardware_benchmark/rf_cli.py": "098680dca1460f4c63b5d4675d5c7ead07687fb1348f84fcb2fca1c71a3e36d5",
            "hardware_benchmark/rf_experiment_cli.py": "1dc2744d47e8ea2fcbcc62f3549b8c497fb68ee975689eabb33bf8ce00ddd641",
            "hardware_benchmark/storage.py": "e32a44544b28ff604cf622db81faf4829c79dc66a301e3714ada08b4b64d9dbe"
          },
          "provenance": "native",
          "hardware": {
            "schema_version": "0.1",
            "collected_at": "2026-10-20T18:07:34.529518+00:00",
            "system": {
              "operating_system": "Windows",
              "os_release": "11",
              "architecture": "ARM64",
              "python_version": "3.14.7",
              "physical_cpu_core_count": 12,
              "logical_cpu_count": 12
            },
            "devices": [
              {
                "device_id": "cpu_0",
                "name": "Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz",
                "manufacturer": "Qualcomm Technologies Inc",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "cpu",
                "attributes": {
                  "scope": "package",
                  "physical_core_count": 12,
                  "logical_processor_count": 12
                }
              },
              {
                "device_id": "gpu_0",
                "name": "Qualcomm(R) Adreno(TM) X1-85 GPU",
                "manufacturer": "Qualcomm Incorporated",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "gpu",
                "attributes": {
                  "integrated": null,
                  "driver_name": null,
                  "driver_version": "31.0.133.1",
                  "pci_address": null
                }
              },
              {
                "device_id": "memory_0",
                "name": "System memory",
                "manufacturer": null,
                "sources": [
                  "psutil.virtual_memory"
                ],
                "device_type": "memory",
                "attributes": {
                  "memory_role": "system",
                  "total_bytes": 16757260288
                }
              }
            ],
            "collection_results": {
              "cpu": {
                "status": "ok",
                "message": null
              },
              "gpu": {
                "status": "ok",
                "message": null
              },
              "memory": {
                "status": "ok",
                "message": null
              }
            }
          },
          "runtime": {
            "versions": {
              "application": "0.1.0",
              "python": "3.14.7",
              "interpreter": "MSC v.1944 64 bit (AMD64)",
              "architecture": "ARM64",
              "numpy": "2.5.4",
              "scikit-learn": "1.9.1",
              "scipy": "1.18.1",
              "joblib": "1.6.0",
              "threadpoolctl": "3.7.0",
              "narwhals": "2.27.1",
              "cloudpickle": "3.1.2"
            },
            "thread_environment": {
              "OMP_NUM_THREADS": null,
              "OPENBLAS_NUM_THREADS": null,
              "MKL_NUM_THREADS": null,
              "NUMEXPR_NUM_THREADS": null
            },
            "threadpools": [
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
                "version": "0.3.31.dev",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              }
            ]
          },
          "recipe": {
            "policy": "rf-training-size-v1",
            "workload": "sklearn_random_forest_classifier:1.0",
            "dataset": "rf-linear-labels-v1",
            "training_rows": [
              1024,
              4096,
              16384
            ],
            "features": 16,
            "evaluation_rows": 2048,
            "train_seed": 42,
            "evaluation_seed": 43,
            "parameters": {
              "n_estimators": 32,
              "criterion": "gini",
              "max_depth": 8,
              "min_samples_split": 2,
              "min_samples_leaf": 1,
              "min_weight_fraction_leaf": 0.0,
              "max_features": "sqrt",
              "max_leaf_nodes": null,
              "min_impurity_decrease": 0.0,
              "bootstrap": true,
              "oob_score": false,
              "n_jobs": 1,
              "random_state": 314159,
              "verbose": 0,
              "warm_start": false,
              "class_weight": null,
              "ccp_alpha": 0.0,
              "max_samples": null,
              "monotonic_cst": null
            },
            "prediction_warmups": 1,
            "prediction_samples": 5,
            "fits": 1,
            "managed_array_budget": 16777216,
            "managed_array_estimate": {
              "master_and_evaluation": 1198080,
              "prepared_training": 1064960,
              "validation_hash_sort_and_output_scratch": 4194304
            },
            "requested_device": "cpu",
            "hard_timeout_seconds": null
          }
        },
        "status": "ok",
        "phase": "complete",
        "reason": null,
        "warnings": [],
        "training": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 42,
          "numpy": "2.5.4",
          "rows": 4096,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "6b88d9e9e4cb6331a07afdf9505f17e9812e2b5ba136e69ae66fc0febcc6f329",
          "y_sha256": "9276eed91816052785bd79d12f8871f5ba17d21b10e6d06956ece5e917e44ed6",
          "class_counts": [
            2091,
            2005
          ]
        },
        "evaluation": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 43,
          "numpy": "2.5.4",
          "rows": 2048,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "06e520ae82824ea39f4645c3d74b09e0f2677d5e7a019a18b382fd88fc71e40f",
          "y_sha256": "80f7bf6b7f1406ae005b55fdf663f6d600aeeb0ec74f6fdf3348e69ad708916f",
          "class_counts": [
            1037,
            1011
          ]
        },
        "parameters": {
          "bootstrap": true,
          "ccp_alpha": 0.0,
          "class_weight": null,
          "criterion": "gini",
          "max_depth": 8,
          "max_features": "sqrt",
          "max_leaf_nodes": null,
          "max_samples": null,
          "min_impurity_decrease": 0.0,
          "min_samples_leaf": 1,
          "min_samples_split": 2,
          "min_weight_fraction_leaf": 0.0,
          "monotonic_cst": null,
          "n_estimators": 32,
          "n_jobs": 1,
          "oob_score": false,
          "random_state": 314159,
          "verbose": 0,
          "warm_start": false
        },
        "structure": {
          "classes": [
            0,
            1
          ],
          "trees": 32,
          "nodes": 6462,
          "max_depth": 8
        },
        "stages": {
          "preparation": {
            "samples_seconds": [
              5.970000347588211e-05
            ],
            "mean_seconds": 5.970000347588211e-05,
            "median_seconds": 5.970000347588211e-05,
            "minimum_seconds": 5.970000347588211e-05,
            "maximum_seconds": 5.970000347588211e-05
          },
          "initialization": {
            "samples_seconds": [
              2.479999966453761e-05
            ],
            "mean_seconds": 2.479999966453761e-05,
            "median_seconds": 2.479999966453761e-05,
            "minimum_seconds": 2.479999966453761e-05,
            "maximum_seconds": 2.479999966453761e-05
          },
          "training": {
            "samples_seconds": [
              0.23564349999651313
            ],
            "mean_seconds": 0.23564349999651313,
            "median_seconds": 0.23564349999651313,
            "minimum_seconds": 0.23564349999651313,
            "maximum_seconds": 0.23564349999651313
          },
          "prediction": {
            "samples_seconds": [
              0.0065694999939296395,
              0.007818600002792664,
              0.006667400011792779,
              0.006859600005554967,
              0.005717099993489683
            ],
            "mean_seconds": 0.006726440001511946,
            "median_seconds": 0.006667400011792779,
            "minimum_seconds": 0.005717099993489683,
            "maximum_seconds": 0.007818600002792664
          },
          "evaluation": {
            "samples_seconds": [
              0.00017279999156016856
            ],
            "mean_seconds": 0.00017279999156016856,
            "median_seconds": 0.00017279999156016856,
            "minimum_seconds": 0.00017279999156016856,
            "maximum_seconds": 0.00017279999156016856
          }
        },
        "quality": {
          "correct": 1943,
          "evaluated": 2048,
          "confusion": [
            [
              986,
              51
            ],
            [
              54,
              957
            ]
          ],
          "accuracy": 0.94873046875,
          "baseline_class": 0,
          "baseline_correct": 1037,
          "baseline_accuracy": 0.50634765625,
          "accuracy_delta": 0.4423828125
        },
        "output_sha256": "90c852ad31ba6253101679c7cde15d742e4450af842264c728aa2114628d6337",
        "validated_outputs": 6
      }
    },
    {
      "index": 5,
      "rows": 1024,
      "repetition": 3,
      "case_key": "91f6073dca337ed5425ebee790139190af0c0309e3bef4242e67a3fbb4b9d4eb",
      "attempt_id": "a1759db3-caeb-4928-9dd1-16e189b32f94",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-5.json",
      "sha256": "4604bc5fa634f476bc32c62830fc44428ec0467ec3e2cf0a465a6a25d678b829",
      "group": "6b5ddad202811c6fb56c609089f505f3ca01f51fd97fc7950fcfdae574b2af9e",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "6296ae3b-4c3b-4de7-adaa-b8fa7c686e15",
        "case_id": "train-1024",
        "trial_id": "d453c647-a4b9-4815-8aac-b21a1c39d460",
        "rows": 1024,
        "started_at": "2026-10-20T18:07:40.229618+00:00",
        "finished_at": "2026-10-20T18:07:40.352361+00:00",
        "context": {
          "host_label": "development-host",
          "source_revision": "source-desktop",
          "source_hashes": {
            "hardware_benchmark/__init__.py": "03f8424a32fd231f867381366ca53bad142fb9f6fbf1c7018b736a001e28d329",
            "hardware_benchmark/__main__.py": "ca82e8c5ab6ba899719864de4bb52b0a9e7320e822327e00a9c8b7d2e63478d7",
            "hardware_benchmark/benchmarks/__init__.py": "4e9d9fc8ab9c8c5f4f487ab06f24399fd73d07951cf155eabcf239c1e9a2baf6",
            "hardware_benchmark/benchmarks/cnn.py": "ab25c4c6c47d01e78ffb9c0e65a876e435cddf76d6ecc955274eeaae68d89b62",
            "hardware_benchmark/benchmarks/cnn_config.py": "0a652cf0ec34cb7eaae45645a801801d7ffb7c9c8f74aeff5e9a0e149b76812b",
            "hardware_benchmark/benchmarks/cpu_baseline.py": "55b21c4ca6a4711a5f413961d5f4057d9abc19c62f7436a7109f145a83831301",
            "hardware_benchmark/benchmarks/ml_runtime.py": "7a286fce873940db7dfc76a31d847f085a00369a64ae07dc5180f2cb828ec845",
            "hardware_benchmark/benchmarks/random_forest.py": "836d59d5e4fc1abde8f34f7c1fe9501e438579e07d0ddc066d0bfeba102dcf2d",
            "hardware_benchmark/cli.py": "be807f33fcc3c7fb2cdc355d3caf1b0cad9302d14be7af39ded85ea0d0568a31",
            "hardware_benchmark/cnn_cli.py": "fa31499fa86cb053ebbf99c337330b4a1dccea35be0591bc82e55a0aa508ed4f",
            "hardware_benchmark/comparison_cli.py": "59ab5b10ec0b1f61b458ddbe6f419093fd5e378fcf1fdf0fbdcdb068117f756e",
            "hardware_benchmark/datasets/__init__.py": "5e55fcd49edcc4fc1c378e77cbb0071652b0ad1bd6b11626f2cc6988d7287f91",
            "hardware_benchmark/datasets/cnn.py": "2dd4e9d3d940046f6b8ba8c0cb22e832dda2ce7e944fea5447bdf3a9b8c2fe30",
            "hardware_benchmark/datasets/random_forest.py": "219c42fb5c7e92af6e44eb0eb8ee8e92aee0e837460db382a98011cb05330e37",
            "hardware_benchmark/desktop/__init__.py": "893b31e4cc766731638f6470db276747971ab129fbaab71e3349e38747a70f9f",
            "hardware_benchmark/desktop/__main__.py": "9a00bb36f9da183a052384e91b1c13be3e44239ff4657d08b4a6948efea2f18c",
            "hardware_benchmark/desktop/app.py": "51e0d3f6dfc6dc903b2b622f8d6f0b8e205833b163c0407e1c9214a0d2727a9b",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "250711665cb42e1ced933e435a70c435312b757194be6737e8a237c2fc974ce3",
            "hardware_benchmark/desktop/custom_window.py": "0d214e0fb1ee05c531c6ad2a06d99ffa5534465dc2446311d3ef6e105b41e060",
            "hardware_benchmark/desktop/profiles.py": "f064d51b4b3ff24ae055f7ce185ef3839acf0fa4279dce9c7540f5eeb7c1877e",
            "hardware_benchmark/desktop/session.py": "9fb7c50e2d72dcc6d351fdb8639293a9379e3e35cecef77086600c0af7e553b3",
            "hardware_benchmark/desktop/worker.py": "e84815c6e5cde0a6e8860ed86a80846dec4342018239f1be885c88b7e245447c",
            "hardware_benchmark/discovery/__init__.py": "1cd4ed2a3029ded984c3bad9ace3b618ceee89d9bebb79330dc5f85224d9efaf",
            "hardware_benchmark/discovery/commands.py": "e866c55c7b89ef2a169274972fcc30459f7ecf99513183f05dea918410316e38",
            "hardware_benchmark/discovery/cpu.py": "b093917dca2362f990337b51c10b525bb1fdc4e78730e1065825a777c947bf5c",
            "hardware_benchmark/discovery/devices.py": "18f2b8b9a8ed6ed1d9b29b7f29703ba38e978114e6f27d3fe99ebd1646465d86",
            "hardware_benchmark/discovery/gpu.py": "6e33f375b7c187af92ac43da553a6528ed1b2fcac97665e3956cb9a25884150c",
            "hardware_benchmark/discovery/memory.py": "6ce58a1d8c0f9a4d28f045f1fc7cfc593a00f18f97400d5c8ea8695938363af7",
            "hardware_benchmark/discovery/models.py": "ecea83c8689e511e9d9ec7836763fa75550fd2a0fc604353af821a4e691b0b4f",
            "hardware_benchmark/discovery/report.py": "3efa36c805ac8ba0fe836bd57b176a5d06820cf69af95f30ebbee7261bdd1aff",
            "hardware_benchmark/discovery/validation.py": "f37645fc08ee16493a47020514862b0a056083a1039890876025c6882760fd55",
            "hardware_benchmark/experiments/__init__.py": "c36d0cfbc5ec5e8ad2a8cbfbcb5d6bf15e37f7a6abeaedcb5d35110648d67d25",
            "hardware_benchmark/experiments/cnn.py": "89d1573c23a5995ea86fe8dfc9cfd063179babc34caa796cffa8ce64732d8473",
            "hardware_benchmark/experiments/cnn_plan.py": "c2b7d0da042b0ec1878f9add08f60f44ee51d3244c859038feb04b673bf0a730",
            "hardware_benchmark/experiments/comparison_cases.py": "b9be48abc126c8ac4422fcfc97575278dd7d8f68fddf62fd375f8705f7197b24",
            "hardware_benchmark/experiments/cpu_comparison.py": "9db7d4f4377092d95162e0ccfa7ff4a119f5a68f3112bc0f5e1b32022a179dc2",
            "hardware_benchmark/experiments/rf_comparison.py": "e94a67f0fb8dbac045cd2b7a1b40d94a307bcc6e28f0b0f669a5f479cb122035",
            "hardware_benchmark/experiments/rf_execution.py": "86c1559bb5fb25992cf690e47857d27106b4782c4fca9d6c9d4061d684d1e9d4",
            "hardware_benchmark/experiments/rf_presets.py": "59bbb39979af6b2bade497eaa2f40e52e2744a771d64bcb1c5f0792a3ae016aa",
            "hardware_benchmark/experiments/rf_profiles.py": "8c5c6baf2708ff086baad639baf551117e6e39f08db0ad96b9450d4f73268f0a",
            "hardware_benchmark/experiments/rf_supervisor.py": "661022a0af215cefa7f2179e8ebb69f4b09f8b123f4bfdce63379f189453b574",
            "hardware_benchmark/experiments/rf_worker.py": "3651fe7c8c178494a62f66d6b5f752971b3e3f7387c3546e2502648b4a4c2c3f",
            "hardware_benchmark/presentation/__init__.py": "bb800724c7504045f10cdc7ee739342bca9c65367bf3f32c9e712f8e09509061",
            "hardware_benchmark/presentation/rf_assets.py": "df835b90d5bcd2f1370ca99004383c323d3c0869b0eac8936cb4f9f8d6d90985",
            "hardware_benchmark/presentation/rf_experiment_render.py": "5b2125b480c9543186a5633132b71b0a470987663b40bb7b999c5a1196366df9",
            "hardware_benchmark/presentation/rf_html.py": "be0ab452eff7174ebba7fb3cecb64b84c739a99d37c5b45a08e6097d0fafe4fb",
            "hardware_benchmark/reporting.py": "dea0f2e7ed245b0e5735f312b4239dfcc7c09b470562cebad9c68a3c70a4e12d",
            "hardware_benchmark/reports/__init__.py": "f800dff65db81442fedf1b1a9ec81dcbe348e5e5f5cf358af9de74c268b7f8d9",
            "hardware_benchmark/reports/cnn.py": "b8496c19afbac4e5624a476fcb32c33a81bf8ae636312168f2084813ca4c19f7",
            "hardware_benchmark/reports/comparison.py": "031c1a133559bc6db9ade600cfbf012df0c75ad33feaab5853f47ed90918005b",
            "hardware_benchmark/reports/export.py": "4e6e6e8df08a60420cb2491ab141c75fae8dc2decd2ac6f9d10743b792cd5278",
            "hardware_benchmark/reports/markdown.py": "7a1fc018ebfb64399d5768109ceb9bc683c8cd0a765d34aa66e89bfbf915930f",
            "hardware_benchmark/reports/reader.py": "69e84f17a051a890aa83ddb72c2a58473a8d9fb0023c6e097b8f9eeb1771b1e5",
            "hardware_benchmark/reports/rf_experiment_evidence.py": "169eb1e07a821043351318c69cf9aa5d1298b7be72a1ed8e3ff45329817d5cee",
            "hardware_benchmark/reports/rf_experiment_summary.py": "7f36e969264ca073371f22c45e1f88b020bffc263a5566af04bc56c176ce83c0",
            "hardware_benchmark/reports/rf_summary.py": "246a29b618b16ca9b8a264f29cc411cfe234560315b970ebb8d4ffe258a3814e",
            "hardware_benchmark/reports/rf_validation.py": "469b057ac29fd438bb957b47b0c1e4766b6fce65e4e5bf780773b32359ebc7bd",
            "hardware_benchmark/reports/validation.py": "cab38cfba181837f37c71f33ab53b79ea31151fe05d933b07305771e80cc1663",
            "hardware_benchmark/rf_cli.py": "098680dca1460f4c63b5d4675d5c7ead07687fb1348f84fcb2fca1c71a3e36d5",
            "hardware_benchmark/rf_experiment_cli.py": "1dc2744d47e8ea2fcbcc62f3549b8c497fb68ee975689eabb33bf8ce00ddd641",
            "hardware_benchmark/storage.py": "e32a44544b28ff604cf622db81faf4829c79dc66a301e3714ada08b4b64d9dbe"
          },
          "provenance": "native",
          "hardware": {
            "schema_version": "0.1",
            "collected_at": "2026-10-20T18:07:34.529518+00:00",
            "system": {
              "operating_system": "Windows",
              "os_release": "11",
              "architecture": "ARM64",
              "python_version": "3.14.7",
              "physical_cpu_core_count": 12,
              "logical_cpu_count": 12
            },
            "devices": [
              {
                "device_id": "cpu_0",
                "name": "Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz",
                "manufacturer": "Qualcomm Technologies Inc",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "cpu",
                "attributes": {
                  "scope": "package",
                  "physical_core_count": 12,
                  "logical_processor_count": 12
                }
              },
              {
                "device_id": "gpu_0",
                "name": "Qualcomm(R) Adreno(TM) X1-85 GPU",
                "manufacturer": "Qualcomm Incorporated",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "gpu",
                "attributes": {
                  "integrated": null,
                  "driver_name": null,
                  "driver_version": "31.0.133.1",
                  "pci_address": null
                }
              },
              {
                "device_id": "memory_0",
                "name": "System memory",
                "manufacturer": null,
                "sources": [
                  "psutil.virtual_memory"
                ],
                "device_type": "memory",
                "attributes": {
                  "memory_role": "system",
                  "total_bytes": 16757260288
                }
              }
            ],
            "collection_results": {
              "cpu": {
                "status": "ok",
                "message": null
              },
              "gpu": {
                "status": "ok",
                "message": null
              },
              "memory": {
                "status": "ok",
                "message": null
              }
            }
          },
          "runtime": {
            "versions": {
              "application": "0.1.0",
              "python": "3.14.7",
              "interpreter": "MSC v.1944 64 bit (AMD64)",
              "architecture": "ARM64",
              "numpy": "2.5.4",
              "scikit-learn": "1.9.1",
              "scipy": "1.18.1",
              "joblib": "1.6.0",
              "threadpoolctl": "3.7.0",
              "narwhals": "2.27.1",
              "cloudpickle": "3.1.2"
            },
            "thread_environment": {
              "OMP_NUM_THREADS": null,
              "OPENBLAS_NUM_THREADS": null,
              "MKL_NUM_THREADS": null,
              "NUMEXPR_NUM_THREADS": null
            },
            "threadpools": [
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
                "version": "0.3.31.dev",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              }
            ]
          },
          "recipe": {
            "policy": "rf-training-size-v1",
            "workload": "sklearn_random_forest_classifier:1.0",
            "dataset": "rf-linear-labels-v1",
            "training_rows": [
              1024,
              4096,
              16384
            ],
            "features": 16,
            "evaluation_rows": 2048,
            "train_seed": 42,
            "evaluation_seed": 43,
            "parameters": {
              "n_estimators": 32,
              "criterion": "gini",
              "max_depth": 8,
              "min_samples_split": 2,
              "min_samples_leaf": 1,
              "min_weight_fraction_leaf": 0.0,
              "max_features": "sqrt",
              "max_leaf_nodes": null,
              "min_impurity_decrease": 0.0,
              "bootstrap": true,
              "oob_score": false,
              "n_jobs": 1,
              "random_state": 314159,
              "verbose": 0,
              "warm_start": false,
              "class_weight": null,
              "ccp_alpha": 0.0,
              "max_samples": null,
              "monotonic_cst": null
            },
            "prediction_warmups": 1,
            "prediction_samples": 5,
            "fits": 1,
            "managed_array_budget": 16777216,
            "managed_array_estimate": {
              "master_and_evaluation": 1198080,
              "prepared_training": 1064960,
              "validation_hash_sort_and_output_scratch": 4194304
            },
            "requested_device": "cpu",
            "hard_timeout_seconds": null
          }
        },
        "status": "ok",
        "phase": "complete",
        "reason": null,
        "warnings": [],
        "training": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 42,
          "numpy": "2.5.4",
          "rows": 1024,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "a106de53bc8f4fb45dc3b283453cd0824fd0d25a268ede80f3dd1dfd42053966",
          "y_sha256": "de521d347597eae388f092f09866efc54c9511a8813fad283981894f38cc60c3",
          "class_counts": [
            527,
            497
          ]
        },
        "evaluation": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 43,
          "numpy": "2.5.4",
          "rows": 2048,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "06e520ae82824ea39f4645c3d74b09e0f2677d5e7a019a18b382fd88fc71e40f",
          "y_sha256": "80f7bf6b7f1406ae005b55fdf663f6d600aeeb0ec74f6fdf3348e69ad708916f",
          "class_counts": [
            1037,
            1011
          ]
        },
        "parameters": {
          "bootstrap": true,
          "ccp_alpha": 0.0,
          "class_weight": null,
          "criterion": "gini",
          "max_depth": 8,
          "max_features": "sqrt",
          "max_leaf_nodes": null,
          "max_samples": null,
          "min_impurity_decrease": 0.0,
          "min_samples_leaf": 1,
          "min_samples_split": 2,
          "min_weight_fraction_leaf": 0.0,
          "monotonic_cst": null,
          "n_estimators": 32,
          "n_jobs": 1,
          "oob_score": false,
          "random_state": 314159,
          "verbose": 0,
          "warm_start": false
        },
        "structure": {
          "classes": [
            0,
            1
          ],
          "trees": 32,
          "nodes": 3766,
          "max_depth": 8
        },
        "stages": {
          "preparation": {
            "samples_seconds": [
              2.989999484270811e-05
            ],
            "mean_seconds": 2.989999484270811e-05,
            "median_seconds": 2.989999484270811e-05,
            "minimum_seconds": 2.989999484270811e-05,
            "maximum_seconds": 2.989999484270811e-05
          },
          "initialization": {
            "samples_seconds": [
              2.9999995604157448e-05
            ],
            "mean_seconds": 2.9999995604157448e-05,
            "median_seconds": 2.9999995604157448e-05,
            "minimum_seconds": 2.9999995604157448e-05,
            "maximum_seconds": 2.9999995604157448e-05
          },
          "training": {
            "samples_seconds": [
              0.07595860000583343
            ],
            "mean_seconds": 0.07595860000583343,
            "median_seconds": 0.07595860000583343,
            "minimum_seconds": 0.07595860000583343,
            "maximum_seconds": 0.07595860000583343
          },
          "prediction": {
            "samples_seconds": [
              0.004662600011215545,
              0.006389700007275678,
              0.005739800006267615,
              0.006706999993184581,
              0.005013299989514053
            ],
            "mean_seconds": 0.005702480001491495,
            "median_seconds": 0.005739800006267615,
            "minimum_seconds": 0.004662600011215545,
            "maximum_seconds": 0.006706999993184581
          },
          "evaluation": {
            "samples_seconds": [
              0.00010309999925084412
            ],
            "mean_seconds": 0.00010309999925084412,
            "median_seconds": 0.00010309999925084412,
            "minimum_seconds": 0.00010309999925084412,
            "maximum_seconds": 0.00010309999925084412
          }
        },
        "quality": {
          "correct": 1931,
          "evaluated": 2048,
          "confusion": [
            [
              993,
              44
            ],
            [
              73,
              938
            ]
          ],
          "accuracy": 0.94287109375,
          "baseline_class": 0,
          "baseline_correct": 1037,
          "baseline_accuracy": 0.50634765625,
          "accuracy_delta": 0.4365234375
        },
        "output_sha256": "3dacb45d3e69bc73e2bff2e428f5304cb2d7402b52238ec2781586ee3c42c3f6",
        "validated_outputs": 6
      }
    },
    {
      "index": 6,
      "rows": 4096,
      "repetition": 3,
      "case_key": "1651b4e1d0343faf726932c20c0b3d9b510da00cc82b0802dd91aecdf846e2f0",
      "attempt_id": "48b4b457-2c9f-4994-afab-5f82783b70a4",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-6.json",
      "sha256": "d958006467a2ebbac9938df5597c0b4161c13ad443e49ac377c741aa17765981",
      "group": "6b5ddad202811c6fb56c609089f505f3ca01f51fd97fc7950fcfdae574b2af9e",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "6296ae3b-4c3b-4de7-adaa-b8fa7c686e15",
        "case_id": "train-4096",
        "trial_id": "c7b6a026-1787-49e7-a056-c6d1934d8475",
        "rows": 4096,
        "started_at": "2026-10-20T18:07:40.371608+00:00",
        "finished_at": "2026-10-20T18:07:40.669038+00:00",
        "context": {
          "host_label": "development-host",
          "source_revision": "source-desktop",
          "source_hashes": {
            "hardware_benchmark/__init__.py": "03f8424a32fd231f867381366ca53bad142fb9f6fbf1c7018b736a001e28d329",
            "hardware_benchmark/__main__.py": "ca82e8c5ab6ba899719864de4bb52b0a9e7320e822327e00a9c8b7d2e63478d7",
            "hardware_benchmark/benchmarks/__init__.py": "4e9d9fc8ab9c8c5f4f487ab06f24399fd73d07951cf155eabcf239c1e9a2baf6",
            "hardware_benchmark/benchmarks/cnn.py": "ab25c4c6c47d01e78ffb9c0e65a876e435cddf76d6ecc955274eeaae68d89b62",
            "hardware_benchmark/benchmarks/cnn_config.py": "0a652cf0ec34cb7eaae45645a801801d7ffb7c9c8f74aeff5e9a0e149b76812b",
            "hardware_benchmark/benchmarks/cpu_baseline.py": "55b21c4ca6a4711a5f413961d5f4057d9abc19c62f7436a7109f145a83831301",
            "hardware_benchmark/benchmarks/ml_runtime.py": "7a286fce873940db7dfc76a31d847f085a00369a64ae07dc5180f2cb828ec845",
            "hardware_benchmark/benchmarks/random_forest.py": "836d59d5e4fc1abde8f34f7c1fe9501e438579e07d0ddc066d0bfeba102dcf2d",
            "hardware_benchmark/cli.py": "be807f33fcc3c7fb2cdc355d3caf1b0cad9302d14be7af39ded85ea0d0568a31",
            "hardware_benchmark/cnn_cli.py": "fa31499fa86cb053ebbf99c337330b4a1dccea35be0591bc82e55a0aa508ed4f",
            "hardware_benchmark/comparison_cli.py": "59ab5b10ec0b1f61b458ddbe6f419093fd5e378fcf1fdf0fbdcdb068117f756e",
            "hardware_benchmark/datasets/__init__.py": "5e55fcd49edcc4fc1c378e77cbb0071652b0ad1bd6b11626f2cc6988d7287f91",
            "hardware_benchmark/datasets/cnn.py": "2dd4e9d3d940046f6b8ba8c0cb22e832dda2ce7e944fea5447bdf3a9b8c2fe30",
            "hardware_benchmark/datasets/random_forest.py": "219c42fb5c7e92af6e44eb0eb8ee8e92aee0e837460db382a98011cb05330e37",
            "hardware_benchmark/desktop/__init__.py": "893b31e4cc766731638f6470db276747971ab129fbaab71e3349e38747a70f9f",
            "hardware_benchmark/desktop/__main__.py": "9a00bb36f9da183a052384e91b1c13be3e44239ff4657d08b4a6948efea2f18c",
            "hardware_benchmark/desktop/app.py": "51e0d3f6dfc6dc903b2b622f8d6f0b8e205833b163c0407e1c9214a0d2727a9b",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "250711665cb42e1ced933e435a70c435312b757194be6737e8a237c2fc974ce3",
            "hardware_benchmark/desktop/custom_window.py": "0d214e0fb1ee05c531c6ad2a06d99ffa5534465dc2446311d3ef6e105b41e060",
            "hardware_benchmark/desktop/profiles.py": "f064d51b4b3ff24ae055f7ce185ef3839acf0fa4279dce9c7540f5eeb7c1877e",
            "hardware_benchmark/desktop/session.py": "9fb7c50e2d72dcc6d351fdb8639293a9379e3e35cecef77086600c0af7e553b3",
            "hardware_benchmark/desktop/worker.py": "e84815c6e5cde0a6e8860ed86a80846dec4342018239f1be885c88b7e245447c",
            "hardware_benchmark/discovery/__init__.py": "1cd4ed2a3029ded984c3bad9ace3b618ceee89d9bebb79330dc5f85224d9efaf",
            "hardware_benchmark/discovery/commands.py": "e866c55c7b89ef2a169274972fcc30459f7ecf99513183f05dea918410316e38",
            "hardware_benchmark/discovery/cpu.py": "b093917dca2362f990337b51c10b525bb1fdc4e78730e1065825a777c947bf5c",
            "hardware_benchmark/discovery/devices.py": "18f2b8b9a8ed6ed1d9b29b7f29703ba38e978114e6f27d3fe99ebd1646465d86",
            "hardware_benchmark/discovery/gpu.py": "6e33f375b7c187af92ac43da553a6528ed1b2fcac97665e3956cb9a25884150c",
            "hardware_benchmark/discovery/memory.py": "6ce58a1d8c0f9a4d28f045f1fc7cfc593a00f18f97400d5c8ea8695938363af7",
            "hardware_benchmark/discovery/models.py": "ecea83c8689e511e9d9ec7836763fa75550fd2a0fc604353af821a4e691b0b4f",
            "hardware_benchmark/discovery/report.py": "3efa36c805ac8ba0fe836bd57b176a5d06820cf69af95f30ebbee7261bdd1aff",
            "hardware_benchmark/discovery/validation.py": "f37645fc08ee16493a47020514862b0a056083a1039890876025c6882760fd55",
            "hardware_benchmark/experiments/__init__.py": "c36d0cfbc5ec5e8ad2a8cbfbcb5d6bf15e37f7a6abeaedcb5d35110648d67d25",
            "hardware_benchmark/experiments/cnn.py": "89d1573c23a5995ea86fe8dfc9cfd063179babc34caa796cffa8ce64732d8473",
            "hardware_benchmark/experiments/cnn_plan.py": "c2b7d0da042b0ec1878f9add08f60f44ee51d3244c859038feb04b673bf0a730",
            "hardware_benchmark/experiments/comparison_cases.py": "b9be48abc126c8ac4422fcfc97575278dd7d8f68fddf62fd375f8705f7197b24",
            "hardware_benchmark/experiments/cpu_comparison.py": "9db7d4f4377092d95162e0ccfa7ff4a119f5a68f3112bc0f5e1b32022a179dc2",
            "hardware_benchmark/experiments/rf_comparison.py": "e94a67f0fb8dbac045cd2b7a1b40d94a307bcc6e28f0b0f669a5f479cb122035",
            "hardware_benchmark/experiments/rf_execution.py": "86c1559bb5fb25992cf690e47857d27106b4782c4fca9d6c9d4061d684d1e9d4",
            "hardware_benchmark/experiments/rf_presets.py": "59bbb39979af6b2bade497eaa2f40e52e2744a771d64bcb1c5f0792a3ae016aa",
            "hardware_benchmark/experiments/rf_profiles.py": "8c5c6baf2708ff086baad639baf551117e6e39f08db0ad96b9450d4f73268f0a",
            "hardware_benchmark/experiments/rf_supervisor.py": "661022a0af215cefa7f2179e8ebb69f4b09f8b123f4bfdce63379f189453b574",
            "hardware_benchmark/experiments/rf_worker.py": "3651fe7c8c178494a62f66d6b5f752971b3e3f7387c3546e2502648b4a4c2c3f",
            "hardware_benchmark/presentation/__init__.py": "bb800724c7504045f10cdc7ee739342bca9c65367bf3f32c9e712f8e09509061",
            "hardware_benchmark/presentation/rf_assets.py": "df835b90d5bcd2f1370ca99004383c323d3c0869b0eac8936cb4f9f8d6d90985",
            "hardware_benchmark/presentation/rf_experiment_render.py": "5b2125b480c9543186a5633132b71b0a470987663b40bb7b999c5a1196366df9",
            "hardware_benchmark/presentation/rf_html.py": "be0ab452eff7174ebba7fb3cecb64b84c739a99d37c5b45a08e6097d0fafe4fb",
            "hardware_benchmark/reporting.py": "dea0f2e7ed245b0e5735f312b4239dfcc7c09b470562cebad9c68a3c70a4e12d",
            "hardware_benchmark/reports/__init__.py": "f800dff65db81442fedf1b1a9ec81dcbe348e5e5f5cf358af9de74c268b7f8d9",
            "hardware_benchmark/reports/cnn.py": "b8496c19afbac4e5624a476fcb32c33a81bf8ae636312168f2084813ca4c19f7",
            "hardware_benchmark/reports/comparison.py": "031c1a133559bc6db9ade600cfbf012df0c75ad33feaab5853f47ed90918005b",
            "hardware_benchmark/reports/export.py": "4e6e6e8df08a60420cb2491ab141c75fae8dc2decd2ac6f9d10743b792cd5278",
            "hardware_benchmark/reports/markdown.py": "7a1fc018ebfb64399d5768109ceb9bc683c8cd0a765d34aa66e89bfbf915930f",
            "hardware_benchmark/reports/reader.py": "69e84f17a051a890aa83ddb72c2a58473a8d9fb0023c6e097b8f9eeb1771b1e5",
            "hardware_benchmark/reports/rf_experiment_evidence.py": "169eb1e07a821043351318c69cf9aa5d1298b7be72a1ed8e3ff45329817d5cee",
            "hardware_benchmark/reports/rf_experiment_summary.py": "7f36e969264ca073371f22c45e1f88b020bffc263a5566af04bc56c176ce83c0",
            "hardware_benchmark/reports/rf_summary.py": "246a29b618b16ca9b8a264f29cc411cfe234560315b970ebb8d4ffe258a3814e",
            "hardware_benchmark/reports/rf_validation.py": "469b057ac29fd438bb957b47b0c1e4766b6fce65e4e5bf780773b32359ebc7bd",
            "hardware_benchmark/reports/validation.py": "cab38cfba181837f37c71f33ab53b79ea31151fe05d933b07305771e80cc1663",
            "hardware_benchmark/rf_cli.py": "098680dca1460f4c63b5d4675d5c7ead07687fb1348f84fcb2fca1c71a3e36d5",
            "hardware_benchmark/rf_experiment_cli.py": "1dc2744d47e8ea2fcbcc62f3549b8c497fb68ee975689eabb33bf8ce00ddd641",
            "hardware_benchmark/storage.py": "e32a44544b28ff604cf622db81faf4829c79dc66a301e3714ada08b4b64d9dbe"
          },
          "provenance": "native",
          "hardware": {
            "schema_version": "0.1",
            "collected_at": "2026-10-20T18:07:34.529518+00:00",
            "system": {
              "operating_system": "Windows",
              "os_release": "11",
              "architecture": "ARM64",
              "python_version": "3.14.7",
              "physical_cpu_core_count": 12,
              "logical_cpu_count": 12
            },
            "devices": [
              {
                "device_id": "cpu_0",
                "name": "Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz",
                "manufacturer": "Qualcomm Technologies Inc",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "cpu",
                "attributes": {
                  "scope": "package",
                  "physical_core_count": 12,
                  "logical_processor_count": 12
                }
              },
              {
                "device_id": "gpu_0",
                "name": "Qualcomm(R) Adreno(TM) X1-85 GPU",
                "manufacturer": "Qualcomm Incorporated",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "gpu",
                "attributes": {
                  "integrated": null,
                  "driver_name": null,
                  "driver_version": "31.0.133.1",
                  "pci_address": null
                }
              },
              {
                "device_id": "memory_0",
                "name": "System memory",
                "manufacturer": null,
                "sources": [
                  "psutil.virtual_memory"
                ],
                "device_type": "memory",
                "attributes": {
                  "memory_role": "system",
                  "total_bytes": 16757260288
                }
              }
            ],
            "collection_results": {
              "cpu": {
                "status": "ok",
                "message": null
              },
              "gpu": {
                "status": "ok",
                "message": null
              },
              "memory": {
                "status": "ok",
                "message": null
              }
            }
          },
          "runtime": {
            "versions": {
              "application": "0.1.0",
              "python": "3.14.7",
              "interpreter": "MSC v.1944 64 bit (AMD64)",
              "architecture": "ARM64",
              "numpy": "2.5.4",
              "scikit-learn": "1.9.1",
              "scipy": "1.18.1",
              "joblib": "1.6.0",
              "threadpoolctl": "3.7.0",
              "narwhals": "2.27.1",
              "cloudpickle": "3.1.2"
            },
            "thread_environment": {
              "OMP_NUM_THREADS": null,
              "OPENBLAS_NUM_THREADS": null,
              "MKL_NUM_THREADS": null,
              "NUMEXPR_NUM_THREADS": null
            },
            "threadpools": [
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
                "version": "0.3.31.dev",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              }
            ]
          },
          "recipe": {
            "policy": "rf-training-size-v1",
            "workload": "sklearn_random_forest_classifier:1.0",
            "dataset": "rf-linear-labels-v1",
            "training_rows": [
              1024,
              4096,
              16384
            ],
            "features": 16,
            "evaluation_rows": 2048,
            "train_seed": 42,
            "evaluation_seed": 43,
            "parameters": {
              "n_estimators": 32,
              "criterion": "gini",
              "max_depth": 8,
              "min_samples_split": 2,
              "min_samples_leaf": 1,
              "min_weight_fraction_leaf": 0.0,
              "max_features": "sqrt",
              "max_leaf_nodes": null,
              "min_impurity_decrease": 0.0,
              "bootstrap": true,
              "oob_score": false,
              "n_jobs": 1,
              "random_state": 314159,
              "verbose": 0,
              "warm_start": false,
              "class_weight": null,
              "ccp_alpha": 0.0,
              "max_samples": null,
              "monotonic_cst": null
            },
            "prediction_warmups": 1,
            "prediction_samples": 5,
            "fits": 1,
            "managed_array_budget": 16777216,
            "managed_array_estimate": {
              "master_and_evaluation": 1198080,
              "prepared_training": 1064960,
              "validation_hash_sort_and_output_scratch": 4194304
            },
            "requested_device": "cpu",
            "hard_timeout_seconds": null
          }
        },
        "status": "ok",
        "phase": "complete",
        "reason": null,
        "warnings": [],
        "training": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 42,
          "numpy": "2.5.4",
          "rows": 4096,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "6b88d9e9e4cb6331a07afdf9505f17e9812e2b5ba136e69ae66fc0febcc6f329",
          "y_sha256": "9276eed91816052785bd79d12f8871f5ba17d21b10e6d06956ece5e917e44ed6",
          "class_counts": [
            2091,
            2005
          ]
        },
        "evaluation": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 43,
          "numpy": "2.5.4",
          "rows": 2048,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "06e520ae82824ea39f4645c3d74b09e0f2677d5e7a019a18b382fd88fc71e40f",
          "y_sha256": "80f7bf6b7f1406ae005b55fdf663f6d600aeeb0ec74f6fdf3348e69ad708916f",
          "class_counts": [
            1037,
            1011
          ]
        },
        "parameters": {
          "bootstrap": true,
          "ccp_alpha": 0.0,
          "class_weight": null,
          "criterion": "gini",
          "max_depth": 8,
          "max_features": "sqrt",
          "max_leaf_nodes": null,
          "max_samples": null,
          "min_impurity_decrease": 0.0,
          "min_samples_leaf": 1,
          "min_samples_split": 2,
          "min_weight_fraction_leaf": 0.0,
          "monotonic_cst": null,
          "n_estimators": 32,
          "n_jobs": 1,
          "oob_score": false,
          "random_state": 314159,
          "verbose": 0,
          "warm_start": false
        },
        "structure": {
          "classes": [
            0,
            1
          ],
          "trees": 32,
          "nodes": 6462,
          "max_depth": 8
        },
        "stages": {
          "preparation": {
            "samples_seconds": [
              6.61999947624281e-05
            ],
            "mean_seconds": 6.61999947624281e-05,
            "median_seconds": 6.61999947624281e-05,
            "minimum_seconds": 6.61999947624281e-05,
            "maximum_seconds": 6.61999947624281e-05
          },
          "initialization": {
            "samples_seconds": [
              2.7600006433203816e-05
            ],
            "mean_seconds": 2.7600006433203816e-05,
            "median_seconds": 2.7600006433203816e-05,
            "minimum_seconds": 2.7600006433203816e-05,
            "maximum_seconds": 2.7600006433203816e-05
          },
          "training": {
            "samples_seconds": [
              0.2384435999993002
            ],
            "mean_seconds": 0.2384435999993002,
            "median_seconds": 0.2384435999993002,
            "minimum_seconds": 0.2384435999993002,
            "maximum_seconds": 0.2384435999993002
          },
          "prediction": {
            "samples_seconds": [
              0.005062399999587797,
              0.009202600005664863,
              0.007370300008915365,
              0.006763599987607449,
              0.005240999991656281
            ],
            "mean_seconds": 0.006727979998686351,
            "median_seconds": 0.006763599987607449,
            "minimum_seconds": 0.005062399999587797,
            "maximum_seconds": 0.009202600005664863
          },
          "evaluation": {
            "samples_seconds": [
              9.139999747276306e-05
            ],
            "mean_seconds": 9.139999747276306e-05,
            "median_seconds": 9.139999747276306e-05,
            "minimum_seconds": 9.139999747276306e-05,
            "maximum_seconds": 9.139999747276306e-05
          }
        },
        "quality": {
          "correct": 1943,
          "evaluated": 2048,
          "confusion": [
            [
              986,
              51
            ],
            [
              54,
              957
            ]
          ],
          "accuracy": 0.94873046875,
          "baseline_class": 0,
          "baseline_correct": 1037,
          "baseline_accuracy": 0.50634765625,
          "accuracy_delta": 0.4423828125
        },
        "output_sha256": "90c852ad31ba6253101679c7cde15d742e4450af842264c728aa2114628d6337",
        "validated_outputs": 6
      }
    }
  ],
  "groups": [
    {
      "id": "6b5ddad202811c6fb56c609089f505f3ca01f51fd97fc7950fcfdae574b2af9e",
      "conditions": {
        "context": {
          "source_revision": "source-desktop",
          "source_hashes": {
            "hardware_benchmark/__init__.py": "03f8424a32fd231f867381366ca53bad142fb9f6fbf1c7018b736a001e28d329",
            "hardware_benchmark/__main__.py": "ca82e8c5ab6ba899719864de4bb52b0a9e7320e822327e00a9c8b7d2e63478d7",
            "hardware_benchmark/benchmarks/__init__.py": "4e9d9fc8ab9c8c5f4f487ab06f24399fd73d07951cf155eabcf239c1e9a2baf6",
            "hardware_benchmark/benchmarks/cnn.py": "ab25c4c6c47d01e78ffb9c0e65a876e435cddf76d6ecc955274eeaae68d89b62",
            "hardware_benchmark/benchmarks/cnn_config.py": "0a652cf0ec34cb7eaae45645a801801d7ffb7c9c8f74aeff5e9a0e149b76812b",
            "hardware_benchmark/benchmarks/cpu_baseline.py": "55b21c4ca6a4711a5f413961d5f4057d9abc19c62f7436a7109f145a83831301",
            "hardware_benchmark/benchmarks/ml_runtime.py": "7a286fce873940db7dfc76a31d847f085a00369a64ae07dc5180f2cb828ec845",
            "hardware_benchmark/benchmarks/random_forest.py": "836d59d5e4fc1abde8f34f7c1fe9501e438579e07d0ddc066d0bfeba102dcf2d",
            "hardware_benchmark/cli.py": "be807f33fcc3c7fb2cdc355d3caf1b0cad9302d14be7af39ded85ea0d0568a31",
            "hardware_benchmark/cnn_cli.py": "fa31499fa86cb053ebbf99c337330b4a1dccea35be0591bc82e55a0aa508ed4f",
            "hardware_benchmark/comparison_cli.py": "59ab5b10ec0b1f61b458ddbe6f419093fd5e378fcf1fdf0fbdcdb068117f756e",
            "hardware_benchmark/datasets/__init__.py": "5e55fcd49edcc4fc1c378e77cbb0071652b0ad1bd6b11626f2cc6988d7287f91",
            "hardware_benchmark/datasets/cnn.py": "2dd4e9d3d940046f6b8ba8c0cb22e832dda2ce7e944fea5447bdf3a9b8c2fe30",
            "hardware_benchmark/datasets/random_forest.py": "219c42fb5c7e92af6e44eb0eb8ee8e92aee0e837460db382a98011cb05330e37",
            "hardware_benchmark/desktop/__init__.py": "893b31e4cc766731638f6470db276747971ab129fbaab71e3349e38747a70f9f",
            "hardware_benchmark/desktop/__main__.py": "9a00bb36f9da183a052384e91b1c13be3e44239ff4657d08b4a6948efea2f18c",
            "hardware_benchmark/desktop/app.py": "51e0d3f6dfc6dc903b2b622f8d6f0b8e205833b163c0407e1c9214a0d2727a9b",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "250711665cb42e1ced933e435a70c435312b757194be6737e8a237c2fc974ce3",
            "hardware_benchmark/desktop/custom_window.py": "0d214e0fb1ee05c531c6ad2a06d99ffa5534465dc2446311d3ef6e105b41e060",
            "hardware_benchmark/desktop/profiles.py": "f064d51b4b3ff24ae055f7ce185ef3839acf0fa4279dce9c7540f5eeb7c1877e",
            "hardware_benchmark/desktop/session.py": "9fb7c50e2d72dcc6d351fdb8639293a9379e3e35cecef77086600c0af7e553b3",
            "hardware_benchmark/desktop/worker.py": "e84815c6e5cde0a6e8860ed86a80846dec4342018239f1be885c88b7e245447c",
            "hardware_benchmark/discovery/__init__.py": "1cd4ed2a3029ded984c3bad9ace3b618ceee89d9bebb79330dc5f85224d9efaf",
            "hardware_benchmark/discovery/commands.py": "e866c55c7b89ef2a169274972fcc30459f7ecf99513183f05dea918410316e38",
            "hardware_benchmark/discovery/cpu.py": "b093917dca2362f990337b51c10b525bb1fdc4e78730e1065825a777c947bf5c",
            "hardware_benchmark/discovery/devices.py": "18f2b8b9a8ed6ed1d9b29b7f29703ba38e978114e6f27d3fe99ebd1646465d86",
            "hardware_benchmark/discovery/gpu.py": "6e33f375b7c187af92ac43da553a6528ed1b2fcac97665e3956cb9a25884150c",
            "hardware_benchmark/discovery/memory.py": "6ce58a1d8c0f9a4d28f045f1fc7cfc593a00f18f97400d5c8ea8695938363af7",
            "hardware_benchmark/discovery/models.py": "ecea83c8689e511e9d9ec7836763fa75550fd2a0fc604353af821a4e691b0b4f",
            "hardware_benchmark/discovery/report.py": "3efa36c805ac8ba0fe836bd57b176a5d06820cf69af95f30ebbee7261bdd1aff",
            "hardware_benchmark/discovery/validation.py": "f37645fc08ee16493a47020514862b0a056083a1039890876025c6882760fd55",
            "hardware_benchmark/experiments/__init__.py": "c36d0cfbc5ec5e8ad2a8cbfbcb5d6bf15e37f7a6abeaedcb5d35110648d67d25",
            "hardware_benchmark/experiments/cnn.py": "89d1573c23a5995ea86fe8dfc9cfd063179babc34caa796cffa8ce64732d8473",
            "hardware_benchmark/experiments/cnn_plan.py": "c2b7d0da042b0ec1878f9add08f60f44ee51d3244c859038feb04b673bf0a730",
            "hardware_benchmark/experiments/comparison_cases.py": "b9be48abc126c8ac4422fcfc97575278dd7d8f68fddf62fd375f8705f7197b24",
            "hardware_benchmark/experiments/cpu_comparison.py": "9db7d4f4377092d95162e0ccfa7ff4a119f5a68f3112bc0f5e1b32022a179dc2",
            "hardware_benchmark/experiments/rf_comparison.py": "e94a67f0fb8dbac045cd2b7a1b40d94a307bcc6e28f0b0f669a5f479cb122035",
            "hardware_benchmark/experiments/rf_execution.py": "86c1559bb5fb25992cf690e47857d27106b4782c4fca9d6c9d4061d684d1e9d4",
            "hardware_benchmark/experiments/rf_presets.py": "59bbb39979af6b2bade497eaa2f40e52e2744a771d64bcb1c5f0792a3ae016aa",
            "hardware_benchmark/experiments/rf_profiles.py": "8c5c6baf2708ff086baad639baf551117e6e39f08db0ad96b9450d4f73268f0a",
            "hardware_benchmark/experiments/rf_supervisor.py": "661022a0af215cefa7f2179e8ebb69f4b09f8b123f4bfdce63379f189453b574",
            "hardware_benchmark/experiments/rf_worker.py": "3651fe7c8c178494a62f66d6b5f752971b3e3f7387c3546e2502648b4a4c2c3f",
            "hardware_benchmark/presentation/__init__.py": "bb800724c7504045f10cdc7ee739342bca9c65367bf3f32c9e712f8e09509061",
            "hardware_benchmark/presentation/rf_assets.py": "df835b90d5bcd2f1370ca99004383c323d3c0869b0eac8936cb4f9f8d6d90985",
            "hardware_benchmark/presentation/rf_experiment_render.py": "5b2125b480c9543186a5633132b71b0a470987663b40bb7b999c5a1196366df9",
            "hardware_benchmark/presentation/rf_html.py": "be0ab452eff7174ebba7fb3cecb64b84c739a99d37c5b45a08e6097d0fafe4fb",
            "hardware_benchmark/reporting.py": "dea0f2e7ed245b0e5735f312b4239dfcc7c09b470562cebad9c68a3c70a4e12d",
            "hardware_benchmark/reports/__init__.py": "f800dff65db81442fedf1b1a9ec81dcbe348e5e5f5cf358af9de74c268b7f8d9",
            "hardware_benchmark/reports/cnn.py": "b8496c19afbac4e5624a476fcb32c33a81bf8ae636312168f2084813ca4c19f7",
            "hardware_benchmark/reports/comparison.py": "031c1a133559bc6db9ade600cfbf012df0c75ad33feaab5853f47ed90918005b",
            "hardware_benchmark/reports/export.py": "4e6e6e8df08a60420cb2491ab141c75fae8dc2decd2ac6f9d10743b792cd5278",
            "hardware_benchmark/reports/markdown.py": "7a1fc018ebfb64399d5768109ceb9bc683c8cd0a765d34aa66e89bfbf915930f",
            "hardware_benchmark/reports/reader.py": "69e84f17a051a890aa83ddb72c2a58473a8d9fb0023c6e097b8f9eeb1771b1e5",
            "hardware_benchmark/reports/rf_experiment_evidence.py": "169eb1e07a821043351318c69cf9aa5d1298b7be72a1ed8e3ff45329817d5cee",
            "hardware_benchmark/reports/rf_experiment_summary.py": "7f36e969264ca073371f22c45e1f88b020bffc263a5566af04bc56c176ce83c0",
            "hardware_benchmark/reports/rf_summary.py": "246a29b618b16ca9b8a264f29cc411cfe234560315b970ebb8d4ffe258a3814e",
            "hardware_benchmark/reports/rf_validation.py": "469b057ac29fd438bb957b47b0c1e4766b6fce65e4e5bf780773b32359ebc7bd",
            "hardware_benchmark/reports/validation.py": "cab38cfba181837f37c71f33ab53b79ea31151fe05d933b07305771e80cc1663",
            "hardware_benchmark/rf_cli.py": "098680dca1460f4c63b5d4675d5c7ead07687fb1348f84fcb2fca1c71a3e36d5",
            "hardware_benchmark/rf_experiment_cli.py": "1dc2744d47e8ea2fcbcc62f3549b8c497fb68ee975689eabb33bf8ce00ddd641",
            "hardware_benchmark/storage.py": "e32a44544b28ff604cf622db81faf4829c79dc66a301e3714ada08b4b64d9dbe"
          },
          "provenance": "native",
          "hardware": {
            "schema_version": "0.1",
            "collected_at": "2026-10-20T18:07:34.529518+00:00",
            "system": {
              "operating_system": "Windows",
              "os_release": "11",
              "architecture": "ARM64",
              "python_version": "3.14.7",
              "physical_cpu_core_count": 12,
              "logical_cpu_count": 12
            },
            "devices": [
              {
                "device_id": "cpu_0",
                "name": "Snapdragon(R) X 12-core X1E80100 @ 3.40 GHz",
                "manufacturer": "Qualcomm Technologies Inc",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "cpu",
                "attributes": {
                  "scope": "package",
                  "physical_core_count": 12,
                  "logical_processor_count": 12
                }
              },
              {
                "device_id": "gpu_0",
                "name": "Qualcomm(R) Adreno(TM) X1-85 GPU",
                "manufacturer": "Qualcomm Incorporated",
                "sources": [
                  "windows_cim"
                ],
                "device_type": "gpu",
                "attributes": {
                  "integrated": null,
                  "driver_name": null,
                  "driver_version": "31.0.133.1",
                  "pci_address": null
                }
              },
              {
                "device_id": "memory_0",
                "name": "System memory",
                "manufacturer": null,
                "sources": [
                  "psutil.virtual_memory"
                ],
                "device_type": "memory",
                "attributes": {
                  "memory_role": "system",
                  "total_bytes": 16757260288
                }
              }
            ],
            "collection_results": {
              "cpu": {
                "status": "ok",
                "message": null
              },
              "gpu": {
                "status": "ok",
                "message": null
              },
              "memory": {
                "status": "ok",
                "message": null
              }
            }
          },
          "runtime": {
            "versions": {
              "application": "0.1.0",
              "python": "3.14.7",
              "interpreter": "MSC v.1944 64 bit (AMD64)",
              "architecture": "ARM64",
              "numpy": "2.5.4",
              "scikit-learn": "1.9.1",
              "scipy": "1.18.1",
              "joblib": "1.6.0",
              "threadpoolctl": "3.7.0",
              "narwhals": "2.27.1",
              "cloudpickle": "3.1.2"
            },
            "thread_environment": {
              "OMP_NUM_THREADS": null,
              "OPENBLAS_NUM_THREADS": null,
              "MKL_NUM_THREADS": null,
              "NUMEXPR_NUM_THREADS": null
            },
            "threadpools": [
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\.venv\\Lib\\site-packages\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
                "version": "0.3.31.dev",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              }
            ]
          },
          "recipe": {
            "policy": "rf-training-size-v1",
            "workload": "sklearn_random_forest_classifier:1.0",
            "dataset": "rf-linear-labels-v1",
            "training_rows": [
              1024,
              4096,
              16384
            ],
            "features": 16,
            "evaluation_rows": 2048,
            "train_seed": 42,
            "evaluation_seed": 43,
            "parameters": {
              "n_estimators": 32,
              "criterion": "gini",
              "max_depth": 8,
              "min_samples_split": 2,
              "min_samples_leaf": 1,
              "min_weight_fraction_leaf": 0.0,
              "max_features": "sqrt",
              "max_leaf_nodes": null,
              "min_impurity_decrease": 0.0,
              "bootstrap": true,
              "oob_score": false,
              "n_jobs": 1,
              "random_state": 314159,
              "verbose": 0,
              "warm_start": false,
              "class_weight": null,
              "ccp_alpha": 0.0,
              "max_samples": null,
              "monotonic_cst": null
            },
            "prediction_warmups": 1,
            "prediction_samples": 5,
            "fits": 1,
            "managed_array_budget": 16777216,
            "managed_array_estimate": {
              "master_and_evaluation": 1198080,
              "prepared_training": 1064960,
              "validation_hash_sort_and_output_scratch": 4194304
            },
            "requested_device": "cpu",
            "hard_timeout_seconds": null
          }
        },
        "evaluation": {
          "recipe": "rf-linear-labels-v1",
          "rng": "PCG64",
          "seed": 43,
          "numpy": "2.5.4",
          "rows": 2048,
          "features": 16,
          "x_dtype": "<f4",
          "y_dtype": "|u1",
          "layout": "C",
          "x_sha256": "06e520ae82824ea39f4645c3d74b09e0f2677d5e7a019a18b382fd88fc71e40f",
          "y_sha256": "80f7bf6b7f1406ae005b55fdf663f6d600aeeb0ec74f6fdf3348e69ad708916f",
          "class_counts": [
            1037,
            1011
          ]
        },
        "parameters": {
          "bootstrap": true,
          "ccp_alpha": 0.0,
          "class_weight": null,
          "criterion": "gini",
          "max_depth": 8,
          "max_features": "sqrt",
          "max_leaf_nodes": null,
          "max_samples": null,
          "min_impurity_decrease": 0.0,
          "min_samples_leaf": 1,
          "min_samples_split": 2,
          "min_weight_fraction_leaf": 0.0,
          "monotonic_cst": null,
          "n_estimators": 32,
          "n_jobs": 1,
          "oob_score": false,
          "random_state": 314159,
          "verbose": 0,
          "warm_start": false
        },
        "policy": {
          "dtype": "float32",
          "layout": "C",
          "max_slots": 9,
          "max_trials_per_size": 3,
          "measurement": {
            "dataset": "rf-linear-labels-v1",
            "evaluation_rows": 2048,
            "evaluation_seed": 43,
            "features": 16,
            "fits": 1,
            "hard_timeout_seconds": null,
            "managed_array_budget": 16777216,
            "managed_array_estimate": {
              "master_and_evaluation": 1198080,
              "prepared_training": 1064960,
              "validation_hash_sort_and_output_scratch": 4194304
            },
            "parameters": {
              "bootstrap": true,
              "ccp_alpha": 0.0,
              "class_weight": null,
              "criterion": "gini",
              "max_depth": 8,
              "max_features": "sqrt",
              "max_leaf_nodes": null,
              "max_samples": null,
              "min_impurity_decrease": 0.0,
              "min_samples_leaf": 1,
              "min_samples_split": 2,
              "min_weight_fraction_leaf": 0.0,
              "monotonic_cst": null,
              "n_estimators": 32,
              "n_jobs": 1,
              "oob_score": false,
              "random_state": 314159,
              "verbose": 0,
              "warm_start": false
            },
            "policy": "rf-training-size-v1",
            "prediction_samples": 5,
            "prediction_warmups": 1,
            "requested_device": "cpu",
            "train_seed": 42,
            "training_rows": [
              1024,
              4096,
              16384
            ],
            "workload": "sklearn_random_forest_classifier:1.0"
          },
          "model": "RandomForestClassifier",
          "order": "serial-round-major",
          "policy": "rf-configurable-size-repeat-v1",
          "required_runtime": {
            "joblib": "1.6.0",
            "scikit-learn": "1.9.1",
            "scipy": "1.18.1",
            "threadpoolctl": "3.7.0"
          }
        }
      },
      "reason": "Same recorded fixed conditions"
    }
  ],
  "cases": [
    {
      "group": "6b5ddad202811c6fb56c609089f505f3ca01f51fd97fc7950fcfdae574b2af9e",
      "rows": 1024,
      "successful_trials": 3,
      "requested_trials": 3,
      "observation_indices": [
        1,
        3,
        5
      ],
      "prediction_call_count": 15,
      "training_seconds": {
        "observations": [
          0.08372540000709705,
          0.07749750000948552,
          0.07595860000583343
        ],
        "n": 3,
        "mean": 0.079060500007472,
        "median": 0.07749750000948552,
        "minimum": 0.07595860000583343,
        "maximum": 0.08372540000709705,
        "sample_sd": 0.004112544505556924
      },
      "prediction_trial_medians_seconds": {
        "observations": [
          0.005534599986276589,
          0.004813599996850826,
          0.005739800006267615
        ],
        "n": 3,
        "mean": 0.005362666663131677,
        "median": 0.005534599986276589,
        "minimum": 0.004813599996850826,
        "maximum": 0.005739800006267615,
        "sample_sd": 0.00048644877948932574
      },
      "accuracy": {
        "observations": [
          0.94287109375,
          0.94287109375,
          0.94287109375
        ],
        "n": 3,
        "mean": 0.94287109375,
        "median": 0.94287109375,
        "minimum": 0.94287109375,
        "maximum": 0.94287109375,
        "sample_sd": 0.0
      },
      "baseline_accuracy": {
        "observations": [
          0.50634765625,
          0.50634765625,
          0.50634765625
        ],
        "n": 3,
        "mean": 0.50634765625,
        "median": 0.50634765625,
        "minimum": 0.50634765625,
        "maximum": 0.50634765625,
        "sample_sd": 0.0
      },
      "accuracy_delta": {
        "observations": [
          0.4365234375,
          0.4365234375,
          0.4365234375
        ],
        "n": 3,
        "mean": 0.4365234375,
        "median": 0.4365234375,
        "minimum": 0.4365234375,
        "maximum": 0.4365234375,
        "sample_sd": 0.0
      }
    },
    {
      "group": "6b5ddad202811c6fb56c609089f505f3ca01f51fd97fc7950fcfdae574b2af9e",
      "rows": 4096,
      "successful_trials": 3,
      "requested_trials": 3,
      "observation_indices": [
        2,
        4,
        6
      ],
      "prediction_call_count": 15,
      "training_seconds": {
        "observations": [
          0.23955910000950098,
          0.23564349999651313,
          0.2384435999993002
        ],
        "n": 3,
        "mean": 0.2378820666684381,
        "median": 0.2384435999993002,
        "minimum": 0.23564349999651313,
        "maximum": 0.23955910000950098,
        "sample_sd": 0.002017292895610211
      },
      "prediction_trial_medians_seconds": {
        "observations": [
          0.006328200004645623,
          0.006667400011792779,
          0.006763599987607449
        ],
        "n": 3,
        "mean": 0.0065864000013486175,
        "median": 0.006667400011792779,
        "minimum": 0.006328200004645623,
        "maximum": 0.006763599987607449,
        "sample_sd": 0.00022872262144299445
      },
      "accuracy": {
        "observations": [
          0.94873046875,
          0.94873046875,
          0.94873046875
        ],
        "n": 3,
        "mean": 0.94873046875,
        "median": 0.94873046875,
        "minimum": 0.94873046875,
        "maximum": 0.94873046875,
        "sample_sd": 0.0
      },
      "baseline_accuracy": {
        "observations": [
          0.50634765625,
          0.50634765625,
          0.50634765625
        ],
        "n": 3,
        "mean": 0.50634765625,
        "median": 0.50634765625,
        "minimum": 0.50634765625,
        "maximum": 0.50634765625,
        "sample_sd": 0.0
      },
      "accuracy_delta": {
        "observations": [
          0.4423828125,
          0.4423828125,
          0.4423828125
        ],
        "n": 3,
        "mean": 0.4423828125,
        "median": 0.4423828125,
        "minimum": 0.4423828125,
        "maximum": 0.4423828125,
        "sample_sd": 0.0
      }
    }
  ],
  "coverage": {
    "ok": 6
  }
}
```
