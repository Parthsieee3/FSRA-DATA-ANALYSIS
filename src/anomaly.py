
from sklearn.ensemble import IsolationForest

def detect_anomalies(df, features, contamination=0.01):
    df2 = df[features].dropna()
    iso = IsolationForest(contamination=contamination, random_state=42)
    iso.fit(df2)
    preds = iso.predict(df2)
    out = df2.copy()
    out['anomaly'] = preds
    out['anomaly_flag'] = out['anomaly'].apply(lambda x: 1 if x==-1 else 0)
    return out
