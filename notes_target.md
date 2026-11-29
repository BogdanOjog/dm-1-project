## Member 1 – Variables vs target

Notebook: `notebooks/01g_target_relations.ipynb`
Figure: `target_boxplots.pdf`

---

### 1. Method

For each numeric variable I compared the median in each rating class and computed the ratio high/low: a ratio close to 1 means that the variable does not differ between the classes. For the variables dominated by zeros, where the median is 0 in almost all classes, I compared the share of sellers with a value above 0. For the categorical variables I computed the distribution of the classes inside each category and compared it with the overall one (low 18.6%, medium 54.7%, high 26.6%). Categories with less than 1% of the sellers are left out.

---

### 2. Numeric variables

| Variable | low | medium | high | high/low |
|---|---|---|---|---|
| `n_listings` | 107 | 88 | 34 | 0.32 |
| `n_listing_days` | 49 | 45 | 24 | 0.49 |
| `price_median` | 22,124 | 23,840.5 | 18,998 | 0.86 |
| `listing_span_days` | 384 | 367 | 329 | 0.86 |
| `mileage_median` | 29,038 | 30,845 | 48,603 | 1.67 |
| `vehicle_age_median` | 2 | 2 | 4 | 2.00 |
| `savings_amount_median` | 191.5 | 327 | 465 | 2.43 |

The other numeric variables (technical variables, `owner_count_median`, `daysonmarket_median`, `pct_isCab`) have a ratio between 0.88 and 1.10.

**Share of sellers with a value above 0 (%)**

| Variable | low | medium | high |
|---|---|---|---|
| `pct_is_new` | 52.4 | 49.8 | 36.2 |
| `savings_amount_median` | 55.9 | 62.0 | 70.6 |
| `pct_salvage` | 10.9 | 8.4 | 8.8 |
| `pct_theft_title` | 20.4 | 15.9 | 10.4 |

**Interpretation**

For the technical variables, `owner_count_median`, `daysonmarket_median` and `pct_isCab` the medians almost do not differ between the classes.

The sellers with a high rating are smaller (34 listings vs 107 for low), sell older cars (4 vs 2 years) with a higher mileage, have new cars less often (36.2% vs 52.4%) and have savings more often (70.6% vs 55.9%). Age, mileage, savings, `pct_is_new` and price belong to the "new vs used" block found in the correlation analysis, so they show mostly the same effect, not separate ones.

For `pct_theft_title`, 20.4% of the low sellers have at least one car with a theft record, against 10.4% of the high sellers. However, the mean share is the same in both classes (0.005), so the difference comes from the size of the seller: a seller with more listings has more chances to have at least one such car. The same holds for `pct_salvage` (mean 0.009 for low, 0.014 for high). These two variables are not related to the rating.

Low and medium are almost the same for all variables (for example 107 vs 88 listings, 2 vs 2 years); the difference is between high and the other two classes.

**Box plots.** The boxes of the three classes overlap for all variables. `n_listings` and `n_listing_days` show the clearest difference. For `vehicle_age_median` Q1 is 0 in all three classes; the difference is in the median (2 years for low and medium, 4 for high) and in Q3 (6.5, 7 and 8 years). For `mileage_median` the difference is in the lower part of the box: Q1 is about 0 for low and medium (sellers with mostly new cars) and about 8,000 miles for high. For `price_median` the medians differ, but the boxes are almost the same. No variable separates the classes alone.

---

### 3. Categorical variables

| Variable | Category | low | medium | high | n |
|---|---|---|---|---|---|
| `franchise_status` | franchise | 20.9 | 58.5 | 20.6 | 6,999 |
| | independent | 16.3 | 50.9 | 32.8 | 6,844 |
| `new_used_profile` | mixed | 20.9 | 58.5 | 20.6 | 6,428 |
| | used_only | 16.6 | 51.5 | 31.8 | 7,384 |
| `dominant_body_type` | suv_crossover | 18.3 | 57.0 | 24.7 | 8,920 |
| | sedan | 21.4 | 50.0 | 28.6 | 3,044 |
| | pickup_truck | 17.7 | 53.6 | 28.7 | 1,424 |
| | coupe | 3.0 | 53.3 | 43.7 | 167 |
| `dominant_transmission` | a | 17.9 | 54.9 | 27.2 | 12,976 |
| | cvt | 29.3 | 52.9 | 17.8 | 847 |
| `dominant_listing_color` | black | 20.1 | 55.8 | 24.1 | 4,475 |
| | white | 18.4 | 55.8 | 25.7 | 5,167 |
| | unknown | 19.0 | 56.0 | 25.0 | 1,510 |
| | gray | 20.0 | 50.9 | 29.1 | 875 |
| | silver | 16.4 | 51.4 | 32.2 | 992 |
| | blue | 14.0 | 47.3 | 38.7 | 372 |
| | red | 9.8 | 48.7 | 41.5 | 417 |

**Interpretation**

`franchise_status` and `new_used_profile` have almost the same distribution of the classes, because they describe almost the same sellers: 91% of the franchise sellers are mixed and 99% of the independent sellers are used_only. Overall, the two variables agree for 95.1% of the sellers (13,163). Independent sellers are more often high (32.8% vs 20.6%).

Coupe sellers are high in 43.7% of the cases and low in only 3.0%, but they are only 167 sellers (5 low). Sellers whose dominant colour is red, blue or silver are also more often high (41.5%, 38.7%, 32.2%). These categories have small sellers: the median number of listings is 19 for coupe, 23 for red, 19 for blue and 31 for silver, against 101 for suv_crossover and white and 70 overall. The dominant colour of a small seller depends more on chance, while for large dealers it is almost always white or black. So the link of body type and colour with the rating comes mostly from the size of the seller.

Sellers with CVT are less often high (17.8% vs 27.2%) and more often low (29.3% vs 17.9%) than sellers with automatic transmission.

---

### 4. Proposals for the decision meeting

- Variables most related to the rating: `n_listings`, `n_listing_days`, `vehicle_age_median`, `mileage_median`, `savings_amount_median` / `has_savings`, `pct_is_new`, `franchise_status`.
- Not related to the rating: technical variables, `pct_salvage`, `pct_theft_title`, `daysonmarket_median`, `owner_count_median`.
- `franchise_status` and `new_used_profile` agree for 95.1% of the sellers: keep only one of them for pattern mining, otherwise we get trivial rules such as franchise → mixed.
- Body type and colour: their link with the rating comes mostly from the size of the seller.
- Classification: no variable separates the classes alone, and low and medium are very similar, so these two classes will be the hardest to separate. F1 per class, as already proposed.