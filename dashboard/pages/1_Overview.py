import streamlit as st
import plotly.express as px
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
st.header('Dataset Overview')
st.write(df.head(10))
col1, col2, col3 = st.columns(3)
col1.metric('Total Transactions', len(df))
col2.metric('Total Claim Amount', f"${df['claim_amount'].sum():,.0f}")
col3.metric('Median Claim Amount', f"${df['claim_amount'].median():,.0f}")

st.subheader('Claim Amount Distribution')
fig = px.histogram(df, x='claim_amount', nbins=50)
st.plotly_chart(fig, use_container_width=True)

st.subheader('Claims by Category')
fig2 = px.bar(df['category'].value_counts().reset_index().rename(columns={'index':'category','category':'count'}), x='category', y='count')
st.plotly_chart(fig2, use_container_width=True)
