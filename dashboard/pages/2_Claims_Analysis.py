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
st.header('Claims Analysis')
st.subheader('Claims by Region and Status')
c = df.groupby(['region','claim_status']).size().reset_index(name='count')
fig = px.bar(c, x='region', y='count', color='claim_status', barmode='group')
st.plotly_chart(fig, use_container_width=True)

st.subheader('Top Merchants by Claim Amount')
m = df.groupby('merchant')['claim_amount'].sum().reset_index().sort_values('claim_amount', ascending=False).head(10)
fig2 = px.bar(m, x='merchant', y='claim_amount')
st.plotly_chart(fig2, use_container_width=True)
