import unittest
from rentlab.count_geography import CountGeography


class CountGeographyTests(unittest.TestCase):
    def source(self):
        return [
            {'district_code':'11140','district_names':'서울특별시 중구'},
            {'district_code':'41131','district_names':'경기도 성남시수정구'},
            {'district_code':'36110','district_names':'세종특별자치시 세종특별자치시'},
            {'district_code':'28110','district_names':'인천광역시 중구'},
            {'district_code':'28140','district_names':'인천광역시 동구'},
            {'district_code':'28260','district_names':'인천광역시 서구'},
            {'district_code':'29140','district_names':'광주광역시 서구'},
            {'district_code':'46110','district_names':'전라남도 목포시'},
        ]

    def make(self, rows=None):
        return CountGeography(self.source() if rows is None else rows,
                              source_snapshot='20241231',contract_snapshot='2026-11-26')

    def test_exact_tokens_and_spacing(self):
        geo=self.make()
        self.assertEqual(geo.resolve('경기도 성남시 수정구 신흥동',measure='count')['source_codes'],['41131'])
        self.assertEqual(geo.resolve('서울특별시 중구 명동',measure='count')['status'],'exact_name_candidate')
        self.assertEqual(geo.resolve('서울특별시 중구동',measure='count')['status'],'unmatched')

    def test_sejong_duplicate_hierarchy(self):
        result=self.make().resolve('세종특별자치시  아름동',measure='count')
        self.assertEqual(result['source_codes'],['36110'])
        self.assertEqual(result['status'],'hierarchy_name_candidate')
        self.assertFalse(result['historical_availability_proven'])

    def test_incheon_both_geographies_use_same_coarse_units(self):
        geo=self.make()
        for district in ['중구','동구','제물포구','영종구']:
            with self.subTest(district=district):
                result=geo.resolve('인천광역시 '+district+' 운서동',measure='count')
                self.assertEqual(result['source_codes'],['28110','28140'])
                self.assertEqual(result['status'],'coarsened_count_group')
        for district in ['서구','서해구','검단구']:
            self.assertEqual(geo.resolve('인천광역시 '+district+' 청라동',measure='count')['source_codes'],['28260'])

    def test_incomplete_group_never_partially_summed(self):
        geo=self.make([v for v in self.source() if v['district_code']!='28140'])
        result=geo.resolve('인천광역시 영종구 운서동',measure='count')
        self.assertEqual(result['status'],'missing_group_components')
        self.assertEqual(result['source_codes'],[])

    def test_incheon_group_rejects_ambiguous_source_names(self):
        rows=self.source()+[{'district_code':'99999','district_names':'인천광역시 중구'}]
        result=self.make(rows).resolve('인천광역시 영종구 운서동',measure='count')
        self.assertEqual(result['status'],'ambiguous')
        self.assertEqual(result['source_codes'],[])

    def test_alias_unmatched_and_ambiguity(self):
        result=self.make().resolve('전남광주통합특별시 서구 치평동',measure='count')
        self.assertEqual(result['source_codes'],['29140'])
        self.assertEqual(result['status'],'alias_name_candidate')
        self.assertEqual(self.make().resolve('미상 지역',measure='count')['source_codes'],[])
        rows=self.source()+[{'district_code':'99999','district_names':'서울특별시 중구'}]
        result=self.make(rows).resolve('서울특별시 중구 명동',measure='count')
        self.assertEqual(result['status'],'ambiguous')
        self.assertEqual(result['source_codes'],[])

    def test_nonadditive_measure_and_unreviewed_vintage_rejected(self):
        for measure in ['index','rate','mean',None]:
            with self.assertRaises(ValueError):self.make().resolve('인천광역시 영종구',measure=measure)
        with self.assertRaises(ValueError):CountGeography(self.source(),source_snapshot='20260930',contract_snapshot='2026-11-26')
        with self.assertRaises(ValueError):CountGeography(self.source(),source_snapshot='20241231',contract_snapshot='2025-01-01')

    def test_invalid_or_duplicate_source_codes_rejected(self):
        for rows in [[],self.source()+self.source()[:1],[{'district_code':'../x','district_names':'서울 중구'}],
                     [{'district_code':'11140','district_names':''}]]:
            with self.assertRaises(ValueError):self.make(rows)
