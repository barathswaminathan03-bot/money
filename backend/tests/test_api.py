import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app import create_app

def test_summary_and_ml():
    c=create_app().test_client(); assert c.get('/api/dashboard/summary').status_code==200
    r=c.get('/api/ml/performance'); assert r.status_code==200 and 'recall' in r.get_json()
def test_invalid_transaction_is_rejected():
    r=create_app().test_client().post('/api/transactions/analyze',json={'amount':'nope'}); assert r.status_code==400
def test_prediction_uses_real_pipeline():
    p={'transaction_id':'CHECK1','sender_account':'ACCT0001','receiver_account':'ACCT0002','amount':9000,'transaction_type':'Wire','timestamp':'2026-04-01T02:00:00','location':'US','currency':'USD','channel':'Online'}
    r=create_app().test_client().post('/api/transactions/analyze',json=p); assert r.status_code==200 and 'risk_score' in r.get_json()['detection']
