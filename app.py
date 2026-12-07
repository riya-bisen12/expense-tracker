import sqlite3
import pandas as pd
import streamlit as st
from datetime import date

# 1. Database Setup (SQLite)
conn = sqlite3.connect("expenses.db", check_same_thread=False)
c = conn.cursor()
c.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        expense_date TEXT,
        title TEXT,
        category TEXT,
        payment_mode TEXT,
        amount REAL
    )
""")
conn.commit()

# 2. Page Setup
st.set_page_config(page_title="Expense Tracker", layout="wide")
st.title("Personal Expense Tracker")

# 3. Sidebar Form to Add New Expense
st.sidebar.header("Add New Expense")
with st.sidebar.form("expense_form", clear_on_submit=True):
    exp_date = st.date_input("Date", date.today())
    title = st.text_input("Description (e.g., Lunch, Metro, Books)")
    category = st.selectbox("Category", ["Food", "Transport", "Bills & Recharge", "Shopping", "Education", "Other"])
    payment_mode = st.selectbox("Payment Mode", ["UPI", "Cash", "Debit/Credit Card"])
    amount = st.number_input("Amount (₹)", min_value=1.0, step=10.0)
    submitted = st.form_submit_button("Save Expense")

    if submitted and title:
        c.execute(
            "INSERT INTO expenses (expense_date, title, category, payment_mode, amount) VALUES (?, ?, ?, ?, ?)",
            (str(exp_date), title, category, payment_mode, amount)
        )
        conn.commit()
        st.sidebar.success("Expense added!")

# 4. Fetch Data using SQL
df = pd.read_sql_query("SELECT * FROM expenses ORDER BY expense_date DESC", conn)

if df.empty:
    st.info("No expenses recorded yet. Use the sidebar on the left to add your first expense!")
else:
    # 5. KPI Summary Row
    total_spent = df["amount"].sum()
    top_category = df.groupby("category")["amount"].sum().idxmax()
    total_txns = len(df)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Spent", f"₹{total_spent:,.2f}")
    col2.metric("Highest Spend Category", top_category)
    col3.metric("Total Transactions", total_txns)

    st.divider()

    # 6. Visual Charts & Category Summary
    chart_col, table_col = st.columns([1, 1])

    with chart_col:
        st.subheader("Spending by Category")
        cat_summary = df.groupby("category")["amount"].sum()
        st.bar_chart(cat_summary)

    with table_col:
        st.subheader("Recent Transactions")
        st.dataframe(df[["expense_date", "title", "category", "payment_mode", "amount"]], use_container_width=True)

    # 7. Export for Power BI / Excel
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download Data as CSV", data=csv, file_name="my_expenses.csv", mime="text/csv")