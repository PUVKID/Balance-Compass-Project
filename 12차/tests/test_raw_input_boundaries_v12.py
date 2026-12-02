import unittest,csv,io,json,hashlib,tempfile
from pathlib import Path
from rentlab.engine import read_manifest,COLUMNS

class RawInputBoundariesV12(unittest.TestCase):
    def fixture(self,root,kind=None,encoding='utf-8'):
        header=list(COLUMNS)+['source_row_id','cluster_id']
        row=['서울특별시 강남구','50','202501','1','1000','0','3','2000','신규','001','01']
        if kind=='nul':row[4]='1000\x00junk'
        if kind=='duplicate':header.append('보증금(만원)');row.append('9999')
        if kind=='empty_header':header.append('');row.append('extra')
        stream=io.StringIO(newline='');writer=csv.writer(stream);writer.writerow(header);writer.writerow(row)
        if kind=='blank':writer.writerow([])
        text=stream.getvalue()
        if kind=='extra_cell':text=text.rstrip('\r\n')+',extra\r\n'
        if kind=='short_row':text=text.rsplit(',01',1)[0]+'\r\n'
        raw=text.encode(encoding);(root/'data.csv').write_bytes(raw)
        m={'files':[dict(path='data.csv',sha256=hashlib.sha256(raw).hexdigest(),rows=1,source_url='https://example.org',acquired_at='2026-12-02T01:00:00' if kind=='naive_time' else '2026-12-02T01:00:00+09:00',snapshot_id='controlled')]}
        path=root/'manifest.json';path.write_text(json.dumps(m),encoding='utf8');return path
    def test_nul_rejected_before_money_normalization(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):read_manifest(self.fixture(Path(tmp),'nul'))
    def test_duplicate_and_empty_headers_rejected(self):
        for kind in ['duplicate','empty_header']:
            with self.subTest(kind=kind),tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(ValueError):read_manifest(self.fixture(Path(tmp),kind))
    def test_blank_rows_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):read_manifest(self.fixture(Path(tmp),'blank'))
    def test_ragged_rows_rejected(self):
        for kind in ['extra_cell','short_row']:
            with self.subTest(kind=kind),tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(ValueError):read_manifest(self.fixture(Path(tmp),kind))
    def test_naive_acquisition_timestamp_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):read_manifest(self.fixture(Path(tmp),'naive_time'))
    def test_valid_utf8_cp949_preserve_ids_and_raw_bytes(self):
        for encoding in ['utf-8','cp949']:
            with self.subTest(encoding=encoding),tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);path=self.fixture(root,encoding=encoding);before=(root/'data.csv').read_bytes()
                frame,provenance=read_manifest(path)
                self.assertEqual(frame.source_row_id.tolist(),['001']);self.assertEqual(frame.cluster_id.tolist(),['01'])
                self.assertEqual(frame['보증금(만원)'].tolist(),['1000']);self.assertEqual((root/'data.csv').read_bytes(),before)
                self.assertEqual(provenance['sources'][0]['verified_sha256'],hashlib.sha256(before).hexdigest())
