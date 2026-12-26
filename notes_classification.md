## Classification

Notebook: `notebooks/04_classification.ipynb`
Functions: `src/split.py`
Figures: `dt_depth_curve.pdf`, `dt_first_levels.pdf`, `knn_tuning.pdf`, `clf_confusion_matrices.pdf`, `clf_roc_curves.pdf`

Target: `seller_rating_class` (low, medium, high).

---

### 1. Setup

The 13,843 sellers are split into **70% train (9,690)** and **30% test (4,153)**, stratified, so the classes have the same shares in both parts (`random_state=42`).

| | low | medium | high |
|---|---|---|---|
| train | 1,805 | 5,304 | 2,581 |
| test | 774 | 2,273 | 1,106 |
| share | 18.6% | 54.7% | 26.6% |

All the choices (variables and parameters) are made on the train part, with **5-fold stratified cross-validation**. The test part is used once, at the end. The standardization (KNN) and the limits of the intervals (Naive Bayes) are computed again inside each fold, on the training folds only.

**Measures**
- **Accuracy:** share of correct predictions. With 54.7% medium sellers it is misleading alone.
- **Macro F1:** the mean of the F1 of the three classes, each with the same weight.
- **AUC:** the area under the ROC curve, mean of the three "one class vs rest" curves. It shows how well the model orders the sellers, and it does not depend on the threshold (0.5 = random, 1 = perfect).

**Baselines**

| | Accuracy | Macro F1 |
|---|---|---|
| always medium | 0.547 | 0.236 |
| random guess with the shares of the classes | 0.405 | 0.333 |

A useful model must reach the first one in accuracy and the second one in macro F1.

---

### 2. Choice of the variables

**Decision Tree:** all 21 numeric variables (one form per variable) and the 4 categorical ones, in 0/1 columns. Redundant variables are not a problem for a tree: one of them is chosen at the split and the other is not used.

**KNN and Naive Bayes:** a reduced list. In KNN a repeated information counts several times in the distance, and Naive Bayes assumes that the variables are independent inside each class.

Two rules for the reduced list: no pair with |r| ≥ 0.7, and from each group of correlated variables the one most related to the rating. The relation with the rating is measured with the ratio between the medians of the high and low sellers (1 = no difference), on train:

| Variable | low | medium | high | high / low |
|---|---|---|---|---|
| `n_listings` | 111 | 89 | 34 | 0.31 |
| `savings_amount_median` | 168 | 327.25 | 470.5 | 2.80 |
| `vehicle_age_median` | 2 | 2 | 4 | 2.00 |
| `mileage_median` | 28,101.5 | 30,496.75 | 49,028 | 1.74 |
| `price_median` | 22,250 | 23,916.75 | 18,998 | 0.85 |
| `owner_count_median` | 1 | 1 | 1 | 1.00 |

Sellers with at least one new car: 53.1% of low, 50.2% of medium, 35.7% of high.

- **New vs used and seller size:** listings and savings are kept. Age is removed (r = −0.75 with listings), and so are `pct_is_new` (r = 0.71 with listings, −0.83 with savings) and owner count (r = 0.78 with mileage, −0.71 with price). Mileage and price cannot be used together (r = −0.86), so both versions of the list were tested.
- **Size of the car:** only the fuel tank is kept (r = 0.82 with length, 0.76 with horsepower). Height and width also describe the size.
- **`pct_salvage`, `pct_theft_title`:** removed, 90.8% and 84.6% zeros.

Comparison in cross-validation:

| Model | Variables | Accuracy | Macro F1 | Std F1 |
|---|---|---|---|---|
| KNN, k = 15 | all (21) | 0.541 | 0.376 | 0.010 |
| KNN, k = 15 | reduced, mileage (11) | 0.542 | 0.380 | 0.012 |
| KNN, k = 15 | reduced, price (11) | 0.542 | 0.382 | 0.010 |
| KNN, k = 99 | all (21) | 0.552 | 0.278 | 0.008 |
| KNN, k = 99 | reduced, mileage (11) | 0.555 | 0.295 | 0.004 |
| KNN, k = 99 | reduced, price (11) | 0.556 | 0.301 | 0.007 |
| Naive Bayes (Gaussian) | all (21) | 0.535 | 0.326 | 0.006 |
| Naive Bayes (Gaussian) | reduced, mileage (11) | 0.538 | 0.308 | 0.008 |
| Naive Bayes (Gaussian) | reduced, price (11) | 0.534 | 0.383 | 0.010 |

**Interpretation**

The choice matters for Naive Bayes: with price the macro F1 is 0.383, against 0.308 with mileage and 0.326 with all the variables. For KNN with k = 15 the differences are smaller than the standard deviation, so the reduced list gives the same result with half of the variables. The ratio of the medians suggested mileage, but cross-validation shows that price is better.

**Chosen list (11 variables):** `log_n_listings`, `sqrt_savings_amount_median`, `log_price_median`, `log_fuel_tank_volume_median`, `highway_fuel_economy_median`, `back_legroom_median`, `front_legroom_median`, `sqrt_pct_isCab`, `sqrt_listing_span_days`, `log_daysonmarket_median`, `sqrt_activity_rate`. The highest correlation in the list is |r| = 0.68 (fuel tank and highway fuel economy).

---

### 3. Rule for choosing the parameters

The same rule for all the algorithms: **among the configurations with an accuracy of at least 0.547 (always medium), the one with the highest macro F1.** For equal results, the simpler model. AUC is reported next to them.

---

### 4. Decision Tree

**Depth alone** (from 1 to 20 tested, `dt_depth_curve.pdf`):

| Depth | Train F1 | Validation F1 | Validation accuracy |
|---|---|---|---|
| 2 | 0.346 | 0.344 | 0.557 |
| 4 | 0.375 | 0.350 | 0.553 |
| 6 | 0.443 | 0.385 | 0.547 |
| 8 | 0.520 | 0.390 | 0.538 |
| 12 | 0.734 | 0.402 | 0.500 |
| 20 | 0.974 | 0.396 | 0.462 |

After depth 6 the train F1 grows up to 0.974, while the validation F1 stays between 0.38 and 0.40 and the accuracy drops: the tree is overfitting.

**First search, 252 configurations:** criterion (gini, entropy), depth (4, 5, 6, 7, 8, 10, 12), minimum sellers in a leaf (1, 10, 20, 50, 100, 200), minimum sellers for a split (2, 50, 100).
- The criterion has almost no effect (mean validation F1 0.379 with gini, 0.374 with entropy), and neither does the minimum for a split (0.376–0.377).
- The depth has the largest effect: from 4 to 12 the mean F1 grows from 0.345 to 0.391, but the accuracy drops from 0.554 to 0.532.

**Second search, 72 configurations, with AUC:** gini, depth (4, 5, 6, 8, 10, 12), minimum sellers in a leaf (10, 20, 50, 100, 150, 200), classes with the same weight or balanced.

| Classes | Depth | Leaf | AUC | Macro F1 | Accuracy |
|---|---|---|---|---|---|
| **not balanced** | **8** | **150** | **0.632** | **0.390** | **0.551** |
| not balanced | 6 | 100 | 0.634 | 0.383 | 0.552 |
| not balanced | 8 | 200 | 0.634 | 0.369 | 0.556 |
| balanced | 6 | 100 | 0.636 | 0.417 | 0.425 |

The best trees have large leaves (100–200 sellers): they learn only general rules. A tree with depth 10 and leaves of at least 20 sellers has an AUC of 0.616.

**Chosen: gini, depth 8, at least 150 sellers in a leaf.** Depths 10 and 12 give the same scores, so the simplest one is kept.

**Tested without improvement: new variables.** The number of days with listings, the listings per active day and the mileage per year do not help (AUC 0.613 with them, 0.616 without them, on the tree with depth 10).

**Balanced classes.** With `class_weight="balanced"` a mistake on a rare class costs more. In cross-validation on train:

| | Chosen tree | Balanced tree (depth 6, leaf 100) |
|---|---|---|
| low found (recall) | 104 of 1,805 (6%) | 839 of 1,805 (46%) |
| medium found | 4,354 of 5,304 (82%) | 1,750 of 5,304 (33%) |
| high found | 885 of 2,581 (34%) | 1,525 of 2,581 (59%) |
| precision of low | 38.5% | 26.9% |
| precision of high | 45.2% | 39.9% |
| accuracy | 0.551 | 0.425 |
| macro F1 | 0.391 | 0.417 |

(Computed on the predictions of the five folds together, so the macro F1 of the chosen tree is 0.391 and not 0.390, the mean of the five folds.)

The balanced tree finds many more low and high sellers, but with many false alarms, and it spreads the medium sellers almost equally over the three classes. The AUC is the same (0.632 and 0.636), so the balancing does not separate the classes better: it only changes how often each class is predicted. It is kept as an experiment, not as the main model.

---

### 5. KNN

36 configurations: k (5, 15, 25, 35, 51, 75, 99, 151, 201), Euclidean or Manhattan distance, neighbours with the same weight or weighted by the distance (`knn_tuning.pdf`).

Effect of k (Euclidean, same weight):

| k | AUC | Macro F1 | Accuracy |
|---|---|---|---|
| 5 | 0.584 | 0.401 | 0.489 |
| 15 | 0.608 | 0.382 | 0.542 |
| 25 | 0.621 | 0.358 | 0.551 |
| 51 | 0.632 | 0.324 | 0.556 |
| 99 | 0.641 | 0.301 | 0.556 |
| 201 | 0.643 | 0.270 | 0.554 |

**Interpretation**

A larger k orders the sellers better (higher AUC), but the vote is won almost always by medium, the largest class, and the macro F1 goes below the random guess (0.333). A small k is too sensitive to noise. The rule k ≈ √N (98 for 9,690 sellers) gives a good accuracy but a macro F1 of only 0.301, so it does not suit imbalanced classes. The weights of the neighbours have little effect.

**Chosen: k = 15, Manhattan distance, same weight** (AUC 0.615, macro F1 0.390, accuracy 0.550). The same k with the Euclidean distance is weaker on all three measures and does not reach the accuracy of 0.547.

---

### 6. Naive Bayes

Two versions: **Gaussian** (a normal distribution for each variable in each class) and **Categorical** (each variable is cut into intervals with about the same number of sellers, and the sellers are counted; Laplace correction with alpha = 1).

| Type | Variables | Intervals | AUC | Macro F1 | Accuracy |
|---|---|---|---|---|---|
| Gaussian | all (21) | – | 0.594 | 0.326 | 0.535 |
| Gaussian | reduced | – | 0.621 | 0.383 | 0.534 |
| **Categorical** | **reduced** | **3** | **0.620** | **0.408** | **0.523** |
| Categorical | reduced | 4 | 0.619 | 0.403 | 0.519 |
| Categorical | reduced | 5 | 0.622 | 0.413 | 0.514 |
| Categorical | reduced | 8 | 0.623 | 0.419 | 0.514 |
| Categorical | reduced | 10 | 0.622 | 0.416 | 0.507 |
| Categorical | reduced + 4 categorical | 3 | 0.617 | 0.413 | 0.501 |

(The version with the categorical variables was also tested with 4, 5, 8 and 10 intervals: AUC 0.616–0.620, accuracy 0.490–0.501.)

**Interpretation**

No version reaches an accuracy of 0.547, so the rule of section 3 cannot be applied and a compromise is chosen. **Chosen: Categorical, 3 intervals.** Compared with the Gaussian version, the macro F1 gains 0.025 and the accuracy loses 0.011. With 8 intervals the macro F1 gains another 0.011, but the accuracy loses another 0.009, so the simpler version is kept. The categorical variables do not help: the AUC is the same and the accuracy is about 0.02 lower.

---

### 7. Results on the test part

| Model | Accuracy (± 0.015) | Macro F1 | AUC | AUC low / medium / high |
|---|---|---|---|---|
| **Decision Tree** | **0.557** | 0.380 | **0.635** | **0.60 / 0.61 / 0.70** |
| KNN | 0.540 | 0.378 | 0.607 | 0.57 / 0.59 / 0.67 |
| Naive Bayes | 0.510 | **0.395** | 0.609 | 0.59 / 0.59 / 0.65 |

| Model | Class | Precision | Recall | F1 |
|---|---|---|---|---|
| Decision Tree | low | 0.412 | 0.043 | 0.077 |
| | medium | 0.579 | 0.854 | 0.690 |
| | high | 0.470 | 0.307 | 0.372 |
| KNN | low | 0.299 | 0.065 | 0.106 |
| | medium | 0.580 | 0.822 | 0.680 |
| | high | 0.425 | 0.294 | 0.348 |
| Naive Bayes | low | 0.319 | 0.085 | 0.135 |
| | medium | 0.593 | 0.680 | 0.634 |
| | high | 0.379 | 0.460 | 0.416 |

**Interpretation**

- **No sign of overfitting.** The test results are close to cross-validation: the accuracy differs by at most 0.013, and the macro F1 is lower by 0.010–0.013.
- **High is the class recognized best** (AUC 0.65–0.70). **Low is almost not recognized:** of the 774 low sellers of the test, the tree finds 33, KNN 50 and Naive Bayes 66. Most of them are predicted as medium (84%, 77% and 64%).
- **Accuracy is not clearly above the baseline:** the 95% interval of the tree (0.542–0.572) contains 0.547. The gain is in the macro F1 (0.380 vs 0.236) and in the AUC.
- **Differences between the models** (95% interval for the difference of two accuracies, treating the two results as independent): the tree is significantly better than Naive Bayes (0.047, margin 0.021), but not than KNN (0.017, margin 0.021).

---

### 8. What the tree learned

The tree has depth 8 and 51 leaves. `log_n_listings` gives more than half of the total decrease of impurity:

| Variable | Importance |
|---|---|
| `log_n_listings` | 0.534 |
| `log_price_median` | 0.098 |
| `log_daysonmarket_median` | 0.055 |
| `pct_is_new` | 0.050 |
| `sqrt_savings_amount_median` | 0.040 |
| `log_vehicle_age_median` | 0.033 |

**First splits** (`dt_first_levels.pdf`; the thresholds are changed back to the original units):

| Sellers | Share of the train | low | medium | high |
|---|---|---|---|---|
| all | 100% | 18.6% | 54.7% | 26.6% |
| at most 58 listings | 45.6% | 14.3% | 47.2% | 38.4% |
| – at most 15 listings | 13.7% | 12.2% | 39.4% | **48.4%** |
| – 16 to 58 listings | 31.9% | 15.2% | 50.6% | 34.2% |
| more than 58 listings | 54.4% | 22.2% | 61.0% | 16.8% |
| – 59 to 149 listings | 25.6% | 17.6% | 58.8% | 23.6% |
| – more than 149 listings | 28.9% | **26.3%** | 63.0% | 10.7% |

The first two levels use only the number of listings. The share of high sellers drops at every step, from 48.4% to 10.7%, and the share of low sellers grows from 12.2% to 26.3%. The next questions are about price, age and `pct_is_new`.

**The leaves with the most high sellers**

| Sellers | low | medium | high | Listings | Savings | Age | Mileage | Price | `pct_is_new` |
|---|---|---|---|---|---|---|---|---|---|
| 178 | 11% | 24% | **65%** | 10 | 1,219 | 4 | 47,572 | 21,994 | 0.00 |
| 181 | 12% | 28% | **60%** | 10 | 560 | 9 | 115,500 | 8,500 | 0.00 |
| 154 | 9% | 38% | **53%** | 10 | 488 | 4 | 44,287 | 20,925 | 0.00 |
| 165 | 19% | 31% | **50%** | 36 | 562 | 3 | 40,800 | 21,685 | 0.00 |

**The leaves with the most low sellers**

| Sellers | low | medium | high | Listings | Savings | Age | Mileage | Price | `pct_is_new` |
|---|---|---|---|---|---|---|---|---|---|
| 172 | **53%** | 37% | 9% | 264.5 | 0 | 0 | 12 | 22,574 | 0.67 |
| 177 | **39%** | 48% | 13% | 216 | 0 | 0 | 20 | 23,100 | 0.61 |
| 187 | **37%** | 57% | 6% | 311 | 0 | 0 | 10 | 31,059 | 0.68 |
| 171 | **36%** | 51% | 12% | 228 | 0 | 0 | 12 | 22,995 | 0.61 |

(medians of the sellers in each leaf)

**Interpretation**

- **Typical high seller:** small (10 to 36 listings), only used cars, with savings compared to the market.
- **Typical low seller:** a large seller (216 to 311 listings) with more than 60% new cars and savings of 0.
- This agrees with the target analysis (small and independent sellers are more often high) and with the clustering: cluster 0 of K-Means, franchise sellers of new and cheaper cars, had the most low sellers (27.1%), and cluster 3, small sellers of used cars, had the most high sellers (42.6%).
- Only one of the four leaves with the most low sellers has a low majority (53%). In the others medium is still the largest class, so the tree predicts medium there. This is why it finds so few low sellers.

---

### 9. Extra analysis: why is low hard to recognize?

The problem was split into six questions with two answers, on train, with cross-validation. The table shows the AUC.

| Question | Decision Tree | KNN (k = 99) | Naive Bayes |
|---|---|---|---|
| low vs high | 0.721 | 0.724 | 0.683 |
| high vs rest | 0.694 | 0.690 | 0.661 |
| medium vs high | 0.687 | 0.687 | 0.658 |
| low vs rest | 0.618 | 0.631 | 0.606 |
| low vs medium | 0.597 | 0.611 | 0.589 |
| low and high together vs medium | 0.596 | 0.611 | 0.596 |

**Interpretation**

Low and medium sellers are very similar in these variables: no algorithm separates them with an AUC above 0.61, while low and high reach 0.72. Low and high together against medium is not easier, because they are the two most different classes. The three algorithms give similar values, so the difficulty comes from the data and not from the algorithm. The rating probably also depends on things that are not in the dataset, such as the service offered to the customers (**hypothesis**).

---

### 10. Which algorithm is the best?

**For this dataset, the Decision Tree.** It has the best accuracy (0.557), the best AUC for every class, and it can be interpreted. Its advantage in accuracy over KNN is not significant.

- **Naive Bayes** has the best macro F1 (0.395) and finds more high sellers (46% vs 31% for the tree), but its accuracy (0.510) is below the baseline. It is an alternative when finding the high sellers matters more than the total number of errors.
- **KNN** is not the first on any measure, and it cannot be interpreted.

All the results are modest: the variables contain some information about the rating, mostly through the size of the seller, but not enough to separate the three classes.

---

### 11. Limitations

- The missing values were filled and the transformations were chosen on the whole dataset, before the split, so the test sellers had a small influence on the preparation. At most 39 values per variable were filled.
- The parameters were chosen with accuracy and macro F1 on imbalanced classes; another purpose (for example, finding the low sellers) would lead to another choice, such as the balanced tree.
- The class shown by a leaf is only its most frequent class: most leaves mix the three classes.

---

### 12. For the report

- **Tables:** results on test (section 7), first splits (section 8), one row per algorithm with the tested and chosen parameters.
- **Figures:** `clf_roc_curves.pdf`, `dt_first_levels.pdf`; `clf_confusion_matrices.pdf` if there is space.
- **In one or two sentences:** balanced classes, new variables, the six questions of section 9.