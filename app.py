import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
# -------------------------------
# Page Config
# -------------------------------

st.set_page_config(page_title="Customer Segmentation Dashboard", layout="wide")

st.title("📊 Customer Segmentation Analytics Dashboard")

# -------------------------------
# Load Data
# -------------------------------

# @st.cache_data
# def load_data():
#     return pd.read_csv("Final_Segmented_Customers.csv")
@st.cache_data
def load_data():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(BASE_DIR, "data", "Final_Segmented_Customers.csv")
    return pd.read_csv(file_path)

df = load_data()

# -------------------------------
# Sidebar Filters
# -------------------------------

st.sidebar.header("Filter Customers")

customer_type = st.sidebar.multiselect(
    "Select Customer Type",
    df["Customer_Type"].unique(),
    default=df["Customer_Type"].unique()
)

filtered_df = df[df["Customer_Type"].isin(customer_type)]

# -------------------------------
# KPI Metrics
# -------------------------------

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", filtered_df.shape[0])
col2.metric("Average Income", round(filtered_df["Annual Income (k$)"].mean(),2))
col3.metric("Average Spending", round(filtered_df["Spending Score (1-100)"].mean(),2))

# -------------------------------
# Scatter Plot
# -------------------------------

st.subheader("Customer Segmentation")

fig, ax = plt.subplots()

for ctype in filtered_df["Customer_Type"].unique():
    temp = filtered_df[filtered_df["Customer_Type"] == ctype]
    ax.scatter(
        temp["Annual Income (k$)"],
        temp["Spending Score (1-100)"],
        label=ctype
    )

ax.set_xlabel("Annual Income")
ax.set_ylabel("Spending Score")
ax.legend()

st.pyplot(fig)

# -------------------------------
# Customer Table
# -------------------------------

st.subheader("Customer Details")
st.dataframe(filtered_df)

# -------------------------------
# Recommendation Summary
# -------------------------------

st.subheader("Marketing Recommendations")

rec = filtered_df.groupby("Customer_Type")["Recommendation"].first().reset_index()
st.table(rec)

st.success("Dashboard Loaded Successfully!")
