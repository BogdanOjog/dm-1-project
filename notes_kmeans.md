## K-Means

Notebooks: `notebooks/03a_kmeans.ipynb` (12 variables), `notebooks/03c_variables_7.ipynb` (7 variables)
Functions: `src/clustering_eval.py`
Figures: `kmeans_k_selection.pdf`, `kmeans_k3_pca.pdf`, `kmeans_k3_k5_pca.pdf` (12 variables); `kmeans_k_selection_7.pdf`, `kmeans_k_selection_7_without10.pdf`, `kmeans_k8_*_7.pdf` (7 variables)

Sections 1–5: first variable list (12 variables). Sections 6–11: second variable list (7 variables), the one chosen.

---

### 1. Setup (12 variables)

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

---

### 6. Why a second variable list

The 12 variables had no redundant pairs (|r| < 0.8), but the variables with no correlation ≥ 0.7 were included without checking what they describe. Grouped by concept: stock newness 2 (mileage, `pct_is_new`), seller size 1 (listings), activity 3 (span, activity rate, days on market), car type 5 (fuel tank, highway, height, width, back legroom), unknown meaning 1 (`pct_isCab`). Car type counted as five variables in the distances; four of them build the second principal component (fuel tank +0.53, highway −0.48, height +0.41, width +0.36). This is why k = 3 split the new car sellers by the type of car.

**Second list (7 variables), one or two per concept:**

| Concept | Variables | Reason |
|---|---|---|
| stock newness | `mileage_median`, `pct_is_new` | as in the first list |
| seller size | `log_n_listings` | as in the first list |
| behaviour and sales speed | `sqrt_activity_rate`, `log_daysonmarket_median` | how often the seller posts, and how fast the cars sell; `listing_span_days` removed, because `activity_rate` already contains the span in its denominator |
| car type | `log_fuel_tank_volume_median`, `highway_fuel_economy_median` | size and fuel economy, two different aspects; height, width and back legroom also describe size |

`sqrt_pct_isCab` removed, because its meaning is not confirmed.

---

### 7. Choice of k (7 variables)

**With all sellers.** Silhouette, Davies-Bouldin and Calinski-Harabasz were all best at k = 2 (0.313, 1.289, 6,800), but k = 2 only splits new from used car sellers. k = 8 had a local minimum of Davies-Bouldin (1.340), but one of its clusters contained only the 10 sellers with highway fuel economy above 60 MPG (8 electric, 2 gasoline).

**Without the 10 sellers above 60 MPG.** They were removed from the clustering and described separately (section 10). The variables were standardized again without them, so that their extreme values do not affect the means and standard deviations.

| k | Silhouette | Davies-Bouldin | Calinski-Harabasz | SSE drop | Smallest cluster |
|---|---|---|---|---|---|
| 2 | 0.308 | 1.305 | 6,861 | – | 6,855 |
| 3 | 0.240 | 1.411 | 4,922 | 8,153 | 3,542 |
| 4 | 0.206 | 1.574 | 4,407 | 7,068 | 2,743 |
| 5 | 0.208 | 1.483 | 4,047 | 4,894 | 2,233 |
| 6 | 0.210 | 1.463 | 3,724 | 3,346 | 1,167 |
| 7 | 0.214 | 1.441 | 3,491 | 2,761 | 861 |
| 8 | 0.195 | 1.511 | 3,250 | 1,901 | 859 |

(k from 2 to 15 tested; full table in the notebook.)

**Interpretation**

k = 2 is again the best on all three indices, and it is rejected for the same reason as before: it only reproduces the new vs used split. k = 3 is second on all three indices, and gives almost the same three groups as k = 3 on the 12 variables (new and expensive, new and cheaper, used: 3,759 / 3,542 / 6,532 sellers vs 3,507 / 4,308 / 6,028). Two different variable lists give the same structure, so this split is stable. k = 7 is a local optimum of two indices (silhouette 0.214, the highest on the 4–7 plateau, and Davies-Bouldin 1.441, a local minimum), and its smallest cluster has 861 sellers (6.2%). The SSE has no clear elbow at 3 or at 7.

**Chosen k = 7**, although the indices are better for k = 3. k = 3 shows only the split into new expensive, new cheaper and used car sellers, which was already visible in the data understanding. k = 7 keeps the two groups of new car sellers and splits the used car sellers into five types, by age of the cars, type of cars, activity and sales speed. It is a more detailed segmentation, not a better one by the indices.

---

### 8. The clusters (k = 7)

| Cluster | Sellers | Mileage | `pct_is_new` | Listings | Activity rate | Days on market | Fuel tank | Highway MPG | Price | Age | Franchise | Main body type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 2,440 | 11 | 0.65 | 206 | 0.19 | 33 | 15.9 | 32 | 26,127 | 0 | 100% | SUV 82% |
| 1 | 1,586 | 70,162 | 0.00 | 24.5 | 0.07 | 36 | 16.3 | 31 | 13,721 | 5 | 16% | sedan 57% |
| 2 | 2,819 | 111,000 | 0.00 | 25 | 0.08 | 34.5 | 18.5 | 26 | 10,095 | 9 | 4% | SUV 58% |
| 3 | 1,010 | 99,500 | 0.00 | 20 | 0.03 | 119 | 18.5 | 26.5 | 10,999 | 8 | 11% | SUV 49% |
| 4 | 3,314 | 19 | 0.61 | 157 | 0.15 | 41 | 19.0 | 26 | 33,985 | 0 | 100% | SUV 80%, pickup 18% |
| 5 | 1,803 | 36,238 | 0.00 | 90 | 0.19 | 27 | 18.0 | 28 | 20,500 | 3 | 39% | SUV 73% |
| 6 | 861 | 102,612 | 0.00 | 21 | 0.07 | 34 | 24.6 | 22 | 18,388 | 7 | 10% | pickup 58% |

(medians; price, age, franchise and body type are not clustering variables, they are used only to describe the clusters)

- **Cluster 0: franchise sellers of new, smaller and cheaper cars.** Many listings, they post often and sell fast (33 days).
- **Cluster 1: independent sellers of small used cars.** The smallest and most economical cars (height 59.3, the lowest value), mostly sedans, 5 years old.
- **Cluster 2: independent sellers of the oldest and cheapest used cars.** 9 years and 111,000 miles; average sales speed.
- **Cluster 3: slow independent used car sellers.** Similar cars to cluster 2, but active for a long period (span 511 days), posting rarely (0.03) and selling slowly (119 days on market).
- **Cluster 4: franchise sellers of new, larger and expensive cars.**
- **Cluster 5: sellers of newer used cars.** 3 years and 36,000 miles, more listings than the other used car clusters, the fastest sales (27 days); 39% franchise, the highest share among the used car clusters.
- **Cluster 6: sellers of large used cars.** 58% pickup trucks, the largest fuel tank and the lowest fuel economy.

---

### 9. Clusters and rating (k = 7)

| Cluster | low | medium | high |
|---|---|---|---|
| all sellers | 18.6% | 54.7% | 26.6% |
| 0 | 27.1% | 55.7% | 17.1% |
| 1 | 14.9% | 47.9% | 37.1% |
| 2 | 15.6% | 51.6% | 32.8% |
| 3 | 17.2% | 40.2% | 42.6% |
| 4 | 17.9% | 60.5% | 21.6% |
| 5 | 19.6% | 63.8% | 16.5% |
| 6 | 13.8% | 50.8% | 35.4% |

**Interpretation**

The clusters with fewer high sellers than average are 0 (−9.5 percentage points), 5 (−10.1) and 4 (−5.0); cluster 0 also has more low sellers (+8.5). These are the clusters with the most franchise sellers (100%, 39% and 100%). The clusters with more high sellers are 3 (+16.0), 1 (+10.5), 6 (+8.8) and 2 (+6.2), all mostly independent (84–96%). This agrees with the target analysis, where independent sellers were more often high (32.8% vs 20.6%).

Cluster 3, the sellers whose cars sell most slowly, has the highest share of high ratings. These sellers are also small (20 listings), and in the target analysis small sellers were more often high, so the rating seems linked to the size of the seller rather than to the sales speed (hypothesis).

---

### 10. The 10 sellers excluded from the clustering

All have only used cars and few listings (5 to 57). 8 sell mostly electric cars (highway 73–105 MPGe) and 2 gasoline cars (67.5 and 72.5 MPG on the highway, marked as suspicious). MPGe is defined on the energy of one gallon of gasoline (33.7 kWh), so it is comparable with MPG in energy terms: the electric cars are really more efficient. Prices range from 8,950 to 54,989. Ratings: 6 high, 3 medium, 1 low; among the 8 electric car sellers, 6 high and 2 medium. With 10 sellers, no general conclusion can be drawn from this.

---

### 11. Comparison with random data

As a check of the structure, K-Means was run 20 times on random data of the same size, and the silhouette of the real data was compared with the random ones (on a sample of 5,000 sellers). Two kinds of random data were used:
- **uniform:** points spread evenly between the minimum and the maximum of each variable;
- **permuted:** the values of each variable are shuffled between sellers, so each variable keeps its distribution but the relations between variables are lost.

z = how many standard deviations the real value is above the mean of the random ones.

**Final configuration (7 variables, 13,833 sellers):**

| k | Real | Uniform (mean) | Uniform (max) | z | Permuted (mean) | Permuted (max) | z |
|---|---|---|---|---|---|---|---|
| 2 | 0.308 | 0.231 | 0.238 | 25.1 | 0.142 | 0.144 | 137.6 |
| 3 | 0.241 | 0.205 | 0.212 | 13.0 | 0.132 | 0.135 | 83.4 |
| 7 | 0.213 | 0.154 | 0.158 | 33.8 | 0.121 | 0.129 | 17.1 |

**Interpretation**

For every k the real data are better than all the 20 random datasets, of both kinds. So the clusters are not produced by chance: they come from the way the variables are related to each other (for example, sellers with many new cars also have low mileage and many listings). At the same time the silhouette stays low (at most 0.31), and DBSCAN finds one dense cloud: the structure is real, but the groups touch each other. The sellers form a continuum with a clear structure, and the clusters are useful cuts of it.

**First version of the test (before removing the 10 sellers above 60 MPG):**

| Configuration | Real | Uniform (mean) | z | Permuted (mean) | z |
|---|---|---|---|---|---|
| 12 variables, k = 3 | 0.189 | 0.214 | −12.6 | 0.074 | 35.5 |
| 7 variables, k = 8 (all sellers) | 0.208 | 0.182 | 6.0 | 0.124 | 19.4 |
| 7 variables, k = 2 (all sellers) | 0.317 | 0.330 | −3.6 | 0.145 | 53.4 |

Here two configurations were worse than the uniform data. For k = 2 on the 7 variables, the real silhouette is almost the same as in the final test (0.317 and 0.308), but the uniform one drops from 0.330 to 0.231. The change is therefore in the random data: the 10 sellers (up to 105 MPG) stretch the range of the highway fuel economy, and the uniform points are spread over that almost empty range, where they are easy to cut into groups (**hypothesis**). The uniform test depends on the extreme values; the permuted one gave the same conclusion both times. Only the final test is used in the report.

---

### 12. Stability of K-Means (7 variables, without the 10 sellers)

For each k from 2 to 10, K-Means was run 30 times with one start each (`n_init=1`, k-means++ starts), and once starting from the centres of the Ward clusters with the same k. The reference is the usual run, the best of 10 starts (`n_init=10`). Agreement = share of sellers in the same cluster as in the reference.

| k | Worst single start: SSE vs reference | Worst single start: agreement | Start from Ward: agreement |
|---|---|---|---|
| 2 | +0.0% | 99.8% | 100.0% |
| 3 | +0.2% | 72.1% | 99.6% |
| 5 | +7.8% | 68.5% | 98.3% |
| 6 | +9.4% | 66.9% | 88.6% |
| 7 | +7.1% | 63.6% | 99.7% |
| 8 | +4.4% | 70.7% | 84.6% |
| 10 | +1.6% | 72.9% | 79.8% |

**Interpretation**

With one start, K-Means can stop in a local optimum: from k = 3 on, the worst start has an SSE up to 9.4% higher and puts up to a third of the sellers in other clusters. With 10 starts the result is stable: the best of the 30 single starts is practically identical to the reference (differences below 1 unit of SSE), so more starts are not needed. Starting from the Ward centres never gives a better SSE, but at k = 2, 3 and 7 it gives the same partition as the reference: two very different starting procedures reach the same clusters, so these partitions do not depend on where K-Means starts. For k = 7 no single start produced a cluster smaller than 856 sellers.

---

### 13. Checks of the preparation

- **Capping** (each variable cut at its 1st and 99th percentile): the indices are practically unchanged (k = 7: silhouette 0.215 vs 0.214, Davies-Bouldin 1.439 vs 1.441) and 97.4% of the sellers stay in the same cluster. The log and square root transformations already reduce enough the influence of the extreme values, so no capping is needed.
- **Mileage inconsistency**: 299 franchise sellers with at least half new cars have a median mileage above 10,000 miles (see `treatment_per_variable.md`); 294 of them are in the two new car clusters (141 in cluster 0, 153 in cluster 4), so the inconsistency does not change the segmentation.
- **Short activity periods**: the 95 sellers active for at most 30 days are spread over five clusters (16, 25, 2, 39, 13), so the unstable activity rate does not create a cluster of its own.
