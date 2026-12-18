import pandas as pd
import numpy as np
FEATURES=['amount_log','hour','is_night','sender_tx_count','receiver_tx_count','sender_mean_amount','amount_vs_sender_mean','is_wire','is_cash','is_foreign','is_online']

def engineer(df):
    x=df.copy(); x['timestamp']=pd.to_datetime(x['timestamp'], errors='coerce'); x['amount']=pd.to_numeric(x['amount'],errors='coerce').fillna(0)
    x['hour']=x.timestamp.dt.hour.fillna(12); x['is_night']=x.hour.isin([0,1,2,3,4,5,23]).astype(int); x['amount_log']=np.log1p(x.amount)
    x['sender_tx_count']=x.groupby('sender_account')['transaction_id'].transform('count')
    x['receiver_tx_count']=x.groupby('receiver_account')['transaction_id'].transform('count')
    x['sender_mean_amount']=x.groupby('sender_account')['amount'].transform('mean').clip(lower=1)
    x['amount_vs_sender_mean']=x.amount/x.sender_mean_amount
    x['is_wire']=(x.transaction_type=='Wire').astype(int); x['is_cash']=(x.transaction_type=='Cash Deposit').astype(int)
    x['is_foreign']=(x.location!='IN').astype(int); x['is_online']=(x.channel.isin(['Online','Mobile'])).astype(int)
    return x
