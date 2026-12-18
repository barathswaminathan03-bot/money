from flask import Blueprint, jsonify, request, send_file
from werkzeug.utils import secure_filename
from pathlib import Path
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import pandas as pd, uuid
from config import UPLOAD_DIR, DATA_DIR
from app.services.store import transactions,enriched,alerts,update_alert,investigations,save_investigation
from app.services.ml_service import predict,performance
api=Blueprint('api',__name__)
def ok(data, status=200): return jsonify(data),status
def filtered_df():
    df,_=enriched(); q=request.args.get('q','').lower(); risk=request.args.get('risk'); typ=request.args.get('type')
    if q: df=df[df.transaction_id.str.lower().str.contains(q)|df.sender_account.str.lower().str.contains(q)|df.receiver_account.str.lower().str.contains(q)]
    if risk: df=df[df.risk_category==risk]
    if typ: df=df[df.transaction_type==typ]
    return df
@api.get('/dashboard/summary')
def dashboard_summary():
    df=filtered_df(); total=len(df); return ok({'total_transactions':total,'suspicious_transactions':int((df.classification=='Suspicious').sum()),'high_risk_transactions':int((df.risk_score>=50).sum()),'critical_alerts':int((df.risk_category=='Critical').sum()),'total_transaction_value':round(float(df.amount.sum()),2),'detection_rate':round(float((df.classification=='Suspicious').mean()*100 if total else 0),2)})
@api.get('/dashboard/analytics')
def analytics():
    df=filtered_df(); df['date']=pd.to_datetime(df.timestamp).dt.strftime('%Y-%m-%d');
    return ok({'volume':df.groupby('date').size().tail(30).reset_index(name='count').to_dict('records'),'risk_distribution':df.risk_category.value_counts().reindex(['Low','Medium','High','Critical'],fill_value=0).rename_axis('name').reset_index(name='value').to_dict('records'),'types':df.transaction_type.value_counts().rename_axis('name').reset_index(name='value').to_dict('records'),'recent':df.sort_values('timestamp',ascending=False).head(10).to_dict('records')})
@api.get('/transactions')
def list_transactions():
    df=filtered_df(); sort=request.args.get('sort','timestamp'); direction=request.args.get('direction','desc'); page=max(1,int(request.args.get('page',1))); size=min(100,max(1,int(request.args.get('size',25))))
    if sort in df.columns: df=df.sort_values(sort,ascending=direction=='asc')
    return ok({'items':df.iloc[(page-1)*size:page*size].to_dict('records'),'total':len(df),'page':page,'size':size})
@api.get('/transactions/<transaction_id>')
def transaction_detail(transaction_id):
    df,outs=enriched(); matches=df[df.transaction_id==transaction_id]
    if matches.empty:return ok({'error':'Transaction not found.'},404)
    row=matches.iloc[0].to_dict(); ix=matches.index[0]; related=df[(df.sender_account.isin([row['sender_account'],row['receiver_account']]))|(df.receiver_account.isin([row['sender_account'],row['receiver_account']]))].head(12).to_dict('records'); return ok({'transaction':row,'detection':outs[ix],'related_transactions':related,'recommendation':'Prioritize review when risk is High or Critical; indicators are investigatory signals only.'})
@api.post('/transactions/analyze')
def analyze():
    payload=request.get_json(silent=True)
    required={'transaction_id','sender_account','receiver_account','amount','transaction_type','timestamp','location','currency','channel'}
    if not isinstance(payload,dict) or required-payload.keys():return ok({'error':'Missing required transaction fields.'},400)
    try: payload['amount']=float(payload['amount'])
    except (TypeError,ValueError):return ok({'error':'amount must be numeric.'},400)
    return ok({'transaction_id':payload['transaction_id'],'detection':predict(payload)[0]})
@api.get('/ml/status')
def ml_status(): return ok({'status':'ready','strategy':'60% Random Forest suspicious probability + 40% normalized Isolation Forest anomaly score'})
@api.post('/ml/predict')
def ml_predict():
    payload=request.get_json(silent=True); 
    if not isinstance(payload,(dict,list)):return ok({'error':'Expected a transaction object or list.'},400)
    return ok({'results':predict(payload)})
@api.get('/ml/performance')
def ml_performance(): return ok(performance())
@api.get('/alerts')
def list_alerts():
    q=request.args.get('q','').lower(); risk=request.args.get('risk'); rows=alerts(); rows=[x for x in rows if (not risk or x['risk_category']==risk) and (not q or q in str(x).lower())]; return ok({'items':rows,'total':len(rows)})
@api.patch('/alerts/<alert_id>')
def patch_alert(alert_id):
    item=update_alert(alert_id,request.get_json(silent=True) or {}); return ok(item if item else {'error':'Alert not found.'},200 if item else 404)
@api.get('/investigations')
def get_investigations(): return ok({'items':investigations()})
@api.post('/investigations')
def create_investigation():
    p=request.get_json(silent=True) or {}; return ok(save_investigation(p),201) if p.get('transaction_id') else ok({'error':'transaction_id is required.'},400)
@api.patch('/investigations/<iid>')
def patch_investigation(iid):
    x=save_investigation(request.get_json(silent=True) or {},iid); return ok(x if x else {'error':'Investigation not found.'},200 if x else 404)
@api.get('/network')
@api.get('/network/<account_id>')
def network(account_id=None):
    df,_=enriched();
    if account_id: df=df[(df.sender_account==account_id)|(df.receiver_account==account_id)]
    nodes=sorted(set(df.sender_account)|set(df.receiver_account)); return ok({'nodes':[{'id':x,'risk':'High' if (df[(df.sender_account==x)|(df.receiver_account==x)].risk_score>=50).any() else 'Low'} for x in nodes],'edges':[{'id':r.transaction_id,'source':r.sender_account,'target':r.receiver_account,'amount':r.amount,'risk':r.risk_category} for r in df.itertuples()]})
@api.post('/upload')
def upload():
    f=request.files.get('file'); required={'transaction_id','sender_account','receiver_account','amount','transaction_type','timestamp','location','currency','channel'}
    if not f or not f.filename.lower().endswith('.csv'):return ok({'error':'A CSV file is required.'},400)
    try: df=pd.read_csv(f); missing=required-set(df.columns)
    except Exception:return ok({'error':'CSV could not be read.'},400)
    if missing:return ok({'error':'Missing columns: '+', '.join(sorted(missing))},400)
    if len(df)>50000:return ok({'error':'Maximum 50,000 rows per upload.'},400)
    uid=str(uuid.uuid4()); out=predict(df.to_dict('records')); df['risk_score']=[x['risk_score'] for x in out]; df['risk_category']=[x['risk_category'] for x in out]; df.to_csv(UPLOAD_DIR/f'{uid}.csv',index=False); return ok({'upload_id':uid,'records':len(df),'results':out},201)
@api.get('/upload/sample')
def sample(): return send_file(DATA_DIR/'transactions.csv',as_attachment=True,download_name='sample_transactions.csv')
@api.get('/upload/results/<uid>')
def results(uid):
    p=UPLOAD_DIR/f'{secure_filename(uid)}.csv'; return ok(pd.read_csv(p).to_dict('records')) if p.exists() else ok({'error':'Upload not found.'},404)
@api.get('/upload/export/<uid>')
def export_upload(uid):
    p=UPLOAD_DIR/f'{secure_filename(uid)}.csv'; return send_file(p,as_attachment=True,download_name='analyzed_transactions.csv') if p.exists() else ok({'error':'Upload not found.'},404)
@api.get('/reports/summary')
def report_summary(): return dashboard_summary()
@api.get('/reports/export')
def report_export():
    df,_=enriched()
    if request.args.get('format') == 'pdf':
        buffer=BytesIO(); pdf=canvas.Canvas(buffer,pagesize=letter); pdf.setTitle('LearnQuest AML Analysis Report')
        pdf.setFont('Helvetica-Bold',16); pdf.drawString(48,750,'LearnQuest AML Analysis Report')
        pdf.setFont('Helvetica',10); lines=[
            'Educational prototype: risk outputs are investigation indicators, not proof of wrongdoing.',
            f'Transactions analyzed: {len(df)}', f'Total transaction value: ${df.amount.sum():,.2f}',
            f'Suspicious model classifications: {(df.classification == "Suspicious").sum()}',
            f'High or critical risk transactions: {(df.risk_score >= 50).sum()}',
            'Risk bands: Low 0–24, Medium 25–49, High 50–74, Critical 75–100.',
            'Hybrid score: 60% classifier suspicious probability + 40% normalized anomaly score.' ]
        for i,line in enumerate(lines): pdf.drawString(48,715-i*22,line)
        pdf.showPage(); pdf.save(); buffer.seek(0)
        return send_file(buffer,mimetype='application/pdf',as_attachment=True,download_name='aml_analysis_report.pdf')
    return send_file(BytesIO(df.to_csv(index=False).encode()),mimetype='text/csv',as_attachment=True,download_name='aml_analysis.csv')
