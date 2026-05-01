import streamlit as st
import pandas as pd

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(page_title="Churn Dashboard", layout="wide")

st.title("📊 Telco Customer Churn Dashboard")

# -----------------------
# LOAD DATA (CSV)
# -----------------------
df = pd.read_csv("data/processed/cleaned_churn_data.csv")

# Safety copy (avoids warnings)
df = df.copy()

# -----------------------
# SIDEBAR FILTERS
# -----------------------
st.sidebar.header("🔍 Filters")

contract_filter = st.sidebar.multiselect(
    "Contract Type",
    options=df["contract"].unique(),
    default=df["contract"].unique()
)

gender_filter = st.sidebar.multiselect(
    "Gender",
    options=df["gender"].unique(),
    default=df["gender"].unique()
)

internet_filter = st.sidebar.multiselect(
    "Internet Service",
    options=df["internetservice"].unique(),
    default=df["internetservice"].unique()
)

# Apply filters
df_filtered = df[
    (df["contract"].isin(contract_filter)) &
    (df["gender"].isin(gender_filter)) &
    (df["internetservice"].isin(internet_filter))
]

# -----------------------
# KPIs
# -----------------------
total_customers = len(df_filtered)
churn_rate = df_filtered["churn"].mean()
revenue_lost = df_filtered[df_filtered["churn"] == 1]["monthlycharges"].sum()
avg_monthly = df_filtered["monthlycharges"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churn Rate", f"{churn_rate*100:.1f}%")
col3.metric("Revenue Lost", f"${revenue_lost:,.0f}")
col4.metric("Avg Monthly Charge", f"${avg_monthly:,.2f}")

st.divider()

# -----------------------
# ROW 1: OVERVIEW
# -----------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Churn Distribution")
    churn_dist = df_filtered["churn"].value_counts()
    churn_dist.index = ["No", "Yes"]
    st.bar_chart(churn_dist)

with col2:
    st.subheader("Revenue Impact")
    revenue = df_filtered.groupby("churn")["monthlycharges"].sum()
    revenue.index = ["No", "Yes"]
    st.bar_chart(revenue)

# -----------------------
# ROW 2: KEY DRIVERS
# -----------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Churn Rate by Contract")
    contract = df_filtered.groupby("contract")["churn"].mean()
    st.bar_chart(contract)

with col2:
    st.subheader("Churn by Payment Method")
    payment = df_filtered.groupby("paymentmethod")["churn"].mean()
    st.bar_chart(payment)

# -----------------------
# ROW 3: CUSTOMER BEHAVIOR
# -----------------------
col1, col2 = st.columns(2)

# Tenure grouping
df_filtered["tenure_group"] = pd.cut(
    df_filtered["tenure"],
    bins=[0, 12, 24, 48, 100],
    labels=["0-12", "13-24", "25-48", "48+"]
)

with col1:
    st.subheader("Churn by Tenure")
    tenure = df_filtered.groupby("tenure_group")["churn"].mean()
    st.bar_chart(tenure)

with col2:
    st.subheader("Avg Monthly Charges (Churn vs Non-Churn)")
    charges = df_filtered.groupby("churn")["monthlycharges"].mean()
    charges.index = ["No", "Yes"]
    st.bar_chart(charges)

# -----------------------
# INSIGHTS (IMPORTANT)
# -----------------------
st.divider()
st.subheader("🔍 Key Insights")

st.markdown(f"""
- Overall churn rate is **{churn_rate*100:.1f}%**
- Customers with **short tenure (0–12 months)** show higher churn
- **Month-to-month contracts** have the highest churn risk
- Higher **monthly charges correlate with higher churn**
- Significant revenue is lost from churned customers
""")