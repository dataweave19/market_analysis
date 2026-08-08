import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------------
# Page config
# ---------------------------------------------------------
st.set_page_config(
    page_title="Marketing Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------------------------------
# Load data
# ---------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("marketing_clean.csv")
    return df

df = load_data()

campaign_cols = ['AcceptedCmp1', 'AcceptedCmp2', 'AcceptedCmp3', 'AcceptedCmp4', 'AcceptedCmp5']

# ---------------------------------------------------------
# Sidebar filters
# ---------------------------------------------------------
st.sidebar.header("Filters")

education_options = sorted(df['Education'].unique())
education_filter = st.sidebar.multiselect(
    "Education", education_options, default=education_options
)

marital_options = sorted(df['Marital_Status'].unique())
marital_filter = st.sidebar.multiselect(
    "Marital Status", marital_options, default=marital_options
)

spend_tier_options = list(df['SpendTier'].cat.categories) if hasattr(df['SpendTier'], 'cat') else sorted(df['SpendTier'].unique())
spend_tier_filter = st.sidebar.multiselect(
    "Spend Tier", spend_tier_options, default=spend_tier_options
)

income_min, income_max = int(df['Income'].min()), int(df['Income'].max())
income_range = st.sidebar.slider(
    "Income Range", income_min, income_max, (income_min, income_max)
)

# ---------------------------------------------------------
# Apply filters
# ---------------------------------------------------------
filtered = df[
    (df['Education'].isin(education_filter)) &
    (df['Marital_Status'].isin(marital_filter)) &
    (df['SpendTier'].isin(spend_tier_filter)) &
    (df['Income'].between(income_range[0], income_range[1]))
]

# ---------------------------------------------------------
# Header + KPIs
# ---------------------------------------------------------
st.title("📊 Marketing Performance Dashboard")
st.caption("Customer campaign response and spend analysis")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Customers", f"{len(filtered):,}")
col2.metric("Response Rate", f"{filtered['Response'].mean():.1%}" if len(filtered) else "—")
col3.metric("Avg Total Spend", f"${filtered['MntTotal'].mean():,.0f}" if len(filtered) else "—")
col4.metric("Avg Income", f"${filtered['Income'].mean():,.0f}" if len(filtered) else "—")

st.divider()

# ---------------------------------------------------------
# Row 1: Campaign performance + Response by Education
# ---------------------------------------------------------
c1, c2 = st.columns(2)

with c1:
    st.subheader("Campaign Performance")
    campaign_perf = filtered[campaign_cols + ['Response']].mean().sort_values(ascending=False)
    campaign_perf_df = campaign_perf.reset_index()
    campaign_perf_df.columns = ['Campaign', 'Acceptance Rate']
    fig1 = px.bar(campaign_perf_df, x='Campaign', y='Acceptance Rate',
                  text_auto='.1%', color='Acceptance Rate', color_continuous_scale='Blues')
    fig1.update_layout(yaxis_tickformat='.0%', showlegend=False)
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("Response Rate by Education")
    resp_edu = filtered.groupby('Education', observed=True)['Response'].mean().sort_values(ascending=False).reset_index()
    fig2 = px.bar(resp_edu, x='Education', y='Response',
                  text_auto='.1%', color='Response', color_continuous_scale='Greens')
    fig2.update_layout(yaxis_tickformat='.0%', showlegend=False)
    st.plotly_chart(fig2, use_container_width=True)

# ---------------------------------------------------------
# Row 2: Income vs Spend + Spend by Marital Status
# ---------------------------------------------------------
c3, c4 = st.columns(2)

with c3:
    st.subheader("Income vs Total Spend")
    fig3 = px.scatter(filtered, x='Income', y='MntTotal', color='SpendTier',
                       hover_data=['Education', 'Marital_Status'],
                       opacity=0.6)
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    st.subheader("Avg Spend by Marital Status")
    spend_marital = filtered.groupby('Marital_Status', observed=True)['MntTotal'].mean().sort_values(ascending=False).reset_index()
    fig4 = px.bar(spend_marital, x='Marital_Status', y='MntTotal',
                  text_auto='.0f', color='MntTotal', color_continuous_scale='Purples')
    st.plotly_chart(fig4, use_container_width=True)

# ---------------------------------------------------------
# Row 3: Product category breakdown
# ---------------------------------------------------------
st.subheader("Spend by Product Category")
product_cols = ['MntWines', 'MntFruits', 'MntMeatProducts',
                'MntFishProducts', 'MntSweetProducts', 'MntGoldProds']
product_spend = filtered[product_cols].sum().sort_values(ascending=False).reset_index()
product_spend.columns = ['Category', 'Total Spend']
fig5 = px.pie(product_spend, names='Category', values='Total Spend', hole=0.4)
st.plotly_chart(fig5, use_container_width=True)

# ---------------------------------------------------------
# Row 4: Raw data (optional expand)
# ---------------------------------------------------------
with st.expander("View filtered raw data"):
    st.dataframe(filtered)
