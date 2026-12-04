"""전수 감사 집계의 모순과 남은 근거를 검사한다. 모델·학습 승인을 만들지 않는다."""
from __future__ import annotations
import argparse
from datetime import datetime,timezone
import hashlib
import json
import math
from numbers import Real
from decimal import Decimal
import warnings
from pathlib import Path

TARGETS=('jeonse','monthly')
SPLITS=('train','validation','calibration','test')

def count(value,name):
    if type(value) is not int or value<0:raise ValueError(f'{name}: 0 이상 정수 집계 필요')
    return value

def assess_audit(audit):
    """신뢰된 감사의 내부 일관성만 검사. 집계 주장 자체의 진실성은 별도 대조한다."""
    report=dict(schema_version=1,checked_at=datetime.now(timezone.utc).isoformat(),
        status='missing_audit',scope='read_only_research_preparation',training_started=False,
        training_authorized=False,performance_measured=False,blockers=[],targets={},
        limitations=['감사 JSON의 일관성은 원문 재감사나 독립 정답 인증을 대신하지 않는다.',
            '학습 승인·성능·가설 지지·사전 등록·독창성을 인증하지 않는다.'])
    if audit is None:
        report['blockers']=['full_input_audit_missing'];return report
    if not isinstance(audit,dict) or audit.get('status')!='full_input_audit_not_experiment_approval':
        raise ValueError('전수 입력 감사 형식 필요')
    for name in ('original_fields_equal','source_row_ids_equal','cluster_ids_equal','stop_state_unchanged'):
        if audit.get(name) is not True:raise ValueError(f'{name}: 직접 확인 근거 필요')
    if audit.get('model_training_executed') is not False:raise ValueError('학습 없는 감사만 허용')
    if count(audit.get('lineage_months'),'lineage_months')!=48:raise ValueError('48개월 전체 감사 필요')
    lineage=count(audit.get('lineage_rows'),'lineage_rows');included=count(audit.get('included_rows'),'included_rows')
    if not lineage:raise ValueError('빈 원문 감사')
    excluded=audit.get('excluded_by_reason')
    if not isinstance(excluded,dict) or any(not isinstance(k,str) or not k.strip() for k in excluded):
        raise ValueError('제외 사유 집계 필요')
    if included+sum(count(v,k) for k,v in excluded.items())!=lineage:raise ValueError('포함/제외 분모 불일치')
    parts=audit.get('by_split');expected={t+'/'+s for t in TARGETS for s in SPLITS}
    if not isinstance(parts,dict) or set(parts)!=expected:raise ValueError('목표/분할 8개 집계 필요')
    total=missing=0
    for key,part in parts.items():
        if not isinstance(part,dict):raise ValueError('분할 집계 형식 오류')
        n=count(part.get('n'),key+'/n');k=count(part.get('clusters'),key+'/clusters')
        unknown=count(part.get('cluster_missing',0),key+'/cluster_missing')
        if unknown>n or k>n-unknown or (n>unknown and k==0):raise ValueError('군집/계약 분모 불일치')
        total+=n;missing+=unknown
        if not n:report['blockers'].append(key+'_empty')
    if total!=included:raise ValueError('분할 합계와 적격 행 수 불일치')
    for target in TARGETS:
        test=parts[target+'/test'];n=test['n'];unknown=test.get('cluster_missing',0);k=test['clusters']
        eligible=n>0 and unknown==0 and k>=20
        report['targets'][target]=dict(test_rows=n,known_test_clusters=k,unknown_test_cluster_rows=unknown,
            full_test_cluster_ci_eligible=eligible,
            inference_note='전체 테스트 군집 CI의 필요조건만 검사; H6 가격부분군·지역조건과 유효재표집은 별도 검사')
        if not eligible:report['blockers'].append(target+'_full_test_cluster_ci_incomplete')
    report['blockers']+=['historical_label_availability_unproven','independent_linkage_truth_missing',
        'feature_vintages_and_join_coverage_unapproved','runtime_native_failure_root_cause_unresolved',
        'user_training_stop']
    report.update(status='audited_with_evidence_gaps',lineage_rows=lineage,included_rows=included,
        missing_cluster_rows=missing,experiment_roles=dict(
            basic='계약일 분할의 사후 공개 스냅숏 예측·8가설/15평가',
            expanded='동일 계약의 외부 특징 추가/제거 탐색 비교; 기본 15평가의 검정으로 혼합하지 않음'))
    return report

def inspect_join(contracts,observations,mode='strict_asof',key_column='cluster_id'):
    """이미 정제된 적격 계약의 같은 원행을 사용해 목표/분할별 특징 결측을 집계한다."""
    import pandas as pd
    import numpy as np
    from .feature_store import join_features
    required={'source_row_id','date','rent','region',key_column}
    if not required.issubset(contracts):raise ValueError('정제 계약의 날짜/목표/식별자 누락')
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('error',FutureWarning)
            dates=pd.to_datetime(contracts.date,errors='coerce')
    except (ValueError,TypeError,OverflowError,FutureWarning) as error:
        raise ValueError('계약일은 시간대 없는 현지 달력 날짜여야 합니다') from error
    if not pd.api.types.is_datetime64_any_dtype(dates.dtype):raise ValueError('계약일 자료형 오류')
    if dates.isna().any() or dates.dt.tz is not None or not dates.dt.year.between(2022,2025).all():
        raise ValueError('고정 프로토콜 밖 계약일')
    if not contracts.rent.map(lambda x:isinstance(x,(Real,Decimal,str)) and not isinstance(x,(bool,np.bool_,np.datetime64,np.timedelta64))).all():
        raise ValueError('월세 목표는 날짜·시간이 아닌 실수 금액이어야 합니다')
    try:rent=pd.to_numeric(contracts.rent,errors='coerce')
    except (ValueError,TypeError,OverflowError) as error:raise ValueError('월세 목표 자료형 오류') from error
    if pd.api.types.is_complex_dtype(rent.dtype):raise ValueError('월세 목표는 복소수가 아닌 실수여야 합니다')
    if contracts.rent.map(lambda x:isinstance(x,bool)).any() or not rent.map(lambda x:math.isfinite(x) and x>=0).all():
        raise ValueError('월세 목표의 유한한 비음수 값 필요')
    frame,audit=join_features(contracts,observations,mode,key_column)
    splits=pd.Series('test',index=frame.index)
    splits.loc[dates.dt.year<=2023]='train'
    splits.loc[dates.dt.year.eq(2024)&dates.dt.month.le(6)]='validation'
    splits.loc[dates.dt.year.eq(2024)&dates.dt.month.gt(6)]='calibration'
    target=rent.gt(0).map({True:'monthly',False:'jeonse'})
    features={}
    for feature in audit['features']:
        features[feature]={}
        for t in TARGETS:
            for s in SPLITS:
                values=frame.loc[target.eq(t)&splits.eq(s),feature]
                features[feature][t+'/'+s]=dict(n=len(values),matched=int(values.notna().sum()),missing=int(values.isna().sum()))
    return dict(status='join_diagnostics_only',training_started=False,historical_availability_proven=False,
        mode=mode,input_rows=len(frame),features=features,
        limitations=['분할별 결합률이며 위치 정답·공표시점 사실성·표본 대표성 또는 특징 승인이 아니다.',
                    '현재 스냅숏 모드의 값을 과거에 사용 가능했던 정보로 해석할 수 없다.'])

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--audit',type=Path)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args(argv)
    try:
        raw=args.audit.read_bytes() if args.audit else None
        report=assess_audit(json.loads(raw.decode('utf-8-sig')) if raw is not None else None)
        report['audit_sha256']=hashlib.sha256(raw).hexdigest() if raw is not None else None
        report['method_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        text=json.dumps(report,ensure_ascii=False,indent=2,allow_nan=False)+'\n'
        if args.output:
            with args.output.open('x',encoding='utf-8',newline='\n') as stream:stream.write(text)
        else:print(text,end='')
        # 2 means the research evidence gaps remain, not a failed data audit.
        return 2
    except (OSError,ValueError,TypeError) as error:
        print('연구 준비 검사 실패: '+type(error).__name__+': '+str(error));return 2

if __name__=='__main__':raise SystemExit(main())
