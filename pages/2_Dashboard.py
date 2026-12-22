import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import init_session, require_login

st.set_page_config(page_title="COVID-19 Dashboard")

init_session()
require_login()

st.title("COVID-19 Dashboard")

conn = connect_database()
df = get_all_records(conn)

st.write("Total records:", len(df))

st.subheader("COVID-19 Overview")

col1, col2 = st.columns(2)

col1.metric("Total Cases", f"{df['cases'].sum():,.0f}")
col2.metric("Total Deaths", f"{df['deaths'].sum():,.0f}")

col3, col4 = st.columns(2)

col3.metric("Total Recovered", f"{df['recovered'].sum():,.0f}")
col4.metric("Active Cases", f"{df['active'].sum():,.0f}")

st.subheader("Country Analysis")

countries = sorted(df["country"].dropna().unique())

selected_country = st.selectbox(
    "Select a country",
    countries
)

country_data = df[df["country"] == selected_country]

st.write("Selected country:", selected_country)

st.write("Cases:", country_data["cases"].sum())
st.write("Deaths:", country_data["deaths"].sum())
st.write("Recovered:", country_data["recovered"].sum())
st.write("Active:", country_data["active"].sum())


st.subheader("Continent Analysis")

continents = sorted(df["continent"].dropna().unique())

selected_continent = st.selectbox(
    "Select a continent",
    continents
)

continent_data = df[df["continent"] == selected_continent]

st.write("Total cases:", continent_data["cases"].sum())
st.write("Total deaths:", continent_data["deaths"].sum())
st.write("Total recovered:", continent_data["recovered"].sum())
st.write("Total active cases:", continent_data["active"].sum())

st.subheader("COVID-19 Cases by Continent")

continent_cases = (
    df.groupby("continent")["cases"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(continent_cases)

st.subheader("COVID-19 Rates")

total_cases = df["cases"].sum()
total_deaths = df["deaths"].sum()
total_recovered = df["recovered"].sum()

if total_cases > 0:
    death_rate = (total_deaths / total_cases) * 100
    recovery_rate = (total_recovered / total_cases) * 100
else:
    death_rate = 0
    recovery_rate = 0

col1, col2 = st.columns(2)

col1.metric("Death Rate", f"{death_rate:.2f}%")
col2.metric("Recovery Rate", f"{recovery_rate:.2f}%")

st.subheader("COVID-19 Cases by Country")

top_countries = df.nlargest(10, "cases")

st.bar_chart(
    top_countries,
    x="country",
    y="cases"
)

st.subheader("Dataset Summary")

st.write("Number of rows:", df.shape[0])
st.write("Number of columns:", df.shape[1])

st.subheader("Numerical Statistics")

st.write(df.describe())

conn.close()
