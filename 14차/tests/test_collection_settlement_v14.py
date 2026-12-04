import unittest
from rentlab.collection_settlement import settle_progress

class SettlementTests(unittest.TestCase):
    def record(self,name='source',valid=True):return dict(name=name,download_verified=True,csv_validated=valid,downloaded_bytes=20,total_bytes=20,rows=2 if valid else 0)
    def test_download_and_csv_denominators_separate(self):
        r=settle_progress([self.record('a'),self.record('b',False)])
        self.assertEqual((r['processed'],r['normalized'],r['total']),(2,1,2))
        self.assertEqual(r['stage'],'completed_with_quarantine');self.assertEqual(r['quarantined'],1)
        self.assertIn('CSV 격리',r['sources'][1]['name'])
    def test_no_quarantine_is_completed(self):
        self.assertEqual(settle_progress([self.record()])['stage'],'completed')
    def test_invalid_or_duplicate_records_rejected(self):
        for records in [[],[self.record(),self.record()],[dict(self.record(),downloaded_bytes=True)],[dict(self.record(),download_verified=False)],[dict(self.record(),rows=-1)],[dict(self.record(),total_bytes=21)]]:
            with self.subTest(records=records),self.assertRaises(ValueError):settle_progress(records)
