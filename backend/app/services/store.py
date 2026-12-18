from pathlib import Path
import json, pandas as pd
from config import DATA_DIR
from .ml_service import predict

def _json(name, default):
    p=DATA_DIR/name
    if not p.exists(): p.write_text(json.dumps(default,indent=2))
    return json.loads(p.read_text())
def _save(name,data): (DATA_DIR/name).write_text(json.dumps(data,indent=2,default=str))
def transactions():
    p=DATA_DIR/'transactions.csv'
    if not p.exists(): from ml.training.train import train; train()
    return pd.read_csv(p)
def enriched():
    df=transactions(); results=predict(df.to_dict('records'))
    for key in ['risk_score','risk_category','classification','anomaly_classification','indicators']:
        df[key]=[r[key] for r in results]
    return df,results
def alerts():
    stored=_json('alerts.json',[])
    if not stored:
        df,outs=enriched(); flagged=df[df.risk_score>=50]
        stored=[{'alert_id':f'ALT{i+1:05d}','transaction_id':r.transaction_id,'sender_account':r.sender_account,'receiver_account':r.receiver_account,'risk_score':r.risk_score,'risk_category':r.risk_category,'detection_reason':'; '.join(r.indicators),'generated_timestamp':str(r.timestamp),'status':'New','priority':r.risk_category} for i,(r,_) in enumerate(zip(flagged.itertuples(),[0]*len(flagged)))]
        _save('alerts.json',stored)
    return stored
def update_alert(alert_id, changes):
    rows=alerts(); hit=next((x for x in rows if x['alert_id']==alert_id),None)
    if not hit:return None
    for k in ('status','priority'):
        if k in changes: hit[k]=changes[k]
    _save('alerts.json',rows); return hit
def investigations(): return _json('investigations.json',[])
def save_investigation(payload, iid=None):
    rows=investigations()
    if iid:
        obj=next((x for x in rows if x['investigation_id']==iid),None)
        if not obj:return None
        for k in ('status','notes','findings','title'): 
            if k in payload: obj[k]=payload[k]
    else:
        obj={'investigation_id':f'INV{len(rows)+1:05d}','transaction_id':payload['transaction_id'],'title':payload.get('title','Transaction review'),'status':'Open','notes':payload.get('notes',''),'findings':payload.get('findings','')}; rows.append(obj)
    _save('investigations.json',rows); return obj
