"""One normalization of downloaded official ZIPs; no model fitting or strategy results."""
from pathlib import Path
import hashlib,json,os,sys,zipfile
import numpy as np
from financelab.data import parse_daily_block,align_rf,validate_source_receipt
ROOT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def member_text(p,expected):
    with zipfile.ZipFile(p) as z:
        infos=z.infolist()
        if len(infos)!=1 or infos[0].filename!=expected or infos[0].file_size>40_000_000:raise ValueError('Unexpected ZIP member')
        return z.read(expected).decode('ascii')
def main():
    receipt=json.loads((ROOT/'docs/15차_공식자료_취득영수증.json').read_text(encoding='utf-8-sig'))
    dest=ROOT/'data/normalized'; dest.mkdir(exist_ok=True)
    output=dest/'industry49_vw_daily_1989_2025.npz'; report=ROOT/'docs/15차_자료정합성_1.json'
    if output.exists() or report.exists():raise ValueError('Existing normalization output: inspect instead of repeating')
    sources=validate_source_receipt(receipt,ROOT)
    for record in sources.values():
        if sha(record['path'])!=record['sha256']:raise ValueError('Downloaded source SHA mismatch')
    industry=sources['industry49_daily_research_portfolios']['path'];factors=sources['daily_RF_alignment_only']['path']
    dates,names,values=parse_daily_block(member_text(industry,'49_Industry_Portfolios_Daily.csv'),'Average Value Weighted Returns -- Daily',49)
    rf_dates,rf_names,rf_values=parse_daily_block(member_text(factors,'F-F_Research_Data_Factors_daily.csv'),None,4)
    if rf_names!=['Mkt-RF','SMB','HML','RF']:raise ValueError('RF schema changed')
    selected=[i for i,day in enumerate(dates) if '19890101'<=day<='20251231']
    used_dates=[dates[i] for i in selected];used_values=[values[i] for i in selected]
    missing=sum(x is None for row in used_values for x in row)
    if missing:raise ValueError('Missing source values in proposed universe: resolve before freezing')
    returns=np.asarray(used_values,dtype=np.float64)
    cash=np.asarray(align_rf(used_dates,rf_dates,[[v[3]] for v in rf_values]),dtype=np.float64)
    if not np.isfinite(returns).all() or returns.shape!=(len(used_dates),49):raise ValueError('Normalized schema invalid')
    np.savez_compressed(output,dates=np.asarray(used_dates,dtype='U8'),assets=np.asarray(names),returns=returns,rf=cash)
    periods={}
    for key,start,end in [('warmup','19890101','19891231'),('train','19900101','20091231'),('validation','20100101','20141231'),('calibration','20150101','20191231'),('test','20200101','20251231')]:
        n=sum(start<=day<=end for day in used_dates);periods[key]={'first_allowed':start,'last_allowed':end,'trading_dates':n,'asset_date_rows':n*49}
        if not n:raise ValueError('Requested period unavailable')
    out={'status':'STRUCTURAL_QUALITY_PASS_NOT_PROTOCOL_OR_TRAINING_APPROVAL','source_receipt':str(ROOT/'docs/15차_공식자료_취득영수증.json'),'source_sha256':[x['sha256'] for x in receipt['files']],
      'output':str(output),'output_sha256':sha(output),'weighting':'value_weighted','assets':names,'asset_count':49,'trading_dates':len(used_dates),'first':used_dates[0],'last':used_dates[-1],
      'periods':periods,'missing_values_in_selected_universe':missing,'rf_exact_date_alignment':True,'units':'decimal daily simple returns (source percent divided by100)','source_vintage':'202609 CRSP database',
      'pit_certified':False,'tradable_instruments':False,'redistribution_authorized':False,'fit_calls':0,'strategy_returns_computed':False,'pid':os.getpid(),'argv':sys.argv,'python':sys.executable,'numpy_version':np.__version__,'script_sha256':sha(Path(__file__))}
    report.write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps({k:out[k] for k in ['status','asset_count','trading_dates','first','last','periods','output_sha256']}))
if __name__=='__main__':main()
