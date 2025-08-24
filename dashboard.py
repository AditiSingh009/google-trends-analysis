import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- Setup ---
sns.set(style="whitegrid")
st.set_page_config(page_title="Tech Companies Trend Dashboard", layout="wide")

OUTPUTS_DIR = "outputs"

# --- Load Data ---
iot_file = os.path.join(OUTPUTS_DIR, "interest_over_time.csv")
ibr_file = os.path.join(OUTPUTS_DIR, "interest_by_region.csv")
related_file = os.path.join(OUTPUTS_DIR, "related_queries.csv")
quick_stats_file = os.path.join(OUTPUTS_DIR, "quick_stats.csv")

iot = pd.read_csv(iot_file, index_col=0, parse_dates=True)
ibr = pd.read_csv(ibr_file, index_col=0)
related_df = pd.read_csv(related_file)
quick_stats = pd.read_csv(quick_stats_file, index_col=0)

kw_list = iot.columns.tolist()

# --- Dashboard Title ---
st.title("📊 Google vs Amazon vs Microsoft – Trends Dashboard")

# --- Quick Stats ---
st.subheader("Quick Stats Summary")
st.dataframe(quick_stats.style.format({
    "first": "{:.1f}",
    "last": "{:.1f}",
    "pct_change_%": "{:.2f}",
    "peak_value": "{:.0f}",
    "avg": "{:.2f}",
    "median": "{:.2f}"
}))

# --- Interest Over Time ---
st.subheader("Search Interest Over Time")
company = st.selectbox("Select Company", kw_list)
st.line_chart(iot[company])

# --- Interest by Region ---
st.subheader("Interest by Region (Top 10)")
company_region = st.selectbox("Select Company for Region Chart", kw_list, key="region")
if company_region in ibr.columns:
    top_regions = ibr.sort_values(by=company_region, ascending=False).head(10)
    st.bar_chart(top_regions[company_region])

# --- Related Queries ---
st.subheader("Top Related Queries")
company_queries = st.selectbox("Select Company for Related Queries", kw_list, key="queries")
top_queries = related_df[(related_df["keyword"] == company_queries) & (related_df["type"] == "top")].head(10)

if not top_queries.empty:
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(x="value", y="query", data=top_queries, palette="viridis", ax=ax)
    ax.set_xlabel("Search Interest (0-100)")
    ax.set_ylabel("Query")
    ax.set_title(f"Top Related Queries for {company_queries}")
    st.pyplot(fig)
else:
    st.write("No top queries available for this company.")

# --- Monthly Average Interest ---
st.subheader("Monthly Average Interest")
monthly = iot.resample("MS").mean()
st.line_chart(monthly[company])

# --- Footer / Info ---
st.markdown("---")
st.markdown("Generated with Python, PyTrends, Pandas, Matplotlib & Streamlit")
