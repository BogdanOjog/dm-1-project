## K-Means

Notebook: `notebooks/03a_kmeans.ipynb`
Functions: `src/clustering_eval.py`
Figures: `kmeans_k_selection.pdf`, `kmeans_k3_pca.pdf`, `kmeans_k3_k5_pca.pdf`

---

### 1. Setup

The 12 clustering variables from `notes_correlations_clean.md`, standardized with z-score (mean 0, standard deviation 1), so that each variable has the same weight in the distances. K-Means with `n_init=10` and `random_state=42`.

---

### 2. Choice of k

| k | SSE | Silhouette | Davies-Bouldin | Calinski-Harabasz |
|---|---|---|---|---|
| 2 | 129,627 | 0.222 | 1.738 | 3,896 |
| 3 | 113,546 | 0.191 | 1.625 | 3,204 |
| 4 | 104,078 | 0.173 | 1.770 | 2,750 |
| 5 | 96,038 | 0.167 | 1.751 | 2,524 |
| 6 | 91,425 | 0.158 | 1.776 | 2,261 |

(k from 2 to 15 tested; full table in the notebook.)

**Interpretation**

Silhouette and Calinski-Harabasz decrease for every k from 2 to 15, so their best value is at k = 2, the smallest k tested: more clusters do not improve the separation. Davies-Bouldin is the only index with a minimum inside the range, at k = 3. The SSE has no sharp elbow, but its decrease drops by about 40% after k = 3 (16,081 → 9,468) and after k = 5 (8,040 → 4,612), so 3 and 5 are the candidates.

The indices do not agree between 2 and 3, and they cannot be compared directly (different scales): in relative terms, k = 3 loses 14% in silhouette and gains 6.5% in Davies-Bouldin compared with k = 2. The choice was therefore made by looking at the clusters:

- k = 2 splits only new car sellers from used car sellers, the "new vs used" dimension we did not want to dominate.
- k = 3 also splits the new car sellers by the type of car.
- k = 5 also splits the used car sellers by their activity.

**Chosen k = 3.** All three indices are better than for k = 5 (silhouette 0.191 vs 0.167, Davies-Bouldin 1.625 vs 1.751, Calinski-Harabasz 3,204 vs 2,524), and k = 3 is one of the two elbows of the SSE curve. The extra split of k = 5 is real (it appears on the third principal component, 14% of the variance, see section 4), but it does not compensate for the weaker indices.

The silhouette is low for every k (at most 0.22) and Davies-Bouldin is above 1, so the clusters overlap: the sellers do not form clearly separated groups.

---

### 3. The clusters (k = 3)

| Cluster | Sellers | Mileage | `pct_is_new` | Listings | Fuel tank | Width | Highway MPG | Price | Horsepower | Age |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 3,507 (25%) | 2,329 | 0.54 | 121 | 20.0 | 82.1 | 25 | 32,053 | 290 | 0 |
| 1 | 4,308 (31%) | 65 | 0.56 | 171 | 16.2 | 73.0 | 30 | 25,765 | 190 | 0 |
| 2 | 6,028 (44%) | 100,052 | 0.00 | 24 | 18.2 | 74.2 | 27 | 11,350 | 228 | 8 |

(medians; price, horsepower and age are not clustering variables, they are used only to describe the clusters)

- **Cluster 0: sellers of new, large and expensive cars.** 68% SUV and 29% pickup trucks.
- **Cluster 1: sellers of new, smaller and cheaper cars.** 82% SUV, 18% sedan, no pickup trucks.
- **Cluster 2: small independent used car sellers.** No new cars, a median of 24 listings, cars of 8 years and about 100,000 miles; 93.7% are independent sellers.

Clusters 0 and 1 are mostly franchise sellers (81.6% and 87.2%).

---

### 4. PCA plots

The first two principal components keep 51% of the information of the 12 variables (28% + 23%), the first three 66% (+14%).

- **PC1** (`pct_is_new` +0.45, `log_n_listings` +0.45, `mileage_median` −0.44): large sellers of new cars on the right, small used car sellers on the left.
- **PC2** (fuel tank +0.53, highway MPG −0.48, height +0.41, width +0.36): large cars at the top, small and economical cars at the bottom.
- **PC3** (listing span +0.63, days on market +0.57, activity rate −0.47): sellers active for a long period, posting rarely and selling slowly at the top.

For k = 3, cluster 2 is on the left, clusters 0 and 1 on the right, 0 above 1. For k = 5, the two clusters of used car sellers that differ only in activity overlap on PC1–PC2 and separate on PC3. So a 2D plot alone cannot show whether clusters are separated.

---

### 5. Clusters and rating

| Cluster | low | medium | high |
|---|---|---|---|
| all sellers | 18.6% | 54.7% | 26.6% |
| 0 | 17.5% | 58.5% | 24.0% |
| 1 | 24.1% | 58.5% | 17.4% |
| 2 | 15.3% | 49.9% | 34.8% |

**Interpretation**

Each cluster has a distribution close to the general one, and medium is the majority everywhere. The clusters separate types of sellers, but the rating differs only by up to about 8 percentage points between them. Cluster 2 has more high sellers (34.8%), which agrees with the target analysis: sellers with only used cars (31.8% high) and small sellers (median of 34 listings for high) are more often high. Cluster 1 has more low sellers (24.1%). The weak link between the clusters and the rating suggests that the variables do not separate the rating classes well, which makes the classification task hard.