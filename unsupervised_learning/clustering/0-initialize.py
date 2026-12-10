#!/usr/bin/env python3
"""Initialize cluster centroids for K-means."""

import numpy as np


def initialize(X, k):
    """Initialize k centroids using a uniform distribution."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if type(k) is not int or k <= 0:
        return None
    n, d = X.shape
    if n == 0 or d == 0:
        return None
    try:
        minimum = np.min(X, axis=0)
        maximum = np.max(X, axis=0)
        return np.random.uniform(minimum, maximum, size=(k, d))
    except (TypeError, ValueError, OverflowError):
        return None
