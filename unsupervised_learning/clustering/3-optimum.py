#!/usr/bin/env python3
"""Test different cluster sizes using intra-cluster variance."""

import numpy as np

kmeans = __import__('1-kmeans').kmeans
variance = __import__('2-variance').variance


def optimum_k(X, kmin=1, kmax=None, iterations=1000):
    """Return K-means results and differences in variance."""
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    n, d = X.shape
    if n == 0 or d == 0:
        return None, None
    if type(kmin) is not int or kmin <= 0:
        return None, None
    if kmax is None:
        kmax = n
    if type(kmax) is not int or kmax <= kmin or kmax > n:
        return None, None
    if type(iterations) is not int or iterations <= 0:
        return None, None

    results = []
    d_vars = []
    for k in range(kmin, kmax + 1):
        C, clss = kmeans(X, k, iterations)
        if C is None or clss is None:
            return None, None
        var = variance(X, C)
        if var is None:
            return None, None
        if k == kmin:
            initial_var = var
        results.append((C, clss))
        d_vars.append(initial_var - var)

    return results, d_vars
