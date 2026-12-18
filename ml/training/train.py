from pathlib import Path
import json, joblib
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix
from ml.dataset.generate import generate_transactions
from ml.feature_engineering.features import engineer, FEATURES

ROOT=Path(__file__).resolve().parents[2]; DATA=ROOT/'backend'/'data'; MODELS=ROOT/'backend'/'models'
def train():
    DATA.mkdir(exist_ok=True); MODELS.mkdir(exist_ok=True); raw=generate_transactions(); raw.to_csv(DATA/'transactions.csv',index=False)
    df=engineer(raw); X=df[FEATURES]; y=df.is_suspicious
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
    rf=RandomForestClassifier(n_estimators=160,max_depth=11,min_samples_leaf=3,class_weight='balanced',random_state=42,n_jobs=-1).fit(Xtr,ytr)
    iso=IsolationForest(n_estimators=160,contamination=.14,random_state=42).fit(Xtr[ytr==0])
    pred=rf.predict(Xte); p,r,f,_=precision_recall_fscore_support(yte,pred,average='binary',zero_division=0)
    metrics={'dataset':'synthetic test split (25%)','accuracy':round(accuracy_score(yte,pred),3),'precision':round(p,3),'recall':round(r,3),'f1':round(f,3),'confusion_matrix':confusion_matrix(yte,pred).tolist(),'test_records':int(len(yte)),'isolation_anomaly_rate':round(float((iso.predict(Xte)==-1).mean()),3),'feature_importance':dict(sorted(zip(FEATURES,rf.feature_importances_),key=lambda x:-x[1]))}
    joblib.dump(rf,MODELS/'random_forest.joblib'); joblib.dump(iso,MODELS/'isolation_forest.joblib'); (MODELS/'metrics.json').write_text(json.dumps(metrics,indent=2)); return metrics
if __name__=='__main__': print(json.dumps(train(),indent=2))
