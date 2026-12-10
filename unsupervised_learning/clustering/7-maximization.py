#!/usr/bin/env python3
"""Perform the maximization step of a Gaussian mixture model."""

import numpy as np


def maximization(X, g):
    """Return the updated priors, means, and covariance matrices."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None
    if not isinstance(g, np.ndarray) or g.ndim != 2:
        return None, None, None

    n, d = X.shape
    k = g.shape[0]
    if n == 0 or d == 0 or k == 0 or g.shape[1] != n:
        return None, None, None

    try:
        if np.any((g < 0) | (g > 1)):
            return None, None, None
        if not np.allclose(np.sum(g, axis=0), 1):
            return None, None, None

        N = np.sum(g, axis=1)
        if np.any(N <= 0):
            return None, None, None

        pi = N / n
        m = (g @ X) / N[:, None]
        S = np.zeros((k, d, d))
        for i in range(k):
            diff = X - m[i]
            S[i] = (diff.T @ (g[i, :, None] * diff)) / N[i]

        return pi, m, S

    except (TypeError, ValueError, FloatingPointError):
        return None, None, None
