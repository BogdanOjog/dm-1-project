## Regression

Notebook: `notebooks/05_regression.ipynb`
Figure: `regression_report.pdf`

Target: `log_price_median` = log(1 + price), because the price has a long right tail.

---

### 1. Setup

- The same split as for the classification (`src/split.py`, seed 42): 9,690 training sellers and 4,153 test sellers.
- The parameters were chosen with 5-fold cross-validation on the training part, with the lowest MSE. The test part was used once.
- KNN standardizes the variables inside the model, so the scaling is learned only on the training folds.
- **MSE** is in squared units of the log price. **R²** is the share of the variance that is explained. The **median error**, in % of the price, is easier to read.
- The savings were left out: they probably depend on the price (hypothesis).

### 2. Choice of the variables

Correlations on the training part:

| Variable | r with the log price | r with mileage |
|---|---|---|
| `mileage_median` | −0.86 | 1.00 |
| `log_vehicle_age_median` | −0.79 | 0.90 |
| `owner_count_median` | −0.71 | 0.78 |
| `pct_is_new` | 0.65 | −0.76 |
| `log_n_listings` | 0.58 | −0.69 |
| `width_median` | 0.51 | −0.28 |
| `log_horsepower_median` | 0.47 | −0.13 |
| `log_daysonmarket_median` | −0.01 | 0.02 |

- **Simple regression:** mileage, the strongest correlation.
- **Multiple regression, tree and KNN:** mileage, log horsepower, log listings, log days on market, one for each concept. Age, owner count and `pct_is_new` repeat the information of the mileage.

### 3. Linear models

**Simple:** log(1 + price) = 10.403 − 1.034·10⁻⁵ × mileage. Each 10,000 extra miles lower the price by about 10%.

**Multiple:** intercept 4.953. The coefficients have different units, so they are compared for an increase of one standard deviation:

| Variable | Coefficient | Effect of 1 std on the log price |
|---|---|---|
| mileage | −9.62·10⁻⁶ | −0.497 |
| log horsepower | 0.989 | 0.228 |
| log listings | 0.0083 | 0.010 |
| log days on market | −0.0063 | −0.004 |

Mileage is the strongest, then horsepower. Listings and days on market add almost nothing.

### 4. Parameters of the non-linear models

**Tree** (MSE in cross-validation):

| Depth | leaf 5 | leaf 15 | leaf 30 | leaf 60 |
|---|---|---|---|---|
| 3 | 0.0737 | 0.0737 | 0.0737 | 0.0737 |
| 5 | 0.0486 | 0.0484 | 0.0487 | 0.0504 |
| 8 | 0.0443 | 0.0426 | 0.0428 | 0.0449 |
| 12 | 0.0495 | 0.0433 | 0.0422 | 0.0447 |
| no limit | 0.0524 | 0.0435 | **0.0421** | 0.0447 |

**KNN** (MSE in cross-validation):

| k | Manhattan, equal | Manhattan, distance | Euclidean, equal | Euclidean, distance |
|---|---|---|---|---|
| 3 | 0.0538 | 0.0543 | 0.0539 | 0.0543 |
| 5 | 0.0487 | 0.0489 | 0.0489 | 0.0492 |
| 11 | 0.0452 | 0.0452 | 0.0454 | 0.0454 |
| 21 | 0.0445 | **0.0440** | 0.0450 | 0.0445 |
| 41 | 0.0454 | 0.0444 | 0.0461 | 0.0450 |
| 81 | 0.0479 | 0.0463 | 0.0487 | 0.0470 |

Chosen: tree with no depth limit and leaves of at least 30 sellers (real depth 16, 247 leaves); KNN with k = 21, Manhattan, weighted by distance. Standard deviation over the folds: 0.003 for the tree, 0.0019 for KNN.

### 5. Results

| Model | MSE train | MSE test | R² train | R² test | Median error |
|---|---|---|---|---|---|
| always the mean | 0.3857 | 0.3853 | 0 | −0.0002 | – |
| simple | 0.1003 | 0.0975 | 0.7400 | 0.7468 | 18.7% |
| multiple | 0.0493 | 0.0501 | 0.8722 | 0.8699 | 13.6% |
| **tree** | 0.0343 | **0.0423** | 0.9112 | **0.8901** | **11.5%** |
| KNN | 0 | 0.0428 | 1 | 0.8888 | 12.8% |

- The training values of KNN say nothing: with distance weights each training seller is its own nearest neighbour.
- The linear models do not overfit. The tree overfits a little (0.911 vs 0.890).
- Difference of the MSE on the test part (95% interval): multiple − tree 0.0078 ± 0.0023; multiple − KNN 0.0073 ± 0.0021; KNN − tree 0.0005 ± 0.0016. So both non-linear models are better than the linear one, and there is no significant difference between them.

### 6. Why the non-linear models are better

Mean error of the multiple regression on six horsepower groups, from the weakest to the strongest cars: 0.021, 0.052, −0.039, −0.016, −0.045, 0.073. If the relation were linear, all would be close to 0. The tree stays within ±0.015. For the mileage the errors of the line are between −0.030 and 0.036.

Importance in the tree: mileage 0.820, horsepower 0.173, listings 0.004, days on market 0.002. First split: mileage ≤ 63,234.

### 7. Where the tree is wrong

| Log price | Sellers | Mean error (observed − predicted) | Mean absolute error |
|---|---|---|---|
| 7.69 – 9.43 | 1,039 | −0.065 | 0.194 |
| 9.43 – 10.01 | 1,038 | 0.004 | 0.151 |
| 10.01 – 10.31 | 1,039 | −0.015 | 0.115 |
| 10.31 – 12.37 | 1,037 | 0.083 | 0.154 |

The predictions are too high for the cheapest sellers and too low for the most expensive ones, because a tree predicts the mean of a leaf. The largest prediction is 107,650, so the 11 test sellers above 100,000 cannot be predicted well.

### 8. Conclusion and limits

- **Best model:** the tree, with the lowest error, although not significantly better than KNN. The multiple regression loses only 0.02 in R² and is easier to read.
- The four variables were chosen from their meaning and correlations; other lists were not compared.
- The missing values were filled before the split.
