# Random-forest training comparison

Host: development-host

Comparison: 47000ed0-f44d-4fbf-aac6-6eae0b6221b1

Training rows vary; 16 features and 2,048 held-out evaluation rows stay fixed.
Each case fits a fresh 32-tree forest (maximum depth 8, requested n_jobs=1).
One fit sample is one trial; five prediction samples reuse that fitted model.

| Case | Status | Group | Fit seconds | Prediction median seconds | Accuracy | Baseline | Delta |
| --- | --- | --- | --- | --- | --- | --- | --- |
| train-1024 | ok | 1 | 0.09646399998746347 | 0.005730700009735301 | 0.94287109375 | 0.50634765625 | 0.4365234375 |
| train-4096 | ok | 1 | 0.23849210000480525 | 0.006032699995557778 | 0.94873046875 | 0.50634765625 | 0.4423828125 |
| train-16384 | ok | 1 | 0.9949928999994881 | 0.006506900012027472 | 0.9677734375 | 0.50634765625 | 0.46142578125 |

## Case evidence

### train-1024

Saved report: train-1024-0124ddc4-f47c-4f57-a416-367402348a7c.json

- preparation: samples (seconds) [5.189998773857951e-05]; mean 5.189998773857951e-05; median 5.189998773857951e-05.
- initialization: samples (seconds) [4.610000178217888e-05]; mean 4.610000178217888e-05; median 4.610000178217888e-05.
- training: samples (seconds) [0.09646399998746347]; mean 0.09646399998746347; median 0.09646399998746347.
- prediction: samples (seconds) [0.007558099998277612, 0.005730700009735301, 0.005981399997835979, 0.005612399996607564, 0.00542269999277778]; mean 0.006061059999046848; median 0.005730700009735301.
- evaluation: samples (seconds) [0.0010056000028271228]; mean 0.0010056000028271228; median 0.0010056000028271228.

### train-4096

Saved report: train-4096-a23c21e2-db25-4322-ae29-bd148b8712a9.json

- preparation: samples (seconds) [8.860000525601208e-05]; mean 8.860000525601208e-05; median 8.860000525601208e-05.
- initialization: samples (seconds) [2.3100001271814108e-05]; mean 2.3100001271814108e-05; median 2.3100001271814108e-05.
- training: samples (seconds) [0.23849210000480525]; mean 0.23849210000480525; median 0.23849210000480525.
- prediction: samples (seconds) [0.006307299991021864, 0.006029899988789111, 0.006124999999883585, 0.00580640000407584, 0.006032699995557778]; mean 0.006060259995865636; median 0.006032699995557778.
- evaluation: samples (seconds) [0.00014800000644754618]; mean 0.00014800000644754618; median 0.00014800000644754618.

### train-16384

Saved report: train-16384-dec0e420-ac18-408b-a79d-252643448319.json

- preparation: samples (seconds) [0.0005575999966822565]; mean 0.0005575999966822565; median 0.0005575999966822565.
- initialization: samples (seconds) [4.6600005589425564e-05]; mean 4.6600005589425564e-05; median 4.6600005589425564e-05.
- training: samples (seconds) [0.9949928999994881]; mean 0.9949928999994881; median 0.9949928999994881.
- prediction: samples (seconds) [0.007172999990871176, 0.006171999993966892, 0.006569599994691089, 0.00632200000109151, 0.006506900012027472]; mean 0.006548699998529628; median 0.006506900012027472.
- evaluation: samples (seconds) [0.00017559999832883477]; mean 0.00017559999832883477; median 0.00017559999832883477.

## Interpretation and limits

Session generation seconds: 0.003648900004918687 (once, shared across cases).
Preparation copies training arrays. Initialization constructs an unfitted estimator.
Training includes fit's internal conversion/allocation. Prediction includes output allocation;
warmup and output checks are excluded. Evaluation computes metrics without another prediction.
Full recipe, seeds, digests, runtime/thread context and model structure are in the JSON evidence.
Groups require matching held-fixed conditions; different groups must not be pooled.
Synthetic accuracy is not real-world quality. Low-quality valid outcomes remain visible.
Fixed ascending order may include order/cache effects. No monotonic trend or speed ranking is assumed.
The 16 MiB managed-array budget excludes model/runtime memory; there is no hard timeout.
n_jobs=1 does not guarantee one process thread. No GPU, cold-cache or RAM-reclamation claim.
