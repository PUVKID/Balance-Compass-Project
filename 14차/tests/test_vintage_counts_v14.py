import unittest
from rentlab.vintage_counts import select_nominal_snapshot, count_candidate


class VintageCountTests(unittest.TestCase):
    def test_strictly_prior_unsorted_and_no_backfill(self):
        dates=['20241231','20211231','20240331']
        self.assertEqual(select_nominal_snapshot(dates,'2024-03-31'),'20211231')
        self.assertEqual(select_nominal_snapshot(dates,'2024-04-01'),'20240331')
        self.assertIsNone(select_nominal_snapshot(dates,'2021-12-31'))
        self.assertIsNone(select_nominal_snapshot([],'2024-01-01'))

    def test_invalid_dates_duplicates_and_types(self):
        for dates,day in [(['20240230'],'2024-03-01'),(['20240101','20240101'],'2025-01-01'),
                          (['２０２４０１０１'],'2025-01-01'),(['20240101'],'2024-1-02'),
                          (['20240101'],'2024-01-02T00:00:00'),('20240101','2024-02-01'),
                          ([20240101],'2024-02-01')]:
            with self.subTest(dates=dates,day=day),self.assertRaises(ValueError):
                select_nominal_snapshot(dates,day)

    def reference(self):
        return {'01110':{'서울특별시 종로구'},'28110':{'인천광역시 중구'},'28140':{'인천광역시 동구'}}

    def rows(self):
        return [dict(snapshot='20211231',district_code='28110',district_names='인천광역시 중구',store_rows=20),
                dict(snapshot='20211231',district_code='28140',district_names='인천광역시 동구',store_rows=30)]

    def test_complete_group_sums_and_keeps_reference_separate(self):
        result=count_candidate(['28110','28140'],self.reference(),self.rows(),snapshot='20211231')
        self.assertEqual(result['value'],50)
        self.assertEqual(result['reference_snapshot'],'20241231')
        self.assertEqual(result['nominal_snapshot'],'20211231')
        self.assertFalse(result['feature_approved'])
        self.assertFalse(result['historical_availability_proven'])

    def test_missing_component_and_name_mismatch_never_partial(self):
        result=count_candidate(['28110','28140'],self.reference(),self.rows()[:1],snapshot='20211231')
        self.assertEqual(result['status'],'missing_components');self.assertIsNone(result['value'])
        rows=self.rows();rows[1]['district_names']='인천광역시 다른구'
        self.assertEqual(count_candidate(['28110','28140'],self.reference(),rows,snapshot='20211231')['status'],'name_mismatch')

    def test_empty_reference_selection_and_unknown_code(self):
        self.assertIsNone(count_candidate([],self.reference(),self.rows(),snapshot='20211231')['value'])
        self.assertEqual(count_candidate(['99999'],self.reference(),self.rows(),snapshot='20211231')['status'],'reference_code_missing')

    def test_zero_and_leading_zero_preserved(self):
        result=count_candidate(['01110'],self.reference(),[dict(snapshot='20211231',district_code='01110',district_names='서울특별시 종로구',store_rows=0)],snapshot='20211231')
        self.assertEqual(result['value'],0);self.assertEqual(result['source_codes'],['01110'])

    def test_bad_counts_codes_duplicate_rows_and_ambiguous_names(self):
        for bad in [True,-1,1.5,'20',float('nan')]:
            rows=self.rows();rows[0]['store_rows']=bad
            with self.subTest(bad=bad),self.assertRaises(ValueError):
                count_candidate(['28110'],self.reference(),rows,snapshot='20211231')
        for rows in [self.rows()+self.rows()[:1], [dict(snapshot='20211231',district_code='2811',district_names='인천광역시 중구',store_rows=20)]]:
            with self.assertRaises(ValueError):count_candidate(['28110'],self.reference(),rows,snapshot='20211231')
        with self.assertRaises(ValueError):count_candidate(['28110','28110'],self.reference(),self.rows(),snapshot='20211231')
        rows=self.rows();rows[0]['district_names']='인천광역시 중구 | 인천광역시 다른구'
        self.assertEqual(count_candidate(['28110'],self.reference(),rows,snapshot='20211231')['status'],'name_mismatch')

    def test_every_row_must_belong_to_selected_snapshot(self):
        for label in ['20241231',None,'2021-12-31']:
            rows=self.rows()
            if label is None:rows[1].pop('snapshot')
            else:rows[1]['snapshot']=label
            with self.subTest(label=label),self.assertRaises(ValueError):
                count_candidate(['28110','28140'],self.reference(),rows,snapshot='20211231')


if __name__=='__main__':unittest.main()
