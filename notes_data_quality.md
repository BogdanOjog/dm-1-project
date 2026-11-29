## Member 1 – Data quality of the whole dataset

Notebook: `notebooks/01f_data_quality.ipynb`
This section collects all the data quality problems found in the analysis of all variables, with the proposed treatment.

---

### 1. Checks without problems

| Check | Result |
|---|---|
| Identical rows | 0 |
| Repeated `sp_id` | 0 |
| Shares (`pct_*`) outside [0, 1] | 0 |
| `n_listing_days` > `listing_span_days` + 1 | 0 |
| `new_used_profile` vs `pct_is_new` | consistent: used_only = 0, new_only = 1, mixed in between |
| Negative values in the technical variables | 0 |

---

### 2. Missing values

| Variable | Missing | Pattern | Proposal |
|---|---|---|---|
| `dominant_wheel_system` | 10,518 (76.0%) | seems random (same profile as the other sellers) | remove the variable |
| `engine_displacement_median` | 3,393 (24.5%) | seems random (same profile, same horsepower distribution, same rating) | median of sellers with a similar fuel tank volume (20 groups); global median for the 7 sellers without fuel tank |
| `owner_count_median` | 39 (0.28%) | sellers with only new cars | 0 for sellers with only new cars, median for the others |
| `pct_isCab`, `pct_salvage`, `pct_theft_title` | 27 (0.20%), same sellers | at least 94.7% new cars, all among the 39 above | 0 for `pct_salvage` and `pct_theft_title`, median for `pct_isCab` |
| technical variables (`back_legroom_median` 19, city / highway fuel economy 16, `front_legroom_median` 7, `fuel_tank_volume_median` 7, `height_median`, `horsepower_median`, `length_median`, `width_median` 6 each) | 33 sellers (0.24%) with at least one missing; 2 with all of them missing | very few sellers | median of sellers with the same body type |
| `mileage_median` | 1 | seller with only used cars, median age 17 | median mileage of sellers with the same age (151,410) |
| `vehicle_age_median` | 1 | – | 2020 − `year_median` |

**Hidden missing values ("unknown")**

| Variable | Sellers | Proposal |
|---|---|---|
| `dominant_listing_color` | 1,510 (10.9%) | kept as a separate category: these sellers have about half new cars, so "unknown" carries information |
| `dominant_transmission` | 6 | grouped into "other" |
| `dominant_fuel_type` | 1 | gasoline (98.7% of the sellers) |

---

### 3. Inconsistencies

| Problem | Sellers | Explanation | Proposal |
|---|---|---|---|
| `year_median` + `vehicle_age_median` ≠ 2020 | 1,795 (13%): 1,001 above 2020, 794 below | Above 2020: 99–100% of the sellers have new cars, and the age computed from the year fits the mileage much better (median error 3,435 and 682 miles vs 14,850 and 27,300 with the recorded age). Below 2020: 89% have no new cars, and the test gives almost the same error with both ages (14,465 vs 13,845). The cause cannot be determined from the seller-level data | recompute the age of all sellers as 2020 − `year_median` (minimum 0), so that the age has one definition; 1,778 ages change, 87.5% of them by at most 1 year |
| `savings_amount_median` = 0 | 5,100 (36.8%) | 4,513 sellers with at least half new cars (sold at list price) and 587 sellers of newer used cars at market price | not missing values; new variable `has_savings` |

---

### 4. Implausible values

| Variable | Sellers | Explanation | Proposal |
|---|---|---|---|
| `front_legroom_median` = 54.35 and 67 inches | 2 (SUV) | far above the usual 40–45 inches, while their back legroom is normal: probably errors | set to missing, fill with the median of SUV sellers |
| city / highway fuel economy above 60 MPG | 8 electric | values in MPGe: real, but in a different unit | keep |
| city / highway fuel economy above 60 MPG | 2 gasoline (72 and 71.5 MPG) | not realistic for gasoline cars | marked as suspicious, kept |
| `back_legroom_median` = 0 | 3 (pickup trucks, van) | vehicles without a rear seat | keep |

---

### 5. Outliers

The outliers found with the IQR rule were checked and are real values, so they are kept. The most extreme cases:

- one seller with 4,959 listings (only used cars, about 28 listings per active day): a very large used car dealer;
- 65 sellers with a median of more than 365 days on market: small used car dealers with slow-selling stock.

Their influence is reduced by the log transformations proposed for each variable.