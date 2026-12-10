#!/usr/bin/env python3
"""Perform expectation maximization for a Gaussian mixture model."""

import numpy as np

initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5, verbose=False):
    """Return the fitted GMM parameters and log likelihood."""
    failure = (None, None, None, None, None)
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return failure
    n, d = X.shape
    if type(k) is not int or k <= 0 or k > n or d == 0:
        return failure
    if type(iterations) is not int or iterations <= 0:
        return failure
    if type(tol) is not float or not np.isfinite(tol) or tol < 0:
        return failure
    if type(verbose) is not bool:
        return failure

    pi, m, S = initialize(X, k)
    if pi is None:
        return failure

    g, log_l = expectation(X, pi, m, S)
    if g is None:
        return failure
    if verbose:
        print(f"Log Likelihood after 0 iterations: {round(log_l, 5)}")

    for i in range(1, iterations + 1):
        old_l = log_l
        pi, m, S = maximization(X, g)
        if pi is None:
            return failure
        g, log_l = expectation(X, pi, m, S)
        if g is None:
            return failure

        converged = abs(log_l - old_l) <= tol
        if verbose and (i % 10 == 0 or i == iterations or converged):
            print(f"Log Likelihood after {i} iterations: {round(log_l, 5)}")
        if converged:
            break

    return pi, m, S, g, log_l
