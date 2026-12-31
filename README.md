# Delhivery Warehouse Throughput ETL and SLA Analysis

## Overview

This is a learning portfolio project by Arijit Majumder, MBA Data Analytics graduate and fresher Data Analyst.
Industry: Logistics and warehousing. Primary tool: Dockerised Python ETL. Dashboard font: Clarendon style slab display.

Business question: Which warehouse clusters keep processing time inside SLA during volume peaks?

## Data honesty note

The dataset is clearly labelled realistic synthetic data generated for learning.
It is not internal company data and it does not claim any real company performance.
Every insight below was computed from the included cleaned CSV with 4,020 records.

## Dashboard

![Dashboard](dashboard.png)

The dashboard uses a company inspired colour theme, KPI cards, a category bar chart,
a monthly trend, an outcome rate chart and a scatter view. It is not a plain white template.

## Key insights

| Metric | Value | Business meaning |
|---|---|---|
| Records analysed | 4,020 | Enough rows to compare categories and months with stable averages |
| Total shipment revenue inr | 1.06 crore INR | Overall scale of the analysed activity |
| Average shipment revenue inr | 2,625 INR | Typical value before skew is considered |
| Median shipment revenue inr | 2,506 INR | Midpoint record, useful beside the mean |
| Average processing hours x10 | 123.3 | Operating level of the secondary driver |
| Sla Met rate | 84.8% | Share of records reaching the tracked outcome |
| Top category | COD Order | Largest contributor at 24.3% of total value |
| Top segment | Hyderabad | Largest segment at 21.0% of total value |
| Peak month | March 2025 | Highest monthly total at 9.62 lakh INR |
| Correlation, value with secondary metric | 0.35 | Direction and strength of association, not causation |
| Average rating | 4.08 out of 5 | Experience quality signal in the synthetic records |

## Category summary

| Shipment Type | Records | Total value | Outcome rate |
|---|---|---|---|
| COD Order | 734 | 25.60 lakh INR | 91.4% |
| Express | 688 | 21.58 lakh INR | 83.3% |
| B2C Parcel | 1,120 | 21.18 lakh INR | 83.7% |
| Reverse Pickup | 742 | 19.96 lakh INR | 83.6% |
| B2B Freight | 736 | 17.20 lakh INR | 82.6% |

## Segment summary

| Warehouse Cluster | Records | Total value | Outcome rate |
|---|---|---|---|
| Hyderabad | 825 | 22.16 lakh INR | 85.7% |
| Delhi NCR | 801 | 21.06 lakh INR | 85.0% |
| Mumbai | 798 | 20.85 lakh INR | 87.2% |
| Bengaluru | 810 | 20.73 lakh INR | 81.7% |
| Kolkata | 786 | 20.72 lakh INR | 84.4% |

## Process, step by step

1. Framed the business question before touching the data, so every chart answers a decision.
2. Generated clearly labelled synthetic records with a fixed random seed for reproducibility.
3. Checked missing values, duplicates, date range and numeric ranges after generation.
4. Standardised category and segment labels so grouping does not split the same label twice.
5. Created the cleaned CSV with one row per record and typed columns for shipment_revenue_inr, processing_hours_x10 and sla_met.
6. Aggregated by shipment_type to compare volume, total value, average value and outcome rate together.
7. Aggregated by warehouse_cluster to see whether segment mix explains category differences.
8. Built a monthly trend to separate steady movement from one month spikes.
9. Compared mean with median to spot skew from large records.
10. Measured correlation between shipment_revenue_inr and processing_hours_x10 and treated it as association, not proof of cause.
11. Ranked categories and segments so recommendations start where impact is largest.
12. Designed the dashboard with KPI cards first, then category, trend, outcome and scatter views.
13. Used Clarendon style slab display on the dashboard so this project has its own visual identity.
14. Wrote findings only from numbers computed in the included data file.
15. Added limitations and a short interview explanation so the work can be defended honestly.

## Findings and recommendations

### Finding 1: COD Order leads on total value

It contributes 25.60 lakh INR, which is 24.3% of the total across 4,020 records.

Recommendation: Protect the drivers behind this category first, because small percentage gains here move the overall number most.

### Finding 2: COD Order has the strongest outcome rate

Its sla met rate is 91.4%, against 82.6% for B2B Freight.

Recommendation: Study what differs in process, mix and timing before copying the playbook to weaker categories.

### Finding 3: Hyderabad is the largest segment

It accounts for 21.0% of total value.

Recommendation: Segment level targets should reflect this weight instead of treating every segment as equal.

### Finding 4: Peak month was March 2025

Monthly value reached 9.62 lakh INR in that month.

Recommendation: Check whether seasonality, campaigns or supply explain the peak before forecasting it forward.

### Finding 5: Average value sits above the median

Mean is 2,625 INR and median is 2,506 INR, so larger records pull the average up.

Recommendation: Report median beside mean in reviews so a few large records do not hide the typical experience.

### Finding 6: Secondary metric moves with value, correlation 0.35

Average processing hours x10 is 123.3 across the dataset.

Recommendation: Treat this as association only. Test changes on a small cohort before claiming cause and effect.

### Finding 7: Overall outcome rate is 84.8%

Average rating is 4.08 out of 5 in the synthetic records.

Recommendation: Set the next improvement target from the best category rate, then track weekly with the same definition.

## Files

| File | Purpose |
|---|---|
| README.md | Project file described in the run section |
| dashboard.png | Project file described in the run section |
| data/delhivery_warehouse_etl_docker_cleaned.csv | Project file described in the run section |
| linkedin_draft.md | Project file described in the run section |
| analysis.py | Project file described in the run section |
| Dockerfile | Project file described in the run section |
| docker-compose.yml | Project file described in the run section |
| .dockerignore | Project file described in the run section |
| requirements.txt | Project file described in the run section |
| etl/etl.py | Project file described in the run section |
| dashboard_app/app.py | Project file described in the run section |

## How to run or recreate

1. Open the cleaned CSV in the data folder and confirm the column names.
2. Recreate the KPI cards from the key insights table definitions.
3. Build the category bar chart, monthly trend, outcome rate chart and scatter view in that order.
4. Apply the colour theme and the Clarendon style slab display font family used on dashboard.png.
5. For SQL files, load the CSV into a table named records and run queries in order.
6. For Excel files, start on the Summary sheet, then inspect Data and Formulas Used.
7. For the Docker project, run docker compose up from the project folder, then open localhost port 8501.
8. Containers were not claimed as run during creation. The compose file is provided for local verification.

## Skills demonstrated

1. Business question framing for logistics and warehousing analytics.
2. Data cleaning and typed CSV preparation.
3. Aggregation by category, segment and month.
4. KPI definition with mean, median, share and outcome rate.
5. Correlation reading with honest causation limits.
6. Dashboard storytelling with colour, hierarchy and a distinct font.
7. Tool specific work in Dockerised Python ETL.
8. Recommendation writing tied to computed evidence.

## What I learned

1. Averages need medians beside them when large records skew the mean.
2. Category rank changes when volume, value and outcome rate are read together.
3. Monthly peaks need a seasonality check before they become forecasts.
4. A dashboard reads faster when KPI cards answer scale before charts explain mix.
5. Honest synthetic data labelling keeps a learning portfolio credible in interviews.

## Limitations

1. Synthetic data cannot prove real customer or company behaviour.
2. No cost, margin or competitor data is included, so profit conclusions are out of scope.
3. Correlation in this file does not establish cause and effect.
4. Category effects were built into generation, so real data may rank categories differently.
5. The next version should use a public dataset with a cited source and refresh the findings.

## Sixty second interview explanation

I built this logistics and warehousing project to answer one question: Which warehouse clusters keep processing time inside SLA during volume peaks?
I prepared 4,020 clearly labelled synthetic records, cleaned them into one typed table,
then compared category, segment and monthly views. The headline result is that
COD Order contributes 24.3% of total value, while
COD Order reaches a 91.4% outcome rate.
I used Dockerised Python ETL for the analysis layer and designed the dashboard in Clarendon style slab display
so the story is readable in under a minute. My recommendation is to protect the
leading category, learn from the best outcome rate, and test changes on a small
cohort before scaling, because correlation here is not proof of causation.

## Author

Arijit Majumder, fresher Data Analyst. Strongest tools: Power BI, Advanced Excel and SQL.
