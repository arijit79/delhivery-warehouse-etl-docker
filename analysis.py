import pandas as pd
df = pd.read_csv("data/delhivery_warehouse_etl_docker_cleaned.csv", parse_dates=["date"])
print(df.groupby("shipment_type").agg(records=("record_id","count"), total=("shipment_revenue_inr","sum"), flag_rate=("sla_met","mean")).sort_values("total",ascending=False))
print(df.set_index("date").resample("M")["shipment_revenue_inr"].sum())
print("Correlation:", df[["shipment_revenue_inr","processing_hours_x10"]].corr().iloc[0,1])
