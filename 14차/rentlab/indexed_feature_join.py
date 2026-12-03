"""Equivalent interval selection using integer ns keys; no per-query pandas filter."""
import numpy as np
import pandas as pd
from .feature_store import MODES,validate_observations

def join_features(contracts,observations,mode='strict_asof',key_column='cluster_id'):
    if mode not in MODES:raise ValueError('평가 모드 오류')
    if key_column not in {'cluster_id','region'}:raise ValueError('허용하지 않는 결합키')
    required={'source_row_id','date',key_column}
    if not required.issubset(contracts):raise ValueError('계약 식별/날짜/결합키 누락')
    if contracts.source_row_id.isna().any() or contracts.source_row_id.astype(str).str.strip().eq('').any() or contracts.source_row_id.duplicated().any():raise ValueError('계약 원행 ID 중복/누락')
    for column in ('source_row_id',key_column):
        if not contracts[column].dropna().map(lambda value:isinstance(value,str)).all():raise ValueError(f'{column} 식별자는 문자열이어야 합니다')
    obs=validate_observations(observations)
    generated={name+suffix for name in set(obs.feature) for suffix in ('','__record','__missing')}
    if generated & set(contracts.columns):raise ValueError('기존 계약 칼럼 충돌')
    dates=pd.to_datetime(contracts.date,errors='coerce')
    if dates.isna().any():raise ValueError('계약일 누락/오류')
    if dates.dt.tz is not None:raise ValueError('계약일은 현지 달력 날짜여야 합니다')
    dates=dates.dt.normalize()
    cutoffs=dates.dt.tz_localize('Asia/Seoul').dt.tz_convert('UTC')
    day_ns=dates.to_numpy(dtype='datetime64[ns]').view('i8')
    cutoff_ns=cutoffs.dt.tz_localize(None).to_numpy(dtype='datetime64[ns]').view('i8')
    keys=contracts[key_column].fillna('').astype(str).tolist()
    queries=dict.fromkeys(zip(keys,day_ns,cutoff_ns))
    frame=contracts.copy();audit={'mode':mode,'input_rows':len(frame),'output_rows':len(frame),'historical_availability_proven':False,'features':{},'availability_note':'관측의 공표/유효시점 조건만 검사. 원천 이력 증거 및 학습 정답 시점은 별도 검증 필요.'}
    nat=np.iinfo(np.int64).min
    for feature,part in obs.groupby('feature',sort=True):
        starts=part.valid_from.to_numpy(dtype='datetime64[ns]').view('i8')
        ends=part.valid_to.to_numpy(dtype='datetime64[ns]').view('i8')
        pubs=part.published_at.dt.tz_convert('UTC').dt.tz_localize(None).to_numpy(dtype='datetime64[ns]').view('i8')
        by_key={}
        for key,start,end,pub,value,source,record in zip(part.entity_key,starts,ends,pubs,part.value,part.source_id,part.record_id):
            by_key.setdefault(str(key),[]).append((int(start),int(end),int(pub),float(value),str(source)+':'+str(record)))
        values={};lineage={}
        for key,day,cutoff in queries:
            best=None;ties=0
            for record in by_key.get(key,()):
                start,end,pub,value,source=record
                if start<=day and (end==nat or day<end) and (mode!='strict_asof' or pub<cutoff):
                    if best is None or pub>best[2]:best=record;ties=1
                    elif pub==best[2]:ties+=1
            if best is None:continue
            if ties!=1:raise ValueError('유효기간과 최신 공표시점이 겹치는 후보가 모호합니다')
            values[(key,day)]=best[3];lineage[(key,day)]=best[4]
        frame[feature]=np.fromiter((values.get((key,day),np.nan) for key,day in zip(keys,day_ns)),dtype=float,count=len(frame))
        frame[feature+'__record']=[lineage.get((key,day),'') for key,day in zip(keys,day_ns)]
        frame[feature+'__missing']=frame[feature].isna().astype(int)
        audit['features'][feature]={'matched_rows':int(frame[feature].notna().sum()),'unmatched_rows':int(frame[feature].isna().sum()),'source_ids':sorted(set(part.source_id))}
    if len(frame)!=len(contracts) or frame.source_row_id.tolist()!=contracts.source_row_id.tolist():raise ValueError('결합 후 계약 원행 변경')
    return frame,audit


def verify_selection(contracts,observations,result,mode='strict_asof',key_column='cluster_id'):
    """Independent scalar Timestamp oracle; verifies every resulting row before fit."""
    import hashlib,json,math
    if not result[contracts.columns].equals(contracts):raise ValueError('기존 계약 열/행/자료형 변경')
    obs=validate_observations(observations)
    days=pd.to_datetime(contracts.date).dt.normalize()
    cutoffs=days.dt.tz_localize('Asia/Seoul').dt.tz_convert('UTC')
    day_ns=days.to_numpy(dtype='datetime64[ns]').view('i8')
    cutoff_ns=cutoffs.dt.tz_localize(None).to_numpy(dtype='datetime64[ns]').view('i8')
    keys=contracts[key_column].fillna('').astype(str).tolist()
    queries=dict.fromkeys(zip(keys,day_ns,cutoff_ns));digest=hashlib.sha256()
    for feature,part in obs.groupby('feature',sort=True):
        if not pd.api.types.is_integer_dtype(result[feature+'__missing'].dtype):raise ValueError('결측 지시자는 정수형 0/1이어야 합니다')
        by_key={}
        for row in part.itertuples(index=False):by_key.setdefault(str(row.entity_key),[]).append(row)
        expected={}
        for key,day_number,cutoff_number in queries:
            day=pd.Timestamp(int(day_number));cutoff=pd.Timestamp(int(cutoff_number),tz='UTC')
            eligible=[row for row in by_key.get(key,()) if row.valid_from<=day and (pd.isna(row.valid_to) or day<row.valid_to) and (mode!='strict_asof' or row.published_at<cutoff)]
            if not eligible:expected[(key,day_number)]=(None,'',1);continue
            latest=max(row.published_at for row in eligible);selected=[row for row in eligible if row.published_at==latest]
            if len(selected)!=1:raise ValueError('기준 계산의 최신 공표시점 모호')
            row=selected[0];expected[(key,day_number)]=(float(row.value),str(row.source_id)+':'+str(row.record_id),0)
        for row_id,key,day,value,record,missing in zip(result.source_row_id,keys,day_ns,result[feature],result[feature+'__record'],result[feature+'__missing']):
            ev,er,em=expected[(key,day)]
            if not ((em==1 and math.isnan(value)) or (em==0 and value==ev)) or record!=er or missing!=em:raise ValueError('기준 계산과 특징값/출처/결측 불일치')
            digest.update((json.dumps([str(row_id),feature,ev,er,em],ensure_ascii=False,separators=(',',':'))+'\n').encode('utf8'))
    return {'status':'all_rows_scalar_selection_equal','rows':len(result),'unique_key_date_cutoffs':len(queries),'selected_value_record_missing_sha256':digest.hexdigest(),'full_original_pandas_join_replayed':False,'reference':'scalar Timestamp interval/latest-publication oracle; same declared source semantics, not historical truth'}
