# COVID-19 Data Analysis App

A Streamlit application for exploring and analysing COVID-19 data. It is designed for users who want to view records, explore statistics and ask AI questions about the dataset.

**Data:** COVID-19 data from the disease.sh API: https://disease.sh/v3/covid-19/countries

## Run it

```bash
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```