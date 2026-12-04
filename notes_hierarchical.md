## Hierarchical clustering

Notebook: `notebooks/03c_variables_7.ipynb`
Figures: `hier_dendrograms_7.pdf`, `hier_dendrograms_manhattan_7.pdf`, `hier_ward_k3_7.pdf`

---

### 1. Setup

The same data as K-Means: the 7 clustering variables (`CLUST_COLS_7`), standardized with z-score, and the 13,833 sellers without the 10 with highway fuel economy above 60 MPG. All sellers are used, not a sample: the 95.7 million pairwise distances are computed once and reused for every linkage. The tree is cut with `fcluster` into k = 2 to 10 clusters.

Linkage = how the distance between two clusters is measured: **single** (closest pair of points), **complete** (farthest pair), **average** (mean of all pairs), **Ward** (merge the pair that increases the SSE the least, the same criterion as K-Means).

---

### 2. Euclidean distance

| Linkage | Largest cluster | Smallest cluster | Best indices |
|---|---|---|---|
| single | 99.9–100% for every k | 1 seller | silhouette 0.542 at k = 2 |
| average | 97.6–99.8% | 3–22 sellers | silhouette 0.500 at k = 2 |
| complete | 61.4% at k = 2, 57.8% at k = 3 | 5,345 at k = 2, 487 at k = 3, 22 from k = 4 | silhouette 0.182 at k = 2 |
| Ward | 17–51% | 742–6,794 sellers | silhouette 0.297, DB 1.342, CH 6,494 at k = 2 |

**Interpretation**

Single and average linkage produce one cluster with almost all sellers, plus clusters of one or a few isolated sellers. This is the chaining effect: single linkage goes from neighbour to neighbour, and between the new car sellers and the used car sellers there is a bridge of intermediate sellers (the noise between the two dense cores found by DBSCAN), so the groups are joined early. Their high silhouette (0.542, 0.500) is misleading: it compares one isolated seller with all the others. Complete linkage gives reasonable sizes only for k = 2 and 3. Ward is the only linkage with balanced clusters for every k.

---

### 3. Manhattan distance

The guidelines ask to choose the distance function, so single, complete and average linkage were repeated with the Manhattan distance (Ward is defined only for the Euclidean distance).

- Single and average: the same chaining (largest cluster 98.3–100%, smallest 1–25 sellers). So the chaining does not come from the way the distance is measured, but from the bridge of intermediate sellers.
- Complete, k = 3: largest cluster 45.7%, smallest 1,360, silhouette 0.231, Davies-Bouldin 1.742, Calinski-Harabasz 3,686, much better than complete with the Euclidean distance (silhouette 0.143, smallest cluster 487). k = 2 is unbalanced (90.2%), and from k = 4 there are clusters of 22 and 7 sellers.

(The indices are always computed with the Euclidean distance, so they can be compared between all configurations.)

---

### 4. Choice: Ward, Euclidean distance, k = 3

| | Silhouette | Davies-Bouldin | Calinski-Harabasz | Largest | Smallest |
|---|---|---|---|---|---|
| Ward, k = 2 | 0.297 | 1.342 | 6,494 | 50.9% | 6,794 |
| Ward, k = 3 | 0.222 | 1.526 | 4,423 | 49.1% | 2,693 |
| Complete Manhattan, k = 3 | 0.231 | 1.742 | 3,686 | 45.7% | 1,360 |

In the Ward dendrogram the last merge is at about 250 and the next one at about 117, so the longest vertical lines, and the natural cut, give k = 2. The indices are also best at k = 2. But k = 2 only splits new from used car sellers (cluster 1: `pct_is_new` 0, 91% independent; cluster 2: `pct_is_new` 0.59, 91% franchise), the same reason for which k = 2 was rejected for K-Means. **Chosen k = 3**, cut between the merges at about 117 and 100: a shorter vertical distance, so the third cluster is less clearly separated than the first two. Ward k = 3 was preferred to complete Manhattan k = 3 for its better Davies-Bouldin (1.526 vs 1.742) and Calinski-Harabasz (4,423 vs 3,686) and its more balanced clusters, although its silhouette is slightly lower (0.222 vs 0.231).

---

### 5. The clusters (Ward, k = 3)

| Cluster | Sellers | Mileage | `pct_is_new` | Listings | Days on market | Fuel tank | Highway MPG | Width | Price | Age | Franchise | Main body types |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6,794 | 97,674 | 0.00 | 25 | 37 | 18.5 | 27 | 75.0 | 12,450 | 7 | 9% | SUV 50%, sedan 32%, pickup 12% |
| 2 | 4,346 | 17 | 0.62 | 160 | 41.5 | 18.6 | 27 | 80.0 | 31,992 | 0 | 100% | SUV 83%, pickup 14% |
| 3 | 2,693 | 15,934 | 0.46 | 161 | 28 | 16.0 | 32 | 73.0 | 23,837 | 0 | 76% | SUV 72%, sedan 28% |

(medians; price, age, franchise and body type are not clustering variables)

- **Cluster 1: independent used car sellers.** Few listings, 7-year-old cars, the lowest prices.
- **Cluster 2: franchise dealers of new, large and expensive cars.**
- **Cluster 3: sellers of new, smaller and cheaper cars, together with some sellers of newer used cars.** Fewer new cars (0.46) and a higher mileage (15,934) than cluster 2, 24% independent: a more mixed group than its K-Means counterpart.

---

### 6. Clusters and rating

| Cluster | low | medium | high |
|---|---|---|---|
| all sellers | 18.6% | 54.7% | 26.6% |
| 1 | 15.6% | 50.8% | 33.6% |
| 2 | 19.3% | 58.8% | 21.9% |
| 3 | 25.2% | 58.2% | 16.6% |

The same pattern as K-Means: the independent used car sellers are more often high (+7.0 percentage points), and the cluster of cheaper new cars is more often low (+6.6) and less often high (−10.0).

---

### 7. Comparison with K-Means

**Same k, same data.**

| | Silhouette | Davies-Bouldin | Calinski-Harabasz |
|---|---|---|---|
| k = 3, K-Means | 0.240 | 1.411 | 4,922 |
| k = 3, Ward | 0.222 | 1.526 | 4,423 |
| k = 7, K-Means | 0.214 | 1.441 | 3,491 |
| k = 7, Ward | 0.144 | 1.704 | 2,747 |

K-Means is better on all three indices at both k, and the gap grows with k. K-Means moves the sellers between clusters until each is at its nearest centre, so it optimizes the partition for a fixed k; Ward merges step by step and never undoes a merge, so its k clusters are unions of groups decided earlier.

**Agreement at k = 3.** 89.1% of the sellers (12,324 of 13,833) are in the same cluster with both methods; with the same cluster sizes and no relation between the two partitions, about 36.7% would agree by chance. The agreement is not uniform: 97% for the used car sellers (6,342 of 6,532), but 71% for the cheaper new car sellers (2,500 of 3,542), 808 of whom Ward puts with the expensive new cars. So the split between new and used car sellers is stable, while the border between the two groups of new car sellers depends on the method. In a continuum of sellers, without empty areas between groups, the borders are not imposed by the data, and each method places them slightly differently.