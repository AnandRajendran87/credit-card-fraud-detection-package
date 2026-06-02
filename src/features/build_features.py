import pandas as pd
import numpy as np


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create reusable fraud detection features from transaction records."""
    required = ["amount", "avg_customer_spend", "velocity_1h", "device_match", "card_present", "transaction_hour"]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    features = df.copy()
    features["amount_deviation_ratio"] = features["amount"] / (features["avg_customer_spend"] + 1)
    features["is_late_night"] = features["transaction_hour"].between(0, 5).astype(int)
    features["device_mismatch"] = (~features["device_match"].astype(bool)).astype(int)
    features["card_not_present"] = (~features["card_present"].astype(bool)).astype(int)
    features["high_velocity"] = (features["velocity_1h"] >= 5).astype(int)
    return features
