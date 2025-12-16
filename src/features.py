
import pandas as pd

def add_time_features(df):
    df = df.copy()
    if 'transaction_date' in df.columns:
        df['transaction_date'] = pd.to_datetime(df['transaction_date'], errors='coerce')
        df['tx_year'] = df['transaction_date'].dt.year
        df['tx_month'] = df['transaction_date'].dt.month
        df['tx_day'] = df['transaction_date'].dt.day
        df['tx_hour'] = df['transaction_date'].dt.hour
        df['tx_dow'] = df['transaction_date'].dt.dayofweek
    if 'payment_date' in df.columns and 'transaction_date' in df.columns:
        df['payment_date'] = pd.to_datetime(df['payment_date'], errors='coerce')
        df['payment_delay'] = (df['payment_date'] - df['transaction_date']).dt.days
    if 'claim_amount' in df.columns:
        df['claim_severity'] = pd.cut(df['claim_amount'],
                                      bins=[-1,1000,10000,100000, df['claim_amount'].max()+1],
                                      labels=['low','medium','high','catastrophic'])
    if 'claimant_age' in df.columns:
        df['age_bucket'] = pd.cut(df['claimant_age'], bins=[0,25,35,50,65,120],
                                  labels=['<25','25-34','35-49','50-64','65+'])
    return df
