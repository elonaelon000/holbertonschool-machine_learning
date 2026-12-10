#!/usr/bin/env python3
"""Perform K-means clustering using scikit-learn."""

import sklearn.cluster


def kmeans(X, k):
    """Return the cluster centroids and labels."""
    model = sklearn.cluster.KMeans(n_clusters=k, n_init=10)
    model.fit(X)
    return model.cluster_centers_, model.labels_
