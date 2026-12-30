## Density-based clustering: DBSCAN, OPTICS, HDBSCAN

Notebooks: `notebooks/03b_dbscan.ipynb` (12 variables), `notebooks/03c_variables_7.ipynb` (7 variables)
Figures: `dbscan_kdistance.pdf`, `dbscan_kdistance_pca3.pdf`, `optics_reachability.pdf`, `pca_explained_variance.pdf`

---

### 1. Choice of the parameters

DBSCAN has two parameters: **eps**, the radius around each seller, and **min_samples**, how many sellers must be within this radius for the area to be dense. Sellers with at least min_samples neighbours within eps are core points, sellers within eps of a core point are border points, and the others are noise.

eps was chosen with the **k-distance plot**: for each seller, the distance to its k-th nearest neighbour (k = min_samples − 1), sorted. The curve is flat for the sellers inside dense areas and rises at the end for the isolated ones; a good eps is just before the rise. There is no fixed rule for min_samples; a common one is 2 × the number of variables (24 for 12 variables, 14 for 7), so several values were tested.

| min_samples | k-distance percentile 90 | 95 | 99 |
|---|---|---|---|
| 12 | 1.95 | 2.32 | 3.32 |
| 24 | 2.15 | 2.53 | 3.70 |
| 50 | 2.37 | 2.78 | 4.06 |

(12 variables.) The curve rises smoothly, with no steps: steps would appear if there were groups with different densities.

---

### 2. Results

To compare different spaces, eps was taken from the percentiles 50, 70, 80, 90 and 95 of the k-distance curve of each space: a low percentile gives a small eps (strict density), the 95th percentile is the knee.

| Space | Result |
|---|---|
| 12 variables | one cluster with almost all sellers; with a small eps, more noise (up to 36%) and many tiny clusters (at most 71 sellers) |
| first 3 and first 5 principal components (66% and 80% of the variance) | the same |
| 7 variables, Euclidean distance | the same |
| 7 variables, Manhattan distance | the same |

To check the whole range of parameters, DBSCAN was run on the 7 variables for min_samples from 3 to 100 and eps from the 10th to the 99th percentile (77 combinations), recording the size of the second largest cluster:

- with noise below 20%, the second largest cluster never has more than 42 sellers;
- large second clusters (521 to 2,134 sellers) appear only with a very small eps, where noise is 58–81%.

So no combination of eps and min_samples gives two or more clusters of reasonable size with acceptable noise. When eps grows, the data go directly from "one large cluster, tiny clusters and noise" to "one cluster": there is never a state with several large clusters, which is what would happen if the groups were separated by empty areas.

**The two dense cores.** With a very strict density (min_samples 100, eps at the 10th percentile), DBSCAN finds two dense cores, and 58% of the sellers are noise (this table is on all the 13,843 sellers; the one on the final data is in section 2b):

| | Sellers | `pct_is_new` | Mileage | Listings | Price | Age |
|---|---|---|---|---|---|---|
| core 0 | 3,637 | 0.62 | 14 | 181 | 29,631 | 0 |
| core 1 | 2,134 | 0.00 | 98,603 | 35 | 11,995 | 7 |
| noise (−1) | 8,072 | 0.00 | 43,815 | 46 | 19,664 | 3 |

The two cores are the new car sellers and the used car sellers, the same split as K-Means with k = 2. The noise sellers are between the two cores in mileage, price and age: they form a bridge, so as soon as eps grows a little, the two cores join into a single cluster.

**The noise sellers** (12 variables, min_samples 24, eps 2.53, 246 sellers, 1.8%) include all 10 sellers with highway fuel economy above 60 MPG and all 3 with back legroom 0. Compared with the other sellers they are small (14 listings vs 73), sell larger cars (fuel tank 24.5 vs 18.1, height 73.9 vs 66.0, width 80.0 vs 75.5) with higher mileage (73,909 vs 33,221), and post less often (activity rate 0.06 vs 0.12).

---

### 2b. On the same data as K-Means and Ward

Run again on the 7 variables without the 10 sellers above 60 MPG, so that all three methods use the same data:
- standard configuration (min_samples 14 = 2 × 7 variables, eps at the 95th percentile): 1 cluster of 13,590 sellers, 243 noise (1.8%);
- strict density (min_samples 100, eps at the 10th percentile): 2 cores of 3,667 and 2,111 sellers, 58.2% noise.

| | Sellers | `pct_is_new` | Mileage | Listings | Price | Age |
|---|---|---|---|---|---|---|
| core 0 | 3,667 | 0.62 | 14 | 180 | 29,699 | 0 |
| core 1 | 2,111 | 0.00 | 98,642 | 34 | 11,995 | 7 |
| noise (−1) | 8,055 | 0.00 | 44,320 | 46 | 19,500 | 3 |

(medians) The profile is the same as on all the sellers: core 0 are the new car sellers, core 1 the used car sellers, and the noise is between them in mileage, price and age.

On the core sellers, K-Means with k = 2 groups 98.8% of them as DBSCAN does, and Ward with k = 2 98.6%: all three methods find the same basic split between new and used car sellers. They differ in the intermediate sellers, which K-Means and Ward assign to one of the groups and DBSCAN leaves as noise.

---

### 3. OPTICS and HDBSCAN

**OPTICS** does not fix one eps: it orders the sellers so that close sellers follow each other, and computes for each the reachability distance. Valleys in the reachability plot are dense areas, i.e. clusters, extracted with the parameter xi. With min_samples 24: for xi from 0.03 to 0.1, one cluster with 99.9% of the sellers; for xi = 0.01, 98.7% noise and 5 clusters with 174 sellers in total.

**HDBSCAN** tries all values of eps and keeps the clusters that remain stable over the widest range of densities; its main parameter is the minimum cluster size. With minimum sizes of 100, 300 and 700 sellers, on the 12 variables and on the first 5 principal components: 90–100% noise. When allowed to return a single cluster, it returns only the densest core, of about the minimum size; when not allowed, it splits the cloud into 2 small clusters (for example 411 and 162 sellers). In a continuous cloud the sellers leave the cluster one by one as the required density grows, and HDBSCAN treats them as noise.

---

### 4. A pitfall: high silhouette with tiny clusters

Some configurations have a higher silhouette than K-Means, for example 0.277 (12 variables, min_samples 5, clusters of 13,044 and 4 sellers), 0.594 (OPTICS, xi = 0.01, 98.7% noise) and 0.49 (HDBSCAN, 95.9% noise). The indices are computed without the noise and compare a few very distant sellers with all the others, so they are high even though the clustering is useless. The indices must always be read together with the noise and the cluster sizes.

---

### 5. Conclusion

DBSCAN looks for dense areas separated by empty areas. With two variable lists, the principal components, two distances, the whole range of parameters, OPTICS and HDBSCAN, the result is always the same: the sellers form a single dense cloud, with no empty areas between groups. This agrees with K-Means (silhouette at most 0.22 on the 12 variables, at most 0.31 on the 7) and with the comparison with random data: the clusters are better than on random data, so the structure is real, but the groups touch each other and form a continuum. Density-based methods are therefore not suited to this dataset; K-Means still gives useful segments, because it always splits the data into k groups, even when there are no gaps between them.
