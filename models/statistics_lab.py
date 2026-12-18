"""Statistical exercises for synthetic sensor measurements."""
import numpy as np
from scipy.stats import binom, linregress, norm


def vector(values, minimum=1):
    a = np.asarray(values, dtype=float)
    if a.ndim != 1 or len(a) < minimum or not np.isfinite(a).all():
        raise ValueError("Expected a finite, nonempty one-dimensional sample")
    return a


def sample_sd(values):
    return float(vector(values, 2).std(ddof=1))


def normal_band(mean, sd, low, high):
    vector([mean, sd, low, high])
    if sd <= 0 or low > high:
        raise ValueError("Use positive spread and ordered bounds")
    dist = norm(loc=mean, scale=sd)
    if low >= mean:
        return float(dist.sf(low) - dist.sf(high))
    return float(dist.cdf(high) - dist.cdf(low))


def exact_count(n, k, p):
    """Probability of k successes in n independent trials."""
    if type(n) is not int or type(k) is not int or not 0 <= k <= n or not 0 <= p <= 1:
        raise ValueError("Invalid trial count, success count or probability")
    return float(binom.pmf(k, n, p))


def errors(actual, predicted):
    a, b = vector(actual), vector(predicted)
    if a.shape != b.shape:
        raise ValueError("Pair each measurement with one prediction")
    residual = a - b
    return dict(mae=float(np.mean(abs(residual))), rmse=float(np.sqrt(np.mean(residual**2))))


def calibration(x, y, split):
    """Fit the first split pairs and score the untouched remainder."""
    x, y = vector(x), vector(y)
    if x.shape != y.shape or type(split) is not int or not 2 <= split < len(x):
        raise ValueError("Need paired training and test samples")
    if np.ptp(x[:split]) == 0:
        raise ValueError("Training inputs must vary")
    line = linregress(x[:split], y[:split])
    result = line.intercept + line.slope * x[split:]
    baseline = np.full(len(result), y[:split].mean())
    return dict(slope=float(line.slope), intercept=float(line.intercept),
                linear=errors(y[split:], result), baseline=errors(y[split:], baseline))
