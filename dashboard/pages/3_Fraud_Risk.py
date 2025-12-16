import streamlit as st
from pathlib import Path
from src.cleaning import load_data, basic_clean, impute_age
from src.features import add_time_features
from src.anomaly import detect_anomalies

DATA_PATH = Path("data/fsra_synthetic_transactions.csv")
@st.cache_data
def load_prep():
    df = load_data(DATA_PATH)
    df = basic_clean(df)
    df = impute_age(df)
    df = add_time_features(df)
    return df

df = load_prep()
st.header('Fraud & Anomaly Detection')
st.write('We use Isolation Forest to flag anomalous transactions (possible fraud/high-risk).')
features = [c for c in ['claim_amount','amount','payment_delay'] if c in df.columns]
if len(features) < 1:
    st.info('Not enough numeric features to run anomaly detection.')
else:
    out = detect_anomalies(df, features)
    st.write('Anomaly sample (first 20):')
    st.dataframe(out.sort_values('anomaly_flag', ascending=False).head(20))
    st.subheader('Anomaly counts by region')
    # join back region column
    out2 = out.join(df[['region']])
    agg = out2.groupby('region')['anomaly_flag'].sum().sort_values(ascending=False)
    st.write(agg)
