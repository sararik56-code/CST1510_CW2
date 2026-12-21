
from pathlib import Path
import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    count_records,
    get_all_records,
    get_columns,
    search_records,
    load_csv
)
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")

conn = connect_database()

# Automatically initialise the records table if it is missing or empty
try:
    total_records = count_records(conn)
except Exception:
    total_records = 0

if total_records == 0:
    csv_file = Path(__file__).resolve().parents[1] / "DATA" / "raw.csv"

    if csv_file.exists():
        try:
            load_csv(conn, csv_file)
            st.success("COVID-19 dataset loaded successfully!")
        except Exception as e:
            conn.close()
            st.error(f"Could not load the dataset: {e}")
            st.stop()
    else:
        conn.close()
        st.error("DATA/raw.csv was not found in the deployed application.")
        st.stop()

# Display records
df = get_all_records(conn)

# Search
left, right = st.columns([1, 2])

search_column = left.selectbox(
    "Search in column", get_columns(conn)
)
search_text = right.text_input("Contains")

if search_text:
    df = search_records(conn, search_column, search_text)

# Sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)

df = df.sort_values(
    sort_column,
    ascending=not largest_first
)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)

conn.close()
