#!/usr/bin/env python3
"""Perform agglomerative clustering using Ward linkage."""

import scipy.cluster.hierarchy
import matplotlib.pyplot as plt


def agglomerative(X, dist):
    """Return Ward cluster labels and display the dendrogram."""
    Z = scipy.cluster.hierarchy.linkage(X, method='ward')
    scipy.cluster.hierarchy.dendrogram(Z, color_threshold=dist)
    plt.show()
    return scipy.cluster.hierarchy.fcluster(Z, dist, criterion='distance')
