import pandas as pd


def compare_feature_means(reference: pd.DataFrame, current: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Simple drift monitoring helper comparing feature means."""
    rows = []
    for col in columns:
        ref_mean = reference[col].mean()
        cur_mean = current[col].mean()
        pct_change = ((cur_mean - ref_mean) / (abs(ref_mean) + 1e-9)) * 100
        rows.append({
            "feature": col,
            "reference_mean": ref_mean,
            "current_mean": cur_mean,
            "pct_change": pct_change,
        })
    return pd.DataFrame(rows)
