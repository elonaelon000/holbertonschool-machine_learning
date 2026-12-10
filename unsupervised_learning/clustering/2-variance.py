#!/usr/bin/env python3
"""Calculate the total intra-cluster variance."""

import numpy as np


def variance(X, C):
    """Return the total intra-cluster variance."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if not isinstance(C, np.ndarray) or C.ndim != 2:
        return None
    if X.shape[1] != C.shape[1]:
        return None
    if X.size == 0 or C.size == 0:
        return None
    try:
        distances = np.sum((X[:, None, :] - C[None, :, :]) ** 2,
                           axis=2)
        min_distances = np.min(distances, axis=1)
        return np.sum(min_distances)
    except (TypeError, ValueError, OverflowError):
        return None
