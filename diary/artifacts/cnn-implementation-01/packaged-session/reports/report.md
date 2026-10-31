# Synthetic CPU CNN experiment

How does training size affect this synthetic CPU CNN?

Controlled synthetic classification; not evidence of real-world image-model performance.

Varied: training image count. Fixed: 16×16 images, 50 parameters, float32 CPU, SGD 0.1, 100 epochs, batch 32.
Trials reset models/optimizers; training data are shared. Epochs and five prediction samples are not independent trials.
Training seconds sum epoch loops; stage wall time also includes checks/checkpoints. Prediction times exclude quality evaluation.

| Trial | Status | Training seconds | Prediction median seconds | Held-out accuracy | Quality |
| --- | --- | ---: | ---: | ---: | --- |
| size-128-trial-0 | ok | 0.751094 | 0.000686 | 0.9844 | passed |
| size-256-trial-0 | ok | 1.345808 | 0.000658 | 1.0000 | passed |
| size-128-trial-1 | ok | 0.750344 | 0.000672 | 1.0000 | passed |
| size-256-trial-1 | ok | 1.647276 | 0.000714 | 1.0000 | passed |
| size-128-trial-2 | ok | 0.797637 | 0.000704 | 1.0000 | passed |
| size-256-trial-2 | ok | 1.332747 | 0.000749 | 1.0000 | passed |

## Summary populations

Each statistic summarizes the listed successful trial IDs within one size. Sample SD uses n−1 and is absent for n<2. Failed/incomplete trials are excluded with outcomes retained. Low-quality finite trials remain included.

```json
[
  {
    "training_size": 128,
    "training_seconds": {
      "trial_ids": [
        "size-128-trial-0",
        "size-128-trial-1",
        "size-128-trial-2"
      ],
      "n": 3,
      "mean": 0.7663585333333334,
      "median": 0.7510938,
      "min": 0.7503445,
      "max": 0.7976373,
      "sample_sd": 0.027090797252265077
    },
    "prediction_trial_median_seconds": {
      "trial_ids": [
        "size-128-trial-0",
        "size-128-trial-1",
        "size-128-trial-2"
      ],
      "n": 3,
      "mean": 0.0006875333333333333,
      "median": 0.0006863,
      "min": 0.0006723,
      "max": 0.000704,
      "sample_sd": 1.58859476687207e-05
    },
    "held_out_accuracy": {
      "trial_ids": [
        "size-128-trial-0",
        "size-128-trial-1",
        "size-128-trial-2"
      ],
      "n": 3,
      "mean": 0.9947916666666666,
      "median": 1.0,
      "min": 0.984375,
      "max": 1.0,
      "sample_sd": 0.009021097956087902
    },
    "held_out_loss": {
      "trial_ids": [
        "size-128-trial-0",
        "size-128-trial-1",
        "size-128-trial-2"
      ],
      "n": 3,
      "mean": 0.5485820472240448,
      "median": 0.5189265012741089,
      "min": 0.4900100529193878,
      "max": 0.6368095874786377,
      "sample_sd": 0.07776319432028671
    }
  },
  {
    "training_size": 256,
    "training_seconds": {
      "trial_ids": [
        "size-256-trial-0",
        "size-256-trial-1",
        "size-256-trial-2"
      ],
      "n": 3,
      "mean": 1.4419436,
      "median": 1.3458078,
      "min": 1.3327473,
      "max": 1.6472757,
      "sample_sd": 0.1779426807510497
    },
    "prediction_trial_median_seconds": {
      "trial_ids": [
        "size-256-trial-0",
        "size-256-trial-1",
        "size-256-trial-2"
      ],
      "n": 3,
      "mean": 0.0007070333333333333,
      "median": 0.0007144,
      "min": 0.0006579,
      "max": 0.0007488,
      "sample_sd": 4.589556986609201e-05
    },
    "held_out_accuracy": {
      "trial_ids": [
        "size-256-trial-0",
        "size-256-trial-1",
        "size-256-trial-2"
      ],
      "n": 3,
      "mean": 1.0,
      "median": 1.0,
      "min": 1.0,
      "max": 1.0,
      "sample_sd": 0.0
    },
    "held_out_loss": {
      "trial_ids": [
        "size-256-trial-0",
        "size-256-trial-1",
        "size-256-trial-2"
      ],
      "n": 3,
      "mean": 0.19725645581881204,
      "median": 0.16418324410915375,
      "min": 0.15811647474765778,
      "max": 0.26946964859962463,
      "sample_sd": 0.06261198233022572
    }
  }
]
```

Requested runtime threads are not a limit on all OS/library threads. Host architecture, runtime, background load and emulation can affect results. No cross-workload score or ranking is computed.
