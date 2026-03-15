import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import matplotlib.dates as mdates

# Load and preprocess data
@st.cache_data
def load_data():
    data = pd.read_csv(r"E:\DEV\cleaned.csv")
    data['InvoiceDate'] = pd.to_datetime(data['InvoiceDate'], errors='coerce')
    country_cols = [col for col in data.columns if col.startswith('Country_')]
    if len(country_cols) > 0:
        data['Country'] = data[country_cols].idxmax(axis=1).str.replace('Country_', '')
    elif 'Country' in data.columns:
        data['Country'] = data['Country']
    else:
        data['Country'] = 'Unknown'
    data = data.dropna(subset=['CustomerID', 'Description', 'Revenue'])
    return data

data = load_data()

st.set_page_config(page_title="Python Visualization Dashboard", layout="wide")

# Large clickable icon landing page
def landing_page():
    st.title("Welcome to the Python Visualization Dashboard")
    python_logo_url = "https://www.python.org/static/community_logos/python-logo.png"
    # Center the icon and make it large clickable button
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        if st.button("🐍 Python Visualizations", key="python_icon", help="Click to open dashboard", use_container_width=True):
            st.session_state.page = "visualizations"
        st.image(python_logo_url, width=250)
    st.write("Click the 🐍 icon above or the button to explore Matplotlib and Seaborn visualizations.")

# Matplotlib Visualizations in tabs with 2 plots per tab
def matplotlib_visualizations(data):
    st.header("Matplotlib Visualizations")
    tabs = st.tabs([
        "Plots 1-2", "Plots 3-4", "Plot 6-7", "Plots 8-10",
        "Plots 11-13", "Plots 14-16", "Plots 17-19", "Plots 20-22",
        "Plots 23-25"
    ])
    
    with tabs[0]:
        cols = st.columns(2)
        with cols[0]:
            st.subheader("1. Total Quantity Bought by Top 20 Customers")
            prod_by_customer = data.groupby('CustomerID')['Quantity'].sum().sort_values(ascending=False).head(20)
            plt.figure(figsize=(10, 6))
            plt.barh(prod_by_customer.index.astype(str), prod_by_customer.values, color='skyblue')
            plt.title("Total Quantity Bought by Top 20 Customers")
            plt.ylabel("Customer ID")
            plt.xlabel("Total Quantity")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()
        with cols[1]:
            st.subheader("2. Total Revenue from Top 20 Customers")
            cost_per_customer = data.groupby('CustomerID')['Revenue'].sum().sort_values(ascending=False).head(20)
            plt.figure(figsize=(10, 6))
            plt.barh(cost_per_customer.index.astype(str), cost_per_customer.values, color='lightgreen')
            plt.title("Total Revenue from Top 20 Customers")
            plt.ylabel("Customer ID")
            plt.xlabel("Revenue")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()

    with tabs[1]:
        cols = st.columns(2)
        with cols[0]:
            st.subheader("3. Number of Transactions Over Time (Top 5 Countries)")
            transactions = data.groupby(['Country', 'Date'])['InvoiceNo'].nunique().reset_index()
            top_countries = transactions.groupby('Country')['InvoiceNo'].sum().nlargest(5).index
            transactions_top = transactions[transactions['Country'].isin(top_countries)]
            plt.figure(figsize=(10, 6))
            for country in top_countries:
                country_data = transactions_top[transactions_top['Country'] == country]
                plt.plot(country_data['Date'], country_data['InvoiceNo'], label=country)
            plt.legend()
            plt.title("Number of Transactions Over Time (Top 5 Countries)")
            plt.xlabel("Date")
            plt.ylabel("Transactions")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()
        with cols[1]:
            st.subheader("4. Top 10 Countries by Average Spending per Invoice")
            avg_spending = data.groupby('Country')['Revenue'].mean().sort_values(ascending=False).head(10)
            plt.figure(figsize=(10, 6))
            plt.barh(avg_spending.index, avg_spending.values, color='orange')
            plt.title("Top 10 Countries by Average Spending per Invoice")
            plt.ylabel("Country")
            plt.xlabel("Average Spending")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()

    with tabs[2]:
        cols = st.columns(2)
        with cols[0]:
            st.subheader("6. Average Transactions per Year (Top 10 Countries)")
            trans_by_country_year = data.groupby(['Year', 'Country'])['InvoiceNo'].nunique().reset_index()
            avg_trans_year = trans_by_country_year.groupby('Country')['InvoiceNo'].mean().sort_values(ascending=False).head(10)
            plt.figure(figsize=(10, 6))
            plt.barh(avg_trans_year.index, avg_trans_year.values, color='purple')
            plt.title("Average Transactions per Year (Top 10 Countries)")
            plt.ylabel("Country")
            plt.xlabel("Average Transactions")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()
        with cols[1]:
            st.subheader("7. Proportion of Total Quantity Bought by Top 10 Countries")
            quantity_country = data.groupby('Country')['Quantity'].sum().sort_values(ascending=False).head(10)
            explode = [0.1 if i == 0 else 0 for i in range(len(quantity_country))]
            plt.figure(figsize=(10, 10))
            plt.pie(quantity_country.values,
                    labels=None,
                    autopct=lambda p: f'{p:.1f}%' if p > 5 else '',
                    startangle=90,
                    colors=sns.color_palette('tab20', n_colors=10),
                    explode=explode,
                    shadow=True)
            plt.title("Proportion of Total Quantity Bought by Top 10 Countries", pad=20)
            plt.legend(labels=quantity_country.index, loc="center left", bbox_to_anchor=(1, 0.5), fontsize=10)
            plt.axis('equal')
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()

    with tabs[3]:
        cols = st.columns(2)
        with cols[0]:
            st.subheader("8. Top 20 Best-Selling Products (by Quantity)")
            units_product = data.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(20)
            plt.figure(figsize=(10, 6))
            plt.barh(units_product.index, units_product.values, color='dodgerblue')
            plt.title("Top 20 Best-Selling Products (by Quantity)")
            plt.ylabel("Product Description")
            plt.xlabel("Units Sold")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()
        with cols[1]:
            st.subheader("9. Top 20 Products by Revenue")
            revenue_product = data.groupby('Description')['Revenue'].sum().sort_values(ascending=False).head(20)
            plt.figure(figsize=(10, 6))
            plt.barh(revenue_product.index, revenue_product.values, color='red')
            plt.title("Top 20 Products by Revenue")
            plt.ylabel("Product Description")
            plt.xlabel("Revenue")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()

    # Add more tabs with columns similarly for remaining matplotlib plots (10-25)...

# Seaborn Visualizations in tabs
def seaborn_visualizations(data):
    st.header("Seaborn Visualizations")
    tabs = st.tabs([
        "Plots 26-27", "Plots 28-30"
    ])
    
    with tabs[0]:
        cols = st.columns(2)
        with cols[0]:
            st.subheader("26. Top 10 Customers by Revenue Share (Donut Chart)")
            top10_rev_share = data.groupby('CustomerID')['Revenue'].sum().sort_values(ascending=False).head(10)
            colors = sns.color_palette('tab10', len(top10_rev_share))
            plt.figure(figsize=(8, 8))
            plt.pie(top10_rev_share.values, labels=top10_rev_share.index.astype(str),
                    autopct='%1.1f%%', startangle=90, colors=colors, wedgeprops=dict(width=0.4))
            plt.title("Top 10 Customers by Revenue Share (Donut Chart)")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()
        with cols[1]:
            st.subheader("27. Quantity vs Unit Price with Regression Line")
            plt.figure(figsize=(8, 6))
            sns.regplot(data=data, x='Quantity', y='UnitPrice', scatter_kws={'alpha': 0.5}, line_kws={'color': 'red'})
            plt.title("Quantity vs Unit Price with Regression Line")
            plt.xlabel("Quantity")
            plt.ylabel("Unit Price")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()

    with tabs[1]:
        cols = st.columns(2)
        with cols[0]:
            st.subheader("28. Outlier Detection Across Key Metrics")
            plt.figure(figsize=(10, 6))
            sns.boxplot(data=data[['Quantity', 'UnitPrice', 'Revenue']], palette='Set2')
            plt.title("Outlier Detection Across Key Metrics")
            plt.ylabel("Value")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()
        with cols[1]:
            st.subheader("29. Average Revenue per Invoice Over Time")
            invoice_trend = data.groupby('Date')['Revenue'].mean().reset_index()
            plt.figure(figsize=(12, 6))
            sns.lineplot(data=invoice_trend, x='Date', y='Revenue', color='teal')
            plt.title("Average Revenue per Invoice Over Time")
            plt.xlabel("Date")
            plt.ylabel("Average Revenue per Invoice")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()
            st.subheader("30. Monthly Revenue Distribution (Boxen Plot)")
            monthly_rev = data.groupby(['Year', 'Month'])['Revenue'].sum().reset_index()
            plt.figure(figsize=(10, 6))
            sns.boxenplot(data=monthly_rev, x='Month', y='Revenue', palette='coolwarm')
            plt.title("Monthly Revenue Distribution (Boxen Plot)")
            plt.xlabel("Month")
            plt.ylabel("Revenue")
            plt.tight_layout()
            st.pyplot(plt.gcf())
            plt.clf()

# Sidebar menu removing radio button, use session state for page
if "page" not in st.session_state:
    st.session_state.page = "landing"

if st.session_state.page == "landing":
    landing_page()
elif st.session_state.page == "visualizations":
    # Visualization selection sidebar
    vis_option = st.sidebar.selectbox("Choose Visualization Category", ("Matplotlib", "Seaborn"))
    if vis_option == "Matplotlib":
        matplotlib_visualizations(data)
    elif vis_option == "Seaborn":
        seaborn_visualizations(data)


