# UK Online Retail II - Data Analysis

## 📌 Project Overview

This project analyzes the UK Online Retail II dataset, which contains online retail transactions from a UK-based non-store online retailer between 2009 and 2011.

The goal of this project is to explore sales performance, products, customers, countries, and revenue trends, while identifying and handling data quality issues.

## 📊 Dataset

The dataset contains:

- 1,067,371 transaction records before cleaning
- 8 columns
- 43 countries
- 5,881 unique customers after cleaning

### Main Columns

| Column | Description |
|---|---|
| Invoice | Invoice/transaction number |
| StockCode | Product code |
| Description | Product description |
| Quantity | Number of products purchased |
| InvoiceDate | Date and time of transaction |
| Price | Unit price |
| Customer ID | Customer identifier |
| Country | Customer's country |

## 🧹 Data Cleaning

The dataset contained several data quality issues:

- Missing Customer IDs
- Missing product descriptions
- Duplicate records
- Cancelled invoices
- Negative quantities
- Zero-price records
- Negative prices
- Manual/adjustment records

These issues were investigated and handled before performing the analysis.

## 📈 Key Insights

### UK Market

The United Kingdom generated approximately **85.0%** of the filtered revenue.

### Best Revenue Month

**November 2011**

Revenue: **£1,503,867**

### Lowest Revenue Month

**February 2011**

Revenue: **£522,546**

### Top Product by Revenue

**REGENCY CAKESTAND 3 TIER**

Revenue: **£330,590**

### Customer Analysis

- Total customers: **5,881**
- Customers with more than one order: **4,255**
- One-time customers: **1,626**

The top 10 customers generated approximately **13.61%** of total revenue.

## 📊 Dashboard

An interactive Streamlit dashboard was developed to visualize:

- Revenue analysis
- Product performance
- Customer analysis
- Country performance
- Monthly revenue trends

## 🛠️ Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook

## 📁 Project Structure

```text
UK-Online-Retail-Data-Analysis/
│
├── app.py
├── requirements.txt
├── UK_Online_Retail_Analysis.ipynb
└── README.md
