from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score

PROC = Path(__file__).resolve().parent.parent / "data" / "processed"

# first list: the 12 variables from notes_correlations_clean.md (no pair with |r| >= 0.8)
CLUST_COLS_12 = ["mileage_median", "pct_is_new", "log_fuel_tank_volume_median", "log_n_listings",
                 "sqrt_listing_span_days", "sqrt_activity_rate", "log_daysonmarket_median",
                 "highway_fuel_economy_median", "height_median", "width_median",
                 "back_legroom_median", "sqrt_pct_isCab"]

# second list: one or two variables per concept
# stock newness: mileage, pct_is_new | seller size: n_listings |
# behaviour and sales speed: activity rate, days on market | car type: fuel tank, highway MPG
CLUST_COLS_7 = ["mileage_median", "pct_is_new", "log_n_listings",
                "sqrt_activity_rate", "log_daysonmarket_median",
                "log_fuel_tank_volume_median", "highway_fuel_economy_median"]

CLUST_COLS = CLUST_COLS_12   # default, so the notebooks already written still work

# variables in their original form, to describe the clusters in real units
DESCR_COLS = ["mileage_median", "pct_is_new", "fuel_tank_volume_median", "n_listings",
              "listing_span_days", "activity_rate", "daysonmarket_median",
              "highway_fuel_economy_median", "height_median", "width_median",
              "back_legroom_median", "pct_isCab"]


def load_data(cols=CLUST_COLS_12):
    """Clean dataset + standardized (z-score) matrix of the chosen clustering variables."""
    clean = pd.read_csv(PROC / "sellers_clean.csv")
    X = StandardScaler().fit_transform(clean[cols])
    return clean, X


def scores(X, labels, sample_size=None):
    """Silhouette, Davies-Bouldin, Calinski-Harabasz. Noise points (label -1) are left out."""
    labels = np.asarray(labels)
    keep = labels != -1
    n_clusters = len(set(labels[keep]))
    if n_clusters < 2:
        return {"n_clusters": n_clusters, "noise": int((~keep).sum()),
                "silhouette": np.nan, "davies_bouldin": np.nan, "calinski_harabasz": np.nan}
    return {
        "n_clusters": n_clusters,
        "noise": int((~keep).sum()),
        "silhouette": silhouette_score(X[keep], labels[keep], sample_size=sample_size, random_state=42),
        "davies_bouldin": davies_bouldin_score(X[keep], labels[keep]),
        "calinski_harabasz": calinski_harabasz_score(X[keep], labels[keep]),
    }


def sizes(labels):
    """Number and share of sellers in each cluster."""
    s = pd.Series(labels).value_counts().sort_index()
    return pd.DataFrame({"sellers": s, "share": (s / s.sum()).round(3)})


def profile(clean, labels):
    """Median of each descriptive variable per cluster, plus the cluster size."""
    out = clean[DESCR_COLS].groupby(np.asarray(labels)).median().round(2)
    out.insert(0, "sellers", pd.Series(labels).value_counts().sort_index())
    return out


def pca_plot(X, labels, ax=None, title=""):
    """Sellers projected on the first two principal components, coloured by cluster."""
    pcs = PCA(n_components=2, random_state=42).fit(X)
    Z = pcs.transform(X)
    if ax is None:
        _, ax = plt.subplots(figsize=(7, 6))
    sc = ax.scatter(Z[:, 0], Z[:, 1], c=labels, s=4, cmap="tab10", alpha=0.6)
    ev = pcs.explained_variance_ratio_
    ax.set_xlabel(f"PC1 ({ev[0]:.0%})")
    ax.set_ylabel(f"PC2 ({ev[1]:.0%})")
    ax.set_title(title)
    ax.legend(*sc.legend_elements(), title="cluster", fontsize=8, markerscale=1.5)
    return ax