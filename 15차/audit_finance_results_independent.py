"""15차 저장 결과 독립 검산. 생산 financelab 함수를 import하거나 fit하지 않는다."""
import argparse
import datetime
import hashlib
import io
import json
import math
import os
from pathlib import Path
import stat
import sys
import time
import traceback
import unittest
import numpy as np

CANDIDATES={'ridge_001':{'family':'ridge','alpha':1.},
            'ridge_010':{'family':'ridge','alpha':10.},
            'ridge_100':{'family':'ridge','alpha':100.},
            'hgb_07':{'family':'hgb','max_leaf_nodes':7},
            'hgb_15':{'family':'hgb','max_leaf_nodes':15}}
MODES=('ai','penalized','equal','risk_only')
COSTS=(0.,.0001,.0005,.001,.0025)
ROOT=Path(__file__).resolve().parent
NORMALIZED='data/normalized/industry49_vw_daily_1989_2025.npz'
NORMALIZED_SHA='4c6948e42b75e76416d461aeed962bf4ff6ad502be024c44ee8628d054e63a04'
def require(ok,message):
    if not ok:raise ValueError(message)
def finite_array(value):
    result=np.asarray(value,dtype=float)
    require(result.size>0 and np.isfinite(result).all(),'비어 있거나 비유한 수치')
    return result
def integer(value,minimum=0):
    return isinstance(value,(int,np.integer)) and not isinstance(value,(bool,np.bool_)) and value>=minimum
def mean(values):
    values=list(map(float,values))
    require(bool(values),'빈 평균')
    result=math.fsum(values)/len(values)
    require(math.isfinite(result),'비유한 평균')
    return result
def metrics(y,p,lo,hi):
    y,p,lo,hi=map(finite_array,(y,p,lo,hi))
    require(y.shape==p.shape==lo.shape==hi.shape and (hi>=lo).all(),'지표 배열 차원/구간')
    error=(y-p).ravel()
    widths=(hi-lo).ravel()
    iscores=(hi-lo+20*np.maximum(lo-y,0)+20*np.maximum(y-hi,0)).ravel()
    return {'mae':mean(abs(float(e)) for e in error),
            'rmse':math.sqrt(mean(float(e)*float(e) for e in error)),
            'coverage':mean(((lo<=y)&(y<=hi)).ravel()),
            'width':mean(widths),'interval_score':mean(iscores)}
def mature_q(dates,errors,origin,window=252,alpha=.1):
    dates=np.asarray(dates);errors=finite_array(errors)
    require(dates.ndim==1 and np.issubdtype(dates.dtype,np.integer) and
            (dates>=0).all() and (np.diff(dates)>0).all(),'잔차 목표 순서')
    require(errors.ndim==2 and len(errors)==len(dates) and (errors>=0).all(),'잔차 차원/범위')
    require(integer(origin) and integer(window,1) and math.isfinite(alpha) and 0<alpha<1,'잔차 원점/창')
    eligible=[i for i,d in enumerate(dates) if int(d)<=origin][-window:]
    values=sorted(float(x) for x in errors[eligible].ravel())
    rank=math.ceil((len(values)+1)*(1-alpha))
    require(0<rank<=len(values),'유한 잔차 순위 부족')
    return values[rank-1]
def sigma21(returns,targets):
    r=finite_array(returns);targets=np.asarray(targets)
    require(r.ndim==2 and targets.ndim==1 and np.issubdtype(targets.dtype,np.integer),'표준편차 차원')
    result=[]
    for t in targets:
        require(22<=t<len(r),'표준편차 시점 범위')
        # 목표 t의 원점 t-2까지 21개 수익률만 읽는다.
        window=r[int(t)-22:int(t)-1]
        row=[]
        for asset in range(r.shape[1]):
            values=[float(x) for x in window[:,asset]]
            center=mean(values)
            variance=math.fsum((x-center)**2 for x in values)/20
            row.append(max(math.sqrt(variance),.0001))
        result.append(row)
    return np.array(result)
def choose_validation(rows,truth,first_cal):
    require(set(rows)==set(CANDIDATES) and integer(first_cal,2),'검증 후보/원점')
    truth=finite_array(truth);scores={}
    for candidate,(targets,pred) in rows.items():
        targets=np.asarray(targets);pred=finite_array(pred)
        require(targets.ndim==1 and np.issubdtype(targets.dtype,np.integer) and
                pred.shape==(len(targets),truth.shape[1]),'검증 저장 차원')
        positions=[i for i,t in enumerate(targets) if int(t)<=first_cal-2]
        require(bool(positions),'성숙 검증 정답 없음')
        scores[candidate]=mean(abs(float(a)-float(b)) for a,b in
                               zip(pred[positions].ravel(),truth[targets[positions]].ravel()))
    chosen={}
    for family in ('ridge','hgb'):
        chosen[family]=min((c for c in rows if CANDIDATES[c]['family']==family),
                           key=lambda c:(scores[c],c))
    primary=CANDIDATES[min(chosen.values(),key=lambda c:(scores[c],c))]['family']
    return chosen,primary,scores
def validate_weights(w):
    require(len(w)>0 and all(math.isfinite(x) and x>=0 for x in w) and math.fsum(w)<=1,
            '비중은 유한 비음수·무차입이어야 함')
def conservative(values):
    values=list(map(float,values))
    require(values and all(math.isfinite(x) and x>=0 for x in values),'비중 범위')
    while math.fsum(values)>1:
        index=max(range(len(values)),key=values.__getitem__)
        values[index]=math.nextafter(values[index],0.)
    return values
def cost_fraction(current,target,cost):
    u,w=list(map(float,current)),list(map(float,target))
    validate_weights(u);validate_weights(w)
    require(len(u)==len(w) and math.isfinite(cost) and 0<=cost<1,'거래 차원/비용')
    if cost==0 or u==w:return 0.
    # 생산 이분법을 재사용하지 않는다. 부호가 고정되는 구간별 선형식의 해다.
    points=sorted(set([0.,1.]+[1-a/b for a,b in zip(u,w) if b>0 and 0<1-a/b<1]))
    for left,right in zip(points,points[1:]):
        probe=(left+right)/2
        signs=[1 if (1-probe)*b-a>=0 else -1 for a,b in zip(u,w)]
        a=math.fsum(s*(b-v) for s,v,b in zip(signs,u,w))
        b=math.fsum(s*v for s,v in zip(signs,w))
        k=cost*a/(1+cost*b)
        if left-2e-15<=k<=right+2e-15:
            k=max(left,min(right,k))
            residual=abs(k-cost*math.fsum(abs((1-k)*b-a) for a,b in zip(u,w)))
            if 0<=k<1 and residual<=2e-13:return k
    raise ValueError('비용 구간해 없음')
def weights(mu,sigma,q,mode):
    mu,sd=map(finite_array,(mu,sigma))
    require(mu.ndim==sd.ndim==1 and mu.shape==sd.shape and (sd>=0).all() and
            math.isfinite(q) and q>=0 and mode in MODES,'배분 차원/범위')
    score=[]
    for prediction,vol in zip(mu,sd):
        signal=max(-5.,min(5.,float(prediction)/.002))
        penalty=q*max(float(vol),.0001)/.02
        score.append({'ai':signal,'penalized':signal-penalty,'risk_only':-penalty,'equal':0.}[mode])
    high=max(score);raw=[math.exp(v-high) for v in score];total=math.fsum(raw)
    return np.array(conservative(v/total for v in raw))
def simulate_independent(returns,rf,target,cost=.0005,every=5):
    r,c,w=map(finite_array,(returns,rf,target))
    require(r.ndim==2 and w.shape==r.shape and c.shape==(len(r),) and
            (r>=-1).all() and (c>=-1).all() and integer(every,1),'회계 차원/수익률')
    for row in w:validate_weights(row)
    risky=[0.]*r.shape[1];cash=1.;wealth=1.;paths=[];net=[];fees=[]
    def trade(next_weights):
        nonlocal risky,cash,wealth
        current=conservative(h/wealth for h in risky)
        k=cost_fraction(current,next_weights,cost);fee=wealth*k;after=wealth-fee
        new=[after*float(v) for v in next_weights];cash_after=after*(1-math.fsum(next_weights))
        require(math.isclose(math.fsum(new)+cash_after+fee,wealth,rel_tol=2e-12,abs_tol=2e-14),
                '독립 거래 자산 항등식')
        risky,cash,wealth=new,cash_after,after
        return fee
    for day in range(len(r)):
        before=wealth
        if before==0:paths.append(0.);net.append(0.);fees.append(0.);continue
        fee=trade(w[day]) if day%every==0 else 0.
        risky=[h*(1+float(v)) for h,v in zip(risky,r[day])]
        cash*=1+float(c[day]);wealth=math.fsum(risky)+cash
        require(math.isfinite(wealth) and wealth>=0,'독립 자산 범위')
        if day==len(r)-1 and wealth>0:fee+=trade([0.]*len(risky))
        paths.append(wealth);net.append(wealth/before-1);fees.append(fee)
    return {'wealth':np.array(paths),'net_returns':np.array(net),'fees':np.array(fees)}
def effects(ai,equal,penalized,coverage):
    a,e,p,c=map(finite_array,(ai,equal,penalized,coverage))
    require(a.ndim==1 and a.shape==e.shape==p.shape==c.shape and
            all((v>=-1).all() for v in (a,e,p)) and ((c>=0)&(c<=1)).all(),'효과량 차원/범위')
    count=math.ceil(len(a)/20)
    es_a=mean(sorted((-float(x) for x in a),reverse=True)[:count])
    es_p=mean(sorted((-float(x) for x in p),reverse=True)[:count])
    return [mean(float(x)-float(y) for x,y in zip(a,e)),es_a-es_p,mean(c)-.9]
def linear_quantile(sorted_values,probability):
    position=(len(sorted_values)-1)*probability
    left=math.floor(position);fraction=position-left
    return float(sorted_values[left])*(1-fraction)+float(sorted_values[min(left+1,len(sorted_values)-1)])*fraction
def bootstrap_independent(ai,equal,penalized,coverage,reps=9999,block=20,seed=20261203,heartbeat=None):
    arrays=[finite_array(v) for v in (ai,equal,penalized,coverage)]
    point=effects(*arrays)
    require(integer(reps,1) and integer(block,1),'bootstrap 횟수/블록')
    n=len(arrays[0]);rng=np.random.default_rng(seed);draws=[[],[],[]]
    for b in range(reps):
        starts=rng.integers(0,n,size=math.ceil(n/block))
        indices=np.array([(int(s)+offset)%n for s in starts for offset in range(block)][:n])
        result=effects(*(a[indices] for a in arrays))
        for j,value in enumerate(result):draws[j].append(value)
        if heartbeat is not None and (b%250==0 or b==reps-1):heartbeat(b+1,reps)
    tail=.05/6
    limits=[[linear_quantile(sorted(row),tail),linear_quantile(sorted(row),1-tail)] for row in draws]
    return {'effects':point,'intervals':limits,'family':3,'tail':tail,'repetitions':reps,
            'block':block,'seed':seed,'conditional_on_fixed_paths':True,'model_selection_repeated':False}


def strict_json(content):
    def pairs(values):
        result={}
        for key,value in values:
            require(key not in result,'중복 JSON key')
            result[key]=value
        return result
    def invalid(value):raise ValueError('비유한 JSON 상수: '+value)
    value=json.loads(content.decode('utf-8-sig'),object_pairs_hook=pairs,parse_constant=invalid)
    def walk(item):
        if isinstance(item,float):require(math.isfinite(item),'JSON 비유한 숫자')
        elif isinstance(item,dict):
            for entry in item.values():walk(entry)
        elif isinstance(item,list):
            for entry in item:walk(entry)
    walk(value);return value
def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf8')
def sha(content):return hashlib.sha256(content).hexdigest()
def safe_path(path,root):
    path=Path(path).absolute();root=Path(root).resolve()
    for part in (path,*path.parents):
        try:info=part.lstat()
        except FileNotFoundError:continue
        require(not stat.S_ISLNK(info.st_mode) and
                not getattr(info,'st_file_attributes',0)&getattr(stat,'FILE_ATTRIBUTE_REPARSE_POINT',1024),
                '링크/reparse 경로 거부')
    require(path.resolve().is_relative_to(root),'허용 root 밖 경로')
    return path
def metadata(path):
    info=Path(path).stat()
    return {k:getattr(info,k) for k in ('st_dev','st_ino','st_size','st_mtime_ns','st_ctime_ns')}
class ReadOnce:
    def __init__(self,root):
        self.root=Path(root).resolve();self.records={};self.json_cache={};self.npz_count=0
    def bytes(self,path,expected=None):
        path=safe_path(path,self.root);key=str(path.resolve())
        require(key not in self.records,'같은 파일 재읽기 거부: '+key)
        before=metadata(path)
        require(before['st_size']<1024**3,'1GiB 이상 파일은 감사 범위 밖')
        with path.open('rb') as stream:
            content=stream.read()
        after=metadata(path)
        require(before==after and len(content)==before['st_size'],'읽는 동안 파일 변경')
        digest=sha(content)
        if expected is not None:require(digest==expected,'파일 SHA 불일치: '+key)
        self.records[key]={'path':key,'sha256':digest,'metadata':after,'reads':1}
        return content
    def json(self,path):
        key=str(Path(path).resolve())
        if key not in self.json_cache:self.json_cache[key]=strict_json(self.bytes(path))
        return self.json_cache[key]
    def npz(self,path,expected,keys):
        content=self.bytes(path,expected);self.npz_count+=1
        with np.load(io.BytesIO(content),allow_pickle=False) as source:
            require(len(source.files)==len(set(source.files)) and set(source.files)==set(keys),'NPZ 정확 스키마 불일치')
            arrays={key:source[key].copy() for key in keys}
        return arrays
    def final_check(self):
        # NPZ는 다시 읽지 않는다. 작은 JSON만 전후 SHA를 대조한다.
        for name,record in self.records.items():
            safe_path(name,self.root)
            require(metadata(name)==record['metadata'],'감사 중 metadata 변경: '+name)
            if Path(name).suffix.lower()=='.json':
                require(sha(Path(name).read_bytes())==record['sha256'],'감사 중 JSON 변경: '+name)
def compare_numeric(actual,expected,label,rtol=2e-9,atol=2e-12):
    a,e=map(finite_array,(actual,expected))
    require(a.shape==e.shape,label+': 차원 불일치')
    difference=np.abs(a-e);threshold=atol+rtol*np.abs(e)
    require((difference<=threshold).all(),label+': 수치 불일치 max='+str(float(difference.max())))
    return {'label':label,'n':int(a.size),'max_abs_difference':float(difference.max()),
            'rtol':rtol,'atol':atol}
ASSETS=('Agric','Food','Soda','Beer','Smoke','Toys','Fun','Books','Hshld','Clths',
        'Hlth','MedEq','Drugs','Chems','Rubbr','Txtls','BldMt','Cnstr','Steel','FabPr',
        'Mach','ElcEq','Autos','Aero','Ships','Guns','Gold','Mines','Coal','Oil',
        'Util','Telcm','PerSv','BusSv','Hardw','Softw','Chips','LabEq','Paper','Boxes',
        'Trans','Whlsl','Rtail','Meals','Banks','Insur','RlEst','Fin','Other')
def quarter_targets(dates,year,quarter):
    start=f'{year}{3*quarter-2:02d}01'
    end=f'{year+1}0101' if quarter==4 else f'{year}{3*quarter+1:02d}01'
    return np.array([i for i,day in enumerate(dates) if start<=str(day)<end],dtype=np.int64)
def audit_execute(args,progress):
    base=ROOT.parents[1];reader=ReadOnce(base);progress('identity')
    gate=reader.json(args.gate);output=safe_path(gate['output'],base/'실제 실험'/'15차')
    require(gate.get('run_id')==args.run_id and gate.get('fit_budget')==188,'요청 실행 identity/예산')
    require(gate.get('user_execution_authorized') is True,'원 실행 승인 결속')
    require(not (output/'run.lock').exists(),'실제 실행 잠금 존재: 완료 전 감사 금지')
    identity=reader.json(output/'run_identity.json');summary=reader.json(output/'summary.json')
    selection=reader.json(output/'selection.json');done=reader.json(output/'predictions_complete.json')
    final_progress=reader.json(output/'progress.json')
    require(identity.get('run_id')==args.run_id and identity.get('gate_files')==gate['files'] and
            identity.get('approved_gate_sha256')==sha(canonical(gate)),'원 실행 gate 결속')
    require(summary.get('status')=='outputs_ready_for_independent_validation' and
            summary.get('research_complete') is False and final_progress.get('research_complete') is False and
            final_progress.get('status')=='outputs_ready_for_independent_validation','완결 저장 결과 대기 상태 필요')
    require(done.get('new_fits',-1)+done.get('reused_fits',-1)==188 and
            done.get('expected_fits')==188 and final_progress.get('completed_fits')==188,
            '188fit 저장 계수')
    files=gate['files'];require(files.get(NORMALIZED)==NORMALIZED_SHA,'고정 원본 SHA')
    # 원자료1회 바이트를 hash하고 그 동일 버퍼만 소비한다.
    normalized=reader.npz(ROOT/NORMALIZED,NORMALIZED_SHA,{'dates','assets','returns','rf'})
    dates=normalized['dates'];returns=normalized['returns'];rf=normalized['rf'];assets=normalized['assets']
    require(dates.shape==(9319,) and returns.shape==(9319,49) and rf.shape==(9319,) and
            assets.shape==(49,) and tuple(map(str,assets))==ASSETS,'원행/49산업 순서/차원')
    require(dates[0]=='19890103' and dates[-1]=='20251231' and
            all(str(a)<str(b) for a,b in zip(dates,dates[1:])),'원 거래일 순서/범위')
    for day in dates:datetime.datetime.strptime(str(day),'%Y%m%d')
    require(np.isfinite(returns).all() and np.isfinite(rf).all() and
            (returns>=-1).all() and (rf>=-1).all(),'원 수익률/RF 범위')
    for relative,expected in files.items():
        if relative==NORMALIZED:continue
        path=safe_path(ROOT/relative,ROOT)
        require(path.suffix.lower() in ('.py','.md','.json') and path.stat().st_size<5*1024**2,
                '대형/범위 밖 manifest 재읽기 거부')
        reader.bytes(path,expected)
    start=next(i for i,day in enumerate(dates) if day>='19900101')
    first_cal=next(i for i,day in enumerate(dates) if day>='20150101')
    collected={};quarter_records=[];step=0
    chosen=None;primary=None;scores=None
    for stage,first,last in (('validation',2010,2014),('calibration',2015,2019),('test',2020,2025)):
        if stage!='validation' and chosen is None:
            rows={candidate:(np.concatenate(collected[('validation',candidate)][0]),
                             np.concatenate(collected[('validation',candidate)][1])) for candidate in CANDIDATES}
            chosen,primary,scores=choose_validation(rows,returns,first_cal)
            require(selection.get('chosen')==chosen and selection.get('primary_family')==primary and
                    selection.get('selection_asof_target_index')==first_cal-2,'검증 선택/cutoff')
            for candidate,value in scores.items():compare_numeric([value],[selection['mae'][candidate]],'선택 MAE '+candidate,2e-12,2e-15)
        for year in range(first,last+1):
            for quarter in range(1,5):
                targets=quarter_targets(dates,year,quarter);require(len(targets)>0,'분기 거래일 없음')
                candidates=list(CANDIDATES) if stage=='validation' else [chosen['ridge'],chosen['hgb']]
                for candidate in candidates:
                    stem=f'{stage}_{year}q{quarter}_{candidate}';receipt=reader.json(output/(stem+'_receipt.json'))
                    contract={k:receipt['contract'].get(k) for k in ('run_id','frozen_files','runtime','python_sha')}
                    expected_contract={'run_id':args.run_id,'frozen_files':files,'runtime':gate['package_versions'],
                                       'python_sha':gate['python_executable_sha256']}
                    require(contract==expected_contract,'분기 원 실행 조건 불일치 '+stem)
                    expected={**expected_contract,'stage':stage,'year':year,'quarter':quarter,'candidate':candidate,
                              'train_first_target':start,'train_last_target':int(targets[0])-2,
                              'first_prediction_target':int(targets[0]),'parameters':CANDIDATES[candidate]}
                    require(receipt['contract']==expected and receipt.get('artifact')==stem+'.npz','분기 시간/후보/파라미터 '+stem)
                    arrays=reader.npz(output/(stem+'.npz'),receipt['sha256'],{'targets','predictions'})
                    tt=arrays['targets'];pred=finite_array(arrays['predictions'])
                    require(np.issubdtype(tt.dtype,np.integer) and np.array_equal(tt,targets) and
                            pred.shape==(len(targets),49),'분기 저장 타깃/순서/예측 차원 '+stem)
                    step+=1;counts=receipt['counts']
                    require(integer(counts.get('new_fits')) and integer(counts.get('reused_fits')) and
                            counts['new_fits']+counts['reused_fits']==step,'분기 fit 계수 '+stem)
                    group=collected.setdefault((stage,candidate),([],[]));group[0].append(tt);group[1].append(pred)
                    quarter_records.append({'artifact':stem+'.npz','rows':len(tt),'first_target':int(tt[0]),
                                            'last_target':int(tt[-1]),'fit_receipt_sha256':reader.records[str((output/(stem+'_receipt.json')).resolve())]['sha256']})
                    progress('prediction_read',step,188)
    require(step==188 and chosen==done.get('chosen') and primary==done.get('primary_family')==summary.get('primary_family'),
            '완료 선택/주모델/예산')
    checks=[];family_reports={}
    for family in ('ridge','hgb'):
        progress('evaluation_'+family)
        candidate=chosen[family]
        cal=collected[('calibration',candidate)];test=collected[('test',candidate)]
        ct,cp=np.concatenate(cal[0]),np.concatenate(cal[1]);tt,tp=np.concatenate(test[0]),np.concatenate(test[1])
        expected_cal=np.array([i for i,d in enumerate(dates) if '20150101'<=d<'20200101'])
        expected_test=np.array([i for i,d in enumerate(dates) if '20200101'<=d<'20260101'])
        require(np.array_equal(ct,expected_cal) and np.array_equal(tt,expected_test),'연도 전체 거래일 누락/순서')
        receipt=reader.json(output/(family+'_evaluation')/'receipt.json')
        expected_contract={**{k:identity_value for k,identity_value in
                             [('run_id',args.run_id),('frozen_files',files),('runtime',gate['package_versions']),
                              ('python_sha',gate['python_executable_sha256'])]},
                           'family':family,'candidate':candidate,'primary':family==primary}
        require(receipt.get('status')=='complete' and receipt.get('contract')==expected_contract,'평가 영수증 조건')
        saved_summary=receipt['summary']
        require(sha(canonical(saved_summary))==receipt.get('summary_sha256') and
                saved_summary==summary['models'][family] and saved_summary.get('candidate')==candidate,'평가 요약 hash/상위 요약 연결')
        keys={'target_indices','target_dates','truth','prediction','low','high','q','coverage_by_date'}
        keys.update(f'{cost}_{mode}_{field}' for cost in map(str,COSTS) for mode in MODES for field in ('net_returns','wealth','fees'))
        saved=reader.npz(output/(family+'_evaluation')/'arrays.npz',receipt['arrays_sha256'],keys)
        require(np.array_equal(saved['target_indices'],tt) and np.array_equal(saved['target_dates'],dates[tt]) and
                np.array_equal(saved['truth'],returns[tt]) and np.array_equal(saved['prediction'],tp),
                '평가 타깃/원행/정답/48분기 예측 정확 동일성')
        cal_sd=sigma21(returns,ct);sd=sigma21(returns,tt)
        cal_error=np.abs(returns[ct]-cp)/cal_sd;test_error=np.abs(returns[tt]-tp)/sd
        available=np.concatenate([ct,tt]);errors=np.concatenate([cal_error,test_error])
        q=[]
        for number,t in enumerate(tt):
            q.append(mature_q(available,errors,int(t)-2))
            if number%100==0:progress('mature_quantiles_'+family,number,len(tt))
        q=np.array(q);lo=tp-q[:,None]*sd;hi=tp+q[:,None]*sd
        coverage=((returns[tt]>=lo)&(returns[tt]<=hi)).sum(axis=1)/49
        for field,expected in [('q',q),('low',lo),('high',hi),('coverage_by_date',coverage)]:
            checks.append(compare_numeric(saved[field],expected,family+'_'+field))
        calculated=metrics(returns[tt],tp,lo,hi)
        require(set(saved_summary['prediction_metrics'])==set(calculated),'예측 지표 정확 필드')
        for field,value in calculated.items():
            checks.append(compare_numeric([saved_summary['prediction_metrics'][field]],[value],family+'_'+field))
        targets={mode:np.stack([weights(mu,vol,float(qv),mode) for mu,vol,qv in zip(tp,sd,q)]) for mode in MODES}
        main={}
        for cost in COSTS:
            for mode in MODES:
                result=simulate_independent(returns[tt],rf[tt],targets[mode],cost,5)
                for field in ('net_returns','wealth','fees'):
                    checks.append(compare_numeric(saved[f'{cost}_{mode}_{field}'],result[field],f'{family}_{cost}_{mode}_{field}'))
                strategy_summary=saved_summary['strategies'][str(cost)][mode]
                for field,value in [('terminal_wealth',result['wealth'][-1]),('mean_net_return',mean(result['net_returns'])),
                                    ('fee_total',math.fsum(result['fees']))]:
                    checks.append(compare_numeric([strategy_summary[field]],[value],f'{family}_{cost}_{mode}_{field}'))
                if cost==.0005:main[mode]=result
                progress('strategy_'+family+'_'+str(cost)+'_'+mode)
        inference=None
        if family==primary:
            inference=bootstrap_independent(main['ai']['net_returns'],main['equal']['net_returns'],
                                            main['penalized']['net_returns'],coverage,
                                            heartbeat=lambda n,total:progress('bootstrap_'+family,n,total))
            for field in ('effects','intervals'):
                checks.append(compare_numeric(saved_summary['inference'][field],inference[field],family+'_'+field,2e-8,2e-12))
            for field in ('family','tail','repetitions','block','seed','conditional_on_fixed_paths','model_selection_repeated'):
                require(saved_summary['inference'][field]==inference[field],'CI 계약 '+field)
        else:require(saved_summary['inference']=={'status':'secondary_model_no_confirmatory_claim'},'보조모델 확증 오인')
        family_reports[family]={'candidate':candidate,'primary':family==primary,'calibration_dates':len(ct),
            'test_dates':len(tt),'assets':49,'test_observations':int(tp.size),'prediction_metrics':calculated,
            'q_min':float(q.min()),'q_max':float(q.max()),'main_5bp':{mode:{'terminal_wealth':float(v['wealth'][-1]),
                'mean_net_return':mean(v['net_returns']),'fee_total':math.fsum(v['fees'])} for mode,v in main.items()},
            'primary_inference':inference,'descriptive_main_5bp':{mode:descriptive(v['net_returns'],v['wealth'],dates[tt],coverage) for mode,v in main.items()}}
    progress('final_identity_check')
    require(reader.npz_count==191,'정확191 NPZ 단일읽기 필요')
    reader.final_check()
    return {'status':'PASS_SAVED_NUMERICAL_IDENTITY','run_id':args.run_id,'research_complete_authorized':False,
            'normalized_rows':9319,'assets':list(ASSETS),'asset_order_sha256':sha(canonical(list(ASSETS))),
            'selection':{'chosen':chosen,'primary_family':primary,'mae':scores,'asof_target_index':first_cal-2,
                         'excluded_validation_target':first_cal-1},
            'families':family_reports,'comparisons':checks,'prediction_artifacts':quarter_records,
            'file_reads':list(reader.records.values()),'npz_single_reads':reader.npz_count,
            'new_research_fits':0,'automatic_retry':False,
            'limits':['원 ZIP을 재생하지 않으므로 normalized 이전의 원자료 진실·PIT·권리는 승인하지 않는다.',
                      '모델을 fit/예측하지 않았으며 checkpoint joblib 전수 모델 검사는 하지 않는다.',
                      'CI는 저장된 고정 경로 조건부이며 모델 선택/학습/온라인보정 과정 전체 불확실성을 포함하지 않는다.',
                      '감독 raw exitcode는 이 수치 검산으로 소급 생성하지 않는다.',
                      '통계적 재현과 경제적 인과효과·수익 보장·과학 최종 승인은 구분한다.']}
def write_new(path,value):
    with Path(path).open('x',encoding='utf8') as stream:
        json.dump(value,stream,ensure_ascii=False,allow_nan=False,indent=2);stream.write('\n')
        stream.flush();os.fsync(stream.fileno())
def process_creation():
    if os.name!='nt':return None
    import ctypes
    class FILETIME(ctypes.Structure):
        _fields_=[('low',ctypes.c_uint32),('high',ctypes.c_uint32)]
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    kernel.GetCurrentProcess.restype=ctypes.c_void_p
    kernel.GetProcessTimes.argtypes=[ctypes.c_void_p,*([ctypes.POINTER(FILETIME)]*4)]
    times=[FILETIME() for _ in range(4)]
    require(kernel.GetProcessTimes(kernel.GetCurrentProcess(),*(ctypes.byref(t) for t in times)), '프로세스 creation 조회 실패')
    return (times[0].high<<32)|times[0].low

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--fixture',action='store_true')
    mode.add_argument('--execute',action='store_true')
    parser.add_argument('--gate',type=Path)
    parser.add_argument('--run-id')
    parser.add_argument('--report',type=Path)
    parser.add_argument('--state',type=Path)
    parser.add_argument('--approval-note')
    args=parser.parse_args()
    if args.fixture:
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(FixtureTests))
        return 0 if result.wasSuccessful() else 1
    require(all((args.gate,args.run_id,args.report,args.state,args.approval_note)),'명시 승인/결속/새 출력 인자 필요')
    for path in (args.report,args.state):
        safe_path(path,ROOT/'docs')
        require(path.name.startswith('15차_결과독립검증') and path.suffix=='.json','감사 전용 새 JSON 경로')
        require(not path.exists(),'이전 감사 결과/상태 덮어쓰기 금지')
    require(args.report.resolve()!=args.state.resolve(),'보고서/상태 경로 중복')
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    state={'status':'RUNNING','pid':os.getpid(),'argv':sys.argv,'cwd':os.getcwd(),'started_at':started,
           'run_id':args.run_id,'approval_note':args.approval_note,'script_sha256':sha(Path(__file__).read_bytes()),
           'python_executable':sys.executable,'python_executable_sha256':sha(Path(sys.executable).read_bytes()),'python_version':sys.version,'numpy_version':np.__version__,'process_creation_filetime':process_creation(),'new_research_fits':0,'automatic_retry':False}
    write_new(args.state,state)
    def progress(phase,count=None,total=None):
        state.update({'phase':phase,'count':count,'total':total,'heartbeat_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
        temporary=args.state.with_suffix('.writing')
        with temporary.open('w',encoding='utf8') as stream:json.dump(state,stream,ensure_ascii=False,allow_nan=False,indent=2)
        os.replace(temporary,args.state)
        print(json.dumps({'phase':phase,'count':count,'total':total},ensure_ascii=False),flush=True)
    try:
        report=audit_execute(args,progress)
        report.update({'started_at':started,'finished_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
                       'audit_runtime':{k:state[k] for k in ('pid','argv','cwd','script_sha256','python_executable','python_executable_sha256','python_version','numpy_version','process_creation_filetime','approval_note')}})
        write_new(args.report,report);state['status']='PASS';progress('complete');return 0
    except BaseException as error:
        failure={'status':'FAIL_NO_AUTOMATIC_RETRY','type':type(error).__name__,'error':str(error),
                 'traceback':traceback.format_exc(),'state':dict(state),'new_research_fits':0}
        if not args.report.exists():write_new(args.report,failure)
        state['status']='FAIL';state['error']=str(error);progress('failed')
        raise

def descriptive(net,wealth,dates,coverage):
    net,wealth,coverage=map(finite_array,(net,wealth,coverage));dates=np.asarray(dates)
    require(net.ndim==1 and net.shape==wealth.shape==coverage.shape==dates.shape and
            (wealth>=0).all(),'기술통계 차원/자산')
    count=math.ceil(len(net)/20);peak=1.;drawdown=0.
    for value in wealth:
        peak=max(peak,float(value))
        drawdown=max(drawdown,1-float(value)/peak)
    annual={}
    for year in sorted(set(str(day)[:4] for day in dates)):
        values=[float(value) for day,value in zip(dates,coverage) if str(day).startswith(year)]
        annual[year]={'days':len(values),'coverage':mean(values)}
    return {'days':len(net),'es95':mean(sorted((-float(x) for x in net),reverse=True)[:count]),
            'maximum_drawdown':drawdown,'initial_wealth_in_drawdown':1.,'coverage_by_year':annual}

class FixtureTests(unittest.TestCase):
    def test_metrics_hand_interval_penalty(self):
        # 하단 이탈 벌점 20*0.5를 빼먹으면 실패한다.
        out=metrics(np.array([0.,2.]),np.array([1.,2.]),np.array([.5,1.5]),np.array([1.5,2.5]))
        self.assertEqual(out['mae'],.5);self.assertAlmostEqual(out['rmse'],math.sqrt(.5))
        self.assertEqual(out['coverage'],.5);self.assertEqual(out['width'],1.)
        self.assertEqual(out['interval_score'],6.)
    def test_maturity_excludes_future_and_rank(self):
        # 미래 잔차 또는 순위의 ceil 규칙 변경을 잡는다.
        self.assertEqual(mature_q(np.arange(10),np.arange(1.,11.)[:,None],8,5,.2),9.)
        with self.assertRaises(ValueError):mature_q(np.arange(10),np.ones((10,1)),float('inf'))
        with self.assertRaises(ValueError):mature_q(np.array([1]),np.array([[1.]]),1,252,.1)
    def test_sigma_uses_origin_target_minus_two(self):
        # 목표64의 창은42..62이며63이 아니므로 미래 변조는 불변이다.
        r=np.arange(70,dtype=float)[:,None]/100
        expected=math.sqrt(38.5)/100
        self.assertAlmostEqual(float(sigma21(r,np.array([64]))[0,0]),expected)
        r[63:]=100
        self.assertAlmostEqual(float(sigma21(r,np.array([64]))[0,0]),expected)
    def test_validation_cutoff_and_deterministic_tie(self):
        # 마지막 검증 목표9를 점수에 넣으면 ridge_010으로 바뀐다.
        y=np.zeros((12,1));rows={}
        for name,p in [('ridge_001',[1,100]),('ridge_010',[2,0]),('ridge_100',[3,0]),('hgb_07',[4,0]),('hgb_15',[4,0])]:
            rows[name]=(np.array([8,9]),np.array(p,dtype=float)[:,None])
        chosen,primary,score=choose_validation(rows,y,10)
        self.assertEqual(chosen,{'ridge':'ridge_001','hgb':'hgb_07'})
        self.assertEqual(primary,'ridge');self.assertEqual(score['ridge_001'],1.)
    def test_cost_piecewise_hand_cases(self):
        # 단순 c*원비중차 근사를 정확한 암묵해로 오인하면 실패한다.
        self.assertAlmostEqual(cost_fraction([0.],[1.],.01),.01/1.01)
        self.assertAlmostEqual(cost_fraction([1.],[0.],.01),.01)
        self.assertAlmostEqual(cost_fraction([1.,0.],[0.,1.],.01),.02/1.01)
        self.assertEqual(cost_fraction([.2,.3],[.2,.3],.01),0.)
    def test_entry_terminal_fee(self):
        result=simulate_independent(np.zeros((1,1)),np.zeros(1),np.ones((1,1)),.01)
        self.assertAlmostEqual(result['wealth'][0],.99/1.01)
        self.assertAlmostEqual(result['net_returns'][0],.99/1.01-1)
    def test_drift_and_cash_rf(self):
        result=simulate_independent(np.array([[1.,0.],[0.,1.]]),np.zeros(2),np.full((2,2),.5),0.)
        np.testing.assert_allclose(result['wealth'],[1.5,2.])
        cash=simulate_independent(np.zeros((2,1)),np.array([.1,.2]),np.zeros((2,1)),0.)
        self.assertAlmostEqual(cash['wealth'][-1],1.32)
    def test_bankruptcy_keeps_dates(self):
        result=simulate_independent(np.array([[-1.],[.2],[.3]]),np.zeros(3),np.ones((3,1)),0.,1)
        np.testing.assert_array_equal(result['wealth'],[0.,0.,0.])
        np.testing.assert_array_equal(result['net_returns'],[-1.,0.,0.])
    def test_allocation_conserves_exposure(self):
        np.testing.assert_allclose(weights([0.,0.],[.01,.01],1.,'ai'),[.5,.5])
        np.testing.assert_allclose(weights([0.,0.],[.01,.01],1.,'penalized'),[.5,.5])
        self.assertLessEqual(math.fsum(weights([.1,-.1,.0],[.01,.02,.03],2.,'ai')),1.)
    def test_effects_and_constant_bootstrap(self):
        point=effects([.1,-.1],[0.,-.2],[0.,-.05],[1.,.8])
        np.testing.assert_allclose(point,[.1,.05,0.],atol=1e-16)
        out=bootstrap_independent(np.full(7,.1),np.zeros(7),np.zeros(7),np.full(7,.9),19,3,5)
        np.testing.assert_allclose(out['intervals'],[[.1,.1],[-.1,-.1],[0.,0.]],atol=1e-16)
    def test_nonfinite_and_leverage_rejected(self):
        with self.assertRaises(ValueError):metrics([0.],[float('nan')],[0.],[1.])
        with self.assertRaises(ValueError):cost_fraction([0.],[1.0000000000001],.01)
        with self.assertRaises(ValueError):simulate_independent([[-1.1]],[0.],[[1.]],0.)
    def test_strict_json_rejects_duplicate_nonfinite(self):
        self.assertEqual(strict_json(b'{"a":1}'),{'a':1})
        for content in (b'{"a":1,"a":2}',b'{"a":NaN}',b'{"a":1e309}'):
            with self.assertRaises(ValueError):strict_json(content)
    def test_payload_hash_and_single_read(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'toy.npz';np.savez_compressed(path,x=np.array([1.,2.]))
            digest=hashlib.sha256(path.read_bytes()).hexdigest();reader=ReadOnce(Path(folder))
            arrays=reader.npz(path,digest,{'x'})
            np.testing.assert_array_equal(arrays['x'],[1.,2.])
            with self.assertRaises(ValueError):reader.npz(path,digest,{'x'})
            with self.assertRaises(ValueError):ReadOnce(Path(folder)).npz(path,'0'*64,{'x'})
    def test_npz_unknown_schema_refused(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'toy.npz';np.savez_compressed(path,x=np.array([1.]))
            with self.assertRaises(ValueError):ReadOnce(Path(folder)).npz(path,None,{'x','y'})
    def test_reader_refuses_outside_root(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):ReadOnce(Path(folder)).bytes(Path(folder).parent/'outside')
    def test_numeric_comparison_rejects_shape_and_nan(self):
        self.assertEqual(compare_numeric([1.],[1.],'동일')['max_abs_difference'],0.)
        with self.assertRaises(ValueError):compare_numeric([1.,2.],[1.],'차원')
        with self.assertRaises(ValueError):compare_numeric([float('nan')],[0.],'비유한')
        with self.assertRaises(ValueError):compare_numeric([1.],[2.],'불일치')


    def test_descriptive_drawdown_includes_initial_one_and_yearly_coverage(self):
        out=descriptive(np.array([.1,-.5,.2]),np.array([.8,.9,.72]),np.array(['20200102','20200103','20210104']),np.array([.5,1.,0.]))
        self.assertEqual(out['days'],3);self.assertAlmostEqual(out['es95'],.5)
        self.assertAlmostEqual(out['maximum_drawdown'],.28)
        self.assertEqual(out['coverage_by_year'],{'2020':{'days':2,'coverage':.75},'2021':{'days':1,'coverage':0.}})

if __name__=='__main__':
    sys.exit(main())
