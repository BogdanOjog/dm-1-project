# Treatment of the variables

For each variable: **transformation**, **justification**, **missing values**.
All numbers come from the outputs of the analysis. Explanations that could not be checked in the data are marked **(hypothesis)**.
g = skewness coefficient from pandas: |g| < 0.5 symmetric, 0.5–1 moderate, ≥ 1 strong.
All log transformations are log(1 + x), because several variables have the value 0 and log(0) does not exist.
`sellers_clean.csv` keeps both the original and the transformed column (`log_...`, `sqrt_...`): the transformed one is used for clustering, the original one to describe the clusters in real units.

---

## Removed variables (7 of 33)

| Variable | Reason |
|---|---|
| `year_median` | redundant with `vehicle_age_median`: their sum is 2020 for 87% of the sellers (r = −0.99 on the original values, −0.89 with log age). It is first used to recompute the age of all sellers (2020 − year), then removed |
| `dominant_wheel_system` | 10,518 missing values (76%), too many to be filled reliably |
| `n_listing_days` | r = 0.84 with `n_listings`; replaced by `activity_rate`, from which it can be recovered: `activity_rate` × (`listing_span_days` + 1) |
| `city_fuel_economy_median` | r = 0.94 with `highway_fuel_economy_median` (decision 1) |
| `engine_displacement_median` | 24.5% missing; the filled values would depend on the fuel tank (decision 2) |
| `dominant_fuel_type` | 98.7% gasoline (decision 3) |
| `new_used_profile` | derived from `pct_is_new`, with less information (decision 4) |

`sp_id` stays as an identifier, but is not used as a variable.
Result: 26 original columns + 2 new ones (`has_savings`, `activity_rate`) + the transformed columns.

---

## General rules

**Outliers.** I found them with the IQR rule (below Q1 − 1.5·IQR or above Q3 + 1.5·IQR) and checked the most extreme ones. Examples:
- the seller with 4,959 listings, about 28 listings per active day: a very large used car dealer **(hypothesis)**;
- the 65 sellers with more than 365 days on market: small dealers with slow-selling stock **(hypothesis)**.

They are real values, so they are **kept**. Their influence is reduced by the transformations. Whether extreme values are capped at a limit is decided at clustering.

**How the transformation was chosen.** I tested log and sqrt and chose the one with the smallest |g|. Exceptions, where no transformation is applied:
- neither one clearly reduces the skewness;
- the skewness comes from a separate group of sellers, not from a tail (`length_median`, `width_median`);
- the variable is discrete with few values, so a transformed value would be hard to interpret (`owner_count_median`).

**Missing values: how the mechanism was checked.** I created a "has value / missing" indicator and compared the medians of the other variables between the two groups.
- If the profile is the same, the values are missing **at random**, so they can be filled with a median.
- If the profile is different, the missing values have a cause. The typical case: the field is not recorded for new cars. Then they are filled according to the cause.

---

## 1. Price and condition

### `price_median`
- **Transformation:** log(1 + x).
- **Justification:** strong right skew, with a tail of expensive sellers (g = 3.45). After log, g = −0.45, and the outliers go from 171 to 70. The relation with mileage also becomes almost linear (r = −0.68 on the original price, −0.86 on log). Interpretation: a linear relation on the log scale means that the price drops by about the same percentage for every extra mile.
- **Missing values:** 0.

### `vehicle_age_median`
- **Transformation:** log(1 + x). We use 1 + x because many sellers have a median age of 0 (new cars).
- **Justification:** on the recomputed ages, g = 2.26 before and 0.05 after log (on the recorded ages: 2.32 and 0.00; the outliers went from 62 to 0).
- **Recomputed for all sellers:** `vehicle_age_median` = 2020 − `year_median`, with 0 as minimum. The recorded age is replaced.
  - In theory the sum `year_median` + `vehicle_age_median` should always be 2020: if, for each car, age = 2020 − year, the same holds for the medians computed on the same cars. In the data it is 2020 for 12,047 sellers (87%); for the others it ranges from 2015 to 2024.
  - **Sum above 2020** (1,001 sellers: 842 between 2020.5 and 2021.5, 159 at 2022 or more). I compared each seller's mileage with the median mileage of the consistent sellers (sum = 2020) of the same age. The median error is 14,850 and 27,300 miles with the recorded age, but only 3,435 and 682 miles with the age computed from the year, so the recorded age is wrong here. Almost all of these sellers have new cars (99.0% and 100%). Having new cars is necessary, but not sufficient: 44.7% of the consistent sellers also have new cars. The exact cause cannot be determined from the seller-level data.
  - **Sum below 2020** (794 sellers, 89% without new cars). The test gives almost the same error with both ages (13,845 vs 14,465), so it does not say which one is correct. The age computed from the year is used anyway, so that the age has a single definition for all sellers. For 750 of them the change is only 0.5–1 year (sums 2019 and 2019.5).
  - 1 seller (row 3520) has no recorded age; with `year_median` = 2020 the age becomes 0.
  - Sellers with `year_median` above 2020 (2020.5 or 2021) would get a negative age; they get **0**.
  - In total 1,778 ages change. 18 sellers with a sum different from 2020 keep their age, because their recorded age was already 0 and the recomputed one is also 0 after setting the minimum (17 with `year_median` 2021, 1 with 2020.5).
  - Limitation: how the recorded age was computed (which reference year) is not described in the project guidelines.
- `year_median` is removed after the age is recomputed.

### `savings_amount_median`
- **Transformation:** sqrt, plus the new variable `has_savings` (1 if the savings are > 0, otherwise 0).
- **Justification:** 5,100 sellers (36.8%) have the value 0. These are not missing values:
  - 4,513 have at least half new cars; among the sellers with `pct_is_new` ≥ 0.5, 99.9% have savings of 0. Explanation: new cars are sold at list price, so without a saving compared to the market **(hypothesis)**;
  - 587 have less than half new cars. Their profile (mileage, price, compared with which group) is in the notebook `01a_price_condition`: **not checked here, to be copied from the output**.

  `has_savings` separates the information "has savings or not" from the size of the savings. On the sellers with savings > 0 I tested several transformations:

  | Transformation | g |
  |---|---|
  | original | 3.13 |
  | log | −2.55 |
  | cbrt | −0.52 |
  | sqrt | 0.24 |

  The log over-corrects: it pulls to the left the 288 sellers with savings below 50 $. Sqrt gives an almost symmetric distribution, and the zeros stay 0.
- **Missing values:** 0.

### `mileage_median`
- **Transformation:** none.
- **Justification:** moderate skew (g = 0.68) and 0 outliers. The log makes it worse (g = −0.91).
- **Missing values:** 1 seller, with only used cars and a median age of 17 years. Filled with the median mileage of the sellers with the same age (151,410 miles), not with the global median, which would be far too low for 17-year-old cars.

### `owner_count_median`
- **Transformation:** none.
- **Justification:** the log reduces g only from 1.30 to 0.94. It is a discrete variable with few values (1, 2, 3...), so a transformed value would be hard to interpret.
- **Missing values:** 39 sellers. The value 0 never appears in the dataset (the minimum is 1), so it is not used for filling. Filled with the value of comparable sellers:
  - **33 have `pct_is_new` ≥ 0.5** (30 with only new cars, plus 3 with 85–98% new cars). The sellers with ≥ 50% new cars who have the value have 1 in 4,388 cases, 2 in 71 and 1.5 in 26. Filled with **1**.
  - **6 sell only used cars** (`pct_is_new` = 0). Filled with **2**, the median of the sellers with only used cars. Two of them have median ages of 51 and 58 years (classic car dealers, **hypothesis**).

---

## 2. Inventory and activity

### `n_listings`
- **Transformation:** log(1 + x).
- **Justification:** the strongest skew among the activity variables (g = 5.25). The median is 70, but the maximum is 4,959. After log g = −0.13, while sqrt (0.95) is not enough. The minimum is 5, so the dataset was filtered to sellers with at least 5 listings **(hypothesis)**.
- **Missing values:** 0.

### `listing_span_days`
- **Transformation:** sqrt.
- **Justification:** g = 2.15. The log over-corrects (g = −1.22), sqrt gives 0.53.
- **Missing values:** 0.

### `daysonmarket_median`
- **Transformation:** log(1 + x).
- **Justification:** g = 8.75. 75% of the sellers are below 51 days, but the maximum is 1,987 days. Log gives 0.47; sqrt gives 2.86, which is not enough.
- **Missing values:** 0.

### `activity_rate` (new variable)
- **Definition:** `n_listing_days` / (`listing_span_days` + 1), the share of the activity period in which the seller posted listings.
  - Example: a seller who posts once a month for a year has a span of about 365 and 12 listing days, so activity_rate ≈ 0.03.
  - 1 is added because some sellers have a span of 0 (active for a single day).
  - The value is between 0 and 1. I checked that `n_listing_days` is never larger than span + 1.
- **Justification:** it replaces `n_listing_days`, which is redundant with `n_listings` (r = 0.84). No information is lost, because `n_listing_days` = `activity_rate` × (`listing_span_days` + 1).
- **Distribution:** median 0.121, Q1 0.066, Q3 0.188, maximum 1. Strong right skew (g = 2.03).
  - 20 sellers have a rate of 1, all with periods of at most 2 days: 14 have span 0 (one active day, one listing day, so 1/1) and 6 have span 1 (2 active days, 2 listing days, so 2/2). The rate of 1 comes from the very short period, not from a long daily activity.
  - On short periods the rate is unstable: one day more or less changes it a lot (with span 1 the rate can only be 0.5 or 1). Few sellers are affected: 24 (0.17%) have a span ≤ 7 days, 96 (0.69%) have a span ≤ 30 days. **Decided:** the formula is not corrected, because `listing_span_days` stays in the dataset next to `activity_rate`, so the short period is visible from the other variable.
- **Transformation:** sqrt. Log gives g = 1.28, sqrt gives 0.37. On values between 0 and 1, log(1 + x) changes little, as for `pct_isCab`.
- **Redundancy:** r = 0.48 with `n_listings` and with `n_listing_days`, r = −0.34 with `listing_span_days`. All are below 0.7, so it is not redundant. `n_listing_days`, which it replaces, had r = 0.84 with `n_listings`.
- **Missing values:** 0. Figure: `activity_rate_dist.pdf`.

### `pct_isCab`
- **Transformation:** sqrt.
- **Justification:** g = 2.04. Log gives 1.46, sqrt gives 0.22. The log helps little because, on values between 0 and 1, log(1 + x) ≈ x: it changes almost nothing.
- **Missing values:** 27 sellers, all with at least 94.7% new cars and all among the 39 without `owner_count_median`. The field is probably not recorded for new cars **(hypothesis)**. Filled with **0**, the median of comparable sellers (those with ≥ 90% new cars), not with the global median (0.118), which describes mostly used car sellers.

### `pct_is_new`
- **Transformation:** none.
- **Justification:** it does not have a tail, but two groups:
  - about 7,400 sellers at 0;
  - almost no sellers between 0 and 0.2;
  - a hump between 0.25 and 0.95.

  No transformation joins the two groups, because the zeros stay zero.
- **Missing values:** 0.

### `pct_salvage`, `pct_theft_title`
- **Transformation:** none.
- **Justification:** dominated by zeros (90.8% and 84.6%), so log and sqrt do not help. They are not turned into binary variables (has / does not have), because in the target analysis "at least one car" depended on the size of the seller. The means are equal between classes: 0.005 for theft, for both low and high.
- **Missing values:** the same 27 sellers as for `pct_isCab`. Filled with **0**: among comparable sellers (those with ≥ 90% new cars) the median is 0 for both, and the mean is 0.002 for salvage and 0.0 for theft.

---

## 3. Technical specifications

Missing values, common rule: 33 sellers (0.24%) have at least one missing value, and 2 have all of them missing. They are filled with **the median of the sellers with the same `dominant_body_type`**, because the medians of the technical variables clearly differ between body types:

| Variable | Lowest median | Highest median |
|---|---|---|
| `length_median` | 178.6 (hatchback) | 216.7 (van) |
| `height_median` | 56.0 (coupe) | 77.0 (van) |
| `fuel_tank_volume_median` | 14.5 (hatchback) | 25.0 (van) |
| `horsepower_median` | 169 (hatchback) | 342.8 (coupe) |
| `highway_fuel_economy_median` | 23.5 (van) | 33.0 (hatchback) |

Exception: `front_legroom_median` (41.2 – 42.0), which almost does not vary.

### `horsepower_median`
- **Transformation:** log(1 + x).
- **Justification:** g = 0.84, right tail (up to 630 hp). Log gives 0.13; sqrt gives 0.44.
- **Missing values:** 6.

### `fuel_tank_volume_median`
- **Transformation:** log(1 + x).
- **Justification:** g = 1.69. Log gives 0.85, so it halves the skewness; sqrt gives 1.22.
- **Missing values:** 7.

### `back_legroom_median`
- **Transformation:** none.
- **Justification:** the strong skew (g = −3.53) comes from 3 sellers with the value 0, pickup trucks and vans (vehicles without a rear seat, **hypothesis**). Without them, g = −0.58. The 3 are real values and are kept.
- **Missing values:** 19.

### `front_legroom_median`
- **Transformation:** none.
- **Justification:** without the 2 errors, g = 0.78. The variable almost does not vary: half of the sellers are between 41.3 and 42.2 inches (IQR 0.9). It stays in the dataset, but **is not used for clustering**, because it brings very little information.
- **Errors:** 2 SUV sellers have 54.35 and 67 inches, far above the usual 40–45, although their back legroom is normal. They are set to missing and filled with the median of SUV sellers.
- **Missing values:** 7 (+ the 2 errors).

### `height_median`
- **Transformation:** none.
- **Justification:** almost symmetric (g = 0.18).
- **Missing values:** 6.

### `length_median`
- **Transformation:** none.
- **Justification:** g = 2.11, but the log reduces it only to 1.78. The skewness does not come from a tail, but from a separate group of sellers above 220 inches: 459 sellers, of which 412 pickup, 34 van, 11 suv_crossover and 2 minivan. A transformation cannot remove a separate group.
- **Missing values:** 6.

### `width_median`
- **Transformation:** none.
- **Justification:** g = 1.02, but the log reduces it only to 0.83. The distribution has two peaks, around 73 and 80 inches, so it is the same case as `length_median`.
- **Missing values:** 6.

### `city_fuel_economy_median` / `highway_fuel_economy_median`
- **Kept:** only `highway_fuel_economy_median` (decision 1).
- **Transformation:** none.
- **Justification:** the skewness (g = 8.10 for city, 3.88 for highway) comes almost entirely from 10 sellers above 60 MPG. Without them, g = 0.73 and 0.30. So the special cases are treated, not transformed.
  - **8 electric car sellers**: MPGe is defined on the energy of one gallon of gasoline (33.7 kWh), so it is comparable with MPG in energy terms; the high values show a real difference in efficiency. (MPGe does not include the losses of producing the electricity and says nothing about costs.)
  - **2 gasoline sellers** have 72 and 71.5 MPG in the city and 67.5 and 72.5 MPG on the highway. They are the only sellers above 60 MPG without electric cars. They are marked as suspicious, but kept.
- **Missing values:** the same 16 sellers for city and highway.

---

## 4. Categorical variables

A category is **rare** if it has less than 1% of the sellers (fewer than about 138). No conclusions can be drawn on rare categories, so they are grouped into "other".

### `dominant_body_type`
- **Treatment:** suv_crossover (64.4%), sedan (22.0%), pickup_truck (10.3%), coupe (167 sellers, 1.2%). The rest (hatchback, van, convertible, minivan, wagon) become "other".
- **Missing values:** 0.

### `dominant_transmission`
- **Treatment:** a (93.7%), cvt (6.1%), other (m 0.1% + unknown, 6 sellers).
- **Justification:** although it is dominated by automatic, CVT carries information about the rating: CVT sellers are less often high (17.8% vs 27.2%) and more often low (29.3% vs 17.9%). Unknown goes into "other": this mixes missing and real values, but it concerns only 6 sellers.
- **Missing values:** 6 hidden ("unknown").

### `dominant_listing_color`
- **Treatment:** white, black, silver, gray, red, blue, unknown. Brown, green, gold and teal become "other". The variable is used only for pattern mining.
- **Hidden missing values:** 1,510 sellers (10.9%) have "unknown". They are not missing at random: these sellers have more new cars (median `pct_is_new` 0.51 vs 0), more listings (116.5 vs 66) and higher prices (27,645 vs 21,495). The colour is probably not recorded for new cars **(hypothesis)**. That is why "unknown" is kept as a separate category: it says something about the seller.

### `franchise_status`
- **Treatment:** none. It has 2 balanced categories (6,999 franchise, 6,844 independent).
- **Missing values:** 0.

### `seller_rating_class` (target)
- **Treatment:** none.
- **Note:** the classes are not balanced: medium 54.7%, high 26.6%, low 18.6%. For classification we will use a stratified split and the F1 score for each class.

---

## 5. Decisions taken

| # | Variable | Options | Decision |
|---|---|---|---|
| 1 | city / highway fuel economy (r = 0.94) | keep one / their mean | only highway. Main argument: r = 0.94, so practically the same information. Secondary argument: g 0.30 vs 0.73. The mean would also have been legitimate (EPA "combined" value = 1 / (0.55/city + 0.45/highway)) |
| 2 | `engine_displacement_median` (24.5% missing) | fill from fuel tank groups / remove | remove. 3,393 values (1 in 4) would be estimated. The test on the known values gives a mean error of 303 cm³ (about 12% of the median of 2,500), against 629 with the global median. The estimate depends on the fuel tank, so it brings no new information. Engine size is correlated with fuel tank (r = 0.83) and with horsepower (r = 0.71) |
| 3 | `dominant_fuel_type` (98.7% gasoline) | remove / gasoline vs other | remove. Only 185 sellers (1.3%) are not gasoline. They are more often high (41.1% vs 26.4%), but they are small sellers (median of 15 listings vs 72), so the link comes from the size, which `n_listings` already captures |
| 4 | `new_used_profile` (95.1% identical to `franchise_status`) | remove / keep for pattern mining | remove. It is built from `pct_is_new` by cutting it into 3 intervals (0, between 0 and 1, 1), so it loses the information "how many new cars": 5% and 95% both become "mixed" |
| 5 | new binary variables (`has_new`, `has_salvage`, `has_theft`) | yes / no | no; the only new binary variable is `has_savings` |
| 6 | `fuel_tank_volume_median` | log / none | log (g 1.69 → 0.85) |