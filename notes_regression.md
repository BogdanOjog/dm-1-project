## Regression

Notebook: `notebooks/05_regression.ipynb`

### 1. What we predict and how we check it

We predict the median price of the cars a seller lists. Price has a long right tail, so we use
log(1 + price), the column `log_price_median` that comes from the data preparation.

Every model is fitted on the training sellers and scored once on the test sellers, with the
shared split of the group (`src/split.py`, seed 42): 9,690 training sellers and 4,153 test
sellers, with the same share of each rating class in both parts.

MSE is in squared log(1 + price) units, so the values are small and not readable as euros. R² is
easier: it is the share of the variance the model explains.

### 2. The models and the settings we tested

| Model | Variables | Settings tested |
|---|---|---|
| Mean baseline | none | predicts the average training price |
| Simple linear regression | `mileage_median` | – |
| Multiple linear regression | `mileage_median`, `log_horsepower_median`, `log_n_listings`, `log_daysonmarket_median` | – |
| Decision tree | the same four | `max_depth` 3, 5, 8, 12, unlimited; `min_samples_leaf` 5, 15, 30, 60 |
| KNN | the same four, standardized | `n_neighbors` 3, 5, 11, 21, 41, 81; `weights` uniform or distance; Manhattan or Euclidean distance |

The settings of the tree and of KNN were chosen with 5-fold cross validation on the training
sellers, minimizing MSE. KNN standardizes the four variables inside the model, so the scaling is
learned on the training part only.

Why these four variables: mileage says how used the stock is, horsepower the kind of cars,
number of listings the size of the seller, days on market how fast the stock moves. We left out
every price and savings column, the rating and the seller id. We also did not put age and
new-car share next to mileage: the three of them measure the same thing, how new the stock is,
and the model would then use three versions of one signal.

### 3. Results on the test sellers

| Model | Test MSE | Test R² |
|---|---|---|
| Mean baseline | 0.3853 | −0.0002 |
| Simple linear regression | 0.0975 | 0.7468 |
| Multiple linear regression | 0.0501 | 0.8699 |
| Decision tree | 0.0423 | 0.8901 |
| KNN | 0.0428 | 0.8888 |

The chosen settings were `min_samples_leaf` = 30 with no depth limit for the tree, and
`n_neighbors` = 21, Manhattan distance and distance weights for KNN.

The simple line is
log(1 + median price) = 10.403 − 1.034·10⁻⁵ × median mileage.
The slope is tiny because mileage is counted in miles: every 10,000 miles take about 0.10 off
the log price, around 10%.

The coefficients of the multiple regression are −9.62·10⁻⁶ for mileage, 0.989 for log
horsepower, 0.0083 for log listings and −0.0063 for log days on market, with intercept 4.953.
Horsepower is by far the strongest: one more unit of log horsepower is worth almost one unit of
log price.

### 4. What the numbers say

- Mileage alone explains 75% of the variance and the line goes down, as expected.
- The four variables together reach 0.87. Most of the gain comes from horsepower, which
  separates cheap city cars from expensive ones.
- The tree wins with 0.89. It wins because the relation is not a straight line: in the scatter
  plot the prices are spread over a wide range for low mileage and get much closer as mileage
  grows, so one slope for every seller is too simple, and a tree can split the sellers instead.
- KNN is practically tied with the tree (0.8888 against 0.8901) but it cannot say which variable
  matters, and it has to keep all 9,690 training sellers to answer.
- Both non-linear models beat the multiple regression by only 0.02 in R², so a good part of the
  price is simply not in these variables.

### 5. Where the model is wrong

Average error of the decision tree in four bands of the real price:

| Real price band (log) | Sellers | Mean error | Mean absolute error |
|---|---|---|---|
| 7.69 – 9.43 | 1,039 | −0.065 | 0.194 |
| 9.43 – 10.01 | 1,038 | 0.004 | 0.151 |
| 10.01 – 10.31 | 1,039 | −0.015 | 0.115 |
| 10.31 – 12.37 | 1,037 | 0.083 | 0.154 |

The model over-predicts the cheapest sellers and under-predicts the most expensive ones. This is
the usual effect of a squared error: the tree prefers an answer in the middle of a group of very
different sellers, so a rare cheap car is predicted too high and a rare expensive one too low.
The middle bands are almost unbiased.

### 6. Limits

- The four variables describe the stock, not the seller's reputation or location, so part of the
  price stays unexplained.
- A tree with no depth limit fits the training data very closely (training R² 0.91 against 0.89
  on test). The gap is small here, but the tree is still the least stable of the five models: a
  different split of the data would change its leaves more than the linear model.
- Distance-weighted KNN can predict a training seller from itself, so its training error is
  meaningless; only the test numbers are used.

### Figures

- `figures/regression_simple_line.pdf` – price against mileage with the fitted line.
- `figures/regression_observed_vs_predicted.pdf` – observed against predicted price for the
  decision tree.
