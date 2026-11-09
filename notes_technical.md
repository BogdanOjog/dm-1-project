## Member 1 – Technical specifications

Variables: `horsepower_median`, `engine_displacement_median`, `city_fuel_economy_median`, `highway_fuel_economy_median`, `fuel_tank_volume_median`, `back_legroom_median`, `front_legroom_median`, `height_median`, `length_median`, `width_median`.
Notebook: `notebooks/01b_technical_specs.ipynb`

---

### 1. Data semantics

All variables are medians over the seller's cars and all are continuous, ratio. The units are presumably the US ones.

| Variable | Meaning | Unit | Range | Missing |
|---|---|---|---|---|
| `horsepower_median` | engine power | hp | 78 – 630 | 6 |
| `engine_displacement_median` | engine size | cm³ | 1,200 – 6,800 | 3,393 |
| `city_fuel_economy_median` | fuel economy in the city | MPG | 10 – 126 | 16 |
| `highway_fuel_economy_median` | fuel economy on the highway | MPG | 15 – 105 | 16 |
| `fuel_tank_volume_median` | fuel tank volume | gallons | 7.15 – 52 | 7 |
| `back_legroom_median` | legroom in the back | inches | 0 – 47.5 | 19 |
| `front_legroom_median` | legroom in the front | inches | 36.6 – 67 | 7 |
| `height_median` | height of the car | inches | 46.85 – 107.5 | 6 |
| `length_median` | length of the car | inches | 151 – 282.3 | 6 |
| `width_median` | width of the car | inches | 65.7 – 105.9 | 6 |

---

### 2. Descriptive statistics (n = 13,843 sellers)

| Variable | Median | Q1 | Q3 | IQR | g | g without special cases |
|---|---|---|---|---|---|---|
| `horsepower_median` | 243 | 188 | 283 | 95 | 0.85 | 0.84 |
| `engine_displacement_median` | 2,500 | 2,400 | 3,500 | 1,100 | 1.29 | 1.28 |
| `city_fuel_economy_median` | 20 | 18 | 22 | 4 | 8.10 | 0.73 |
| `highway_fuel_economy_median` | 27.5 | 25 | 30 | 5 | 3.88 | 0.30 |
| `fuel_tank_volume_median` | 18.25 | 16.4 | 19.2 | 2.8 | 1.83 | 1.69 |
| `back_legroom_median` | 37.8 | 36.8 | 38.6 | 1.8 | −3.53 | −0.58 |
| `front_legroom_median` | 41.8 | 41.3 | 42.2 | 0.9 | 3.49 | 0.78 |
| `height_median` | 66 | 61.6 | 68 | 6.4 | 0.18 | 0.17 |
| `length_median` | 189.8 | 184.6 | 192.7 | 8.1 | 2.18 | 2.11 |
| `width_median` | 75.55 | 72.9 | 80 | 7.1 | 1.06 | 1.02 |

The special cases are the 10 sellers with fuel economy above 60 MPG (8 electric), the 2 sellers with a front legroom of 54.35 and 67 inches and the 3 sellers with a back legroom of 0.

**Interpretation**

For four variables the skewness comes almost entirely from these few sellers: without them, `city_fuel_economy_median` goes from 8.10 to 0.73, `highway_fuel_economy_median` from 3.88 to 0.30, `back_legroom_median` from −3.53 to −0.58 and `front_legroom_median` from 3.49 to 0.78. For these variables the solution is to treat the special cases, not to transform them. For the other variables the skewness stays almost the same, so it is real. `height_median` is almost symmetric.

`front_legroom_median` almost does not vary between sellers: half of them are between 41.3 and 42.2 inches.

---

### 3. Distribution plots

| Figure | Settings | Outside the histogram axis |
|---|---|---|
| `horsepower_median_dist.pdf`, `engine_displacement_median_dist.pdf`, `fuel_tank_volume_median_dist.pdf`, `height_median_dist.pdf`, `length_median_dist.pdf`, `width_median_dist.pdf` | 40 bins | – |
| `city_fuel_economy_median_dist.pdf`, `highway_fuel_economy_median_dist.pdf` | bins of 1 MPG, x-axis up to 60 | 10 sellers (electric) |
| `back_legroom_median_dist.pdf` | bins of 0.5 inches, x-axis 25–48 | 8 sellers (0.06%) |
| `front_legroom_median_dist.pdf` | bins of 0.25 inches, x-axis 36–50 | 2 sellers (errors) |

**Interpretation**

For six variables I used 40 bins, which show the main peaks of the distributions. For fuel economy I used bins of 1 MPG, because the official values are whole numbers and their medians are whole or half values, and I cut the axis at 60 MPG to leave out the electric cars, which are measured in another unit (MPGe). For legroom the values are very close to each other, so I used narrow bins of 0.5 and 0.25 inches; with wider bins the whole distribution would fall into 2–3 bars. The sellers outside the axis are visible in the box plots.

`length_median` has most sellers between 180 and 200 inches, plus a small group around 230 inches, probably pickup sellers. `width_median` has two peaks, around 73 and 80 inches. `engine_displacement_median` has separate peaks at standard engine sizes (2,000, 2,500, 3,500 cm³). `back_legroom_median` has 8 sellers below 25 inches: the 3 sellers with 0 (pickups and vans without a rear seat) and 5 with values between about 19 and 24 inches, probably pickups with a small rear seat.

---

### 4. Transformations

Tested only on the sellers without the special cases.

| Variable | g before | g log | g sqrt | Chosen |
|---|---|---|---|---|
| `length_median` | 2.11 | 1.78 | 1.94 | none |
| `fuel_tank_volume_median` | 1.69 | 0.85 | 1.22 | none |
| `engine_displacement_median` | 1.28 | 0.39 | 0.80 | log |
| `width_median` | 1.02 | 0.83 | 0.92 | none |
| `horsepower_median` | 0.84 | 0.13 | 0.44 | log |

**Interpretation**

The log transformation clearly reduces the skewness of `engine_displacement_median` and `horsepower_median`. For `length_median` and `width_median` the improvement is small, because their skewness does not come from a tail but from a separate group of sellers, which a transformation cannot remove.

---

### 5. Proposals for the decision meeting

- **log(1 + x)**: `engine_displacement_median`, `horsepower_median`.
- No transformation: the other technical variables.
- Special cases: treated as described in the data quality section (errors in `front_legroom_median` set to missing and filled; electric cars kept).
- `front_legroom_median`: almost constant (IQR 0.9 inches), so it brings little information; proposed to be left out of clustering.