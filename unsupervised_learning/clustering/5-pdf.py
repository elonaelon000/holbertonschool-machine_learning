#!/usr/bin/env python3
"""Calculate the probability density of a Gaussian distribution."""

import numpy as np


def pdf(X, m, S):
    """Return the Gaussian probability density for each data point."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None

    n, d = X.shape
    if not isinstance(m, np.ndarray) or m.shape != (d,):
        return None
    if not isinstance(S, np.ndarray) or S.shape != (d, d):
        return None
    if n == 0 or d == 0:
        return None

    try:
        diff = X - m
        sign, log_det = np.linalg.slogdet(S)
        if sign <= 0:
            return None

        solved = np.linalg.solve(S, diff.T).T
        exponent = np.sum(diff * solved, axis=1)
        log_p = -0.5 * (d * np.log(2 * np.pi) + log_det + exponent)
        return np.maximum(np.exp(log_p), 1e-300)

    except (TypeError, ValueError, np.linalg.LinAlgError):
        return None
