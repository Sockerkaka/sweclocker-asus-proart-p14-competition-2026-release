# Configurable random-forest experiment

How do training size and repeated fresh fits affect RF training time, prediction time and held-out quality?

Profile: Desktop reusable pilot

Session: 5114317c-f074-45b2-955c-9e73a5b38a98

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
| 1 | 1024 | 1 | ok | True | 166.2 | 6.811 | 5 | 94.29 | 50.63 | — |
| 2 | 4096 | 1 | ok | True | 382.5 | 10.99 | 5 | 94.87 | 50.63 | — |
| 3 | 1024 | 2 | ok | True | 115.3 | 10.04 | 5 | 94.29 | 50.63 | — |
| 4 | 4096 | 2 | ok | True | 377.5 | 11.2 | 5 | 94.87 | 50.63 | — |
| 5 | 1024 | 3 | ok | True | 143.1 | 9.772 | 5 | 94.29 | 50.63 | — |
| 6 | 4096 | 3 | ok | True | 385.6 | 10.34 | 5 | 94.87 | 50.63 | — |

## Compatible-case summaries

n/N is successful trials in this group / all requested trials at that size. Mean, median, range and sample SD summarize only the listed trial indices. Prediction aggregates use one median per trial, never all calls pooled together.

| Group | Rows | Trials n/N | Indices | Measure | Mean | Median | Min | Max | Sample SD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 8b43ad4c8ece | 1024 | 3/3 | 1, 3, 5 | Fit ms | 141.5 | 143.1 | 115.3 | 166.2 | 25.51 |
| 8b43ad4c8ece | 1024 | 3/3 | 1, 3, 5 | Per-trial prediction median ms | 8.876 | 9.772 | 6.811 | 10.04 | 1.794 |
| 8b43ad4c8ece | 1024 | 3/3 | 1, 3, 5 | Accuracy % | 94.29 | 94.29 | 94.29 | 94.29 | 0 |
| 8b43ad4c8ece | 1024 | 3/3 | 1, 3, 5 | Baseline % | 50.63 | 50.63 | 50.63 | 50.63 | 0 |
| 8b43ad4c8ece | 1024 | 3/3 | 1, 3, 5 | Accuracy delta percentage points | 43.65 | 43.65 | 43.65 | 43.65 | 0 |
| 8b43ad4c8ece | 4096 | 3/3 | 2, 4, 6 | Fit ms | 381.9 | 382.5 | 377.5 | 385.6 | 4.091 |
| 8b43ad4c8ece | 4096 | 3/3 | 2, 4, 6 | Per-trial prediction median ms | 10.84 | 10.99 | 10.34 | 11.2 | 0.4467 |
| 8b43ad4c8ece | 4096 | 3/3 | 2, 4, 6 | Accuracy % | 94.87 | 94.87 | 94.87 | 94.87 | 0 |
| 8b43ad4c8ece | 4096 | 3/3 | 2, 4, 6 | Baseline % | 50.63 | 50.63 | 50.63 | 50.63 | 0 |
| 8b43ad4c8ece | 4096 | 3/3 | 2, 4, 6 | Accuracy delta percentage points | 44.24 | 44.24 | 44.24 | 44.24 | 0 |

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
  "session_id": "5114317c-f074-45b2-955c-9e73a5b38a98",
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
      "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
      "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
      "hardware_benchmark/desktop/custom_controller.py": "9a6c7acc837b1c5d054d67456025d061406cd3513ad37a92fddb95e1d5662842",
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
      "collected_at": "2026-10-20T18:14:49.576397+00:00",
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
    "generation_seconds": 0.0027883000002475455,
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
      "attempt_id": "1a152371-c3b9-493f-a2e6-898a9c5d8f2e",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-1.json",
      "sha256": "7b3f25c400efe763bbd2612d99f93496af290e493cc8fa1e0a21f7eeab51ccf6",
      "group": "8b43ad4c8eceebefc00e0c01eee389ebf7601acd2dd54160fa9be0639b7b6b70",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "5114317c-f074-45b2-955c-9e73a5b38a98",
        "case_id": "train-1024",
        "trial_id": "b5d59b67-67ca-4da3-93e5-7713d40b4d46",
        "rows": 1024,
        "started_at": "2026-10-20T18:14:56.846577+00:00",
        "finished_at": "2026-10-20T18:14:57.077938+00:00",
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
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "9a6c7acc837b1c5d054d67456025d061406cd3513ad37a92fddb95e1d5662842",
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
            "collected_at": "2026-10-20T18:14:49.576397+00:00",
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
              0.0001545999984955415
            ],
            "mean_seconds": 0.0001545999984955415,
            "median_seconds": 0.0001545999984955415,
            "minimum_seconds": 0.0001545999984955415,
            "maximum_seconds": 0.0001545999984955415
          },
          "initialization": {
            "samples_seconds": [
              4.949999856762588e-05
            ],
            "mean_seconds": 4.949999856762588e-05,
            "median_seconds": 4.949999856762588e-05,
            "minimum_seconds": 4.949999856762588e-05,
            "maximum_seconds": 4.949999856762588e-05
          },
          "training": {
            "samples_seconds": [
              0.16622759999881964
            ],
            "mean_seconds": 0.16622759999881964,
            "median_seconds": 0.16622759999881964,
            "minimum_seconds": 0.16622759999881964,
            "maximum_seconds": 0.16622759999881964
          },
          "prediction": {
            "samples_seconds": [
              0.007802699998137541,
              0.006810500010033138,
              0.006536199987749569,
              0.006125699990661815,
              0.008733599999686703
            ],
            "mean_seconds": 0.007201739997253753,
            "median_seconds": 0.006810500010033138,
            "minimum_seconds": 0.006125699990661815,
            "maximum_seconds": 0.008733599999686703
          },
          "evaluation": {
            "samples_seconds": [
              0.00020360000780783594
            ],
            "mean_seconds": 0.00020360000780783594,
            "median_seconds": 0.00020360000780783594,
            "minimum_seconds": 0.00020360000780783594,
            "maximum_seconds": 0.00020360000780783594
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
      "attempt_id": "7e1802cc-2f9d-462b-97d6-de6e3cc26171",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-2.json",
      "sha256": "d40ebb27523e72801fc09e013ad9dd2e161889840bc3b618fdc5eea432969fb3",
      "group": "8b43ad4c8eceebefc00e0c01eee389ebf7601acd2dd54160fa9be0639b7b6b70",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "5114317c-f074-45b2-955c-9e73a5b38a98",
        "case_id": "train-4096",
        "trial_id": "b4cbdd1e-a4e6-4876-a698-93db5e73a995",
        "rows": 4096,
        "started_at": "2026-10-20T18:14:57.105816+00:00",
        "finished_at": "2026-10-20T18:14:57.578377+00:00",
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
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "9a6c7acc837b1c5d054d67456025d061406cd3513ad37a92fddb95e1d5662842",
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
            "collected_at": "2026-10-20T18:14:49.576397+00:00",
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
              0.00011529999028425664
            ],
            "mean_seconds": 0.00011529999028425664,
            "median_seconds": 0.00011529999028425664,
            "minimum_seconds": 0.00011529999028425664,
            "maximum_seconds": 0.00011529999028425664
          },
          "initialization": {
            "samples_seconds": [
              3.029999788850546e-05
            ],
            "mean_seconds": 3.029999788850546e-05,
            "median_seconds": 3.029999788850546e-05,
            "minimum_seconds": 3.029999788850546e-05,
            "maximum_seconds": 3.029999788850546e-05
          },
          "training": {
            "samples_seconds": [
              0.3825122999987798
            ],
            "mean_seconds": 0.3825122999987798,
            "median_seconds": 0.3825122999987798,
            "minimum_seconds": 0.3825122999987798,
            "maximum_seconds": 0.3825122999987798
          },
          "prediction": {
            "samples_seconds": [
              0.01303360000019893,
              0.012759699995513074,
              0.010263399992254563,
              0.010986199995386414,
              0.007956599991302937
            ],
            "mean_seconds": 0.010999899994931183,
            "median_seconds": 0.010986199995386414,
            "minimum_seconds": 0.007956599991302937,
            "maximum_seconds": 0.01303360000019893
          },
          "evaluation": {
            "samples_seconds": [
              0.00016650000179652125
            ],
            "mean_seconds": 0.00016650000179652125,
            "median_seconds": 0.00016650000179652125,
            "minimum_seconds": 0.00016650000179652125,
            "maximum_seconds": 0.00016650000179652125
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
      "attempt_id": "6c6b98c4-ffd6-41ef-9f84-96bdc924016e",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-3.json",
      "sha256": "f389a9b5cc85883a845b908ea2f3dca0e03f386dc7234a20f9f9113744dcc8a8",
      "group": "8b43ad4c8eceebefc00e0c01eee389ebf7601acd2dd54160fa9be0639b7b6b70",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "5114317c-f074-45b2-955c-9e73a5b38a98",
        "case_id": "train-1024",
        "trial_id": "de8d72b6-518c-449a-adf6-16e4bfd276c4",
        "rows": 1024,
        "started_at": "2026-10-20T18:14:57.602878+00:00",
        "finished_at": "2026-10-20T18:14:57.795943+00:00",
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
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "9a6c7acc837b1c5d054d67456025d061406cd3513ad37a92fddb95e1d5662842",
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
            "collected_at": "2026-10-20T18:14:49.576397+00:00",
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
              5.319999763742089e-05
            ],
            "mean_seconds": 5.319999763742089e-05,
            "median_seconds": 5.319999763742089e-05,
            "minimum_seconds": 5.319999763742089e-05,
            "maximum_seconds": 5.319999763742089e-05
          },
          "initialization": {
            "samples_seconds": [
              2.0400009816512465e-05
            ],
            "mean_seconds": 2.0400009816512465e-05,
            "median_seconds": 2.0400009816512465e-05,
            "minimum_seconds": 2.0400009816512465e-05,
            "maximum_seconds": 2.0400009816512465e-05
          },
          "training": {
            "samples_seconds": [
              0.11528939999698196
            ],
            "mean_seconds": 0.11528939999698196,
            "median_seconds": 0.11528939999698196,
            "minimum_seconds": 0.11528939999698196,
            "maximum_seconds": 0.11528939999698196
          },
          "prediction": {
            "samples_seconds": [
              0.010044399998150766,
              0.005867400002898648,
              0.010324000002583489,
              0.00909640001191292,
              0.01603590000013355
            ],
            "mean_seconds": 0.010273620003135874,
            "median_seconds": 0.010044399998150766,
            "minimum_seconds": 0.005867400002898648,
            "maximum_seconds": 0.01603590000013355
          },
          "evaluation": {
            "samples_seconds": [
              0.00019530000281520188
            ],
            "mean_seconds": 0.00019530000281520188,
            "median_seconds": 0.00019530000281520188,
            "minimum_seconds": 0.00019530000281520188,
            "maximum_seconds": 0.00019530000281520188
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
      "attempt_id": "3fd58cef-7f60-40da-bbb2-9e265e56c964",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-4.json",
      "sha256": "1ee1c1ef5500e5421e72ad0b0ce61ac8c72b703aac3fbf9033c760083b3c470f",
      "group": "8b43ad4c8eceebefc00e0c01eee389ebf7601acd2dd54160fa9be0639b7b6b70",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "5114317c-f074-45b2-955c-9e73a5b38a98",
        "case_id": "train-4096",
        "trial_id": "71272e43-051d-421a-a9f8-41cc8152d0cb",
        "rows": 4096,
        "started_at": "2026-10-20T18:14:57.830573+00:00",
        "finished_at": "2026-10-20T18:14:58.320585+00:00",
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
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "9a6c7acc837b1c5d054d67456025d061406cd3513ad37a92fddb95e1d5662842",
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
            "collected_at": "2026-10-20T18:14:49.576397+00:00",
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
              6.679999933112413e-05
            ],
            "mean_seconds": 6.679999933112413e-05,
            "median_seconds": 6.679999933112413e-05,
            "minimum_seconds": 6.679999933112413e-05,
            "maximum_seconds": 6.679999933112413e-05
          },
          "initialization": {
            "samples_seconds": [
              2.749999111983925e-05
            ],
            "mean_seconds": 2.749999111983925e-05,
            "median_seconds": 2.749999111983925e-05,
            "minimum_seconds": 2.749999111983925e-05,
            "maximum_seconds": 2.749999111983925e-05
          },
          "training": {
            "samples_seconds": [
              0.3775284000003012
            ],
            "mean_seconds": 0.3775284000003012,
            "median_seconds": 0.3775284000003012,
            "minimum_seconds": 0.3775284000003012,
            "maximum_seconds": 0.3775284000003012
          },
          "prediction": {
            "samples_seconds": [
              0.01782590000948403,
              0.013444500000332482,
              0.011200100008863956,
              0.008570100006181747,
              0.010087100003147498
            ],
            "mean_seconds": 0.012225540005601943,
            "median_seconds": 0.011200100008863956,
            "minimum_seconds": 0.008570100006181747,
            "maximum_seconds": 0.01782590000948403
          },
          "evaluation": {
            "samples_seconds": [
              0.0001387999946018681
            ],
            "mean_seconds": 0.0001387999946018681,
            "median_seconds": 0.0001387999946018681,
            "minimum_seconds": 0.0001387999946018681,
            "maximum_seconds": 0.0001387999946018681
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
      "attempt_id": "5603f69c-ef20-4957-8986-9b708cb451c9",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-5.json",
      "sha256": "ce686d12f67aaead78a7a9259c3734c0ae314c3cc651d4f2edf56a956bca8f5a",
      "group": "8b43ad4c8eceebefc00e0c01eee389ebf7601acd2dd54160fa9be0639b7b6b70",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "5114317c-f074-45b2-955c-9e73a5b38a98",
        "case_id": "train-1024",
        "trial_id": "6e5e3874-b368-4587-b9d8-1933420cf2e9",
        "rows": 1024,
        "started_at": "2026-10-20T18:14:58.340218+00:00",
        "finished_at": "2026-10-20T18:14:58.562917+00:00",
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
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "9a6c7acc837b1c5d054d67456025d061406cd3513ad37a92fddb95e1d5662842",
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
            "collected_at": "2026-10-20T18:14:49.576397+00:00",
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
              2.7399990358389914e-05
            ],
            "mean_seconds": 2.7399990358389914e-05,
            "median_seconds": 2.7399990358389914e-05,
            "minimum_seconds": 2.7399990358389914e-05,
            "maximum_seconds": 2.7399990358389914e-05
          },
          "initialization": {
            "samples_seconds": [
              1.8999999156221747e-05
            ],
            "mean_seconds": 1.8999999156221747e-05,
            "median_seconds": 1.8999999156221747e-05,
            "minimum_seconds": 1.8999999156221747e-05,
            "maximum_seconds": 1.8999999156221747e-05
          },
          "training": {
            "samples_seconds": [
              0.1431190000002971
            ],
            "mean_seconds": 0.1431190000002971,
            "median_seconds": 0.1431190000002971,
            "minimum_seconds": 0.1431190000002971,
            "maximum_seconds": 0.1431190000002971
          },
          "prediction": {
            "samples_seconds": [
              0.0071690999902784824,
              0.012587500008521602,
              0.009771600001840852,
              0.010618299987982027,
              0.00847559999965597
            ],
            "mean_seconds": 0.009724419997655786,
            "median_seconds": 0.009771600001840852,
            "minimum_seconds": 0.0071690999902784824,
            "maximum_seconds": 0.012587500008521602
          },
          "evaluation": {
            "samples_seconds": [
              0.00021300000662449747
            ],
            "mean_seconds": 0.00021300000662449747,
            "median_seconds": 0.00021300000662449747,
            "minimum_seconds": 0.00021300000662449747,
            "maximum_seconds": 0.00021300000662449747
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
      "attempt_id": "e52e4eee-04b7-417d-a908-6d9eee3f14c7",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-6.json",
      "sha256": "9f0065634359ca5e4efe2caaf9b68a538a8400e7833d1e8acdaae9ee875104b6",
      "group": "8b43ad4c8eceebefc00e0c01eee389ebf7601acd2dd54160fa9be0639b7b6b70",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "5114317c-f074-45b2-955c-9e73a5b38a98",
        "case_id": "train-4096",
        "trial_id": "778c7872-85d4-4b46-b8cb-e61da8b3858f",
        "rows": 4096,
        "started_at": "2026-10-20T18:14:58.588160+00:00",
        "finished_at": "2026-10-20T18:14:59.060691+00:00",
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
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "9a6c7acc837b1c5d054d67456025d061406cd3513ad37a92fddb95e1d5662842",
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
            "collected_at": "2026-10-20T18:14:49.576397+00:00",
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
              3.100000321865082e-05
            ],
            "mean_seconds": 3.100000321865082e-05,
            "median_seconds": 3.100000321865082e-05,
            "minimum_seconds": 3.100000321865082e-05,
            "maximum_seconds": 3.100000321865082e-05
          },
          "initialization": {
            "samples_seconds": [
              1.7999991541728377e-05
            ],
            "mean_seconds": 1.7999991541728377e-05,
            "median_seconds": 1.7999991541728377e-05,
            "minimum_seconds": 1.7999991541728377e-05,
            "maximum_seconds": 1.7999991541728377e-05
          },
          "training": {
            "samples_seconds": [
              0.3856400999939069
            ],
            "mean_seconds": 0.3856400999939069,
            "median_seconds": 0.3856400999939069,
            "minimum_seconds": 0.3856400999939069,
            "maximum_seconds": 0.3856400999939069
          },
          "prediction": {
            "samples_seconds": [
              0.010341999994125217,
              0.009771099998033606,
              0.011293000003206544,
              0.009578400000464171,
              0.010410399991087615
            ],
            "mean_seconds": 0.01027897999738343,
            "median_seconds": 0.010341999994125217,
            "minimum_seconds": 0.009578400000464171,
            "maximum_seconds": 0.011293000003206544
          },
          "evaluation": {
            "samples_seconds": [
              0.00019289999909233302
            ],
            "mean_seconds": 0.00019289999909233302,
            "median_seconds": 0.00019289999909233302,
            "minimum_seconds": 0.00019289999909233302,
            "maximum_seconds": 0.00019289999909233302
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
      "id": "8b43ad4c8eceebefc00e0c01eee389ebf7601acd2dd54160fa9be0639b7b6b70",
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
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "9a6c7acc837b1c5d054d67456025d061406cd3513ad37a92fddb95e1d5662842",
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
            "collected_at": "2026-10-20T18:14:49.576397+00:00",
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
      "group": "8b43ad4c8eceebefc00e0c01eee389ebf7601acd2dd54160fa9be0639b7b6b70",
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
          0.16622759999881964,
          0.11528939999698196,
          0.1431190000002971
        ],
        "n": 3,
        "mean": 0.1415453333320329,
        "median": 0.1431190000002971,
        "minimum": 0.11528939999698196,
        "maximum": 0.16622759999881964,
        "sample_sd": 0.025505536162643366
      },
      "prediction_trial_medians_seconds": {
        "observations": [
          0.006810500010033138,
          0.010044399998150766,
          0.009771600001840852
        ],
        "n": 3,
        "mean": 0.008875500003341585,
        "median": 0.009771600001840852,
        "minimum": 0.006810500010033138,
        "maximum": 0.010044399998150766,
        "sample_sd": 0.0017935366427172844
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
      "group": "8b43ad4c8eceebefc00e0c01eee389ebf7601acd2dd54160fa9be0639b7b6b70",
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
          0.3825122999987798,
          0.3775284000003012,
          0.3856400999939069
        ],
        "n": 3,
        "mean": 0.38189359999766265,
        "median": 0.3825122999987798,
        "minimum": 0.3775284000003012,
        "maximum": 0.3856400999939069,
        "sample_sd": 0.004091089276110038
      },
      "prediction_trial_medians_seconds": {
        "observations": [
          0.010986199995386414,
          0.011200100008863956,
          0.010341999994125217
        ],
        "n": 3,
        "mean": 0.010842766666125195,
        "median": 0.010986199995386414,
        "minimum": 0.010341999994125217,
        "maximum": 0.011200100008863956,
        "sample_sd": 0.0004466696192723137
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
