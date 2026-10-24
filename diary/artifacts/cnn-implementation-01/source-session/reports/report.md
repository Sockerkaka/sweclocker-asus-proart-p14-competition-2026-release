# Synthetic CPU CNN experiment

How does training size affect this synthetic CPU CNN?

Controlled synthetic classification; not evidence of real-world image-model performance.

Varied: training image count. Fixed: 16×16 images, 50 parameters, float32 CPU, SGD 0.1, 100 epochs, batch 32.
Trials reset models/optimizers; training data are shared. Epochs and five prediction samples are not independent trials.
Training seconds sum epoch loops; stage wall time also includes checks/checkpoints. Prediction times exclude quality evaluation.

| Trial | Status | Training seconds | Prediction median seconds | Held-out accuracy | Quality |
| --- | --- | ---: | ---: | ---: | --- |
| size-128-trial-0 | ok | 0.654761 | 0.000567 | 0.9844 | passed |
| size-256-trial-0 | ok | 1.181907 | 0.000789 | 1.0000 | passed |
| size-128-trial-1 | ok | 0.624174 | 0.000818 | 1.0000 | passed |
| size-256-trial-1 | ok | 1.158647 | 0.000624 | 1.0000 | passed |
| size-128-trial-2 | ok | 0.614769 | 0.000637 | 1.0000 | passed |
| size-256-trial-2 | ok | 1.242871 | 0.000657 | 1.0000 | passed |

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
      "mean": 0.6312346,
      "median": 0.6241744,
      "min": 0.6147688,
      "max": 0.6547606,
      "sample_sd": 0.02090982627474462
    },
    "prediction_trial_median_seconds": {
      "trial_ids": [
        "size-128-trial-0",
        "size-128-trial-1",
        "size-128-trial-2"
      ],
      "n": 3,
      "mean": 0.0006741666666666667,
      "median": 0.0006373,
      "min": 0.0005673,
      "max": 0.0008179,
      "sample_sd": 0.0001293037251332433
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
      "mean": 1.1944749000000001,
      "median": 1.1819066,
      "min": 1.1586472,
      "max": 1.2428709,
      "sample_sd": 0.043495741562709286
    },
    "prediction_trial_median_seconds": {
      "trial_ids": [
        "size-256-trial-0",
        "size-256-trial-1",
        "size-256-trial-2"
      ],
      "n": 3,
      "mean": 0.0006899666666666666,
      "median": 0.0006575,
      "min": 0.0006238,
      "max": 0.0007886,
      "sample_sd": 8.706505230764714e-05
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
