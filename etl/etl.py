import os, pandas as pd
from sqlalchemy import create_engine
df = pd.read_csv("data/delhivery_warehouse_etl_docker_cleaned.csv", parse_dates=["date"])
df["value_per_secondary_unit"] = df["shipment_revenue_inr"] / df["processing_hours_x10"]
engine = create_engine(os.environ["DATABASE_URL"])
df.to_sql("records", engine, if_exists="replace", index=False)
print(f"Loaded {len(df)} rows")
