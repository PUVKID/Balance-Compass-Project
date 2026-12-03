"""Finite pre-outcome experiment ledger. Selected IDs are resolved from development only."""
from itertools import product

FAMILIES=('mean','ridge','elastic','hgb','rf','extra','mlp')
POLICIES=('ai','penalty','risk_only','equal_weight','buy_hold','band_0','band_001','band_005','band_01')
COST_BPS=(0,1,5,10,25)
EVERY=(1,5,21)

def candidates():
    out=[dict(id='mean',family='mean',params={})]
    def add(family,tag,**params):
        out.append(dict(id=family+'_'+tag,family=family,params=params))
    for a in (1,10,100):add('ridge',str(a),alpha=a)
    for a,l in product((.00001,.0001),(.1,.9)):
        add('elastic',str(a)+'_'+str(l),alpha=a,l1_ratio=l,max_iter=2000,tol=1e-5)
    for leaf in (7,15,31):
        add('hgb',str(leaf),max_leaf_nodes=leaf,max_iter=60,learning_rate=.1,
            min_samples_leaf=50,max_bins=32,l2_regularization=1,early_stopping=False)
    for family in ('rf','extra'):
        for leaf in (50,200):
            p=dict(min_samples_leaf=leaf,n_estimators=64,max_depth=12,
                   max_leaf_nodes=63,max_features=.5,n_jobs=2,bootstrap=family=='rf')
            if family=='rf':p['max_samples']=.7
            add(family,str(leaf),**p)
    for hidden in (32,64):
        add('mlp',str(hidden),hidden_layer_sizes=[hidden],solver='adam',max_iter=80,
            batch_size=4096,learning_rate_init=.001,alpha=.001,early_stopping=False,shuffle=True)
    return out

def feature_indices():
    full=list(range(61))
    return dict(full=full,no_industry=list(range(12)),
                no_common=[i for i in full if i not in (9,10,11)],
                no_volatility=[i for i in full if i not in (5,6)],
                no_rolling=[i for i in full if i not in range(2,9)],
                lag_industry=[0,1]+list(range(12,61)))

def variants():
    out=[dict(id='feature_'+name,family='selected_primary',features=name,window=None,seed=42)
         for name in feature_indices() if name!='full']
    out.extend(dict(id='window_'+str(w),family='selected_primary',features='full',window=w,seed=42) for w in (1260,2520))
    out.extend(dict(id=f'{f}_seed_{s}',family=f,features='full',window=None,seed=s)
               for f,s in product(('hgb','rf','extra','mlp'),(7,2026)))
    return out

def fit_jobs():
    out=[]
    def add(series,family,year,quarter,**extra):
        phase='development' if year<2024 else 'calibration' if year<2026 else 'test'
        out.append(dict(id=f'{series}_{year}Q{quarter}',series=series,family=family,
            year=year,quarter=quarter,phase=phase,**extra))
    # Observe each family in the first quarter to ground elapsed-time estimates.
    # Independent fits retain exactly the same IDs, arrays, seeds and parameters.
    for year,q,candidate in product(range(2020,2024),range(1,5),candidates()):
        add(candidate['id'],candidate['family'],year,q,candidate=candidate['id'],seed=42)
    periods=[(y,q) for y in (2024,2025,2026) for q in range(1,5) if (y,q)<=(2026,3)]
    for f,(year,q) in product(FAMILIES,periods):
        add('selected_'+f,f,year,q,candidate='development_selected:'+f,seed=42)
    for v,(year,q) in product(variants(),periods):
        add(v['id'],v['family'],year,q,candidate='development_selected:'+v['family'],
            seed=v['seed'],features=v['features'],window=v['window'])
    return out

def evaluation_cells():
    series=[dict(group='base',series=f,family=f,interval='normalized252',period=p)
            for f,p in product(FAMILIES,('development_trade','calibration','test'))]
    series.extend(dict(group='auxiliary',series='selected_primary',family='selected_primary',interval=i,period=p)
                  for i,p in product(('normalized63','normalized126','absolute252'),('calibration','test')))
    series.extend(dict(group='variant',series=v['id'],family=v['family'],interval='normalized252',period='test')
                  for v in variants())
    out=[]
    for s,policy,cost,every in product(series,POLICIES,COST_BPS,EVERY):
        canonical_family='shared' if policy in ('equal_weight','buy_hold') else s['family']
        canonical_every=1 if policy=='buy_hold' else every
        # Family/interval-invariant EW rows and cadence-invariant buyhold rows
        # remain visible but point at one canonical accounting calculation.
        canonical_series='shared' if policy in ('equal_weight','buy_hold') else s['series']
        canonical_interval='none' if policy in ('equal_weight','buy_hold','ai') else s['interval']
        fields=(s['group'],s['series'],s['interval'],s['period'],policy,str(cost),str(every))
        out.append(dict(**s,id='|'.join(fields),policy=policy,cost_bps=cost,every=every,
            canonical_key='|'.join(map(str,(canonical_family,canonical_series,canonical_interval,s['period'],policy,cost,canonical_every))),
            lambda_source='base_family_development'))
    return out

def manifest():
    return dict(status='DRAFT_NOT_EXECUTION_APPROVAL',research_fits=514,candidates=candidates(),
        feature_indices=feature_indices(),fit_jobs=fit_jobs(),evaluation_cells=evaluation_cells(),
        selected_lambda_is_alias=True,zero_forecast_scope='point_metrics_only',
        deliberately_unmeasured=[dict(series=v['id'],period='calibration',reason='residual_warmup_only') for v in variants()],
        new_research_fits=0,automatic_retries=0)
