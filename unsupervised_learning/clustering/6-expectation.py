#!/usr/bin/env python3
"""Calculate the expectation step of a Gaussian mixture model."""

import numpy as np

pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """Return posterior probabilities and total log likelihood."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    if not isinstance(pi, np.ndarray) or pi.ndim != 1:
        return None, None

    n, d = X.shape
    k = pi.shape[0]
    if n == 0 or d == 0 or k == 0:
        return None, None
    if not isinstance(m, np.ndarray) or m.shape != (k, d):
        return None, None
    if not isinstance(S, np.ndarray) or S.shape != (k, d, d):
        return None, None

    try:
        if np.any((pi < 0) | (pi > 1)):
            return None, None
        if not np.isclose(np.sum(pi), 1):
            return None, None

        g = np.zeros((k, n))
        for i in range(k):
            P = pdf(X, m[i], S[i])
            if P is None:
                return None, None
            g[i] = pi[i] * P

        total = np.sum(g, axis=0)
        if np.any(total <= 0) or not np.all(np.isfinite(total)):
            return None, None

        log_likelihood = np.sum(np.log(total))
        g = g / total
        return g, log_likelihood

    except (TypeError, ValueError, FloatingPointError):
        return None, None
