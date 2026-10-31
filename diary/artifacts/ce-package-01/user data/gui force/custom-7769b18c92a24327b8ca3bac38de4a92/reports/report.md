# Configurable random-forest experiment

How do training size and repeated fresh fits affect RF training time, prediction time and held-out quality?

Profile: Size repeatability

Session: d4791eb8-5ffe-4a10-bb2b-681c11827836

Selected training rows: 1024, 4096. Requested trials per size: 3. Varied: Training rows (nested prefixes); Independent fresh-fit repetition.

Fixed: 16 float32 features, PCG64 seeds 42/43, 2048 held-out rows, 32 trees, depth <= 8, model seed 314159, n_jobs=1, one untimed prediction warmup and five timed prediction calls per trial.

Session hardware/runtime context is unavailable. See per-trial recorded context.

Fit timing measures model.fit, excluding data generation, preparation, initialization and external checks. Prediction timing measures one predict_proba call on all 2048 held-out rows, including its output allocation. Warmup, external validation and checkpoint writes are excluded. Shared generation time is session evidence, not a per-trial observation.

## Coverage and individual observations

Times are milliseconds. A trial is one attempted fresh fit. Prediction median summarizes calls within that trial. Non-success measurements are partial evidence, excluded from aggregates.

| Trial | Rows | Repeat | Status | Included | Fit ms | Prediction median ms | Calls | Accuracy % | Baseline % | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1024 | 1 | not&#95;run | False | Not available | Not available | Not available | Not available | Not available | Worker ended before this slot |
| 2 | 4096 | 1 | not&#95;run | False | Not available | Not available | Not available | Not available | Not available | Worker ended before this slot |
| 3 | 1024 | 2 | not&#95;run | False | Not available | Not available | Not available | Not available | Not available | Worker ended before this slot |
| 4 | 4096 | 2 | not&#95;run | False | Not available | Not available | Not available | Not available | Not available | Worker ended before this slot |
| 5 | 1024 | 3 | not&#95;run | False | Not available | Not available | Not available | Not available | Not available | Worker ended before this slot |
| 6 | 4096 | 3 | not&#95;run | False | Not available | Not available | Not available | Not available | Not available | Worker ended before this slot |

## Compatible-case summaries

n/N is successful trials in this group / all requested trials at that size. Mean, median, range and sample SD summarize only the listed trial indices. Prediction aggregates use one median per trial, never all calls pooled together.

| Group | Rows | Trials n/N | Indices | Measure | Mean | Median | Min | Max | Sample SD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

No successful compatible observations; no summary statistics are available.

## Limits and diagnostics

- Trials are independent executions with fixed data and model seeds, not independent datasets.
- Prediction calls within one fitted model are timing samples, not independent training trials.
- Only successful compatible trials enter aggregates; partial measurements remain visible separately.
- Sample standard deviation describes observed spread, not a confidence interval; it is unknown for n &lt; 2.
- No overall score, ranking, statistical significance or automatic bottleneck diagnosis is inferred.
- Effective power, thermals, background load and thread counts may be unknown; recorded context is not proof of identical conditions.
- Training sizes use nested prefixes; held-out data is reused, never used for training.
- Serial round-major ordering is not randomized counterbalancing. No hard memory limit or deadline is enforced.
- Session context unavailable/invalid: &#91;Errno 2&#93; No such file or directory: &#x27;C:&#92;&#92;Users&#92;&#92;Project Maintainer&#92;&#92;OneDrive&#92;&#92;Documents&#92;&#92;GitHub&#92;&#92;sweclocker-asus-proart-p14-competition-2026&#92;&#92;diary&#92;&#92;artifacts&#92;&#92;ce-package-01&#92;&#92;user data&#92;&#92;gui force&#92;&#92;custom-7769b18c92a24327b8ca3bac38de4a92&#92;&#92;evidence&#92;&#92;context.json&#x27;
- Dataset preparation evidence unavailable/invalid: &#91;Errno 2&#93; No such file or directory: &#x27;C:&#92;&#92;Users&#92;&#92;Project Maintainer&#92;&#92;OneDrive&#92;&#92;Documents&#92;&#92;GitHub&#92;&#92;sweclocker-asus-proart-p14-competition-2026&#92;&#92;diary&#92;&#92;artifacts&#92;&#92;ce-package-01&#92;&#92;user data&#92;&#92;gui force&#92;&#92;custom-7769b18c92a24327b8ca3bac38de4a92&#92;&#92;evidence&#92;&#92;datasets.json&#x27;

## Raw evidence and fixed context

Includes hardware, versions, source identities, dataset hashes, exact recipe, raw timings, per-trial quality and comparison-group conditions. Missing values remain null.

```json
{
  "format": "rf_experiment_summary",
  "version": "1.0",
  "renderer": "rf-experiment-report-1.0",
  "session_id": "d4791eb8-5ffe-4a10-bb2b-681c11827836",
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
  "context": null,
  "datasets": null,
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
  "warnings": [
    "Session context unavailable/invalid: [Errno 2] No such file or directory: 'C:\\\\Users\\\\benchmark-user\\\\OneDrive\\\\Documents\\\\GitHub\\\\sweclocker-asus-proart-p14-competition-2026\\\\diary\\\\artifacts\\\\ce-package-01\\\\user data\\\\gui force\\\\custom-7769b18c92a24327b8ca3bac38de4a92\\\\evidence\\\\context.json'",
    "Dataset preparation evidence unavailable/invalid: [Errno 2] No such file or directory: 'C:\\\\Users\\\\benchmark-user\\\\OneDrive\\\\Documents\\\\GitHub\\\\sweclocker-asus-proart-p14-competition-2026\\\\diary\\\\artifacts\\\\ce-package-01\\\\user data\\\\gui force\\\\custom-7769b18c92a24327b8ca3bac38de4a92\\\\evidence\\\\datasets.json'"
  ],
  "trials": [
    {
      "index": 1,
      "rows": 1024,
      "repetition": 1,
      "case_key": "91f6073dca337ed5425ebee790139190af0c0309e3bef4242e67a3fbb4b9d4eb",
      "attempt_id": "f8f4730f-6a92-4882-9927-71b425b536e8",
      "status": "not_run",
      "phase": "pending",
      "reason": "Worker ended before this slot",
      "report": null,
      "sha256": null,
      "group": null,
      "included": false,
      "warnings": [],
      "measurement": null
    },
    {
      "index": 2,
      "rows": 4096,
      "repetition": 1,
      "case_key": "1651b4e1d0343faf726932c20c0b3d9b510da00cc82b0802dd91aecdf846e2f0",
      "attempt_id": "d9a5da0b-8863-4e47-837f-22eb0294dfa8",
      "status": "not_run",
      "phase": "pending",
      "reason": "Worker ended before this slot",
      "report": null,
      "sha256": null,
      "group": null,
      "included": false,
      "warnings": [],
      "measurement": null
    },
    {
      "index": 3,
      "rows": 1024,
      "repetition": 2,
      "case_key": "91f6073dca337ed5425ebee790139190af0c0309e3bef4242e67a3fbb4b9d4eb",
      "attempt_id": "3219782d-d8ef-4886-8598-0d9c8f896be3",
      "status": "not_run",
      "phase": "pending",
      "reason": "Worker ended before this slot",
      "report": null,
      "sha256": null,
      "group": null,
      "included": false,
      "warnings": [],
      "measurement": null
    },
    {
      "index": 4,
      "rows": 4096,
      "repetition": 2,
      "case_key": "1651b4e1d0343faf726932c20c0b3d9b510da00cc82b0802dd91aecdf846e2f0",
      "attempt_id": "bba5b3f3-9ff8-4a1d-b24f-29d032a55d26",
      "status": "not_run",
      "phase": "pending",
      "reason": "Worker ended before this slot",
      "report": null,
      "sha256": null,
      "group": null,
      "included": false,
      "warnings": [],
      "measurement": null
    },
    {
      "index": 5,
      "rows": 1024,
      "repetition": 3,
      "case_key": "91f6073dca337ed5425ebee790139190af0c0309e3bef4242e67a3fbb4b9d4eb",
      "attempt_id": "006cf134-5c24-4aca-9cd3-362585aee9de",
      "status": "not_run",
      "phase": "pending",
      "reason": "Worker ended before this slot",
      "report": null,
      "sha256": null,
      "group": null,
      "included": false,
      "warnings": [],
      "measurement": null
    },
    {
      "index": 6,
      "rows": 4096,
      "repetition": 3,
      "case_key": "1651b4e1d0343faf726932c20c0b3d9b510da00cc82b0802dd91aecdf846e2f0",
      "attempt_id": "a5054484-1e98-445d-8171-0a9de9fcfd76",
      "status": "not_run",
      "phase": "pending",
      "reason": "Worker ended before this slot",
      "report": null,
      "sha256": null,
      "group": null,
      "included": false,
      "warnings": [],
      "measurement": null
    }
  ],
  "groups": [],
  "cases": [],
  "coverage": {
    "not_run": 6
  }
}
```
