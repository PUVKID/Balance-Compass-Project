"""검토한 두 공간판의 가산 건수 연결 후보. 원계약/군집/행을 변경하지 않는다.

인천의 새 구별 수치를 추정하지 않고 구·신 공간판이 공유하는 큰 범위를
사용한다. 가격지수·비율·평균에는 사용할 수 없다. 과거 공표/위치 정답이나
특징 자격 승인은 별도이며 이 모듈이 부여하지 않는다.
"""
from collections import defaultdict


def _key(value):
    return ''.join(value.split())


class CountGeography:
    def __init__(self, rows, *, source_snapshot, contract_snapshot):
        if source_snapshot != '20241231' or contract_snapshot != '2026-11-26':
            raise ValueError('검토한 원천/계약 공간 스냅숏만 지원')
        if not isinstance(rows, list) or not rows:
            raise ValueError('시군구 원천 목록 필요')
        self.source_snapshot = source_snapshot
        self.contract_snapshot = contract_snapshot
        self.direct = defaultdict(set)
        self.alias = defaultdict(set)
        self.hierarchy = defaultdict(set)
        self.by_code = {}
        for row in rows:
            if not isinstance(row, dict):
                raise ValueError('시군구 원천 형식 오류')
            code, names = row.get('district_code'), row.get('district_names')
            if (not isinstance(code, str) or not code.isascii() or not code.isdigit()
                    or len(code) != 5 or code in self.by_code
                    or not isinstance(names, str) or not names.strip()):
                raise ValueError('시군구 코드/이름 누락·중복·형식 오류')
            self.by_code[code] = set()
            for name in names.split(' | '):
                parts = name.split()
                if len(parts) < 2:
                    raise ValueError('시도와 시군구 이름 필요')
                canonical = _key(name)
                self.by_code[code].add(canonical)
                self.direct[canonical].add(code)
                if parts[0] in {'광주광역시', '전라남도'}:
                    self.alias[_key('전남광주통합특별시 ' + ' '.join(parts[1:]))].add(code)
                if code == '36110' and parts == ['세종특별자치시', '세종특별자치시']:
                    self.hierarchy['세종특별자치시'].add(code)

    def _result(self, status, codes=(), *, scope=None):
        return dict(status=status, source_codes=sorted(codes),
                    source_snapshot=self.source_snapshot, contract_snapshot=self.contract_snapshot,
                    aggregation='sum' if codes else None, spatial_scope=scope,
                    historical_availability_proven=False, feature_approved=False)

    def resolve(self, region, *, measure):
        if measure != 'count':
            raise ValueError('가산 건수만 지원; 지수/평균/비율 합산 금지')
        if not isinstance(region, str):
            raise ValueError('계약 지역 문자열 필요')
        parts = region.split()
        # 같은 큰 범위가 구·신 공간판 양쪽에 적용된다. 새 구에 나누어 넣지 않는다.
        if len(parts) >= 2 and parts[0] == '인천광역시':
            district = parts[1]
            group = ({'28110': '인천광역시 중구', '28140': '인천광역시 동구'}
                     if district in {'중구', '동구', '제물포구', '영종구'} else
                     {'28260': '인천광역시 서구'}
                     if district in {'서구', '서해구', '검단구'} else None)
            if group is not None:
                if any(len(self.direct.get(_key(name), ())) > 1 for name in group.values()):
                    return self._result('ambiguous')
                if not all(_key(name) in self.by_code.get(code, ()) for code, name in group.items()):
                    return self._result('missing_group_components')
                return self._result('coarsened_count_group', group,
                                    scope='2024 원천 구성 시군구 전체의 합집합; 새 구별 추정값 아님')
        # 공백 제거는 토큰 경계에서만 비교한다. 중구동을 중구에 붙이지 않는다.
        prefixes = {''.join(parts[:i]) for i in range(1, len(parts) + 1)}
        for index, status in [(self.direct, 'exact_name_candidate'),
                              (self.hierarchy, 'hierarchy_name_candidate'),
                              (self.alias, 'alias_name_candidate')]:
            codes = set().union(*(index.get(prefix, set()) for prefix in prefixes))
            if len(codes) > 1:
                return self._result('ambiguous')
            if codes:
                return self._result(status, codes, scope='2024 원천 시군구 단위의 명칭 연결 후보')
        return self._result('unmatched')
