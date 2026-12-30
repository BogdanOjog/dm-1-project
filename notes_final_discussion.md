## Clustering: final discussion

All three methods on the same data: the 7 clustering variables, standardized with z-score, and 13,833 sellers (the 10 sellers above 60 MPG are described separately).

---

### 1. Summary table

| | K-Means | Hierarchical (Ward) | DBSCAN |
|---|---|---|---|
| **Chosen configuration** | k = 7 | k = 3 | min_samples 14, eps at the 95th percentile of the k-distance |
| **Clusters / noise** | 7, no noise | 3, no noise | 1 cluster, 1.8% noise (243 sellers) |
| **Cluster sizes** | 861 – 3,314 | 2,693 – 6,794 | 13,590 |
| **Silhouette / DB / CH, k = 3** | 0.240 / 1.411 / 4,922 | 0.222 / 1.526 / 4,423 | not applicable |
| **Silhouette / DB / CH, k = 7** | 0.214 / 1.441 / 3,491 | 0.144 / 1.704 / 2,747 | not applicable |
| **Basic split (new / used)** | k = 2: 98.8% same grouping as DBSCAN on its cores | k = 2: 98.6% same grouping as DBSCAN on its cores | strict density (min_samples 100, eps at the 10th percentile): 2 cores (3,667 and 2,111 sellers), 58.2% noise |
| **Agreement with K-Means, k = 3** | – | 89.1% (36.7% expected by chance) | – |
| **Stability** | the same partition from k-means++ starts and from the Ward centres (99.7%) | deterministic | deterministic |
| **What it found** | 7 types of sellers: 2 of new cars, 5 of used cars | new expensive / new cheaper / used | one dense cloud, no empty areas between groups |
| **Type of algorithm** | splits the data into k groups, optimizing the SSE directly | merges step by step, never undoes a merge | looks for dense areas separated by empty areas |

---

### 2. How the methods were compared

- **K-Means and Ward** are compared at the **same k** (3 and 7) on the same data, with the internal indices: both put every seller in a cluster, so the comparison is fair. Comparing K-Means with k = 7 and Ward with k = 3 would mix the effect of the algorithm with the effect of k, because the silhouette and Calinski-Harabasz decrease with k.
- **DBSCAN** is not compared with the same indices. Silhouette, Davies-Bouldin and Calinski-Harabasz assume ball-shaped clusters and ignore the noise; computed only on the non-noise sellers they are too optimistic (for example silhouette 0.277 with clusters of 13,044 and 4 sellers). Indices designed for density-based clusterings exist (DBCV, Moulavi et al., 2014) but were not used. DBSCAN is therefore compared by its results (number of clusters, noise, cluster sizes) and by how its two dense cores agree with K-Means and Ward at k = 2.

---

### 3. Which algorithm is the best?

**For this dataset, K-Means.** At the same k it has better indices than Ward on all three measures, and its partition does not depend on the starting centres. With k = 7 it gives the most detailed and interpretable segmentation: two groups of franchise new car sellers (cheaper and smaller, more expensive and larger) and five groups of used car sellers (small cars, oldest and cheapest cars, slow sellers, newer used cars, large cars and pickup trucks).

**Ward** finds the same basic structure (89.1% agreement at k = 3, 97% for the used car sellers), but with weaker indices, because its merges are greedy and cannot be undone. Single and average linkage fail completely (chaining), with both the Euclidean and the Manhattan distance.

**DBSCAN** does not find separated groups with any parameters, distance or variable list, and neither do OPTICS and HDBSCAN. This is not a failure of the algorithm, but a result about the data.

---

### 4. What the results say about the data

- All three methods agree on the basic split between new and used car sellers (98.6–98.8% on the DBSCAN cores; 97% for the used car sellers between K-Means and Ward).
- The sellers do not form separated groups: DBSCAN finds one dense cloud, single linkage chains, and the silhouette stays low for every k (at most 0.31).
- The structure is nevertheless real: for k = 2, 3 and 7 the silhouette is higher than on all the 20 random datasets, both uniform (0.308 vs 0.231, 0.241 vs 0.205, 0.213 vs 0.154) and with shuffled variables (0.142, 0.132, 0.121). The variables are related to each other (sellers with many new cars also have low mileage and many listings), and the clusters use these relations.
- So the sellers form a **continuum**, with two dense areas (new car sellers and used car sellers) joined by a bridge of intermediate sellers. A possible reason is that each variable is a median over the seller's cars, which smooths the differences between sellers (hypothesis).
- The clusters of K-Means and Ward are therefore useful cuts of this continuum, which describe types of sellers, not groups that exist by themselves. Their borders, especially between the two groups of new car sellers, depend on the method.
- The rating differs only moderately between the clusters (at most 16 percentage points for high, in the slow used car sellers of K-Means cluster 3), with the same pattern in all methods: the independent used car sellers are more often high, the franchise sellers less often. This suggests that the variables separate the rating classes only weakly, which will make the classification task hard.
