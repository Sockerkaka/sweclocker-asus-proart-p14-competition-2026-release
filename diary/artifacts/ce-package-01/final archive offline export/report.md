# Configurable random-forest experiment

How do training size and repeated fresh fits affect RF training time, prediction time and held-out quality?

Profile: Size repeatability

Session: 8dadaa0b-7a16-44ee-80a9-d14a22e6875b

Selected training rows: 1024, 4096. Requested trials per size: 3. Varied: Training rows (nested prefixes); Independent fresh-fit repetition.

Fixed: 16 float32 features, PCG64 seeds 42/43, 2048 held-out rows, 32 trees, depth <= 8, model seed 314159, n_jobs=1, one untimed prediction warmup and five timed prediction calls per trial.

Recorded host: development-machine-packaged; evidence: native; CPU: Unknown.
Recorded runtime: Python 3.14.7, NumPy 2.5.4, scikit-learn 1.9.1; architecture: ARM64.
Source revision: private-revision-048-working-package. Full source hashes and runtime thread metadata are in the evidence details.
n_jobs=1 is the forest setting, not a verified whole-process thread limit. GPU inventory does not indicate GPU execution.

Fit timing measures model.fit, excluding data generation, preparation, initialization and external checks. Prediction timing measures one predict_proba call on all 2048 held-out rows, including its output allocation. Warmup, external validation and checkpoint writes are excluded. Shared generation time is session evidence, not a per-trial observation.

## Coverage and individual observations

Times are milliseconds. A trial is one attempted fresh fit. Prediction median summarizes calls within that trial. Non-success measurements are partial evidence, excluded from aggregates.

| Trial | Rows | Repeat | Status | Included | Fit ms | Prediction median ms | Calls | Accuracy % | Baseline % | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1024 | 1 | ok | True | 86.76 | 5.291 | 5 | 94.29 | 50.63 | — |
| 2 | 4096 | 1 | ok | True | 208.3 | 5.576 | 5 | 94.87 | 50.63 | — |
| 3 | 1024 | 2 | ok | True | 71.95 | 5.594 | 5 | 94.29 | 50.63 | — |
| 4 | 4096 | 2 | ok | True | 216.4 | 5.372 | 5 | 94.87 | 50.63 | — |
| 5 | 1024 | 3 | ok | True | 71.21 | 5.003 | 5 | 94.29 | 50.63 | — |
| 6 | 4096 | 3 | ok | True | 208.6 | 5.504 | 5 | 94.87 | 50.63 | — |

## Compatible-case summaries

n/N is successful trials in this group / all requested trials at that size. Mean, median, range and sample SD summarize only the listed trial indices. Prediction aggregates use one median per trial, never all calls pooled together.

| Group | Rows | Trials n/N | Indices | Measure | Mean | Median | Min | Max | Sample SD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 66053faece61 | 1024 | 3/3 | 1, 3, 5 | Fit ms | 76.64 | 71.95 | 71.21 | 86.76 | 8.775 |
| 66053faece61 | 1024 | 3/3 | 1, 3, 5 | Per-trial prediction median ms | 5.296 | 5.291 | 5.003 | 5.594 | 0.2956 |
| 66053faece61 | 1024 | 3/3 | 1, 3, 5 | Accuracy % | 94.29 | 94.29 | 94.29 | 94.29 | 0 |
| 66053faece61 | 1024 | 3/3 | 1, 3, 5 | Baseline % | 50.63 | 50.63 | 50.63 | 50.63 | 0 |
| 66053faece61 | 1024 | 3/3 | 1, 3, 5 | Accuracy delta percentage points | 43.65 | 43.65 | 43.65 | 43.65 | 0 |
| 66053faece61 | 4096 | 3/3 | 2, 4, 6 | Fit ms | 211.1 | 208.6 | 208.3 | 216.4 | 4.591 |
| 66053faece61 | 4096 | 3/3 | 2, 4, 6 | Per-trial prediction median ms | 5.484 | 5.504 | 5.372 | 5.576 | 0.1037 |
| 66053faece61 | 4096 | 3/3 | 2, 4, 6 | Accuracy % | 94.87 | 94.87 | 94.87 | 94.87 | 0 |
| 66053faece61 | 4096 | 3/3 | 2, 4, 6 | Baseline % | 50.63 | 50.63 | 50.63 | 50.63 | 0 |
| 66053faece61 | 4096 | 3/3 | 2, 4, 6 | Accuracy delta percentage points | 44.24 | 44.24 | 44.24 | 44.24 | 0 |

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
  "session_id": "8dadaa0b-7a16-44ee-80a9-d14a22e6875b",
  "question": "How do training size and repeated fresh fits affect RF training time, prediction time and held-out quality?",
  "plan": {
    "format": "rf_experiment_plan",
    "version": "1.0",
    "profile": {
      "format": "rf_experiment_profile",
      "version": "1.0",
      "name": "Size repeatability",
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
    "profile_sha256": "610a456963b6e21b3913c18f10057e386839994432e1c4355ab2f1d1d5a0f69d",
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
    "host_label": "development-machine-packaged",
    "source_revision": "private-revision-048-working-package",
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
      "hardware_benchmark/desktop/__main__.py": "23d239f28461463d29e608537bb3ad507b789b6fa54f79508a795343bb65fb2e",
      "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
      "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
      "hardware_benchmark/desktop/custom_controller.py": "818b3d104e97245875c16a74839d68111fbe01b00eea72b77c245529b7a2dd97",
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
      "hardware_benchmark/experiments/rf_supervisor.py": "f6596cf9509f501ba6254b0fd48c65888151105472481094bd7078c00c7931ee",
      "hardware_benchmark/experiments/rf_worker.py": "753a25d348e8d3162fb6b59e4bc7dc21d96692720c23b3622032fdede682b9a6",
      "hardware_benchmark/portable.py": "6d1113d0c4293e5fb461346fad3272c8e34f1d94c4d08659261ce70448b3e500",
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
      "collected_at": "2026-10-20T18:48:01.874779+00:00",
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
          "status": "error",
          "message": "[WinError 2] The system cannot find the file specified"
        },
        "gpu": {
          "status": "error",
          "message": "[WinError 2] The system cannot find the file specified"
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
          "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
          "version": "0.3.34.106.0",
          "threading_layer": "pthreads",
          "architecture": "Haswell"
        },
        {
          "user_api": "openmp",
          "internal_api": "openmp",
          "num_threads": 12,
          "prefix": "vcomp",
          "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\sklearn\\.libs\\vcomp140.dll",
          "version": null
        },
        {
          "user_api": "blas",
          "internal_api": "openblas",
          "num_threads": 12,
          "prefix": "libscipy_openblas",
          "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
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
    "generation_seconds": 0.0031964999943738803,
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
      "attempt_id": "e42abe42-d4be-4ef6-ab78-b00a3143f5ad",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-1.json",
      "sha256": "fac32808a9f606986c69dc8c670ebe324c438d6613e78a5affeb88e7e098ef3b",
      "group": "66053faece61fba47b6759ba46216caffc9134d15dad35b8e6eef53f26476fb2",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "8dadaa0b-7a16-44ee-80a9-d14a22e6875b",
        "case_id": "train-1024",
        "trial_id": "4128ea82-941f-4f2f-bc69-19dca86bc774",
        "rows": 1024,
        "started_at": "2026-10-20T18:48:03.961154+00:00",
        "finished_at": "2026-10-20T18:48:04.097768+00:00",
        "context": {
          "host_label": "development-machine-packaged",
          "source_revision": "private-revision-048-working-package",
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
            "hardware_benchmark/desktop/__main__.py": "23d239f28461463d29e608537bb3ad507b789b6fa54f79508a795343bb65fb2e",
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "818b3d104e97245875c16a74839d68111fbe01b00eea72b77c245529b7a2dd97",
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
            "hardware_benchmark/experiments/rf_supervisor.py": "f6596cf9509f501ba6254b0fd48c65888151105472481094bd7078c00c7931ee",
            "hardware_benchmark/experiments/rf_worker.py": "753a25d348e8d3162fb6b59e4bc7dc21d96692720c23b3622032fdede682b9a6",
            "hardware_benchmark/portable.py": "6d1113d0c4293e5fb461346fad3272c8e34f1d94c4d08659261ce70448b3e500",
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
            "collected_at": "2026-10-20T18:48:01.874779+00:00",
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
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
              },
              "gpu": {
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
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
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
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
              4.1799998143687844e-05
            ],
            "mean_seconds": 4.1799998143687844e-05,
            "median_seconds": 4.1799998143687844e-05,
            "minimum_seconds": 4.1799998143687844e-05,
            "maximum_seconds": 4.1799998143687844e-05
          },
          "initialization": {
            "samples_seconds": [
              4.769999941345304e-05
            ],
            "mean_seconds": 4.769999941345304e-05,
            "median_seconds": 4.769999941345304e-05,
            "minimum_seconds": 4.769999941345304e-05,
            "maximum_seconds": 4.769999941345304e-05
          },
          "training": {
            "samples_seconds": [
              0.08676260001084302
            ],
            "mean_seconds": 0.08676260001084302,
            "median_seconds": 0.08676260001084302,
            "minimum_seconds": 0.08676260001084302,
            "maximum_seconds": 0.08676260001084302
          },
          "prediction": {
            "samples_seconds": [
              0.005290599990985356,
              0.005346999998437241,
              0.005643600001349114,
              0.005060399998910725,
              0.004646900008083321
            ],
            "mean_seconds": 0.005197699999553151,
            "median_seconds": 0.005290599990985356,
            "minimum_seconds": 0.004646900008083321,
            "maximum_seconds": 0.005643600001349114
          },
          "evaluation": {
            "samples_seconds": [
              0.0007048999977996573
            ],
            "mean_seconds": 0.0007048999977996573,
            "median_seconds": 0.0007048999977996573,
            "minimum_seconds": 0.0007048999977996573,
            "maximum_seconds": 0.0007048999977996573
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
      "attempt_id": "fdc30d6e-0528-45f6-9e94-34a0d8d2346b",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-2.json",
      "sha256": "d7cae8628acdd59bf7590b65e6c1f9dacf6cb38ed9b441e4fba373a62f5f934e",
      "group": "66053faece61fba47b6759ba46216caffc9134d15dad35b8e6eef53f26476fb2",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "8dadaa0b-7a16-44ee-80a9-d14a22e6875b",
        "case_id": "train-4096",
        "trial_id": "5c66092f-e2a7-49c3-83ba-a11eb7844e6d",
        "rows": 4096,
        "started_at": "2026-10-20T18:48:04.111532+00:00",
        "finished_at": "2026-10-20T18:48:04.395114+00:00",
        "context": {
          "host_label": "development-machine-packaged",
          "source_revision": "private-revision-048-working-package",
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
            "hardware_benchmark/desktop/__main__.py": "23d239f28461463d29e608537bb3ad507b789b6fa54f79508a795343bb65fb2e",
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "818b3d104e97245875c16a74839d68111fbe01b00eea72b77c245529b7a2dd97",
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
            "hardware_benchmark/experiments/rf_supervisor.py": "f6596cf9509f501ba6254b0fd48c65888151105472481094bd7078c00c7931ee",
            "hardware_benchmark/experiments/rf_worker.py": "753a25d348e8d3162fb6b59e4bc7dc21d96692720c23b3622032fdede682b9a6",
            "hardware_benchmark/portable.py": "6d1113d0c4293e5fb461346fad3272c8e34f1d94c4d08659261ce70448b3e500",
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
            "collected_at": "2026-10-20T18:48:01.874779+00:00",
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
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
              },
              "gpu": {
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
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
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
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
              4.4899992644786835e-05
            ],
            "mean_seconds": 4.4899992644786835e-05,
            "median_seconds": 4.4899992644786835e-05,
            "minimum_seconds": 4.4899992644786835e-05,
            "maximum_seconds": 4.4899992644786835e-05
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
              0.20831010000256356
            ],
            "mean_seconds": 0.20831010000256356,
            "median_seconds": 0.20831010000256356,
            "minimum_seconds": 0.20831010000256356,
            "maximum_seconds": 0.20831010000256356
          },
          "prediction": {
            "samples_seconds": [
              0.005376099987188354,
              0.005576399998972192,
              0.006443999998737127,
              0.005752799988840707,
              0.005275699993944727
            ],
            "mean_seconds": 0.0056849999935366215,
            "median_seconds": 0.005576399998972192,
            "minimum_seconds": 0.005275699993944727,
            "maximum_seconds": 0.006443999998737127
          },
          "evaluation": {
            "samples_seconds": [
              0.00016539999342057854
            ],
            "mean_seconds": 0.00016539999342057854,
            "median_seconds": 0.00016539999342057854,
            "minimum_seconds": 0.00016539999342057854,
            "maximum_seconds": 0.00016539999342057854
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
      "attempt_id": "7497d378-d1cf-428d-9168-e968ef3e53b1",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-3.json",
      "sha256": "eb745f8dca821e4e14fbb1b0b9d594fbf2644d2889714301fd5a8036c99659ce",
      "group": "66053faece61fba47b6759ba46216caffc9134d15dad35b8e6eef53f26476fb2",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "8dadaa0b-7a16-44ee-80a9-d14a22e6875b",
        "case_id": "train-1024",
        "trial_id": "93ff77af-16d9-4bae-afdd-d33b7cab1c6d",
        "rows": 1024,
        "started_at": "2026-10-20T18:48:04.419142+00:00",
        "finished_at": "2026-10-20T18:48:04.572901+00:00",
        "context": {
          "host_label": "development-machine-packaged",
          "source_revision": "private-revision-048-working-package",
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
            "hardware_benchmark/desktop/__main__.py": "23d239f28461463d29e608537bb3ad507b789b6fa54f79508a795343bb65fb2e",
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "818b3d104e97245875c16a74839d68111fbe01b00eea72b77c245529b7a2dd97",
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
            "hardware_benchmark/experiments/rf_supervisor.py": "f6596cf9509f501ba6254b0fd48c65888151105472481094bd7078c00c7931ee",
            "hardware_benchmark/experiments/rf_worker.py": "753a25d348e8d3162fb6b59e4bc7dc21d96692720c23b3622032fdede682b9a6",
            "hardware_benchmark/portable.py": "6d1113d0c4293e5fb461346fad3272c8e34f1d94c4d08659261ce70448b3e500",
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
            "collected_at": "2026-10-20T18:48:01.874779+00:00",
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
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
              },
              "gpu": {
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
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
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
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
              4.439998883754015e-05
            ],
            "mean_seconds": 4.439998883754015e-05,
            "median_seconds": 4.439998883754015e-05,
            "minimum_seconds": 4.439998883754015e-05,
            "maximum_seconds": 4.439998883754015e-05
          },
          "initialization": {
            "samples_seconds": [
              1.4699995517730713e-05
            ],
            "mean_seconds": 1.4699995517730713e-05,
            "median_seconds": 1.4699995517730713e-05,
            "minimum_seconds": 1.4699995517730713e-05,
            "maximum_seconds": 1.4699995517730713e-05
          },
          "training": {
            "samples_seconds": [
              0.07194879998860415
            ],
            "mean_seconds": 0.07194879998860415,
            "median_seconds": 0.07194879998860415,
            "minimum_seconds": 0.07194879998860415,
            "maximum_seconds": 0.07194879998860415
          },
          "prediction": {
            "samples_seconds": [
              0.0054422999965026975,
              0.005594100002781488,
              0.005502700005308725,
              0.005726699993829243,
              0.005709999997634441
            ],
            "mean_seconds": 0.0055951599992113184,
            "median_seconds": 0.005594100002781488,
            "minimum_seconds": 0.0054422999965026975,
            "maximum_seconds": 0.005726699993829243
          },
          "evaluation": {
            "samples_seconds": [
              0.00014039999223314226
            ],
            "mean_seconds": 0.00014039999223314226,
            "median_seconds": 0.00014039999223314226,
            "minimum_seconds": 0.00014039999223314226,
            "maximum_seconds": 0.00014039999223314226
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
      "attempt_id": "f1543331-bcb5-4367-9419-eec500b8b559",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-4.json",
      "sha256": "d25b2fd1032d84e06c3e75bc949d877516267489d8d2ba5c6596fa3b4d1279d3",
      "group": "66053faece61fba47b6759ba46216caffc9134d15dad35b8e6eef53f26476fb2",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "8dadaa0b-7a16-44ee-80a9-d14a22e6875b",
        "case_id": "train-4096",
        "trial_id": "a2c157fe-d78f-49ab-a2af-02a6cd32ca09",
        "rows": 4096,
        "started_at": "2026-10-20T18:48:04.610636+00:00",
        "finished_at": "2026-10-20T18:48:04.891019+00:00",
        "context": {
          "host_label": "development-machine-packaged",
          "source_revision": "private-revision-048-working-package",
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
            "hardware_benchmark/desktop/__main__.py": "23d239f28461463d29e608537bb3ad507b789b6fa54f79508a795343bb65fb2e",
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "818b3d104e97245875c16a74839d68111fbe01b00eea72b77c245529b7a2dd97",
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
            "hardware_benchmark/experiments/rf_supervisor.py": "f6596cf9509f501ba6254b0fd48c65888151105472481094bd7078c00c7931ee",
            "hardware_benchmark/experiments/rf_worker.py": "753a25d348e8d3162fb6b59e4bc7dc21d96692720c23b3622032fdede682b9a6",
            "hardware_benchmark/portable.py": "6d1113d0c4293e5fb461346fad3272c8e34f1d94c4d08659261ce70448b3e500",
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
            "collected_at": "2026-10-20T18:48:01.874779+00:00",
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
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
              },
              "gpu": {
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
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
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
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
              3.7300007534213364e-05
            ],
            "mean_seconds": 3.7300007534213364e-05,
            "median_seconds": 3.7300007534213364e-05,
            "minimum_seconds": 3.7300007534213364e-05,
            "maximum_seconds": 3.7300007534213364e-05
          },
          "initialization": {
            "samples_seconds": [
              2.130000211764127e-05
            ],
            "mean_seconds": 2.130000211764127e-05,
            "median_seconds": 2.130000211764127e-05,
            "minimum_seconds": 2.130000211764127e-05,
            "maximum_seconds": 2.130000211764127e-05
          },
          "training": {
            "samples_seconds": [
              0.2163911000097869
            ],
            "mean_seconds": 0.2163911000097869,
            "median_seconds": 0.2163911000097869,
            "minimum_seconds": 0.2163911000097869,
            "maximum_seconds": 0.2163911000097869
          },
          "prediction": {
            "samples_seconds": [
              0.005751200005761348,
              0.0053047999972477555,
              0.005371799998101778,
              0.005917400005273521,
              0.005204499990213662
            ],
            "mean_seconds": 0.005509939999319613,
            "median_seconds": 0.005371799998101778,
            "minimum_seconds": 0.005204499990213662,
            "maximum_seconds": 0.005917400005273521
          },
          "evaluation": {
            "samples_seconds": [
              0.00011059999815188348
            ],
            "mean_seconds": 0.00011059999815188348,
            "median_seconds": 0.00011059999815188348,
            "minimum_seconds": 0.00011059999815188348,
            "maximum_seconds": 0.00011059999815188348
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
      "attempt_id": "835ff050-65dc-4994-88e5-67680376c708",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-5.json",
      "sha256": "0677672730169a7d327e61f0e344ade7b5d2b5a10925497a621670aebec0bd0f",
      "group": "66053faece61fba47b6759ba46216caffc9134d15dad35b8e6eef53f26476fb2",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "8dadaa0b-7a16-44ee-80a9-d14a22e6875b",
        "case_id": "train-1024",
        "trial_id": "1d95967c-35e7-4727-95de-959fc1f040cc",
        "rows": 1024,
        "started_at": "2026-10-20T18:48:04.902545+00:00",
        "finished_at": "2026-10-20T18:48:05.024317+00:00",
        "context": {
          "host_label": "development-machine-packaged",
          "source_revision": "private-revision-048-working-package",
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
            "hardware_benchmark/desktop/__main__.py": "23d239f28461463d29e608537bb3ad507b789b6fa54f79508a795343bb65fb2e",
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "818b3d104e97245875c16a74839d68111fbe01b00eea72b77c245529b7a2dd97",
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
            "hardware_benchmark/experiments/rf_supervisor.py": "f6596cf9509f501ba6254b0fd48c65888151105472481094bd7078c00c7931ee",
            "hardware_benchmark/experiments/rf_worker.py": "753a25d348e8d3162fb6b59e4bc7dc21d96692720c23b3622032fdede682b9a6",
            "hardware_benchmark/portable.py": "6d1113d0c4293e5fb461346fad3272c8e34f1d94c4d08659261ce70448b3e500",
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
            "collected_at": "2026-10-20T18:48:01.874779+00:00",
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
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
              },
              "gpu": {
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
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
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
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
              2.2299995180219412e-05
            ],
            "mean_seconds": 2.2299995180219412e-05,
            "median_seconds": 2.2299995180219412e-05,
            "minimum_seconds": 2.2299995180219412e-05,
            "maximum_seconds": 2.2299995180219412e-05
          },
          "initialization": {
            "samples_seconds": [
              1.8699996871873736e-05
            ],
            "mean_seconds": 1.8699996871873736e-05,
            "median_seconds": 1.8699996871873736e-05,
            "minimum_seconds": 1.8699996871873736e-05,
            "maximum_seconds": 1.8699996871873736e-05
          },
          "training": {
            "samples_seconds": [
              0.07120759999088477
            ],
            "mean_seconds": 0.07120759999088477,
            "median_seconds": 0.07120759999088477,
            "minimum_seconds": 0.07120759999088477,
            "maximum_seconds": 0.07120759999088477
          },
          "prediction": {
            "samples_seconds": [
              0.004908599992631935,
              0.00553379999473691,
              0.0049411000072723255,
              0.006583399997907691,
              0.005002899997634813
            ],
            "mean_seconds": 0.005393959998036735,
            "median_seconds": 0.005002899997634813,
            "minimum_seconds": 0.004908599992631935,
            "maximum_seconds": 0.006583399997907691
          },
          "evaluation": {
            "samples_seconds": [
              0.00010470001143403351
            ],
            "mean_seconds": 0.00010470001143403351,
            "median_seconds": 0.00010470001143403351,
            "minimum_seconds": 0.00010470001143403351,
            "maximum_seconds": 0.00010470001143403351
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
      "attempt_id": "adcb4037-379f-4ba2-8e22-eaffe317b68e",
      "status": "ok",
      "phase": "complete",
      "reason": null,
      "report": "trial-6.json",
      "sha256": "765df12ace3a3dc5dbb0022a92356b4c3294322f1439f08490d63ef4b06cfbc3",
      "group": "66053faece61fba47b6759ba46216caffc9134d15dad35b8e6eef53f26476fb2",
      "included": true,
      "warnings": [],
      "measurement": {
        "format": "rf_training_trial",
        "version": "1.0",
        "comparison_id": "8dadaa0b-7a16-44ee-80a9-d14a22e6875b",
        "case_id": "train-4096",
        "trial_id": "fce82938-aaf6-422b-a4f2-3f5f92cce980",
        "rows": 4096,
        "started_at": "2026-10-20T18:48:05.037245+00:00",
        "finished_at": "2026-10-20T18:48:05.298170+00:00",
        "context": {
          "host_label": "development-machine-packaged",
          "source_revision": "private-revision-048-working-package",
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
            "hardware_benchmark/desktop/__main__.py": "23d239f28461463d29e608537bb3ad507b789b6fa54f79508a795343bb65fb2e",
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "818b3d104e97245875c16a74839d68111fbe01b00eea72b77c245529b7a2dd97",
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
            "hardware_benchmark/experiments/rf_supervisor.py": "f6596cf9509f501ba6254b0fd48c65888151105472481094bd7078c00c7931ee",
            "hardware_benchmark/experiments/rf_worker.py": "753a25d348e8d3162fb6b59e4bc7dc21d96692720c23b3622032fdede682b9a6",
            "hardware_benchmark/portable.py": "6d1113d0c4293e5fb461346fad3272c8e34f1d94c4d08659261ce70448b3e500",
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
            "collected_at": "2026-10-20T18:48:01.874779+00:00",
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
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
              },
              "gpu": {
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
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
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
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
              4.149999585933983e-05
            ],
            "mean_seconds": 4.149999585933983e-05,
            "median_seconds": 4.149999585933983e-05,
            "minimum_seconds": 4.149999585933983e-05,
            "maximum_seconds": 4.149999585933983e-05
          },
          "initialization": {
            "samples_seconds": [
              1.2999997125007212e-05
            ],
            "mean_seconds": 1.2999997125007212e-05,
            "median_seconds": 1.2999997125007212e-05,
            "minimum_seconds": 1.2999997125007212e-05,
            "maximum_seconds": 1.2999997125007212e-05
          },
          "training": {
            "samples_seconds": [
              0.2085742999915965
            ],
            "mean_seconds": 0.2085742999915965,
            "median_seconds": 0.2085742999915965,
            "minimum_seconds": 0.2085742999915965,
            "maximum_seconds": 0.2085742999915965
          },
          "prediction": {
            "samples_seconds": [
              0.005742599998484366,
              0.0052946000068914145,
              0.005847500011441298,
              0.005132599995704368,
              0.005503599997609854
            ],
            "mean_seconds": 0.00550418000202626,
            "median_seconds": 0.005503599997609854,
            "minimum_seconds": 0.005132599995704368,
            "maximum_seconds": 0.005847500011441298
          },
          "evaluation": {
            "samples_seconds": [
              0.00015269999857991934
            ],
            "mean_seconds": 0.00015269999857991934,
            "median_seconds": 0.00015269999857991934,
            "minimum_seconds": 0.00015269999857991934,
            "maximum_seconds": 0.00015269999857991934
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
      "id": "66053faece61fba47b6759ba46216caffc9134d15dad35b8e6eef53f26476fb2",
      "conditions": {
        "context": {
          "source_revision": "private-revision-048-working-package",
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
            "hardware_benchmark/desktop/__main__.py": "23d239f28461463d29e608537bb3ad507b789b6fa54f79508a795343bb65fb2e",
            "hardware_benchmark/desktop/app.py": "66d655346ba0738e43ca930d2b3ac54295640ee7851ae5880d7f7a970036a302",
            "hardware_benchmark/desktop/controller.py": "3d2f85bc962d8aed06768b66d02048430fa2afd8ac5b7ddff29409715e7b2ea5",
            "hardware_benchmark/desktop/custom_controller.py": "818b3d104e97245875c16a74839d68111fbe01b00eea72b77c245529b7a2dd97",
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
            "hardware_benchmark/experiments/rf_supervisor.py": "f6596cf9509f501ba6254b0fd48c65888151105472481094bd7078c00c7931ee",
            "hardware_benchmark/experiments/rf_worker.py": "753a25d348e8d3162fb6b59e4bc7dc21d96692720c23b3622032fdede682b9a6",
            "hardware_benchmark/portable.py": "6d1113d0c4293e5fb461346fad3272c8e34f1d94c4d08659261ce70448b3e500",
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
            "collected_at": "2026-10-20T18:48:01.874779+00:00",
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
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
              },
              "gpu": {
                "status": "error",
                "message": "[WinError 2] The system cannot find the file specified"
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
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\numpy.libs\\libscipy_openblas64_-ed4f167a5330424524f45258e7ca2c8d.dll",
                "version": "0.3.34.106.0",
                "threading_layer": "pthreads",
                "architecture": "Haswell"
              },
              {
                "user_api": "openmp",
                "internal_api": "openmp",
                "num_threads": 12,
                "prefix": "vcomp",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\sklearn\\.libs\\vcomp140.dll",
                "version": null
              },
              {
                "user_api": "blas",
                "internal_api": "openblas",
                "num_threads": 12,
                "prefix": "libscipy_openblas",
                "filepath": "C:\\Users\\benchmark-user\\OneDrive\\Documents\\GitHub\\sweclocker-asus-proart-p14-competition-2026\\dist\\ce-package-01-extracted verification\\first install\\HardwareBenchmark\\_internal\\scipy.libs\\libscipy_openblas-197ee2fc9b4d071f7e048078cac74115.dll",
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
      "group": "66053faece61fba47b6759ba46216caffc9134d15dad35b8e6eef53f26476fb2",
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
          0.08676260001084302,
          0.07194879998860415,
          0.07120759999088477
        ],
        "n": 3,
        "mean": 0.07663966666344398,
        "median": 0.07194879998860415,
        "minimum": 0.07120759999088477,
        "maximum": 0.08676260001084302,
        "sample_sd": 0.008774547226271415
      },
      "prediction_trial_medians_seconds": {
        "observations": [
          0.005290599990985356,
          0.005594100002781488,
          0.005002899997634813
        ],
        "n": 3,
        "mean": 0.0052958666638005525,
        "median": 0.005290599990985356,
        "minimum": 0.005002899997634813,
        "maximum": 0.005594100002781488,
        "sample_sd": 0.00029563518887856333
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
      "group": "66053faece61fba47b6759ba46216caffc9134d15dad35b8e6eef53f26476fb2",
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
          0.20831010000256356,
          0.2163911000097869,
          0.2085742999915965
        ],
        "n": 3,
        "mean": 0.21109183333464898,
        "median": 0.2085742999915965,
        "minimum": 0.20831010000256356,
        "maximum": 0.2163911000097869,
        "sample_sd": 0.00459120037454495
      },
      "prediction_trial_medians_seconds": {
        "observations": [
          0.005576399998972192,
          0.005371799998101778,
          0.005503599997609854
        ],
        "n": 3,
        "mean": 0.005483933331561275,
        "median": 0.005503599997609854,
        "minimum": 0.005371799998101778,
        "maximum": 0.005576399998972192,
        "sample_sd": 0.0001037081163850887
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
