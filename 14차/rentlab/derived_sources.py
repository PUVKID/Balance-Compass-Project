"""Bounded SBIZ aggregate lineage checks; never certify historical availability."""
from datetime import datetime
import csv,hashlib,io,json

AVAILABILITY='derived_artifact_available_at_not_original_publication'
VALIDITY='nominal_snapshot_analysis_window_not_verified_historical_validity'


def require(condition,message):
    if not condition:raise ValueError('파생 계보: '+message)


def timestamp(value):
    try:result=datetime.fromisoformat(str(value).replace('Z','+00:00'))
    except (ValueError,TypeError) as e:raise ValueError('파생 계보: 가용시각 형식') from e
    require(result.tzinfo is not None,'시간대 누락')
    return result


def validate_aggregate_bytes(path,source,entry,snapshot):
    """Validate the exact bytes parsed, independently of JSON's declared lineage."""
    raw=path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==source['sha256'],'읽은 집계 CSV 바이트 해시')
    try:
        reader=csv.DictReader(io.StringIO(raw.decode(source.get('encoding','utf-8-sig')),newline=''),strict=True)
        require(reader.fieldnames is not None and len(reader.fieldnames)==4 and set(reader.fieldnames)=={'snapshot','district_code','district_names','store_rows'},'집계 CSV 4열 명세')
        codes=set();total=0;rows=0
        for row in reader:
            require(None not in row and all(v is not None and '\x00' not in v for v in row.values()),'집계 CSV 행 구조/NUL')
            require(row['snapshot']==snapshot,'실제 CSV 행 판본 불일치')
            code=row['district_code'];value=row['store_rows'];names=row['district_names'].split('|')
            require(len(code)==5 and code.isascii() and code.isdecimal() and code not in codes,'집계 코드 형식/중복')
            require(all(n.strip()==n and len(n.split())>=2 for n in names) and len(names)==len(set(names)),'집계 시도/지역 명칭 집합')
            require(value.isascii() and value.isdecimal(),'집계 수록건수는 비음수 정수')
            codes.add(code);rows+=1;total+=int(value)
    except (UnicodeError,LookupError,csv.Error) as e:raise ValueError('파생 계보: 집계 CSV 구문/인코딩') from e
    require(rows==source['rows']==entry['district_rows'] and total==entry['source_rows'],'실제 집계 행수/원행 합계 불일치')


def validate_derived_source(source,descriptor,checked):
    """Hash and cross-bind retained receipts, audits, transforms and aggregate review."""
    lineage=source.get('derived_lineage')
    require(isinstance(lineage,dict),'명세 누락')
    require(type(lineage.get('schema_version')) is int and lineage['schema_version']==1,'schema version')
    require(lineage.get('kind')=='sbiz_count_aggregate','허용하지 않는 파생 종류')
    for flag in ['historical_availability_proven','feature_approved']:
        require(lineage.get(flag) is False,'역사성/특징 승인 소급 금지')
    require(descriptor.get('historical_availability_proven') is False and descriptor.get('allowed_modes')==['retrospective_snapshot'],'회고 전용 명세 필요')
    require(descriptor.get('feature_approved',False) is False,'입력 구조검사에서 특징 승인 소급 금지')
    require(lineage.get('availability_time_semantics')==AVAILABILITY and lineage.get('validity_semantics')==VALIDITY,'시각/유효기간 의미 누락')
    snapshot=lineage.get('snapshot')
    require(isinstance(snapshot,str) and len(snapshot)==8 and snapshot.isascii() and snapshot.isdecimal(),'판본 형식')
    try:day=datetime.strptime(snapshot,'%Y%m%d').date()
    except ValueError as e:raise ValueError('파생 계보: 판본 날짜') from e
    require(day.strftime('%Y%m%d')==snapshot,'판본 날짜 형식')
    original_status=lineage.get('original_csv_status')
    require(original_status in {'quarantined','strict_validated'},'원본 CSV 상태 누락')
    require(lineage.get('original_csv_approved') is (original_status=='strict_validated'),'원본 승인 상태 위조')
    refs=lineage.get('references')
    common={'original_zip','source_receipt','aggregate_index','transform_code','independent_review'}
    branch={'normalization_manifest','original_value_audit','aggregation_report'} if original_status=='quarantined' else {'strict_quality_report'}
    require(isinstance(refs,dict) and set(refs)==common|branch,'필수 참조/분기 불일치')
    paths={k:checked(record) for k,record in refs.items()}
    def document(role):
        raw=paths[role].read_bytes()
        require(hashlib.sha256(raw).hexdigest()==refs[role]['sha256'],'읽은 근거 바이트 해시 불일치')
        try:result=json.loads(raw.decode('utf-8-sig'))
        except (ValueError,UnicodeError) as e:raise ValueError('파생 계보: JSON 근거 형식') from e
        require(isinstance(result,dict),'근거 객체 필요')
        return result
    def selected(records):
        require(isinstance(records,list) and all(isinstance(x,dict) for x in records),'판별 근거 목록')
        found=[x for x in records if x.get('snapshot')==snapshot]
        require(len(found)==1,'유일한 판별 근거 필요')
        return found[0]
    receipt=document('source_receipt');index=document('aggregate_index');review=document('independent_review')
    require(receipt.get('source_id')=='SBIZ_STORES' and receipt.get('raw_sha256')==refs['original_zip']['sha256'],'원ZIP/취득명세 연결')
    require(isinstance(receipt.get('selected_history'),dict) and receipt['selected_history'].get('snapshot_date')==day.isoformat(),'취득 명목판 연결')
    require(index.get('status')=='candidate_vintage_aggregates_not_feature_manifest','집계 후보 명세 상태')
    for flag in ['historical_availability_proven','feature_approved']:
        require(index.get(flag) is False,'집계 명세 승인 소급')
    entry=selected(index.get('files'));source_path=checked(source)
    require((paths['aggregate_index'].parent/entry.get('path','')).resolve()==source_path,'출력 경로 연결')
    require(entry.get('sha256')==source['sha256'] and type(entry.get('district_rows')) is int and entry['district_rows']==source['rows'],'출력 해시/행수 연결')
    require(type(entry.get('source_rows')) is int and entry['source_rows']>0,'원행수 형식')
    for flag in ['historical_availability_proven','feature_approved']:require(entry.get(flag) is False,'판별 승인 소급')
    validate_aggregate_bytes(source_path,source,entry,snapshot)
    require(review.get('verdict')=='PASS' and review.get('open_actionable_findings')==[],'미완료/실패 독립 검토')
    bindings=review.get('input_code_report_sha256')
    require(isinstance(bindings,dict),'독립 검토 지문 누락')
    reviewed={'aggregate_index','transform_code'} | ({'original_value_audit','aggregation_report'} if original_status=='quarantined' else {'strict_quality_report'})
    for role in reviewed:require(bindings.get(paths[role].name)==refs[role]['sha256'],'독립 검토 입력 지문 불일치')
    available=timestamp(source['acquired_at'])
    require(available>=timestamp(receipt.get('acquired_at')) and available>=timestamp(index.get('created_at')),'근거 생성 전 가용시각')
    if original_status=='quarantined':
        require(receipt.get('status')=='failed_acquisition_or_validation' and entry.get('source_kind')=='normalized_derivative_candidate','원본 격리 유지 필요')
        norm=document('normalization_manifest');audit=document('original_value_audit');aggregate=document('aggregation_report')
        require(norm.get('status')=='normalized_source_candidate' and norm.get('snapshot')==snapshot,'정규화 상태/판본')
        require(norm.get('source_manifest_sha256')==refs['source_receipt']['sha256'] and norm.get('source_zip_sha256')==refs['original_zip']['sha256'],'정규화 원본 연결')
        require(norm.get('historical_availability_proven') is False and norm.get('feature_approved') is False,'정규화 승인 소급')
        require(audit.get('complete') is True and audit.get('all_examined_passed') is True,'미완료 원본값 감사')
        audited=selected(audit.get('sources'));derived=selected(aggregate.get('snapshots'))
        require(audited.get('passed') is True and audited.get('manifest_sha256')==refs['normalization_manifest']['sha256'],'원본값 감사 대상 연결')
        require(audited.get('historical_availability_proven') is False and audited.get('feature_approved') is False,'감사 승인 소급')
        require(aggregate.get('status')=='completed_count_candidates_only' and aggregate.get('raw_quarantine_reversed') is False,'집계 격리 해제 금지')
        require(aggregate.get('historical_availability_proven') is False and aggregate.get('feature_approved') is False,'집계 승인 소급')
        require(aggregate.get('script_sha256')==refs['transform_code']['sha256'] and aggregate.get('audited_source_report_sha256')==refs['original_value_audit']['sha256'],'집계 코드/감사 연결')
        require(index.get('normalization_aggregation_report_sha256')==refs['aggregation_report']['sha256'],'집계 보고서 지문 연결')
        require(derived.get('source_manifest_sha256')==refs['normalization_manifest']['sha256'] and derived.get('output_sha256')==source['sha256'] and derived.get('source_raw_csv_quarantine_retained') is True,'집계 입력/출력/격리 연결')
        require(norm.get('rows')==audited.get('rows')==derived.get('source_rows')==entry['source_rows'],'원행수 계보 연결')
    else:
        require(receipt.get('status')=='acquired_historical_candidate' and entry.get('source_kind')=='strict_csv_existing_aggregate','엄격 통과판 상태 필요')
        quality=document('strict_quality_report');q=selected(quality.get('sources'))
        require(quality.get('complete') is True,'미완료 원본 품질검사')
        require(q.get('raw_sha256')==refs['original_zip']['sha256'] and q.get('manifest_sha256')==refs['source_receipt']['sha256'] and q.get('rows')==entry['source_rows'],'엄격 판별 원본 연결')
        require(index.get('existing_strict_quality_report_sha256')==refs['strict_quality_report']['sha256'],'엄격 품질보고서 연결')
    return available
