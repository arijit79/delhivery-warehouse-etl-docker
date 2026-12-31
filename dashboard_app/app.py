import pandas as pd, streamlit as st
st.title("Delhivery Warehouse Throughput ETL and SLA Analysis")
df = pd.read_csv("data/delhivery_warehouse_etl_docker_cleaned.csv")
st.metric("Total value", f"{df['shipment_revenue_inr'].sum():,.0f}")
st.bar_chart(df.groupby("shipment_type")["shipment_revenue_inr"].sum())
st.dataframe(df.head(50))
