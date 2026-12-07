"""All declared rows, development-only policy selection, and one primary hypothesis family."""
from pathlib import Path
import hashlib,io,json,math,os
import numpy as np
from .plan import FAMILIES,evaluation_cells
from .engine import atomic_json
from .metrics import point_metrics,interval_metrics,calibrated_widths,portfolio_metrics,conditional_intervals
from .portfolio import simulate_band
from baseline15.checkpoint import canonical,guard_path

LAMBDAS={'band_0':0.,'band_001':.01,'band_005':.05,'band_01':.1}

def choose_lambda(scores):
    if set(scores)!={0.,.01,.05,.1} or not all(math.isfinite(v) for v in scores.values()):
        raise ValueError('Complete finite development policy scores required')
    return min(scores,key=lambda value:(-scores[value],value))

def policy_targets(policy,pred,halfwidth):
    p=np.asarray(pred,dtype=float);h=np.asarray(halfwidth,dtype=float)
    if p.ndim!=2 or p.shape!=h.shape or not p.size or not np.isfinite(p).all() or not np.isfinite(h).all() or (h<0).any():
        raise ValueError('Invalid policy prediction panels')
    if policy in ('equal_weight','buy_hold'):
        weights=np.full_like(p,1/p.shape[1])
    else:
        z=np.clip(p/.002,-5,5)
        if policy=='penalty':z=z-h/.02
        elif policy=='risk_only':z=-h/.02
        elif policy!='ai' and policy not in LAMBDAS:raise ValueError('Undeclared policy')
        z=z-z.max(axis=1,keepdims=True);weights=np.exp(z);weights/=weights.sum(axis=1,keepdims=True)
    # Floating quotients must not introduce leverage; preserve relative weights
    # except for the representable-ULP decrease needed by the exact cost engine.
    for row in weights:
        while math.fsum(map(float,row))>1:
            index=int(np.argmax(row));row[index]=math.nextafter(float(row[index]),0.)
    return weights

def resolved_cell(cell,primary_family):
    result=dict(cell)
    family=primary_family if cell['family']=='selected_primary' else cell['family']
    series=family if cell['group']=='auxiliary' else cell['series']
    if cell['policy'] in ('equal_weight','buy_hold'):family_key=series_key='shared'
    else:family_key,series_key=family,series
    interval='none' if cell['policy'] in ('equal_weight','buy_hold','ai') else cell['interval']
    cadence=1 if cell['policy']=='buy_hold' else cell['every']
    result.update(resolved_family=family,resolved_series=series,
        canonical_key='|'.join(map(str,(family_key,series_key,interval,cell['period'],cell['policy'],cell['cost_bps'],cadence))))
    return result

def period_mask(dates,indices,period,first_calibration_target):
    days=np.asarray(dates);ix=np.asarray(indices)
    if period=='development_trade':return (days>='20210101')&(days<'20240101')&(ix<=first_calibration_target-2)
    if period=='calibration':return (days>='20240101')&(days<='20251231')
    if period=='test':return (days>='20260101')&(days<='20260930')
    raise ValueError('Undeclared evaluation period')

def combine(packets):
    ordered=sorted(packets,key=lambda p:int(p['target_indices'][0]))
    keys=('target_indices','target_dates','origin_indices','pred','y','sigma','rf_origin')
    out={key:np.concatenate([p[key] for p in ordered]) for key in keys}
    if (out['target_indices'][1:]<=out['target_indices'][:-1]).any():raise ValueError('Overlapping prediction packet dates')
    return out

def _store_arrays(folder,key,arrays,identity):
    folder=guard_path(folder);folder.mkdir(parents=True,exist_ok=True)
    name=hashlib.sha256(key.encode('utf8')).hexdigest();path=folder/(name+'.npz');receipt=path.with_suffix('.json')
    if path.exists() or receipt.exists():
        if not path.is_file() or not receipt.is_file():raise ValueError('Partial evaluation output requires review')
        record=json.loads(receipt.read_text(encoding='utf8'));raw=path.read_bytes()
        if record.get('identity')!=identity or record.get('sha256')!=hashlib.sha256(raw).hexdigest():raise ValueError('Evaluation identity/hash mismatch')
        with np.load(io.BytesIO(raw),allow_pickle=False) as previous:
            if set(previous.files)!=set(arrays) or any(not np.array_equal(previous[k],arrays[k]) for k in arrays):
                raise ValueError('Completed evaluation does not match deterministic recomputation')
        return dict(path=str(path),sha256=record['sha256'])
    buffer=io.BytesIO();np.savez_compressed(buffer,**arrays);raw=buffer.getvalue()
    with path.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
    record=dict(identity=identity,sha256=hashlib.sha256(raw).hexdigest())
    atomic_json(receipt,record)
    return dict(path=str(path),sha256=record['sha256'])

def evaluate_all(collected,selection,dates,returns,rf,output,control,assets=None):
    if assets is None or len(assets)!=49 or len(set(map(str,assets)))!=49 or any(not str(name).strip() for name in assets):
        raise ValueError('Exact 49-industry names are required for the full appendix')
    output=guard_path(output);identity=json.loads((output/'run_identity.json').read_text(encoding='utf8'))
    first_cal=int(np.flatnonzero(dates>='20240101')[0]);primary=selection['primary_family']
    base={f:combine(collected[selection['selected'][f]]+collected['selected_'+f]) for f in FAMILIES}
    variant={name:combine(packets) for name,packets in collected.items() if name.startswith(('feature_','window_')) or '_seed_' in name}
    contexts={};paths={};point_rows=[]
    market=np.asarray(returns).mean(axis=1)
    def signal_vol(ix):return np.array([market[int(j)-22:int(j)-1].std(ddof=0) for j in ix])
    reference=base[primary];development=reference['target_indices'][(reference['target_dates']>='20200101')&(reference['target_dates']<'20240101')&(reference['target_indices']<=first_cal-2)]
    thresholds=np.quantile(signal_vol(development),[1/3,2/3],method='linear')
    def context(series,interval,period):
        key=(series,interval,period)
        if key in contexts:return contexts[key]
        source=variant[series] if series in variant else base[series]
        mask=period_mask(source['target_dates'],source['target_indices'],period,first_cal)
        target=source['target_indices'][mask]
        if not len(target):raise ValueError('Declared result context has no observations')
        window=252 if interval=='absolute252' else int(interval.removeprefix('normalized'))
        widths=calibrated_widths(source['target_indices'],source['y'],source['pred'],source['sigma'],target,window=window,normalized=interval!='absolute252')
        pred=source['pred'][mask];truth=source['y'][mask]
        mean_source=base['mean'];mean_lookup={int(i):j for j,i in enumerate(mean_source['target_indices'])}
        mean_prediction=mean_source['pred'][[mean_lookup[int(i)] for i in target]]
        ctx=dict(indices=target,days=source['target_dates'][mask],pred=pred,y=truth,widths=widths,
            rf_origin=source['rf_origin'][mask],returns=np.asarray(returns)[target],rf=np.asarray(rf)[target],
            interval_summary=interval_metrics(truth,pred,widths),volatility=signal_vol(target))
        ctx['point_zero']=point_metrics(truth,pred,np.zeros_like(pred))
        ctx['point_mean']=point_metrics(truth,pred,mean_prediction)
        forecast_groups=[]
        for label,group_mask in [('vol_low',ctx['volatility']<=thresholds[0]),
                ('vol_middle',(ctx['volatility']>thresholds[0])&(ctx['volatility']<=thresholds[1])),
                ('vol_high',ctx['volatility']>thresholds[1])]:
            count=int(group_mask.sum())
            forecast_groups.append(dict(group=label,dates=count,under_30_dates=count<30,confirmatory_test=False,
                point_zero=point_metrics(truth[group_mask],pred[group_mask],np.zeros_like(pred[group_mask])) if count else None,
                intervals=interval_metrics(truth[group_mask],pred[group_mask],widths[group_mask]) if count else None))
        industry_rows=[]
        for index,name in enumerate(assets):
            intervals=interval_metrics(truth[:,index],pred[:,index],widths[:,index])
            intervals.pop('date_coverage')
            industry_rows.append(dict(industry=str(name),dates=len(target),
                point_zero=point_metrics(truth[:,index],pred[:,index],np.zeros(len(target))),
                point_mean=point_metrics(truth[:,index],pred[:,index],mean_prediction[:,index]),intervals=intervals,
                confirmatory_test=False))
        ctx['stored']=_store_arrays(output/'interval_panels','|'.join(key),
            dict(target_indices=target,pred=pred,y=truth,halfwidth=widths,observed_sigma=source['sigma'][mask]),dict(identity,context=list(key)))
        contexts[key]=ctx
        point_rows.append(dict(series=series,interval=interval,period=period,point_zero=ctx['point_zero'],point_mean=ctx['point_mean'],
            intervals=ctx['interval_summary'],forecast_groups=forecast_groups,industries=industry_rows,
            date_metrics=dict(dates=ctx['days'].tolist(),mae=np.abs(truth-pred).mean(axis=1).tolist(),
                rmse=np.sqrt(((truth-pred)**2).mean(axis=1)).tolist()),source=ctx['stored']))
        return ctx
    def account(cell):
        key=cell['canonical_key']
        if key in paths:return paths[key]
        if control() is not True:raise RuntimeError('User control blocks accounting')
        ctx=context(cell['resolved_series'],cell['interval'],cell['period'])
        policy=cell['policy'];target=policy_targets(policy,ctx['pred'],ctx['widths'])
        mode='band' if policy in LAMBDAS else 'buy_hold' if policy=='buy_hold' else 'periodic'
        path=simulate_band(ctx['returns'],ctx['rf'],target,ctx['pred'],ctx['widths'],ctx['rf_origin'],
            cost_rate=cell['cost_bps']/10000,every=cell['every'],penalty=LAMBDAS.get(policy,0.),control=control,mode=mode)
        stats=portfolio_metrics(path,ctx['rf'])
        stats['skips']=sum(bool(d.get('scheduled')) and not d['trade'] and not d.get('bankrupt',False) for d in path['decisions']) if mode=='band' else 0
        arrays={k:path[k] for k in ('wealth','net_returns','gross_returns','fees','turnover')}
        arrays.update(target_indices=ctx['indices'],trade_flags=np.array([d['trade'] for d in path['decisions']]),
            expected_gain=np.array([d.get('expected_gain',0.) if mode=='band' else 0. for d in path['decisions']]),
            risk_margin=np.array([d.get('risk_margin',0.) if mode=='band' else 0. for d in path['decisions']]))
        stored=_store_arrays(output/'accounting_paths',key,arrays,dict(identity,canonical_key=key))
        group_rows=[]
        groups={f'vol_{state}':mask for state,mask in [('low',ctx['volatility']<=thresholds[0]),
            ('middle',(ctx['volatility']>thresholds[0])&(ctx['volatility']<=thresholds[1])),('high',ctx['volatility']>thresholds[1])]}
        for year_quarter in sorted({day[:4]+'Q'+str((int(day[4:6])-1)//3+1) for day in ctx['days']}):
            groups[year_quarter]=np.array([day[:4]+'Q'+str((int(day[4:6])-1)//3+1)==year_quarter for day in ctx['days']])
        for label,mask in groups.items():
            count=int(mask.sum());group_rows.append(dict(group=label,dates=count,under_30_dates=count<30,
                net_mean=float(path['net_returns'][mask].mean()) if count else None,
                confirmatory_test=False))
        record=dict(metrics=stats,path=stored,canonical_key=key,descriptive_groups=group_rows)
        paths[key]=record
        return record
    lambda_selection={}
    for family in FAMILIES:
        scores={};references={}
        for policy,value in LAMBDAS.items():
            cell=resolved_cell(dict(group='base',series=family,family=family,interval='normalized252',period='development_trade',policy=policy,cost_bps=5,every=5),primary)
            record=account(cell);scores[value]=record['metrics']['net_mean']-.05*record['metrics']['es95'];references[policy]=record['path']
        lambda_selection[family]=dict(selected_lambda=choose_lambda(scores),development_scores={str(k):v for k,v in scores.items()},
            development_paths=references,selection_cutoff=first_cal-2,reselected_on_calibration_or_test=False)
    atomic_json(output/'development_lambda_selection.json',lambda_selection)
    rows=[];cells=evaluation_cells()
    for n,template in enumerate(cells,1):
        cell=resolved_cell(template,primary);record=account(cell)
        rows.append(dict(cell,selected_lambda=lambda_selection[cell['resolved_family']]['selected_lambda'],**record))
        if n%25==0 or n==len(cells):atomic_json(output/'evaluation_progress.json',dict(status='evaluating_all_declared_cells',completed=n,expected=5670,unique_paths=len(paths),research_complete=False))
    if len(rows)!=5670 or {r['id'] for r in rows}!={c['id'] for c in cells}:raise ValueError('Missing, duplicate, or undeclared comparison rows')
    selected_policy=next(p for p,v in LAMBDAS.items() if v==lambda_selection[primary]['selected_lambda'])
    def primary_path(policy):
        cell=resolved_cell(dict(group='base',series=primary,family=primary,interval='normalized252',period='test',policy=policy,cost_bps=5,every=5),primary)
        record=paths[cell['canonical_key']];raw=Path(record['path']['path']).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=record['path']['sha256']:raise ValueError('Primary saved path SHA changed')
        with np.load(io.BytesIO(raw),allow_pickle=False) as data:return data['net_returns'].copy(),record['path']
    band,band_file=primary_path(selected_policy);ai,ai_file=primary_path('ai')
    cov=np.asarray(context(primary,'normalized252','test')['interval_summary']['date_coverage'])
    inference={str(block):conditional_intervals(band,ai,cov,block=block,control=control) for block in (20,10,40)}
    atomic_json(output/'primary_inference.json',dict(primary_family=primary,selected_policy=selected_policy,
        primary_block='20',sensitivity_blocks=['10','40'],conditional=inference,band=band_file,ai=ai_file,
        conformal_alpha=.1,confidence_family_error=.05,family=3))
    atomic_json(output/'all_comparison_rows.json',dict(rows=rows,visible_rows=5670,unique_paths=len(paths),
        selected_lambda_alias=True,initial_and_terminal_costs_included=True))
    development_metrics=[]
    for cid in sorted(selection['mae']):
        candidate=combine(collected[cid]);mask=(candidate['target_dates']>='20200101')&(candidate['target_dates']<'20240101')&(candidate['target_indices']<=first_cal-2)
        mean_lookup={int(i):j for j,i in enumerate(base['mean']['target_indices'])}
        mean_pred=base['mean']['pred'][[mean_lookup[int(i)] for i in candidate['target_indices'][mask]]]
        development_metrics.append(dict(candidate=cid,dates=int(mask.sum()),selection_cutoff=first_cal-2,
            point_zero=point_metrics(candidate['y'][mask],candidate['pred'][mask],np.zeros_like(candidate['pred'][mask])),
            point_mean=point_metrics(candidate['y'][mask],candidate['pred'][mask],mean_pred)))
    atomic_json(output/'all_prediction_metrics.json',dict(contexts=point_rows,development_candidates=development_metrics,zero_forecast_scope='point_metrics_only',
        zero_forecast=[dict(period=p,metrics=point_metrics(base['mean']['y'][period_mask(base['mean']['target_dates'],base['mean']['target_indices'],p,first_cal)],
            np.zeros_like(base['mean']['y'][period_mask(base['mean']['target_dates'],base['mean']['target_indices'],p,first_cal)]),
            base['mean']['pred'][period_mask(base['mean']['target_dates'],base['mean']['target_indices'],p,first_cal)])) for p in ('development_trade','calibration','test')]))
    return dict(primary_family=primary,lambda_selection=lambda_selection,visible_comparison_rows=5670,
        unique_accounting_paths=len(paths),point_interval_contexts=len(contexts),
        volatility_thresholds=thresholds.tolist(),primary_inference=inference['20'],
        full_table='all_comparison_rows.json',all_prediction_metrics='all_prediction_metrics.json',
        limitations=['revised_research_portfolios_not_tradable_ETFs','prior_parser_2026_exposure_possible',
        'short_2026_period','conditional_fixed_paths_not_selection_or_refit_uncertainty'])
