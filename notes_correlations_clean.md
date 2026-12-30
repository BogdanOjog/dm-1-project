## Correlations on the clean dataset and clustering variables

Notebook: `notebooks/02b_correlations_clean.ipynb`
Figure: `correlation_heatmap_clean.pdf`

---

### 1. Method

Pearson correlation on the 22 numeric variables of `sellers_clean.csv`, each in its final form: transformed if a transformation was chosen, original otherwise. `has_savings` is included: with a 0/1 variable, r shows how different the other variable is between the two groups, so it can show whether `has_savings` is redundant.

Pairs: |r| ≥ 0.9: 1, |r| ≥ 0.8: 7, |r| ≥ 0.7: 16 (week 2: 1, 10, 21; fewer now because 7 variables were removed).

---

### 2. Comparison with week 2

| Pair | Week 2 | Clean data |
|---|---|---|
| age – mileage | 0.89 | 0.90 |
| `pct_is_new` – age | −0.88 | −0.89 |
| mileage – price | −0.86 | −0.86 |
| `pct_is_new` – savings | −0.83 | −0.83 |
| length – fuel tank | 0.84 | 0.82 |

The two pairs with age became slightly stronger after the age was recomputed for 1,778 sellers. Mileage – price and `pct_is_new` – savings did not change, because these variables were not changed in the preparation (at most 1 filled value). Length – fuel tank decreased a little, because fuel tank is now in log form.

New pairs: `has_savings` with `sqrt_savings_amount_median` (0.86), with `pct_is_new` (−0.86) and with age (0.75).

---

### 3. Blocks

**"New vs used"**: age, mileage, `pct_is_new`, price, owner count, savings, `has_savings`. They all describe how new the seller's stock is. Age appears in almost all strong pairs: older stock means higher mileage, fewer new cars, lower prices and more owners.

**Size of the car and engine**: `log_fuel_tank_volume_median` with `length_median` (0.82) and `log_horsepower_median` (0.76).

`log_n_listings` is correlated with age (−0.75) and `pct_is_new` (0.71): sellers with new cars have more listings. Franchise sellers have a median of 154 listings, independent sellers 26, and almost all sellers with new cars are franchise (95.1% overlap between `franchise_status` and `new_used_profile`).

---

### 4. Variables for clustering

In the distance between two sellers, each variable adds one term. If several variables say the same thing, that information is counted several times and dominates the distances. So from each block only one or two representatives are kept.

**Used (12)**

| Variable | Reason |
|---|---|
| `mileage_median` | represents the "new vs used" block; overlaps less with `pct_is_new` (r = −0.76) than age (r = −0.89) |
| `pct_is_new` | share of new cars, which age and mileage do not show |
| `log_fuel_tank_volume_median` | represents the size block (r = 0.82 with length, 0.76 with horsepower) |
| `log_n_listings` | size of the seller; \|r\| < 0.8 and a different meaning from the "new vs used" block |
| `sqrt_listing_span_days`, `sqrt_activity_rate`, `log_daysonmarket_median`, `highway_fuel_economy_median`, `height_median`, `width_median`, `back_legroom_median`, `sqrt_pct_isCab` | no correlation ≥ 0.7 with any other variable, so they bring different information |

**Not used (10)**

| Variable | Reason |
|---|---|
| `log_vehicle_age_median` | r = 0.90 with `mileage_median` |
| `log_price_median`, `owner_count_median`, `sqrt_savings_amount_median`, `has_savings` | "new vs used" block, already represented |
| `length_median`, `log_horsepower_median` | represented by fuel tank |
| `front_legroom_median` | almost constant (IQR 0.9 inches) |
| `pct_salvage`, `pct_theft_title` | dominated by zeros (90.8% and 84.6%): after standardization the few sellers above 0 end up far from all the others and would dominate the distances |

`highway_fuel_economy_median` (10 sellers above 60 MPG) and `back_legroom_median` (3 sellers with 0) also have a few extreme values, but they are kept as they are, because these sellers are too few to matter. To be checked in the clustering results: whether any cluster is made only of these sellers.

**Result of the check.** With the 12 variables, DBSCAN puts all 10 highway sellers and all 3 back legroom sellers in the noise. With the 7-variable list, K-Means with k = 8 puts the 10 highway sellers (8 electric, 2 gasoline) in a cluster of their own. For this reason they were removed from the final clustering (13,833 sellers) and described separately in `notes_kmeans.md`, section 10. They stay in the clean dataset: the MPGe of the electric cars is comparable with MPG in energy terms, and the 2 gasoline sellers remain marked as suspicious.
