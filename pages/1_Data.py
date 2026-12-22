import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records, search_records
from app_model.session import init_session, require_login

st.set_page_config(page_title="COVID-19 Data")

init_session()
require_login()

st.title("COVID-19 Dataset")

conn = connect_database()

df = get_all_records(conn)


st.write("Total records:", len(df))

# Search section
st.subheader("Search Records")

column = st.selectbox("Choose a column", df.columns)

search_text = st.text_input("Enter search term")

if search_text:
    df = search_records(conn, column, search_text)

# Sorting section
st.subheader("Sort Records")

sort_column = st.selectbox("Sort by", df.columns)

order = st.radio(
    "Sort order",
    ["Ascending", "Descending"]
)

df = df.sort_values(
    by=sort_column,
    ascending=(order == "Ascending")
)

st.dataframe(df, use_container_width=True)

st.download_button(
    label="Download Data as CSV",
    data=df.to_csv(index=False),
    file_name="covid19_data.csv",
    mime="text/csv"
)

conn.close()