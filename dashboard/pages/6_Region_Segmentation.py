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
st.header('Region Segmentation')
regions = df['region'].dropna().unique().tolist()
sel = st.selectbox('Select region', options=regions)
sub = df[df['region']==sel]
st.write('Summary for', sel)
st.write(sub.describe(include='all'))
fig = px.bar(sub.groupby('category')['claim_amount'].sum().reset_index(), x='category', y='claim_amount')
st.plotly_chart(fig, use_container_width=True)
