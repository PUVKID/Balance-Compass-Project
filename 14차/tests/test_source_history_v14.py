import unittest
from rentlab.source_history import parse_history, select_snapshot

class HistoryTests(unittest.TestCase):
    def html(self,date='2024-01-28',name='자료_20231231'):
        return '<tr><td><a data-public-pk="uddi:abc" data-public-detail-sn="1">'+name+'</a></td><td>'+date+'</td></tr>'
    def test_dates_and_source_identity(self):
        row=select_snapshot(parse_history(self.html()),'20231231')
        self.assertEqual(row['registered_date'],'2024-01-28')
        self.assertEqual(row['snapshot_date'],'2023-12-31')
        self.assertFalse(row['historical_availability_proven'])
    def test_inconsistent_date_rejected(self):
        with self.assertRaises(ValueError):select_snapshot(parse_history(self.html('2023-01-28')),'20231231')
    def test_ambiguous_or_missing_rejected(self):
        for rows in [[],parse_history(self.html()*2)]:
            with self.assertRaises(ValueError):select_snapshot(rows,'20231231')
    def test_invalid_dates_and_non_snapshot_names(self):
        for html in [self.html('2024-99-28'),self.html(name='자료_20230230'),self.html(name='연도별 카페 수')]:
            with self.assertRaises(ValueError):select_snapshot(parse_history(html),'20231231')

if __name__=='__main__':unittest.main()
