from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

PROC = Path(__file__).resolve().parent.parent / "data" / "processed"
TARGET = "seller_rating_class"

# one form per variable: the final form chosen in the data preparation
NUM_COLS = ["log_price_median", "sqrt_savings_amount_median", "mileage_median", "log_vehicle_age_median",
            "owner_count_median", "log_horsepower_median", "highway_fuel_economy_median",
            "log_fuel_tank_volume_median", "back_legroom_median", "front_legroom_median",
            "height_median", "length_median", "width_median", "sqrt_pct_isCab", "pct_is_new",
            "pct_salvage", "pct_theft_title", "log_n_listings", "sqrt_listing_span_days",
            "log_daysonmarket_median", "sqrt_activity_rate"]
CAT_COLS = ["dominant_body_type", "dominant_transmission", "dominant_listing_color", "franchise_status"]


def load_split():
    """Clean dataset, split 70/30, with the same share of each rating class in both parts."""
    clean = pd.read_csv(PROC / "sellers_clean.csv")
    train, test = train_test_split(clean, test_size=0.3, stratify=clean[TARGET], random_state=42)
    return train, test