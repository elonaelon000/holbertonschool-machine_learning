#!/usr/bin/env python3
"""Select the number of GMM clusters using BIC."""

import numpy as np

expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False):
    """Return the best model, log likelihoods, and BIC values."""
    failure = (None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return failure
    n, d = X.shape
    if n == 0 or d == 0:
        return failure
    if type(kmin) is not int or kmin <= 0:
        return failure
    if kmax is None:
        kmax = n
    if type(kmax) is not int or kmax <= kmin or kmax > n:
        return failure
    if type(iterations) is not int or iterations <= 0:
        return failure
    if type(tol) is not float or not np.isfinite(tol) or tol < 0:
        return failure
    if type(verbose) is not bool:
        return failure

    likelihoods = np.zeros(kmax - kmin + 1)
    b = np.zeros_like(likelihoods)
    best_k = None
    best_result = None
    best_bic = np.inf

    for i, k in enumerate(range(kmin, kmax + 1)):
        pi, m, S, _, likelihood = expectation_maximization(
            X, k, iterations, tol, verbose
        )
        if pi is None or likelihood is None:
            return failure
        p = (k - 1) + k * d + k * d * (d + 1) // 2
        likelihoods[i] = likelihood
        b[i] = p * np.log(n) - 2 * likelihood
        if b[i] < best_bic:
            best_bic = b[i]
            best_k = k
            best_result = (pi, m, S)

    return best_k, best_result, likelihoods, b
