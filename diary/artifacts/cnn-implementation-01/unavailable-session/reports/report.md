# Synthetic CPU CNN experiment

How does training size affect this synthetic CPU CNN?

Controlled synthetic classification; not evidence of real-world image-model performance.

Varied: training image count. Fixed: 16×16 images, 50 parameters, float32 CPU, SGD 0.1, 100 epochs, batch 32.
Trials reset models/optimizers; training data are shared. Epochs and five prediction samples are not independent trials.
Training seconds sum epoch loops; stage wall time also includes checks/checkpoints. Prediction times exclude quality evaluation.

| Trial | Status | Training seconds | Prediction median seconds | Held-out accuracy | Quality |
| --- | --- | ---: | ---: | ---: | --- |
| size-128-trial-0 | unavailable | — | — | — | not measured |

size-128-trial-0: No package metadata was found for torch

| size-256-trial-0 | unavailable | — | — | — | not measured |

size-256-trial-0: No package metadata was found for torch

| size-128-trial-1 | unavailable | — | — | — | not measured |

size-128-trial-1: No package metadata was found for torch

| size-256-trial-1 | unavailable | — | — | — | not measured |

size-256-trial-1: No package metadata was found for torch

| size-128-trial-2 | unavailable | — | — | — | not measured |

size-128-trial-2: No package metadata was found for torch

| size-256-trial-2 | unavailable | — | — | — | not measured |

size-256-trial-2: No package metadata was found for torch


## Summary populations

Each statistic summarizes the listed successful trial IDs within one size. Sample SD uses n−1 and is absent for n<2. Failed/incomplete trials are excluded with outcomes retained. Low-quality finite trials remain included.

```json
[
  {
    "training_size": 128,
    "training_seconds": {
      "trial_ids": [],
      "n": 0,
      "mean": null,
      "median": null,
      "min": null,
      "max": null,
      "sample_sd": null
    },
    "prediction_trial_median_seconds": {
      "trial_ids": [],
      "n": 0,
      "mean": null,
      "median": null,
      "min": null,
      "max": null,
      "sample_sd": null
    },
    "held_out_accuracy": {
      "trial_ids": [],
      "n": 0,
      "mean": null,
      "median": null,
      "min": null,
      "max": null,
      "sample_sd": null
    },
    "held_out_loss": {
      "trial_ids": [],
      "n": 0,
      "mean": null,
      "median": null,
      "min": null,
      "max": null,
      "sample_sd": null
    }
  },
  {
    "training_size": 256,
    "training_seconds": {
      "trial_ids": [],
      "n": 0,
      "mean": null,
      "median": null,
      "min": null,
      "max": null,
      "sample_sd": null
    },
    "prediction_trial_median_seconds": {
      "trial_ids": [],
      "n": 0,
      "mean": null,
      "median": null,
      "min": null,
      "max": null,
      "sample_sd": null
    },
    "held_out_accuracy": {
      "trial_ids": [],
      "n": 0,
      "mean": null,
      "median": null,
      "min": null,
      "max": null,
      "sample_sd": null
    },
    "held_out_loss": {
      "trial_ids": [],
      "n": 0,
      "mean": null,
      "median": null,
      "min": null,
      "max": null,
      "sample_sd": null
    }
  }
]
```

Requested runtime threads are not a limit on all OS/library threads. Host architecture, runtime, background load and emulation can affect results. No cross-workload score or ranking is computed.
