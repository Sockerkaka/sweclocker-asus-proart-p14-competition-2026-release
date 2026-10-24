# CPU CNN experiment

How do image dimensions change fixed-epoch CNN training and held-out quality?

Varied settings: rows, columns. All other plan settings are fixed.

Each trial starts fresh. Epoch timings are successive training work, not independent trials.
Training includes shuffle, batches, forward/backpropagation, SGD updates and finite checks;
generation, initialization, quality evaluation, prediction and persistence are outside training timing.
Prediction samples include batches, output allocation and finite checks; one warmup is excluded.

| Case | Trial | Outcome | Train seconds (sum of epochs) | Prediction median seconds | Held-out accuracy |
| --- | --- | --- | --- | --- | --- |
| images-8 | 0 | ok | 0.025770200 | 0.000396500 | 1.000 |
| images-8 | 1 | ok | 0.024142700 | 0.000476100 | 0.906 |
| images-12 | 0 | ok | 0.034493900 | 0.000670900 | 1.000 |
| images-12 | 1 | ok | 0.034870300 | 0.000621600 | 0.938 |

Balanced synthetic line classification; majority accuracy is 0.5. Completion does not require beating it.
Speed and quality are separate observations. Shape changes also change task geometry and work.
Float64 NumPy CPU reference, not GPU performance or a general ML score. Fixed serial case order may bias timings.
Memory/work estimates are preflight estimates, not measured peaks or enforced limits. No hard timeout.
Effective thread count, thermal/power state and competing load are unknown. No cross-session ranking is supported.
Raw per-epoch/prediction timings, hashes, configurations and partial work are retained in JSON.
