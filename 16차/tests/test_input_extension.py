import hashlib,io,unittest,zipfile
from bandlab.inputs import parse_extension, checked_member

class ExtensionBoundaries(unittest.TestCase):
    def text(self,rows='20260102,1,-100\n20260105,2,3\n'):
        return 'notes\nAverage Value Weighted Returns -- Daily\n,A,B\n20251231,999,999\n'+rows+'\nAverage Equal Weighted Returns -- Daily\n,A,B\n20260102,88,88\n'
    def test_only_declared_block_and_new_dates_percent_units(self):
        dates,names,r=parse_extension(self.text(),'Average Value Weighted Returns -- Daily',2)
        self.assertEqual(dates,['20260102','20260105']);self.assertEqual(names,['A','B'])
        self.assertEqual(r,[[.01,-1.],[.02,.03]])
    def test_duplicates_missing_invalid_calendar_and_future_fail(self):
        for rows in ('20260102,1,2\n20260102,2,3\n','20260102,-99.99,2\n','20260230,1,2\n','20261001,1,2\n','20260102,-101,2\n'):
            with self.subTest(rows=rows),self.assertRaises(ValueError):parse_extension(self.text(rows),'Average Value Weighted Returns -- Daily',2)
    def test_header_and_block_are_unique(self):
        for text in (self.text().replace(',A,B',',A,A'),self.text()+self.text(),self.text().replace('Average Value Weighted Returns -- Daily','other')):
            with self.assertRaises(ValueError):parse_extension(text,'Average Value Weighted Returns -- Daily',2)
    def test_zip_bytes_hash_and_member_are_bound_before_decode(self):
        buffer=io.BytesIO()
        with zipfile.ZipFile(buffer,'w') as z:z.writestr('expected.csv',self.text())
        data=buffer.getvalue();sha=hashlib.sha256(data).hexdigest()
        self.assertEqual(checked_member(data,sha,'expected.csv'),self.text())
        with self.assertRaises(ValueError):checked_member(data,'0'*64,'expected.csv')
        with self.assertRaises(ValueError):checked_member(data,sha,'other.csv')

if __name__=='__main__':unittest.main()
