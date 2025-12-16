
import pandas as pd
from pathlib import Path

def load_data(path):
    path = Path(path)
    df = pd.read_csv(path)
    return df

def basic_clean(df):
    df = df.copy()
    df.columns = [c.strip() for c in df.columns]
    for col in ['transaction_date','payment_date']:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
    for col in ['amount','claim_amount','claimant_age']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    if 'currency' in df.columns:
        df['currency'] = df['currency'].fillna('CAD')
    for col in ['region','category','transaction_type','claim_status','merchant']:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
    return df

def impute_age(df):
    df = df.copy()
    if 'claimant_age' in df.columns:
        if 'region' in df.columns:
            med = df.groupby('region')['claimant_age'].median()
            df['claimant_age'] = df.apply(lambda r: med.get(r['region']) if pd.isna(r['claimant_age']) else r['claimant_age'], axis=1)
            df['claimant_age'] = df['claimant_age'].fillna(df['claimant_age'].median())
        else:
            df['claimant_age'] = df['claimant_age'].fillna(df['claimant_age'].median())
    return df
