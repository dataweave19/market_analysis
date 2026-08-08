📊 Marketing Performance Dashboard

An interactive dashboard analyzing customer campaign response, spending behavior, and demographics to identify what drives marketing ROI.

🔗 **Live app:** [marketanalysisgit-jsudj4rc7l8k9chppqnlkq.streamlit.app](https://marketanalysisgit-jsudj4rc7l8k9chppqnlkq.streamlit.app/)

## Overview

This project analyzes customer-level marketing campaign data to answer a core business question: **which customer segments respond best to campaigns, and what drives their spending?**

Built with Python (pandas) for data cleaning and feature engineering, and Streamlit + Plotly for an interactive dashboard.

## Key Findings

- Overall last-campaign response rate: **15.1%**
- Campaign 4 was the best-performing historical campaign (~7.4% acceptance)
- Income is strongly correlated with total spend (0.82) and purchase frequency (0.78)
- [Add 1–2 more findings specific to your filtered views, e.g. which education/marital segment responds best]

## Features

- Interactive filters: Education, Marital Status, Spend Tier, Income range
- KPI summary cards (customer count, response rate, avg spend, avg income)
- Campaign performance comparison
- Response rate by education level
- Income vs. spend relationship (by segment)
- Average spend by marital status
- Product category spend breakdown
- Expandable raw data table

## Dataset

[Marketing Analytics dataset](https://www.kaggle.com/datasets/jackdaoud/marketing-data) (iFood-style customer data) via Kaggle, containing customer demographics, purchase history, and campaign response data for 2,205 customers.

## Tech Stack

- **Python** (pandas, numpy) — data cleaning and feature engineering
- **Streamlit** — dashboard framework
- **Plotly** — interactive visualizations
- **Streamlit Community Cloud** — deployment

## Run Locally

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure

```
├── app.py                  # Streamlit dashboard
├── marketing_clean.csv     # Cleaned dataset
├── requirements.txt        # Dependencies
└── README.md
```
