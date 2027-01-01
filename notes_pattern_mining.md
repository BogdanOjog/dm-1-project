## Pattern Mining

Notebook: `notebooks/06_pattern_mining.ipynb`
Figures: `pattern_counts.pdf`, `pattern_rule_metric_histograms.pdf`

---

### 1. From variables to items

Each seller is a transaction with exactly **6 items**, one for each variable; there are **19 different items**. Everything is computed on the training part (9,690 sellers). Price, mileage, age and savings were left out, because they describe the same thing as `pct_is_new`.

The numeric variables are cut at 1/3 and 2/3 of the training sellers:

| Variable | low | medium | high |
|---|---|---|---|
| `n_listings` | ≤ 36 (0.340) | 37–130 (0.328) | > 130 (0.332) |
| `daysonmarket_median` | ≤ 29 (0.340) | ≤ 45 (0.331) | > 45 (0.329) |
| `pct_is_new` | 0 (0.531) | ≤ 0.489 (0.136) | > 0.489 (0.333) |

In brackets, the support. The groups of `pct_is_new` are not equal, because more than half of the sellers have no new cars.
Other items: SUV 0.642, sedan 0.222, pickup 0.103, other 0.021, coupe 0.012; franchise 0.508, independent 0.492; rating low 0.186, medium 0.547, high 0.266.

### 2. Frequent itemsets (Apriori)

| min_sup | all | closed | maximal | 1 | 2 | 3 | 4 | 5 | 6 | with low | with medium | with high |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 1,073 | 958 | 125 | 19 | 120 | 341 | 379 | 183 | 31 | 170 | 310 | 206 |
| 0.02 | 704 | 646 | 111 | 18 | 113 | 262 | 228 | 77 | 6 | 80 | 214 | 120 |
| **0.05** | **343** | **322** | **68** | 17 | 90 | 147 | 77 | 12 | 0 | 21 | 99 | 41 |
| 0.10 | 144 | 141 | 39 | 17 | 62 | 52 | 12 | 1 | 0 | 3 | 39 | 11 |
| 0.20 | 41 | 41 | 14 | 14 | 20 | 7 | 0 | 0 | 0 | 0 | 8 | 1 |
| 0.30 | 19 | 19 | 9 | 12 | 6 | 1 | 0 | 0 | 0 | 0 | 2 | 0 |

- **5% was chosen:** at 20% no itemset with low is possible (its support is 0.186), and at 10% there are only 3.
- Almost all the itemsets are closed, so they rarely repeat each other.

Interest = support / support expected if the items were independent (1 = no relation).

| Itemset | Support | Interest |
|---|---|---|
| new low + independent | 0.487 | 1.86 |
| listings low + new low + independent | 0.311 | 3.50 |
| new high + franchise | 0.333 | 1.97 |
| listings high + new high + franchise | 0.241 | 4.28 |
| SUV + listings high + new high + franchise | 0.190 | 5.25 |
| new low + independent + rating high | 0.162 | 2.33 |
| listings low + new low + independent + rating high | 0.128 | 5.41 |
| SUV + franchise + rating low | 0.083 | 1.36 |

They describe two opposite types: small independent sellers of used cars, and large franchise sellers of new cars.

### 3. Association rules (support 5%)

| min_conf | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|
| rules | 1,937 | 1,456 | 962 | 695 | 499 | 367 | 237 | 159 |
| to low | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| to medium | 98 | 98 | 98 | 73 | 27 | 0 | 0 | 0 |
| to high | 38 | 25 | 9 | 0 | 0 | 0 | 0 | 0 |

At confidence 0.4 (962 rules):
- 112 rules have a confidence above 0.95; 110 of them conclude new low (52), franchise (40) or independent (18). They are obvious.
- 360 rules (37%) have a lift between 1.7 and 2.05. For a conclusion with a support of about 0.5 the maximum lift is about 2.
- 123 rules have a lift between 0.9 and 1.1, so almost no relation.

Without the redundant rules (confidence at least 0.02 higher than every shorter rule with the same conclusion), 249 of the 967 rules with one item on the right are left (confidence ≥ 0.2):

| Rule | Support | Confidence | Lift |
|---|---|---|---|
| listings medium + franchise → new medium | 0.068 | 0.378 | 2.78 |
| days high + listings high + franchise → new high | 0.073 | 0.876 | 2.63 |
| listings high + franchise → new high | 0.241 | 0.803 | 2.41 |
| days medium + new high → listings high | 0.093 | 0.787 | 2.37 |
| sedan + days medium + new low → independent | 0.053 | 0.979 | 1.99 |
| days low + independent → listings low | 0.113 | 0.672 | 1.98 |

### 4. Rules about the rating

A rule for low with confidence 0.4 would need a lift of at least 0.4 / 0.186 = 2.15, and there is none. So the rules start from confidence 0.2 and are compared by lift.

| Rule | Support | Confidence | Lift |
|---|---|---|---|
| listings high → low | 0.084 | 0.252 | 1.35 |
| new high → low | 0.077 | 0.231 | 1.24 |
| franchise → low | 0.107 | 0.210 | 1.13 |
| days low + franchise → medium | 0.107 | 0.626 | 1.14 |
| listings high → medium | 0.207 | 0.624 | 1.14 |
| days high + listings low → high | 0.052 | 0.435 | 1.63 |
| listings low → high | 0.139 | 0.409 | 1.54 |
| days high + independent → high | 0.062 | 0.367 | 1.38 |
| independent → high | 0.163 | 0.332 | 1.25 |

Small independent sellers have a high rating more often. The rating is linked to the other characteristics much less than these are linked to each other.

### 5. Predicting the rating

- Only rules with the rating on the right and without it on the left. Each seller gets the class of the first matching rule, sorted by confidence or by lift; without a rule, medium.
- **Tested** (5-fold cross-validation on the training part, cuts and rules learned again in each fold): support 0.02, 0.05, 0.10; lift 1.0, 1.1, 1.2, 1.3, 1.5; confidence 0.2, 0.25, 0.3, 0.4, 0.5; two orders. 134 configurations gave rules in every fold.
- **Chosen with the macro F1:** support 0.05, lift 1.3, confidence 0.25: macro F1 0.391 (std 0.009), accuracy 0.399. The rule of the classification (accuracy ≥ 0.547) was not used, because the configurations that reach it have a macro F1 of at most 0.288, below the random guess.
- On the whole training part: 15 rules (12 for high, 3 for low). The two orders give the same predictions.

Test part:

| Model | Accuracy | Macro F1 |
|---|---|---|
| always medium | 0.547 | 0.236 |
| random guess | 0.405 | 0.333 |
| Decision Tree | 0.557 | 0.380 |
| KNN | 0.540 | 0.378 |
| Naive Bayes | 0.510 | 0.395 |
| **rules** | **0.386** | **0.379** |

| Class | Precision | Recall | F1 |
|---|---|---|---|
| low | 0.239 | 0.410 | 0.302 |
| medium | 0.570 | 0.293 | 0.387 |
| high | 0.373 | 0.559 | 0.447 |

Confusion matrix:

| True | low | medium | high |
|---|---|---|---|
| low | 317 | 194 | 263 |
| medium | 828 | 667 | 778 |
| high | 179 | 309 | 618 |

1,170 test sellers (28%) match no rule; these are all the medium predictions. The rules find more low and high sellers than the tree, but with many false alarms, like the balanced tree. They are not a better classifier.

### 6. Limits

- The cuts lose information; other cuts or variables would give other patterns.
- The rules show what appears together, not a cause.
- One rule decides for each seller; a vote between more rules was not tested.
