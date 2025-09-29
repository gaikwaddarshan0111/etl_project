import pandas as pd

def transform(df):
    print("Transforming data...")
    df = df.dropna(subset=["customer_id", "quantity"]).copy()
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["quantity"] = df["quantity"].astype(int)
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df