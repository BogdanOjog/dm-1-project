## Pattern mining

Notebook: `notebooks/06_pattern_mining.ipynb`

### 1. How a seller becomes a transaction

Each seller is one transaction and each characteristic is an item. Three numeric variables are
cut into three groups of the same size, using the quantiles of the training sellers only:

| Variable | low | medium | high |
|---|---|---|---|
| `n_listings` | up to 36 | 37 to 130 | more than 130 |
| `daysonmarket_median` | up to 29 | 30 to 45 | more than 45 |
| `pct_is_new` | no new cars (0) | up to 0.49 | more than 0.49 |

The first cut of `pct_is_new` falls on 0 because more than half of the sellers have no new cars
at all, so the "low" group is exactly the sellers with a used-only inventory.

Body type (5 values after the preparation), franchise status (2 values) and the rating class
(3 values) become one item each. That gives 19 items per seller, for example
`n_listings=low`, `body_suv_crossover`, `franchise_independent`, `rating=high`.

The cuts are learned on the training sellers and then applied to the test sellers, so no
information from the test set goes into the items.

### 2. Frequent itemsets

Support is the share of sellers that contain the itemset. We tried five values:

| min_support | Frequent itemsets |
|---|---|
| 0.02 | 704 |
| 0.05 | 343 |
| 0.10 | 144 |
| 0.20 | 41 |
| 0.30 | 19 |

The drop is very fast. At 2% support there are hundreds of itemsets, most of them combinations of
three or four items that only appear together in a small group of sellers. At 20% support only 41
survive, and at 30% only 19, which is the number of single items that are common enough on their
own. So the data has no large group of sellers that share many characteristics: the inventory of
a seller is a few strong features, not a rich combination.

### 3. Association rules

With support fixed at 5% we changed the minimum confidence:

| min_confidence | Rules |
|---|---|
| 0.20 | 1,937 |
| 0.30 | 1,456 |
| 0.40 | 962 |
| 0.50 | 695 |
| 0.60 | 499 |
| 0.70 | 367 |

The number of rules also falls fast, and the histogram of confidence and lift
(`figures/pattern_rule_metric_histograms.pdf`) shows why: most rules have a confidence between
0.4 and 0.7 and a lift around 1, and only a few reach a lift above 2.

### 4. The strongest rules

Among the rules that do not use the rating, the highest lift at support 5% and confidence 0.4
all describe the same group: franchises with many listings, a high share of new cars and SUV
crossovers.

| Rule | Support | Confidence | Lift |
|---|---|---|---|
| `pct_is_new=medium` → `franchise_franchise, n_listings=medium` | 0.068 | 0.502 | 2.78 |
| `daysonmarket_median=high, franchise_franchise, n_listings=high` → `pct_is_new=high, body_suv_crossover` | 0.058 | 0.696 | 2.65 |
| `franchise_franchise, n_listings=high, daysonmarket_median=high` → `pct_is_new=high` | 0.073 | 0.876 | 2.63 |
| `pct_is_new=high, daysonmarket_median=medium` → `franchise_franchise, n_listings=high` | 0.093 | 0.787 | 2.63 |

These rules describe a type of seller: a franchise dealer with a large stock of new cars that
stays on the market longer. They are descriptive, not causal: nothing says that being a
franchise makes the cars new, it is simply the same kind of business.

### 5. Using the rules to predict the rating

We kept only rules with one rating on the right side and no rating on the left side, so the
prediction never uses the answer. For every seller we take the matching rule with the highest
confidence, and the majority rating when no rule matches.

The confidence and lift thresholds were chosen on the training sellers, maximizing the macro F1,
and then used once on the test sellers. The best choice was lift above 1.2 and confidence at
least 0.2, which keeps 9 rules.

| | Accuracy | Macro F1 |
|---|---|---|
| Majority rating | 0.5473 | 0.2358 |
| Rules | 0.5242 | 0.3628 |

| Real rating | Predicted high | Predicted medium |
|---|---|---|
| high | 0.504 | 0.496 |
| medium | 0.287 | 0.713 |
| low | 0.264 | 0.736 |

### 6. What the numbers say

All 9 selected rules predict the same thing, `rating=high`, and they all start from a small
number of listings, alone or together with an independent franchise, a low share of new cars or
a SUV. In words: sellers with a small stock are more often rated high.

The rules lose a little accuracy against the majority prediction but gain a lot of macro F1,
because the majority prediction never finds a single high rated seller. Half of the truly high
rated sellers are caught, at the price of labelling a quarter of the low rated sellers as high.

The honest reading is that the inventory items carry a little information about the rating, not
a lot. The rating is probably driven by things the dataset does not contain, such as the
reputation of the dealer or the quality of the single listings.

### 7. Limits

- We discretized only three numeric variables and did not include price, so the item set is
  small. A wider item set would give more rules but also many more spurious ones.
- The rules are mined on the training sellers and the thresholds are chosen on the same sellers,
  so the training F1 is optimistic. The test numbers are the ones to trust.
- The prediction is a single rule per seller, the one with the highest confidence. A voting
  scheme over all matching rules could be better, but it is also much harder to explain.

### Figures

- `figures/pattern_itemsets_by_support.pdf` – frequent itemsets against minimum support.
- `figures/pattern_rules_by_confidence.pdf` – number of rules against minimum confidence.
- `figures/pattern_rule_metric_histograms.pdf` – confidence and lift of the rules.
