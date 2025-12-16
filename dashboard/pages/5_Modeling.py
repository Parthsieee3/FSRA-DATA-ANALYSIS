import streamlit as st
from pathlib import Path
import pandas as pd

from src.cleaning import load_data, basic_clean, impute_age
from src.features import add_time_features
from src.modelling import simple_train, save_model

DATA_PATH = Path("data/fsra_synthetic_transactions.csv")

@st.cache_data
def load_prep():
    df = load_data(DATA_PATH)
    df = basic_clean(df)
    df = impute_age(df)
    df = add_time_features(df)
    return df

df = load_prep()

st.header("Modeling & Prediction (Settled vs Not Settled)")

# Create target
df["target"] = df["claim_status"].apply(
    lambda x: 0 if str(x).strip().lower() == "settled" else 1
)

# Verify classes
st.subheader("Class Distribution")
st.write(df["target"].value_counts())

# Feature selection
features = [col for col in ["amount", "claim_amount", "claimant_age", "payment_delay"] if col in df.columns]

st.subheader("Selected Features")
st.write(features)

if len(df["target"].unique()) < 2:
    st.error("❌ Cannot train model — dataset contains only ONE class after filtering.")
else:
    model, metrics, test_data = simple_train(df, features, target_col="target")

    st.subheader("Model Performance")
    st.write(metrics)

    # Save model
    save_path = Path(__file__).parents[1] / "models" / "rf_model.joblib"
    save_model(model, save_path)
    st.success(f"Model saved to: {save_path}")

    st.subheader("Feature Importance")
    try:
        importances = model.feature_importances_
        fi = dict(zip(features, importances))
        st.write(fi)
    except:
        st.info("Feature importances not available for this model.")
