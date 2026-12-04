import unittest
from financelab.data import parse_daily_block, align_rf, validate_source_receipt
from pathlib import Path

class DataContractTests(unittest.TestCase):
    def test_weighting_blocks_are_not_mixed(self):
        text='Average Value Weighted Returns -- Daily\n,A,B\n19900102,1,2\n\nAverage Equal Weighted Returns -- Daily\n,A,B\n19900102,9,8\n'
        dates,names,values=parse_daily_block(text,'Average Value Weighted Returns -- Daily',2)
        self.assertEqual((dates,names,values),(['19900102'],['A','B'],[[.01,.02]]))
    def test_missing_codes_are_not_losses(self):
        _,_,v=parse_daily_block(',A,B\n19900102,-99.99,-999\n',None,2)
        self.assertEqual(v,[[None,None]])
    def test_minus_one_is_real_total_loss(self):
        _,_,v=parse_daily_block(',A\n19900102,-100\n',None,1)
        self.assertEqual(v,[[-1.]])
    def test_below_total_loss_rejected(self):
        with self.assertRaises(ValueError):parse_daily_block(',A\n19900102,-101\n',None,1)
    def test_duplicate_dates_rejected(self):
        with self.assertRaises(ValueError):parse_daily_block(',A\n19900102,1\n19900102,2\n',None,1)
    def test_invalid_date_rejected(self):
        with self.assertRaises(ValueError):parse_daily_block(',A\n19900230,1\n',None,1)
    def test_nonfinite_and_junk_rejected(self):
        for value in ['nan','inf','1x','']:
            with self.assertRaises(ValueError):parse_daily_block(',A\n19900102,'+value+'\n',None,1)
    def test_duplicate_columns_rejected(self):
        with self.assertRaises(ValueError):parse_daily_block(',A,A\n19900102,1,2\n',None,2)
    def test_malformed_row_does_not_silently_truncate(self):
        with self.assertRaises(ValueError):parse_daily_block(',A\n19900102,1\n1990010x,2\n19900104,3\n',None,1)
    def test_missing_rf_rejected(self):
        with self.assertRaises(ValueError):align_rf(['19900102'],['19900103'],[[0.]])
    def test_exact_rf_alignment(self):
        self.assertEqual(align_rf(['19900103'],['19900102','19900103'],[[.01],[.02]]),[.02])
    def test_receipt_requires_both_exact_sources(self):
        root=Path('fixture_root').resolve()
        with self.assertRaises(ValueError):validate_source_receipt({'files':[]},root)
        good=[{'role':role,'file':str(root/'data/raw'/name),'sha256':'a'*64} for role,name in [('industry49_daily_research_portfolios','49_Industry_Portfolios_daily_CSV.zip'),('daily_RF_alignment_only','F-F_Research_Data_Factors_daily_CSV.zip')]]
        self.assertEqual(len(validate_source_receipt({'files':good},root)),2)
        with self.assertRaises(ValueError):validate_source_receipt({'files':good[:1]},root)
        wrong=[dict(r) for r in good];wrong[1]['file']=str(root/'elsewhere.zip')
        with self.assertRaises(ValueError):validate_source_receipt({'files':wrong},root)

if __name__=='__main__':unittest.main()
