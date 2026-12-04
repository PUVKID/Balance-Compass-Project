"""명목상 이전 판의 가산 건수 후보. 실제 공표·공간 정답·특징 자격은 승인하지 않는다."""
from datetime import date


def _snapshot(value):
    if not isinstance(value,str) or len(value)!=8 or not value.isascii() or not value.isdecimal():
        raise ValueError('명목 기준일은 YYYYMMDD 문자열 필요')
    try:return date.fromisoformat(value[:4]+'-'+value[4:6]+'-'+value[6:])
    except ValueError as error:raise ValueError('잘못된 명목 기준일') from error


def select_nominal_snapshot(snapshots, contract_date):
    """계약일보다 엄격히 이른 가장 최근 명목판. 공표 이용가능성 검사가 아니다."""
    if not isinstance(snapshots,list):raise ValueError('명목판 목록 필요')
    if not isinstance(contract_date,str) or len(contract_date)!=10:
        raise ValueError('계약일은 YYYY-MM-DD 문자열 필요')
    try:day=date.fromisoformat(contract_date)
    except ValueError as error:raise ValueError('잘못된 계약일') from error
    if day.isoformat()!=contract_date:raise ValueError('계약일 ISO 형식 오류')
    parsed=[(value,_snapshot(value)) for value in snapshots]
    if len({value for value,_ in parsed})!=len(parsed):raise ValueError('명목판 중복')
    eligible=[(day_,value) for value,day_ in parsed if day_<day]
    return max(eligible)[1] if eligible else None


def _code(value):
    return isinstance(value,str) and len(value)==5 and value.isascii() and value.isdecimal()


def _names(value):
    if not isinstance(value,str) or not value.strip():raise ValueError('원천 명칭 필요')
    names=value.split(' | ')
    if any(len(name.split())<2 for name in names):raise ValueError('원천 시도/시군구 명칭 필요')
    return {''.join(name.split()) for name in names}


def count_candidate(source_codes, reference_names, rows, *, snapshot):
    """20241231공간참조 구성과 선택판의 코드·명칭집합이 모두 맞을 때만 합계 후보."""
    _snapshot(snapshot)
    if (not isinstance(source_codes,list) or any(not _code(c) for c in source_codes)
            or len(set(source_codes))!=len(source_codes)):
        raise ValueError('선택 코드 형식/중복 오류')
    if not isinstance(reference_names,dict) or not isinstance(rows,list):
        raise ValueError('공간참조 명칭과 선택판 목록 필요')
    by_code={}
    for row in rows:
        if not isinstance(row,dict):raise ValueError('선택판 행 형식 오류')
        if row.get('snapshot')!=snapshot:
            raise ValueError('선택한 명목판과 원천 행의 판본 누락/불일치')
        code=row.get('district_code');number=row.get('store_rows')
        if not _code(code) or code in by_code or type(number) is not int or number<0:
            raise ValueError('선택판 코드/중복/비음수 정수 건수 오류')
        by_code[code]=(number,_names(row.get('district_names')))
    def result(status,value=None):
        return dict(status=status,value=value,source_codes=sorted(source_codes),
                    reference_snapshot='20241231',nominal_snapshot=snapshot,
                    historical_availability_proven=False,feature_approved=False)
    if not source_codes:return result('unmatched_reference')
    if any(code not in reference_names for code in source_codes):return result('reference_code_missing')
    if any(code not in by_code for code in source_codes):return result('missing_components')
    for code in source_codes:
        names=reference_names[code]
        if not isinstance(names,set) or not names or any(not isinstance(x,str) or not x.strip() for x in names):
            raise ValueError('공간참조 명칭집합 오류')
        # 공백 표기만 정규화한다. 추가/다른 명칭을 무시하거나 일부 구성만 합산하지 않는다.
        if by_code[code][1]!={''.join(name.split()) for name in names}:
            return result('name_mismatch')
    return result('count_candidate',sum(by_code[code][0] for code in source_codes))
