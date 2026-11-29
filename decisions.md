# Decisions log

## Member 1 – Price & condition (week 1)

Variables: `price_median`, `savings_amount_median`, `mileage_median`, `year_median`, `vehicle_age_median`, `owner_count_median`.
Notebook: `notebooks/01a_price_condition.ipynb`

---

### 1. Data semantics

All variables are medians over each seller's listings, so half values (e.g. 2010.5) are expected.

| Variable | Meaning | Type | Unit | Range | Missing |
|---|---|---|---|---|---|
| `price_median` | median asking price of the seller's cars | continuous, ratio | USD (presuambly) | 1,699 – 236,438 | 0 |
| `savings_amount_median` | median amount by which the seller's cars are priced below market value (presuambly) | continuous, ratio | USD | 0 – 9,333 | 0 |
| `mileage_median` | median mileage of the seller's cars | continuous, ratio | miles | 0 – 238,541 | 1 |
| `year_median` | median model year of the seller's cars | discrete, interval | year | 1960 – 2021 | 0 |
| `vehicle_age_median` | median age of the seller's cars (≈ 2020 − model year) | discrete, ratio | years | 0 – 60 | 1 |
| `owner_count_median` | median number of previous owners (used cars only) | discrete, ratio | owners | 1 – 6 | 39 |

---

### 2. Descriptive statistics (n = 13,843 sellers)

All variables are skewed (|g| between 0.68 and 3.45), so they are described with median and IQR. Even for `mileage_median`, the least skewed one, mean − 1 std = 51,463 − 51,845 = −382 miles, an impossible value.

| Variable | Median | Q1 | Q3 | IQR | g |
|---|---|---|---|---|---|
| `price_median` | 22,385 | 12,495 | 29,888 | 17,393 | 3.45 |
| `savings_amount_median` | 358 | 0 | 734 | 734 | 2.40 |
| `mileage_median` | 33,596.5 | 25 | 96,915.75 | 96,890.75 | 0.68 |
| `year_median` | 2017 | 2013 | 2020 | 7 | −2.25 |
| `vehicle_age_median` | 3 | 0 | 7 | 7 | 2.32 |
| `owner_count_median` | 1 | 1 | 2 | 1 | 1.30 |

**Interpretation**

`price_median` has a large range, from 1,699 to 236,438. Most probably it is in dollars. The mean is close to the median, with a difference of about 700, which shows that the central part of the distribution is almost symmetric, and 75% of the sellers have values up to 29,888. Still, there is a quite large standard deviation, of 14,365, which means that there are big differences between sellers, amplified by the extreme values of the luxury car sellers, which form a long tail to the right (the maximum is almost 15 standard deviations from the mean). The shape of the central part could indicate two groups of sellers, new car sellers and used car sellers, which has to be checked with the histogram.

For `savings_amount_median` there are values between 0 and 9,333, and at least 25% of the sellers have the value 0. I assume that this variable means the amount saved compared to the market price, and for the ones with value 0, I would assume that they are the sellers who sell their cars at the market price or above it, because there are no negative values. The median is 358 and the mean is 446, so the mean is above the median, which shows that the distribution is right-skewed, with a tail towards the large values. It should be checked whether the 0 values are linked to the new car sellers.

`mileage_median` shows the median mileage of a seller's cars, and the values go from 0 to 238,541 miles. In the first quartile we have values up to 25 miles, which tells us that at least 25% of the sellers sell mostly practically new cars. The median is 33,596, quite far from the mean, which is 51,463, with a difference of about 18,000. 75% of the sellers have a median mileage below 100,000 miles. Here too, the mean is above the median, so there is a right skew, this time a strong one. Besides this, there is one missing value for this variable. Here too it is possible to have two groups of sellers, new car sellers and used car sellers, which has to be checked with the histogram.

`year_median` shows the median model year of a seller's cars. It goes from 1960 to 2021. The median is in 2017, and the mean is 2016 (2015.9). Because of the extreme values, going down to 1960, which pull the mean down, the distribution is left-skewed.

`vehicle_age_median` looks at first sight like the same variable as the previous one, only inverted. The values go from 0, which would mean sellers of new cars, up to 60. 50% of the sellers have values up to 3, and 75% of the sellers have values up to 7 years. It has a right-skewed distribution (the mean of 4.1 is above the median of 3). To check whether the two variables say the same thing, I computed `year_median` + `vehicle_age_median`. For 12,047 out of 13,842 sellers (87%) the sum is exactly 2020, which indicates that the age was computed relative to the collection year. The sellers whose sum is different are active over a longer period (the median activity period is 451.5 days, compared to 348 for the others), so a possible explanation is that their listings fall in different years. The sums of 2022 or more (159 sellers, 1.15%) appear only for sellers with a mixed inventory (`pct_is_new` between 0.09 and 0.87) and with many listings (median 149), so most probably the two medians were computed on different subsets of cars. Only one of these variables will be kept.

`owner_count_median` takes values between 1 and 6 and has 39 missing values (0.28%). The minimum is 1, which would contradict the other variables like `mileage_median`, which starts from 0: at least 25% of the sellers sell practically new cars, which should have 0 owners. At least 50% of the sellers have a median equal to 1, meaning that at least half of their used cars have a single owner. The mean (1.43) is above the median (1), so it has a right skew, with the values very concentrated on 1. I checked the 39 sellers with this variable missing and found that at least 75% of them have only new cars, and for at least 75% of them the median age is 0 and the median mileage is 5 miles. This indicates that for new cars the number of owners is probably not recorded, and each seller's median was computed only on the used cars. That is why the minimum is 1, and the sellers who have only new cars have no value at all. This is where the missing values come from. The consequence is that `owner_count_median` describes only the used part of the inventory. When filling in the missing values, the most logical would be the value 0 for the sellers with only new cars, and the median for the few exceptions that have used cars (up to 58 years old).

Missing values: for the missing values of mileage and age, which have one each, I checked and it is not the same seller, there are 2. Also, the one with the missing age is also one of the 39 that do not have `owner_count_median` filled in. Still, this is a negligible impact, 2 out of 13,843. That is why it needs a decision whether they are removed completely or we try to recover them. For example, the age can be recovered like this: 2020 − `year_median`, because 87% of the sellers follow this relation, while the mileage can only be filled in (e.g. with the median) or the seller removed.

---

### 3. Distribution plots

| Figure | Settings | Outside the histogram axis |
|---|---|---|
| `price_median_dist.pdf` | k = 100, x-axis cut at 80,000 | 65 sellers (0.5%) |
| `savings_amount_median_dist.pdf` | k = 50, x-axis cut at 3,000 | 34 |
| `mileage_median_dist.pdf` | k = 25, x-axis cut at 200,000 | 19 |
| `year_median_dist.pdf` | 1-year bins (k = 62), x-axis from 2000 | 48 |
| `vehicle_age_median_dist.pdf` | 1-year bins (k = 62), x-axis up to 21 | 45 |
| `owner_count_median_dist.pdf` | one bin per value (k = 11) | – |

Proposed for the report: `price_median_dist.pdf`, `savings_transformations.pdf`, `mileage_median_dist.pdf`.

**Interpretation**

For the `price_median` plot, I chose k = 100 and a limit of the values at 80,000, because most of the values visible on the histogram stop at around 60,000. The 65 sellers above 80,000 represent only 0.5% of the total, and to see the outliers we have the box plot, where we can clearly see how frequent the outliers are and how far their values go. Besides this, I chose k = 100 because this way the two peaks assumed earlier are visible quite well: a concentration of sellers around 28,000 and one around 8,000–9,000. These could correspond to new car sellers and used car sellers respectively, a hypothesis that still has to be checked.

For `savings_amount_median` I set k = 50, with a limit at 3,000 on the histogram, because beyond that there are only outliers, which can be seen better in the box plot. The plot clearly shows that a large part of the data is at the beginning of the range, with a hump around 600 $, and the box plot shows that we have a strongly right-skewed distribution.

For `mileage_median`, likewise, we see a dominant number of sellers at the beginning of the histogram, for which I chose k = 25, so that the difference can be seen as well as possible. I also tried k = 50, but because of the values at the beginning of the plot, the others were barely visible. As seen in the data too, at least 25% of the sellers have a median mileage of at most 25 miles, selling mostly new cars, but there are two more concentrations, around 30,000 and around 100,000 miles. One assumption would be that there are three categories of sellers. The box plot also shows that we have a right-skewed distribution, but there are no outliers.

Being the same data represented differently, `year_median` and `vehicle_age_median` are practically the same plot, mirrored. For both I chose k = 62. Both have a large concentration of values at one end: `year_median` at the right end, being the recent years, and `vehicle_age_median` at the left end, most sellers having cars with a low age. Given that the data is mostly concentrated in the last 20 years, I set a limit both for `year_median` and for `vehicle_age_median`, and the outliers can be seen on the box plot. The skewness is also mirrored: `year_median` is left-skewed, and `vehicle_age_median` is right-skewed. The mirror can also be seen in the box plot: for `vehicle_age_median`, Q1 coincides with the minimum (0), which is why the left whisker is missing, and for `year_median`, Q3 (2020) is very close to the maximum (2021), which is why the right whisker is very short.

For `owner_count_median` I chose k = 11, so that each bar corresponds to a single value. The plot shows that the values start from 1, which would mean that even a new car has at least one owner. From what I investigated, I found that the sellers who sell only new cars do not have this field filled in. The box plot shows that the median coincides with the left end of the plot, which tells us that at least 50% of the sellers have a median number of owners equal to 1, which is also visible in the data analysis. Also, here we have a right-skewed distribution.

---

### 4. Outliers, missing values and transformations

**Skewness and outliers (IQR rule) before / after log(1 + x)**

| Variable | g before | g after log | Outliers before | Outliers after log |
|---|---|---|---|---|
| `price_median` | 3.45 | −0.45 | 171 | 70 |
| `savings_amount_median` | 2.40 | −0.40 | 218 | 0 |
| `mileage_median` | 0.68 | −0.91 | 0 | 0 |
| `year_median` | −2.25 | −2.29 | 65 | 67 |
| `vehicle_age_median` | 2.32 | 0.00 | 62 | 0 |
| `owner_count_median` | 1.30 | 0.94 | 51 | 6 |

**`savings_amount_median`, only sellers with savings > 0**

| Transformation | g | Outliers low | Outliers high |
|---|---|---|---|
| original | 3.13 | 0 | 320 |
| log(1 + x) | −2.55 | 551 | 34 |
| sqrt(x) | 0.24 | 185 | 158 |
| cbrt(x) | −0.52 | 330 | 100 |

**Interpretation**

From the checks I made, I did not find errors or suspicious values in the data, so I kept all the outliers. I identified the outliers with the IQR rule, and to see whether they are errors, I checked for example whether the sellers with very old cars have a plausible mileage and whether the sellers with very high prices have few listings.

For the missing values in my variables I propose three rules. For `vehicle_age_median`, the only missing value can be recovered as 2020 − `year_median`, because this relation holds for 87% of the sellers. For `mileage_median`, we fill the only missing value with the median. For `owner_count_median` we put 0 for the sellers who sell only new cars and the median for the others.

To reduce the skewness and the effect of the outliers I tried the log(1 + x) transformation. For `price_median`, |g| decreased from 3.45 to 0.45, and for `vehicle_age_median` from 2.32 to 0, so the distribution became practically symmetric. For `owner_count_median` the skewness decreased only a little, from 1.30 to 0.94. For `mileage_median` and `year_median` the skewness increased, from 0.68 to 0.91 and from 2.25 to 2.29, so there the transformation does not help.

On `savings_amount_median` I did not apply log, because 36.8% of the sellers have the value 0, and after the transformation the histogram splits in two: a very tall bar at 0 and a hump around 6.5. That is why I propose a new variable, `has_savings`, which is 1 for the sellers with savings greater than 0 and 0 for the rest. This way we separate the information "has savings or not" from how large the savings are, and we can analyse separately the sellers who actually have savings. For them I tried several transformations: g is 3.13 on the original data, −2.55 after log, −0.52 after the cube root and 0.24 after the square root. The logarithm over-corrects and pulls to the left the 288 sellers with savings below 50 $, so I chose the square root, with which the distribution is almost symmetric.

The transformations also reduced the number of outliers. For `price_median` they decreased from 171 to 70, for `vehicle_age_median` from 62 to 0, and for `owner_count_median` from 51 to 6. For `savings_amount_median`, on the sellers with savings, the number of outliers stays almost the same after the square root (343 compared to 320), but now they are split on both sides (185 low, 158 high), which corresponds to an almost symmetric distribution. For `mileage_median` they stayed at 0, and for `year_median` they increased from 65 to 67.

Based on these results, I propose that we drop `year_median`, because it is redundant: for 87% of the sellers its sum with `vehicle_age_median` is exactly 2020. We keep `vehicle_age_median`, which after log has no more outliers and is symmetric, so it is easier to use further on. For `price_median` and `vehicle_age_median` I would use the log form, and for `savings_amount_median` the `has_savings` variable together with the square root. I would leave `mileage_median` untransformed, because the logarithm increases its skewness. I would also leave `owner_count_median` as it is: even though the outliers decrease, it is a discrete variable with few values, and the transformation would be hard to interpret.

---

### 5. Proposals for the decision meeting

- Outliers are real values → **kept**. Capping (e.g. at the 99th percentile or at the IQR bounds) to be decided at clustering.
- Missing values:
  - `vehicle_age_median` (1): recover as 2020 − `year_median`;
  - `mileage_median` (1): the seller has only used cars (pct_is_new = 0, median age 17), so it is filled with the median mileage of sellers with the same age:151410 ;
  - `owner_count_median` (39): 0 for sellers with only new cars, median for the others.
- The 159 sellers with `year_median + vehicle_age_median ≥ 2022`: recompute age as 2020 − `year_median`. **Updated in the data preparation:** the age is recomputed for all sellers (see `treatment_per_variable.md`).
- **Drop** `year_median` (redundant with `vehicle_age_median`).
- **log(1 + x)**: `price_median`, `vehicle_age_median`.
- `savings_amount_median`: new variable `has_savings` (0/1) + **sqrt** for sellers with savings > 0.
- No transformation: `mileage_median`, `owner_count_median`.

## Member 1 – Correlation analysis (week 2)

Notebook: `notebooks/01d_correlations.ipynb`
Figures: `correlation_heatmap.pdf`, `correlation_scatter_strong.pdf`

---

### 1. Method

I used the Pearson correlation on all 24 numeric variables of the dataset. For the variables I transformed in week 1 I used the transformed version (log price, log age, sqrt savings). Pearson measures only linear relations, and on the original variables the long tails made it underestimate them: between mileage and price r goes from −0.68 on the original price to −0.86 on the log price, and between owner count and price from −0.51 to −0.71. The variables of the other members are still in their original form until the decision meeting.

I tested three thresholds: |r| ≥ 0.9 gives 1 pair, |r| ≥ 0.8 gives 10 pairs and |r| ≥ 0.7 gives 21 pairs. I used 0.7 to choose the pairs to examine, and I propose for elimination only the pairs with |r| ≥ 0.8 where the two variables also measure the same thing. A strong correlation alone is not enough: two variables can be correlated because they depend on a common factor, while still meaning different things.

---

### 2. Strong pairs (|r| ≥ 0.8)

| Pair | r | Same meaning? | Proposal |
|---|---|---|---|
| `highway_fuel_economy_median` – `city_fuel_economy_median` | 0.94 | yes, both measure fuel efficiency | drop one or replace both with their mean (check missing values with Member 2) |
| `log_vehicle_age_median` – `mileage_median` | 0.89 | no: age vs distance driven, older cars have more miles | keep both |
| `log_vehicle_age_median` – `year_median` | −0.89 | yes: age ≈ 2020 − year | drop `year_median` |
| `pct_is_new` – `log_vehicle_age_median` | −0.88 | no (see findings) | keep both, choose one for clustering |
| `mileage_median` – `log_price_median` | −0.86 | no: both depend on how new the cars are | keep both |
| `length_median` – `fuel_tank_volume_median` | 0.84 | partly: both depend on the size of the car | to decide with Member 2 |
| `n_listing_days` – `n_listings` | 0.84 | partly: cars vs days, both measure activity | check the definitions with Member 3 |
| `pct_is_new` – `sqrt_savings_amount_median` | −0.83 | no (see findings) | keep both |
| `fuel_tank_volume_median` – `engine_displacement_median` | 0.83 | partly: both depend on the size and design of the car | to decide with Member 2 |
| `year_median` – `mileage_median` | −0.83 | – | removed together with `year_median` |

---

### 3. Main findings

**Block "new vs used".** `pct_is_new`, `log_vehicle_age_median`, `mileage_median`, `sqrt_savings_amount_median`, `log_price_median` and `owner_count_median` are all strongly correlated with each other. They describe the same dimension: how new the seller's inventory is. If we keep all of them for clustering, this dimension will weigh too much in the distances, and K-Means will probably just split the sellers into new car and used car sellers.

**`pct_is_new` vs `log_vehicle_age_median` (−0.88).** `pct_is_new` is the share of new cars in the seller's inventory (0.6 = 60% new cars). The two variables are not the same: a seller with 6 new cars and 4 cars of 10 years has a median age of 0, like a seller with only new cars, but `pct_is_new` is 0.6 for the first and 1.0 for the second. The median age does not see the used part of a mixed inventory.

**`pct_is_new` vs savings (−0.83).** All sellers with `pct_is_new` ≥ 0.5 have savings equal to 0. New cars are sold at their list price, so they have no saving compared to the market, and when they are more than half of the inventory the median saving becomes 0. This explains most of the 36.8% zeros found in week 1. Between 0 and 0.5 the savings decrease as the share of new cars grows, so the relation is not linear, even if r = −0.83. I deepend the analysis and found that 4,513 of the 5,100 zeros (88.5%) come from sellers with at least half new cars. The remaining 587 are used car sellers with more listings (median 57 vs 36), lower mileage (38,436 vs 77,272 miles) and higher prices (about 22,500 vs 15,800 USD) than the used car sellers with savings: they probably sell newer used cars at market price, which would explain their zero savings.

**`mileage_median` vs `log_price_median` (−0.86).** The relation is almost linear on the log scale, which means that the price drops by about the same percentage for every extra mile driven. There is a vertical band at mileage ≈ 0 (new car sellers) with a very wide range of prices.

**`length_median` vs `fuel_tank_volume_median` (0.84).** The relation is linear, but there are horizontal lines (e.g. around 26), probably because the values are medians and many sellers are dominated by the same popular model. For longer cars the points are more spread, so the redundancy is strong but not perfect.

**`year_median` vs `log_vehicle_age_median`.** r is −0.89 instead of −0.99 on the original data, because applying the log to only one of the two variables bends a linear relation. The redundancy is the same.

**Size and engine variables.** `length_median`, `width_median`, `height_median`, `fuel_tank_volume_median`, `engine_displacement_median` and `horsepower_median` are correlated with each other, because bigger cars usually have bigger engines and tanks. They could be combined into fewer variables, but size and engine power are different concepts, and the variables have different units, so they have to be standardized (z-score) first. PCA could be used to combine them.

**Other scatter plots.** In the plots with `log_vehicle_age_median` the points form lines at fixed values. They correspond to whole ages: 0, 1, 2 and 3 years become 0, 0.69, 1.10 and 1.39 after the log. The age takes only whole or half values, so after the log it keeps the same fixed levels, and they get closer to each other for older cars. An interesting pattern is the one between `pct_is_new` and `log_vehicle_age_median`: a high share of new cars appears only for sellers with a median age of 0 to 3 years, while sellers with older cars have almost no new cars. There are also a few sellers with a median age of 0 and no new cars, probably sellers of used cars from the current year. For `engine_displacement_median` the points form vertical lines around values like 2,000, 2,500, 3,000 and 3,500 cm³. I assume that these are the most common engine sizes, and that manufacturers avoid less standard values like 2,220 or 2,750 cm³.



---

### 4. Proposals for the decision meeting

- Drop `year_median` (confirmed by the correlation analysis).
- City / highway fuel economy: drop one or replace them with their mean (with Member 2).
- Size and engine variables: keep them for now; consider a combined variable or PCA after standardization (with Member 2).
- `n_listings` / `n_listing_days`: check what each one measures before deciding (with Member 3).
- `pct_is_new` and `log_vehicle_age_median`: keep both in the dataset, use only one of them for clustering.
- Clustering: use only 1–2 variables from the "new vs used" block, so that it does not dominate the distances.