import streamlit as st
from pathlib import Path
from src.cleaning import load_data, basic_clean, impute_age
from src.features import add_time_features

DATA_PATH = Path("data/fsra_synthetic_transactions.csv")

@st.cache_data
def load_prep():
    df = load_data(DATA_PATH)
    df = basic_clean(df)
    df = impute_age(df)
    df = add_time_features(df)
    return df

df = load_prep()
st.header('Data Export')
csv = df.to_csv(index=False).encode('utf-8')
st.download_button('Download cleaned CSV', csv, 'fsra_cleaned.csv', 'text/csv')
