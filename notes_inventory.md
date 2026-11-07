## Member 1 – Inventory and activity variables

Variables: `pct_isCab`, `pct_is_new`, `pct_salvage`, `pct_theft_title`, `n_listings`, `n_listing_days`, `listing_span_days`, `daysonmarket_median`.
Notebook: `notebooks/01c_inventory_activity.ipynb`

---

### 1. Data semantics

The `pct_*` variables are shares of the seller's inventory: a value of 0.6 means that 60% of the seller's cars have that property.

| Variable | Meaning | Type | Unit | Range | Missing |
|---|---|---|---|---|---|
| `pct_isCab` | share of cab cars (meaning to confirm) | continuous, ratio | share | 0 – 1 | 27 |
| `pct_is_new` | share of new cars | continuous, ratio | share | 0 – 1 | 0 |
| `pct_salvage` | share of cars that were badly damaged and repaired (salvage title) | continuous, ratio | share | 0 – 1 | 27 |
| `pct_theft_title` | share of cars with a theft record | continuous, ratio | share | 0 – 0.76 | 27 |
| `n_listings` | number of listings of the seller | discrete, ratio | listings | 5 – 4,959 | 0 |
| `n_listing_days` | number of days in which the seller posted listings (presumably) | discrete, ratio | days | 1 – 272 | 0 |
| `listing_span_days` | days between the first and the last listing | discrete, ratio | days | 0 – 3,553 | 0 |
| `daysonmarket_median` | median number of days a car stays on the website | discrete, ratio | days | 0 – 1,987 | 0 |

---

### 2. Descriptive statistics (n = 13,843 sellers)

| Variable | Median | Q1 | Q3 | IQR | % zero | g |
|---|---|---|---|---|---|---|
| `pct_isCab` | 0.12 | 0.05 | 0.21 | 0.16 | 12.9 | 2.04 |
| `pct_is_new` | 0.00 | 0.00 | 0.59 | 0.59 | 53.3 | 0.55 |
| `pct_salvage` | 0.00 | 0.00 | 0.00 | 0 | 90.8 | 10.34 |
| `pct_theft_title` | 0.00 | 0.00 | 0.00 | 0 | 84.6 | 14.11 |
| `n_listings` | 70 | 25 | 168 | 143 | 0 | 5.25 |
| `n_listing_days` | 39 | 18 | 68 | 50 | 0 | 0.98 |
| `listing_span_days` | 362 | 223 | 508 | 285 | 0.1 | 2.15 |
| `daysonmarket_median` | 36 | 26 | 51 | 25 | 0.1 | 8.75 |

**Interpretation**

All variables are right-skewed. The strongest skewness is for `pct_theft_title` (14.11), `pct_salvage` (10.34), `daysonmarket_median` (8.75) and `n_listings` (5.25).

`pct_salvage` and `pct_theft_title` are 0 for most sellers, which is understandable, because sellers usually avoid badly damaged or stolen cars. Still, 9.2% of the sellers have at least one salvage car and 15.4% have at least one car with a theft record.

`pct_isCab` is 0 for only 12.9% of the sellers, and on average 16% of a seller's inventory has this property. This is too much for cars used as taxis, so the meaning of this variable still has to be confirmed.

`pct_is_new` is 0 for 53.3% of the sellers, so more than half of the sellers have no new cars at all.

`n_listings` has a minimum of 5, so no seller has fewer than 5 listings. The dataset was probably filtered to sellers with at least 5 listings.

For `daysonmarket_median`, 75% of the sellers have values between 0 and 51 days, but the maximum is 1,987 days, almost 5.5 years.

**Coherence checks.** No share is outside the [0, 1] interval, and no seller has more listing days than its activity period + 1 day.

---

### 3. Distribution plots

| Figure | Settings | Outside the histogram axis |
|---|---|---|
| `pct_isCab_dist.pdf`, `pct_is_new_dist.pdf`, `pct_salvage_dist.pdf`, `pct_theft_title_dist.pdf` | 20 bins of 0.05 between 0 and 1 | – |
| `n_listings_dist.pdf` | 40 bins of 20 listings, x-axis cut at 800 | 37 sellers (0.3%) |
| `n_listing_days_dist.pdf` | k = 25 | – |
| `listing_span_days_dist.pdf` | 40 bins of 40 days, x-axis cut at 1,600 | 105 sellers (0.8%) |
| `daysonmarket_median_dist.pdf` | 60 bins of 5 days, x-axis cut at 300 | 119 sellers (0.9%) |

**Interpretation**

For the four shares I used the same 20 bins of 0.05 between 0 and 1, so that the plots can be compared and the axis covers the whole possible interval. For `n_listings`, `listing_span_days` and `daysonmarket_median` I cut the x-axis, because a few extreme sellers stretch it and the shape of the distribution was not visible. The sellers above the limit can be seen in the box plot.

`pct_is_new` does not have a tail but two groups: about 7,400 sellers at 0, almost no sellers between 0 and 0.2, and a hump between 0.25 and 0.95 with a peak around 0.65. There is no second peak at 1, so sellers with only new cars almost do not exist: the sellers who have new cars also sell used ones.

`pct_salvage` and `pct_theft_title` are dominated by zeros, with many sellers spread up to 1 in the box plot.

`pct_isCab` has a classic right skew, with a small bar at 1.0: sellers whose whole inventory has this property.

`n_listing_days` has a moderate skew, with a peak around 15 days and a second hump around 60 days. `listing_span_days` has most sellers between 0 and 800 days, with a peak around 400 and a tail up to 3,553 days.

---

### 4. Outliers, missing values and transformations

**Skewness before / after the transformations**

| Variable | g before | g log | g sqrt | Chosen |
|---|---|---|---|---|
| `pct_isCab` | 2.04 | 1.46 | 0.22 | sqrt |
| `n_listings` | 5.25 | −0.13 | 0.95 | log |
| `n_listing_days` | 0.98 | −0.47 | 0.23 | sqrt |
| `listing_span_days` | 2.15 | −1.22 | 0.53 | sqrt |
| `daysonmarket_median` | 8.75 | 0.47 | 2.86 | log |

**Interpretation**

For each variable I chose the transformation with the smallest |g|. For `pct_is_new`, `pct_salvage` and `pct_theft_title` no transformation helps, because the zeros stay zeros after log or sqrt.

`pct_isCab`, `pct_salvage` and `pct_theft_title` have 27 missing values, all for the same sellers. All 27 have at least 94.7% new cars and all are among the 39 sellers without `owner_count_median`, so these fields are probably not recorded for new cars.

65 sellers (0.5%) have a median of more than 365 days on market. They sell almost only used cars, have few listings (median 26 vs 70 overall) and a long activity period (75% of them above 505 days): small used car dealers with slow-selling stock. They are real values and are kept; the log transformation reduces their influence.

One seller has 4,959 listings, almost three times more than any other: only used cars, 178 listing days over 883 days (about 28 listings per active day). It is probably a very large used car dealer, so the value is kept; the log transformation reduces its influence.

`n_listing_days` and `listing_span_days` are not the same thing: the first counts the days in which the seller posted listings, the second measures how long the seller was active. For example, a seller who posts once a month for a year has a span of about 365 days but only 12 listing days. Their correlation is below 0.7, so they are not redundant. On the other hand, `n_listing_days` and `n_listings` are strongly correlated (r = 0.84).

---

### 5. Proposals for the decision meeting

- Missing values (27 sellers): 0 for `pct_salvage` and `pct_theft_title`, median for `pct_isCab`.
- Outliers are real values → **kept**.
- **sqrt**: `pct_isCab`, `n_listing_days`, `listing_span_days`.
- **log(1 + x)**: `n_listings`, `daysonmarket_median`.
- `pct_is_new`: two groups (0 and 0.25–0.95), so a transformation does not help; possible new variable `has_new` (0/1), like `has_savings`.
- `pct_salvage`, `pct_theft_title`: dominated by zeros; possible binarization (`has_salvage`, `has_theft`).
- New variable `activity_rate` = `n_listing_days` / (`listing_span_days` + 1): the share of the activity period in which the seller posted listings.
- Drop `n_listing_days`: it is redundant with `n_listings` (r = 0.84) and can be recovered from `activity_rate` and `listing_span_days`. Keep `n_listings`, `listing_span_days` and `activity_rate`.
- Confirm the meaning of `pct_isCab`.