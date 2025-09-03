import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

st.set_page_config(page_title="E-Commerce Analytics (SQLite)", layout="wide")
st.title("📊 E-Commerce Analytics Dashboard")

engine = create_engine("sqlite:///ecommerce.db")

@st.cache_data(show_spinner=False)
def load_table(sql):
    with engine.connect() as conn:
        return pd.read_sql(sql, conn)

tabs = st.tabs(["Revenue Trend", "Top Products"])

with tabs[0]:
    st.subheader("Revenue Over Time (Daily)")
    df = load_table("SELECT order_date, SUM(quantity*unit_price) AS revenue FROM orders GROUP BY order_date ORDER BY order_date;")
    st.line_chart(df.set_index("order_date"))

with tabs[1]:
    st.subheader("Top Products by Revenue")
    df = load_table("SELECT product_id, SUM(quantity*unit_price) AS revenue FROM orders GROUP BY product_id ORDER BY revenue DESC LIMIT 10;")
    st.bar_chart(df.set_index("product_id")["revenue"])

st.caption("SQLite + Streamlit • Synthetic data for demo")
