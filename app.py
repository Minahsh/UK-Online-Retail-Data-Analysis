import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="UK Online Retail Analytics",
    page_icon="🛍️",
    layout="wide"
)


# =========================================================
# LOAD DATA
# =========================================================

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "online_retail_II_cleaned.csv"


@st.cache_data
def load_data():

    df = pd.read_csv(DATA_FILE)

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    if "Revenue" not in df.columns:
        df["Revenue"] = df["Quantity"] * df["Price"]

    return df


df = load_data()


# =========================================================
# TITLE
# =========================================================

st.title("🛍️ UK Online Retail Analytics Dashboard")

st.markdown(
    """
    **Interactive analysis of sales performance, products,
    customers, and countries.**
    """
)

st.markdown("---")


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.header("🔎 Dashboard Filters")


# Country
countries = sorted(df["Country"].dropna().unique())

selected_countries = st.sidebar.multiselect(
    "Country",
    countries
)


# Date
min_date = df["InvoiceDate"].min().date()
max_date = df["InvoiceDate"].max().date()

selected_dates = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)


# =========================================================
# FILTER DATA
# =========================================================

filtered_df = df.copy()


if selected_countries:

    filtered_df = filtered_df[
        filtered_df["Country"].isin(selected_countries)
    ]


if len(selected_dates) == 2:

    start_date = pd.Timestamp(selected_dates[0])

    end_date = (
        pd.Timestamp(selected_dates[1])
        + pd.Timedelta(days=1)
    )

    filtered_df = filtered_df[
        (filtered_df["InvoiceDate"] >= start_date)
        &
        (filtered_df["InvoiceDate"] < end_date)
    ]


# =========================================================
# KPI CALCULATIONS
# =========================================================

total_revenue = filtered_df["Revenue"].sum()

total_quantity = filtered_df["Quantity"].sum()

unique_customers = filtered_df["Customer ID"].nunique()

unique_orders = filtered_df["Invoice"].nunique()


# =========================================================
# KPI CARDS
# =========================================================

col1, col2, col3, col4 = st.columns(4)


col1.metric(
    "💷 Total Revenue",
    f"£{total_revenue:,.0f}"
)


col2.metric(
    "📦 Quantity Sold",
    f"{total_quantity:,}"
)


col3.metric(
    "👥 Customers",
    f"{unique_customers:,}"
)


col4.metric(
    "🧾 Orders",
    f"{unique_orders:,}"
)


st.markdown("---")


# =========================================================
# EXECUTIVE INSIGHTS
# =========================================================

st.subheader("💡 Key Insights")


# UK revenue share
uk_revenue = (
    filtered_df[
        filtered_df["Country"] == "United Kingdom"
    ]["Revenue"].sum()
)

if total_revenue != 0:

    uk_percentage = (
        uk_revenue / total_revenue
    ) * 100

else:

    uk_percentage = 0


# Monthly revenue
monthly_revenue = (
    filtered_df
    .set_index("InvoiceDate")
    .resample("ME")["Revenue"]
    .sum()
)


if len(monthly_revenue) > 0:

    highest_month = monthly_revenue.idxmax()
    highest_month_revenue = monthly_revenue.max()

    lowest_month = monthly_revenue.idxmin()
    lowest_month_revenue = monthly_revenue.min()

else:

    highest_month = None
    highest_month_revenue = 0
    lowest_month = None
    lowest_month_revenue = 0


# Top product
product_data = filtered_df.dropna(
    subset=["Description"]
)

operational_items = [
    "Manual",
    "POSTAGE",
    "DOTCOM POSTAGE"
]

product_data = product_data[
    ~product_data["Description"].isin(
        operational_items
    )
]


if len(product_data) > 0:

    top_product = (
        product_data
        .groupby("Description")["Revenue"]
        .sum()
        .idxmax()
    )

    top_product_revenue = (
        product_data
        .groupby("Description")["Revenue"]
        .sum()
        .max()
    )

else:

    top_product = "N/A"
    top_product_revenue = 0


# Display insights

c1, c2, c3 = st.columns(3)


with c1:

    st.info(
        f"""
        **🇬🇧 UK Market**

        The United Kingdom generates
        **{uk_percentage:.1f}%**
        of the filtered revenue.
        """
    )


with c2:

    if highest_month is not None:

        st.success(
            f"""
            **📈 Best Month**

            {highest_month.strftime('%B %Y')}

            Revenue:
            **£{highest_month_revenue:,.0f}**
            """
        )


with c3:

    st.warning(
        f"""
        **🏆 Top Product**

        {top_product}

        Revenue:
        **£{top_product_revenue:,.0f}**
        """
    )


st.markdown("---")


# =========================================================
# TABS
# =========================================================

tab1, tab2, tab3 = st.tabs(
    [
        "📈 Revenue",
        "🛍️ Products",
        "👥 Customers"
    ]
)


# =========================================================
# TAB 1 - REVENUE
# =========================================================

with tab1:

    st.header("📈 Revenue Analysis")


    col1, col2 = st.columns(2)


    # -----------------------------------------------------
    # COUNTRY REVENUE
    # -----------------------------------------------------

    with col1:

        country_revenue = (
            filtered_df
            .groupby("Country")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .sort_values()
        )


        fig_country = px.bar(
            country_revenue,
            orientation="h",
            title="Top 10 Countries by Revenue",
            labels={
                "value": "Revenue (£)",
                "Country": "Country"
            }
        )


        st.plotly_chart(
            fig_country,
            use_container_width=True
        )


    # -----------------------------------------------------
    # MONTHLY REVENUE
    # -----------------------------------------------------

    with col2:

        monthly_chart = (
            filtered_df
            .set_index("InvoiceDate")
            .resample("ME")["Revenue"]
            .sum()
            .reset_index()
        )


        fig_monthly = px.line(
            monthly_chart,
            x="InvoiceDate",
            y="Revenue",
            title="Monthly Revenue Trend",
            markers=True,
            labels={
                "InvoiceDate": "Month",
                "Revenue": "Revenue (£)"
            }
        )


        st.plotly_chart(
            fig_monthly,
            use_container_width=True
        )


    # -----------------------------------------------------
    # BEST / WORST MONTH
    # -----------------------------------------------------

    col1, col2 = st.columns(2)


    with col1:

        st.metric(
            "📈 Highest Revenue Month",
            highest_month.strftime("%B %Y")
            if highest_month is not None
            else "N/A",
            f"£{highest_month_revenue:,.0f}"
        )


    with col2:

        st.metric(
            "📉 Lowest Revenue Month",
            lowest_month.strftime("%B %Y")
            if lowest_month is not None
            else "N/A",
            f"£{lowest_month_revenue:,.0f}"
        )


# =========================================================
# TAB 2 - PRODUCTS
# =========================================================

with tab2:

    st.header("🛍️ Product Analysis")


    col1, col2 = st.columns(2)


    # -----------------------------------------------------
    # TOP PRODUCTS BY REVENUE
    # -----------------------------------------------------

    with col1:

        top_products_revenue = (
            product_data
            .groupby("Description")["Revenue"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .sort_values()
        )


        fig_product_revenue = px.bar(
            top_products_revenue,
            orientation="h",
            title="Top 10 Products by Revenue",
            labels={
                "value": "Revenue (£)",
                "Description": "Product"
            }
        )


        st.plotly_chart(
            fig_product_revenue,
            use_container_width=True
        )


    # -----------------------------------------------------
    # TOP PRODUCTS BY QUANTITY
    # -----------------------------------------------------

    with col2:

        top_products_quantity = (
            product_data
            .groupby("Description")["Quantity"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .sort_values()
        )


        fig_product_quantity = px.bar(
            top_products_quantity,
            orientation="h",
            title="Top 10 Products by Quantity Sold",
            labels={
                "value": "Quantity",
                "Description": "Product"
            }
        )


        st.plotly_chart(
            fig_product_quantity,
            use_container_width=True
        )


# =========================================================
# TAB 3 - CUSTOMERS
# =========================================================

with tab3:

    st.header("👥 Customer Analysis")


    customer_df = filtered_df.dropna(
        subset=["Customer ID"]
    ).copy()


    # -----------------------------------------------------
    # TOP CUSTOMERS
    # -----------------------------------------------------

    top_customers = (
        customer_df
        .groupby("Customer ID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
    )


    fig_customers = px.bar(
        top_customers,
        orientation="h",
        title="Top 10 Customers by Revenue",
        labels={
            "value": "Revenue (£)",
            "Customer ID": "Customer ID"
        }
    )


    st.plotly_chart(
        fig_customers,
        use_container_width=True
    )


    # -----------------------------------------------------
    # REPEAT VS ONE-TIME CUSTOMERS
    # -----------------------------------------------------

    customer_orders = (
        customer_df
        .groupby("Customer ID")["Invoice"]
        .nunique()
    )


    repeat_customers = (
        customer_orders > 1
    ).sum()


    one_time_customers = (
        customer_orders == 1
    ).sum()


    customer_type = pd.DataFrame(
        {
            "Customer Type": [
                "Repeat Customers",
                "One-Time Customers"
            ],

            "Customers": [
                repeat_customers,
                one_time_customers
            ]
        }
    )


    fig_customer_type = px.pie(
        customer_type,
        names="Customer Type",
        values="Customers",
        title="Repeat vs One-Time Customers"
    )


    st.plotly_chart(
        fig_customer_type,
        use_container_width=True
    )


    # Customer insight

    total_customers = (
        repeat_customers + one_time_customers
    )


    if total_customers > 0:

        repeat_percentage = (
            repeat_customers / total_customers
        ) * 100

    else:

        repeat_percentage = 0


    st.info(
        f"""
        **Customer Retention Insight**

        {repeat_customers:,} customers made more than one order,
        representing approximately **{repeat_percentage:.1f}%**
        of customers.
        """
    )


# =========================================================
# DOWNLOAD FILTERED DATA
# =========================================================

st.markdown("---")

st.subheader("📥 Download Filtered Data")


csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")


st.download_button(
    label="Download CSV",
    data=csv_data,
    file_name="filtered_retail_data.csv",
    mime="text/csv"
)


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "UK Online Retail II | Data Analysis Project"
)