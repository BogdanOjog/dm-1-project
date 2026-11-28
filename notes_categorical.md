## Member 1 – Categorical variables and target

Variables: `dominant_body_type`, `dominant_fuel_type`, `dominant_transmission`, `dominant_wheel_system`, `dominant_listing_color`, `franchise_status`, `new_used_profile`, `seller_rating_class`.
Notebook: `notebooks/01e_categorical_target.ipynb`
Figure: `categorical_bars.pdf`

---

### 1. Data semantics

The `dominant_*` variables are the most frequent value among the seller's cars (the mode), the categorical equivalent of the medians used for the numeric variables.

| Variable | Meaning | Type | Categories | Missing | Most frequent |
|---|---|---|---|---|---|
| `dominant_body_type` | most frequent body type | nominal | 9 | 0 | suv_crossover (64.4%) |
| `dominant_fuel_type` | most frequent fuel type | nominal | 7 | 0 | gasoline (98.7%) |
| `dominant_transmission` | most frequent transmission (a = automatic, cvt, m = manual) | nominal | 4 | 0 | a (93.7%) |
| `dominant_wheel_system` | most frequent drive type (fwd, rwd, awd, 4wd, 4x2) | nominal | 5 | 10,518 | fwd (53.6% of the sellers with a value) |
| `dominant_listing_color` | most frequent colour | nominal | 11 | 0 | white (37.3%) |
| `franchise_status` | official dealer of a manufacturer or independent | binary | 2 | 0 | franchise (50.6%) |
| `new_used_profile` | type of inventory: used_only, mixed, new_only | ordinal | 3 | 0 | used_only (53.3%) |
| `seller_rating_class` | seller rating (target) | ordinal | 3 | 0 | medium (54.7%) |

---

### 2. Frequencies

**Interpretation**

Two variables are dominated by a single category: `dominant_fuel_type` (gasoline 98.7%) and `dominant_transmission` (automatic 93.7%, cvt 6.1%, manual 0.1%). `dominant_body_type` is mostly covered by three categories: suv_crossover 64.4%, sedan about 22% and pickup_truck about 10%. `dominant_listing_color` has the most categories (11), with white 37.3% and black about 32%. The most balanced variable is `franchise_status` (6,999 franchise vs 6,844 independent).

Categories with less than 1% of the sellers (fewer than about 138 sellers), which carry too little information:

| Variable | Rare categories |
|---|---|
| `dominant_body_type` | hatchback, van, convertible, minivan, wagon |
| `dominant_fuel_type` | flex_fuel_vehicle, diesel, biodiesel, hybrid, electric, unknown |
| `dominant_transmission` | m, unknown |
| `dominant_wheel_system` | 4x2 |
| `dominant_listing_color` | brown, green, gold, teal |
| `new_used_profile` | new_only |

Some variables have hidden missing values as the category "unknown": `dominant_fuel_type` and `dominant_transmission` (6 sellers) below 1%, and `dominant_listing_color` with about 11% of the sellers.

**`new_used_profile` vs `pct_is_new`.** `new_used_profile` is built from `pct_is_new`: used_only is exactly `pct_is_new` = 0 (7,384 sellers), new_only is exactly 1 (31 sellers) and mixed is any value in between (6,428 sellers). It is redundant, but it contains less information than `pct_is_new`, because it says only whether the seller has new cars, not how many.

**Target.** The classes are not balanced: medium 7,577 (54.7%), high 3,687 (26.6%), low 2,579 (18.6%). A model that always predicts medium would already have 54.7% accuracy, so for classification we will need a stratified split and the F1 score for each class.

---

### 3. Missing values

`dominant_wheel_system` is missing for 10,518 sellers (76%). Sellers with and without the value have almost the same profile (median `pct_is_new` 0 vs 0, listings 70 vs 71, price 22,250 vs 22,880, franchise 50% vs 52%), so the values seem to be missing at random. With 76% missing, the variable cannot be filled reliably and is proposed for removal.

`dominant_listing_color` is "unknown" for about 11% of the sellers. These sellers have a different profile from the others (median `pct_is_new` 0.51 vs 0, listings 116.5 vs 66, price 27,645 vs 21,495), so the colour is probably not recorded for new cars. "unknown" is kept as a separate category, because it carries information about the seller.

---

### 4. Proposals for the decision meeting

| Variable | Proposal |
|---|---|
| `dominant_body_type` | keep suv_crossover, sedan, pickup_truck and coupe (above 1%); the rest → other |
| `dominant_fuel_type` | gasoline vs other, or remove it: it is almost constant and does not bring new information |
| `dominant_transmission` | keep a, cvt, other (m + unknown); sellers with CVT are less often high (18% vs 27%) and more often low (29% vs 18%) than sellers with automatic transmission, so the variable carries some information about the rating |
| `dominant_wheel_system` | remove (76% missing) |
| `dominant_listing_color` | white, black, silver, gray, red, blue, other, unknown; only for pattern mining |
| `franchise_status` | keep as it is |
| `new_used_profile` | keep for pattern mining, with new_only merged into mixed (0.2%); not used for clustering, because `pct_is_new` gives more information |
| `seller_rating_class` | keep as it is; imbalanced classes → stratified split and F1 per class |

For fuel, "unknown" concerns a single seller: if the variable is kept, it is replaced with gasoline, which is the case for 98.7% of the sellers. For transmission, putting "unknown" into "other" mixes missing values with real values, but it concerns only 6 sellers.