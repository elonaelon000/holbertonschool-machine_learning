#!/usr/bin/env python3
"""Fit a Gaussian mixture model using scikit-learn."""

import sklearn.mixture


def gmm(X, k):
    """Return the mixture parameters, labels, and BIC score."""
    model = sklearn.mixture.GaussianMixture(n_components=k)
    model.fit(X)
    pi = model.weights_
    m = model.means_
    S = model.covariances_
    clss = model.predict(X)
    bic = model.bic(X)
    return pi, m, S, clss, bic
