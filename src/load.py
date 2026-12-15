from pathlib import Path
import numpy as np
import pandas as pd

RAW = Path(__file__).resolve().parents[1] / "data" / "raw" / "weights.csv"

def load_weights(path=RAW):
    df = pd.read_csv(path, parse_dates=["Date"])

    # Keep only the raw columns; everything derived is recomputed later
    df = df[["Weigh_In_No", "Date", "Actual_Weight_kg", "Measured"]].rename(
        columns={"Weigh_In_No": "n", "Date": "date",
                 "Actual_Weight_kg": "weight_kg", "Measured": "measured"})

    # Sheets exports booleans as the text TRUE/FALSE
    df["measured"] = df["measured"].astype(str).str.upper() == "TRUE"

    # Filled-in rows become missing, never numbers
    df.loc[~df["measured"], "weight_kg"] = np.nan

    # Days since the first weigh-in, the time axis for the filter
    df = df.sort_values("date").reset_index(drop=True)
    df["t_days"] = (df["date"] - df["date"].iloc[0]).dt.days

    # Sanity checks: stop loudly if the data isn't what you expect
    assert df["measured"].sum() == 49, "expected 49 real readings"
    assert set(df["t_days"].diff().dropna()) <= {3, 4}, "unexpected gap"
    return df

if __name__ == "__main__":
    print(load_weights().to_string())