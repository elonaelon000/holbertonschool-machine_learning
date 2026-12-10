#!/usr/bin/env python3
"""Initialize a Gaussian mixture model."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans


def initialize(X, k):
    """Return the priors, means, and covariance matrices."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None

    n, d = X.shape
    if type(k) is not int or k <= 0 or k > n or d == 0:
        return None, None, None

    m, _ = kmeans(X, k)
    if m is None:
        return None, None, None

    pi = np.full(k, 1 / k)
    S = np.repeat(np.eye(d)[None, :, :], k, axis=0)

    return pi, m, S
