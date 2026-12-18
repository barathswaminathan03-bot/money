from pathlib import Path
import json, joblib, numpy as np, pandas as pd
from config import MODEL_DIR, RISK_WEIGHTS, RISK_THRESHOLDS
from ml.feature_engineering.features import engineer, FEATURES
from ml.training.train import train

def ensure_models():
    if not (MODEL_DIR/'random_forest.joblib').exists(): train()
    return joblib.load(MODEL_DIR/'random_forest.joblib'),joblib.load(MODEL_DIR/'isolation_forest.joblib')
def predict(raw):
    rf,iso=ensure_models(); frame=engineer(pd.DataFrame(raw if isinstance(raw,list) else [raw])); X=frame[FEATURES]
    probs=rf.predict_proba(X)[:,1]; raw_anomaly=-iso.score_samples(X)
    # Score normalization uses training-independent bounded percentile-like calibration, not probability.
    anomaly_norm=np.clip((raw_anomaly-.35)/.35,0,1); risks=100*(RISK_WEIGHTS['classifier']*probs+RISK_WEIGHTS['anomaly']*anomaly_norm)
    importance=dict(zip(FEATURES,rf.feature_importances_)); results=[]
    for idx,row in frame.iterrows():
        risk=round(float(risks[idx]),1); category=next(c for cutoff,c in RISK_THRESHOLDS if risk>=cutoff); indicators=[]
        if row.amount_vs_sender_mean>3: indicators.append('Rule: amount is over 3× this sender’s observed average.')
        if row.is_night: indicators.append('Rule: transaction occurred during unusual overnight hours.')
        if row.is_foreign: indicators.append('Rule: transaction location is outside the primary domestic region.')
        if iso.predict(X.iloc[[idx]])[0]==-1: indicators.append('Model: Isolation Forest found an atypical feature pattern.')
        contributions=sorted(([{'feature':f,'value':round(float(row[f]),3),'importance':round(float(importance[f]),4)} for f in FEATURES]),key=lambda x: -(x['importance']*abs(x['value'])))[:4]
        results.append({'random_forest_probability':round(float(probs[idx]),4),'classification':'Suspicious' if probs[idx]>=.5 else 'Legitimate','anomaly_score':round(float(raw_anomaly[idx]),4),'anomaly_classification':'Anomalous' if iso.predict(X.iloc[[idx]])[0]==-1 else 'Normal','risk_score':risk,'risk_category':category,'priority':category,'indicators':indicators or ['Model: no explicit rule indicator; risk is based on learned feature pattern.'],'feature_contributions':contributions})
    return results
def performance():
    ensure_models(); return json.loads((MODEL_DIR/'metrics.json').read_text())
