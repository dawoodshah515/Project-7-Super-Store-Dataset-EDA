# app.py
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(page_title="Superstore Sales Dashboard", layout="wide")
st.title("📊 Superstore Sales Dashboard")

# ---------------------------
# Load Dataset
# ---------------------------
df = pd.read_csv("train.csv")

# Convert Order Date to datetime and extract year/month
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True, errors='coerce')
df['year'] = df['Order Date'].dt.year
df['month'] = df['Order Date'].dt.month

# ---------------------------
# Sidebar Filters (Multi-Select)
# ---------------------------
st.sidebar.header("Filter Data")

# Multi-select for Year
selected_years = st.sidebar.multiselect(
    "Select Year(s)",
    options=sorted(df['year'].dropna().unique()),
    default=sorted(df['year'].dropna().unique())
)

# Multi-select for State
selected_states = st.sidebar.multiselect(
    "Select State(s)",
    options=sorted(df['State'].dropna().unique()),
    default=sorted(df['State'].dropna().unique())
)

# Multi-select for Category
selected_categories = st.sidebar.multiselect(
    "Select Category(s)",
    options=sorted(df['Category'].unique()),
    default=sorted(df['Category'].unique())
)

# Filter dataframe based on selections
df_filtered = df[
    (df['year'].isin(selected_years)) &
    (df['State'].isin(selected_states)) &
    (df['Category'].isin(selected_categories))
]

# ---------------------------
# Key Metrics
# ---------------------------
total_sales = df_filtered['Sales'].sum()
avg_sales = df_filtered['Sales'].mean()
top_customer = df_filtered.groupby('Customer Name')['Sales'].sum().idxmax()
top_product = df_filtered.groupby('Product Name')['Sales'].sum().idxmax()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Average Sales", f"${avg_sales:,.2f}")
col3.metric("Top Customer", top_customer)
col4.metric("Top Product", top_product)

# ---------------------------
# Sales by Category (Bar)
# ---------------------------
st.subheader("Sales by Category")
category_sales = df_filtered.groupby('Category')['Sales'].sum().reset_index()
fig_category = px.bar(category_sales, x='Category', y='Sales', color='Category', text='Sales', title="Sales by Category")
st.plotly_chart(fig_category, use_container_width=True)

# ---------------------------
# Sales by Sub-Category (Horizontal Bar)
# ---------------------------
st.subheader("Sales by Sub-Category")
subcat_sales = df_filtered.groupby('Sub-Category')['Sales'].sum().sort_values().reset_index()
fig_subcat = px.bar(subcat_sales, x='Sales', y='Sub-Category', orientation='h', color='Sales', text='Sales', title="Sales by Sub-Category")
st.plotly_chart(fig_subcat, use_container_width=True)

# ---------------------------
# Sales by State (Bar)
# ---------------------------
st.subheader("Sales by State")
state_sales = df_filtered.groupby('State')['Sales'].sum().sort_values(ascending=False).reset_index()
fig_state = px.bar(state_sales, x='State', y='Sales', color='Sales', text='Sales', title="Sales by State")
st.plotly_chart(fig_state, use_container_width=True)

# ---------------------------
# Top 10 Customers
# ---------------------------
st.subheader("Top 10 Customers by Sales")
top_customers = df_filtered.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head(10).reset_index()
fig_customers = px.bar(top_customers, x='Customer Name', y='Sales', color='Sales', text='Sales', title="Top 10 Customers")
st.plotly_chart(fig_customers, use_container_width=True)

# ---------------------------
# Monthly Sales Trend
# ---------------------------
st.subheader("Monthly Sales Trend")
monthly_sales = df_filtered.groupby(['year','month'])['Sales'].sum().reset_index()
fig_monthly = px.line(monthly_sales, x='month', y='Sales', color='year', markers=True, title="Monthly Sales Trend")
st.plotly_chart(fig_monthly, use_container_width=True)

# ---------------------------
# Scatter: Sales vs Sub-Category
# ---------------------------
st.subheader("Sales Distribution by Sub-Category")
df_filtered = df_filtered.dropna(subset=['Sales', 'Sub-Category', 'Category'])
fig_scatter = px.scatter(df_filtered, x='Sub-Category', y='Sales', color='Category', size='Sales', title="Sales Distribution Scatter Plot")
st.plotly_chart(fig_scatter, use_container_width=True)

# ---------------------------
# Pie Chart: Category Share
# ---------------------------
st.subheader("Sales Share by Category")
fig_pie = px.pie(category_sales, values='Sales', names='Category', title="Category Share")
st.plotly_chart(fig_pie, use_container_width=True)

# ---------------------------
# Histogram: Sales Distribution
# ---------------------------
st.subheader("Sales Distribution")
fig_hist = px.histogram(df_filtered, x='Sales', nbins=30, title="Distribution of Sales")
st.plotly_chart(fig_hist, use_container_width=True)

# ---------------------------
# Box Plot: Sales by Category
# ---------------------------
st.subheader("Sales by Category (Box Plot)")
fig_box = px.box(df_filtered, x='Category', y='Sales', color='Category', title="Sales Distribution by Category")
st.plotly_chart(fig_box, use_container_width=True)
