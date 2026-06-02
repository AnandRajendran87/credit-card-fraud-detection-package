import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from src.features.build_features import build_features

FEATURE_COLUMNS = [
    "amount",
    "avg_customer_spend",
    "velocity_1h",
    "transaction_hour",
    "amount_deviation_ratio",
    "is_late_night",
    "device_mismatch",
    "card_not_present",
    "high_velocity",
]


def train(input_csv: str, model_path: str = "fraud_model.joblib") -> None:
    df = pd.read_csv(input_csv)
    df = build_features(df)
    X = df[FEATURE_COLUMNS]
    y = df["is_fraud"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=100,
        class_weight="balanced",
        random_state=42,
        max_depth=6,
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(classification_report(y_test, predictions))
    joblib.dump({"model": model, "features": FEATURE_COLUMNS}, model_path)


if __name__ == "__main__":
    train("datasets/sample_transactions.csv")
