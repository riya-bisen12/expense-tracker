# Personal Expense Analytics & Tracking Dashboard

**Live Demo:** [Open Expense Tracker App](https://riya-expense-tracker.streamlit.app)

An end-to-end personal finance and expense analytics web application built using **Python, SQLite, Pandas, and Streamlit**. Designed to record daily transactions in a relational database, compute real-time spending KPIs, visualize category-wise expenses, and export clean CSV reports for external analysis.

## Key Features
* **Persistent SQL Storage:** Uses a relational SQLite database (`expenses.db`) with parameterized SQL queries (`CREATE TABLE`, `INSERT INTO`, `SELECT`) to store and retrieve transaction records.
* **Real-Time KPI Metrics:** Automatically calculates Total Spend, Highest Spend Category, and Total Transactions using Pandas aggregations.
* **Interactive Data Visualization:** Displays category-wise spending bar charts and searchable transaction tables.
* **CSV Data Export:** Allows one-click download of structured transaction data compatible with Excel and SQL workflows.

## Tech Stack
* **Language:** Python
* **Database:** SQLite (`sqlite3`, SQL)
* **Data Analysis:** Pandas
* **Frontend & Dashboard:** Streamlit
* **Deployment:** GitHub & Streamlit Community Cloud

## Database Schema
```sql
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    expense_date TEXT,
    title TEXT,
    category TEXT,
    payment_mode TEXT,
    amount REAL
);
