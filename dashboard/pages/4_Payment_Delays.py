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
st.header('Payment Delay Analysis')
if 'payment_delay' in df.columns:
    st.subheader('Distribution of payment delays')
    fig = px.histogram(df, x='payment_delay', nbins=40)
    st.plotly_chart(fig, use_container_width=True)
    st.subheader('Payment delay by category')
    fig2 = px.box(df, x='category', y='payment_delay')
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.info('payment_delay not available in dataset.')
