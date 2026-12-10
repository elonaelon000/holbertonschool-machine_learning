#!/usr/bin/env python3
"""Perform K-means clustering."""

import numpy as np


def kmeans(X, k, iterations=1000):
    """Return the centroids and cluster assignments."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    if type(k) is not int or k <= 0:
        return None, None
    if type(iterations) is not int or iterations <= 0:
        return None, None
    n, d = X.shape
    if n == 0 or d == 0:
        return None, None
    try:
        minimum = np.min(X, axis=0)
        maximum = np.max(X, axis=0)
        C = np.random.uniform(minimum, maximum, size=(k, d))
        for _ in range(iterations):
            old_C = C.copy()
            distances = np.linalg.norm(
                X[:, None, :] - C[None, :, :], axis=2
            )
            clss = np.argmin(distances, axis=1)
            for i in range(k):
                points = X[clss == i]
                if len(points) == 0:
                    C[i] = np.random.uniform(minimum, maximum, size=d)
                else:
                    C[i] = np.mean(points, axis=0)
            if np.array_equal(old_C, C):
                return C, clss
        distances = np.linalg.norm(
            X[:, None, :] - C[None, :, :], axis=2
        )
        clss = np.argmin(distances, axis=1)
        return C, clss
    except (TypeError, ValueError, OverflowError):
        return None, None
