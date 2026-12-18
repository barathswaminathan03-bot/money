"""Deterministic educational transaction generator; synthetic data is not real AML evidence."""
from pathlib import Path
import numpy as np
import pandas as pd

def generate_transactions(n=1800, seed=42):
    rng = np.random.default_rng(seed); accounts = [f'ACCT{n:04d}' for n in range(1, 181)]
    base = pd.Timestamp('2026-01-01')
    rows=[]; types=['Transfer','Card','Wire','Cash Deposit','ACH']; locations=['IN','US','GB','SG','AE']
    for i in range(n):
        suspicious = rng.random() < .14
        sender = rng.choice(accounts); receiver = rng.choice([a for a in accounts if a != sender])
        amount = float(rng.lognormal(7.0 if suspicious else 5.4, .95 if suspicious else .7))
        if suspicious and rng.random() < .45: amount = float(rng.choice([9700, 9850, 9900, 9990]) + rng.normal(0, 35))
        hour = int(rng.choice([0,1,2,3,4,23]) if suspicious and rng.random()<.5 else rng.integers(7,22))
        rows.append({'transaction_id':f'TXN{i+1:06d}','sender_account':sender,'receiver_account':receiver,
          'amount':round(max(amount,10),2),'transaction_type':rng.choice(types, p=[.35,.25,.12,.12,.16]),
          'timestamp':base+pd.Timedelta(days=int(rng.integers(0,180)),hours=hour,minutes=int(rng.integers(0,60))),
          'location':rng.choice(locations, p=[.70,.12,.06,.06,.06]),'currency':'USD','channel':rng.choice(['Online','Branch','ATM','Mobile'],p=[.42,.18,.12,.28]),'is_suspicious':int(suspicious)})
    df=pd.DataFrame(rows).sort_values('timestamp').reset_index(drop=True)
    # inject linked rapid/circular motion examples while preserving deterministic labels
    for j in range(0, min(60,n-2),3):
        a,b,c=accounts[j%len(accounts)],accounts[(j+1)%len(accounts)],accounts[(j+2)%len(accounts)]
        for k,(x,y) in enumerate([(a,b),(b,c),(c,a)]):
            idx=j+k; df.loc[idx,['sender_account','receiver_account','amount','timestamp','is_suspicious']]=[x,y,25000+j*4,base+pd.Timedelta(days=j,hours=k),1]
    return df

if __name__ == '__main__':
    target=Path(__file__).resolve().parents[2]/'backend'/'data'/'transactions.csv'; generate_transactions().to_csv(target,index=False); print(target)
