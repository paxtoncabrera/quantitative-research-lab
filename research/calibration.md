# Can a straight line calibrate a synthetic sensor?

**Hypothesis.** A line fitted on four pairs will have smaller mean absolute error than the training mean on the two remaining pairs.

**Method.** Run `python -m experiments.calibration`. The data are hand-built, unitless examples. Fit inputs 0, 1, 2, 3 to readings 1, 3, 5, 7. Reserve inputs 4 and 5 with readings 10 and 10 for evaluation. The fitted line is y = 2x + 1. The training mean is 4.

| Method | Predictions | Mean absolute error | Root mean squared error |
|---|---|---:|---:|
| Linear | 9, 11 | 1 | 1 |
| Training mean | 4, 4 | 6 | 6 |

The line performed better on these two examples. The training points lie exactly on a line by construction. Two held-out readings cannot establish performance on real measurements. A follow-up could vary the measurement noise and repeat the comparison.

## Independent arithmetic checks

The four training readings have squared deviations totaling 20. Dividing by 3 and taking the square root gives a sample standard deviation of 2.582. A standard normal variable falls between −1 and 1 with probability about 68.27%. Exactly two heads occur in 6 of the 16 equally likely outcomes of four independent fair coin flips (37.5%). These probability examples make no assumptions about the sensor.
