import io,unittest,zipfile,importlib,tempfile,struct,zlib
from pathlib import Path

def archive(items):
 stream=io.BytesIO()
 with zipfile.ZipFile(stream,'w',zipfile.ZIP_DEFLATED) as z:
  for name,body in items:
   info=zipfile.ZipInfo(name)
   # Windows ZipInfo normalizes backslashes; preserve the intentionally bad fixture bytes.
   info.filename=name;info.orig_filename=name;z.writestr(info,body)
 return stream.getvalue()

class BulkSourceTests(unittest.TestCase):
 def parser(self):return importlib.import_module('rentlab.bulk_sources').inspect_archive
 def test_utf8_and_cp949_member_counts(self):
  r=self.parser()(archive([('a.csv','이름,지역\n가,서울\n'.encode('utf-8-sig')),('b.csv','이름,지역\n나,부산\n'.encode('cp949'))]))
  self.assertEqual(r['rows'],2);self.assertEqual(len(r['tables']),2)
 def test_reject_wrong_width(self):
  with self.assertRaises(ValueError):self.parser()(archive([('a.csv',b'a,b\n1,2,3\n')]))
 def test_reject_missing_and_duplicate_header(self):
  for body in [b'a,a\n1,2\n',b'a,\n1,2\n',b'']:
   with self.subTest(body=body),self.assertRaises(ValueError):self.parser()(archive([('a.csv',body)]))
 def test_reject_unsafe_and_duplicate_member_names(self):
  for names in [['../a.csv'],['/a.csv'],['C:/a.csv'],['a\\b.csv'],['a.csv','a.csv']]:
   payload=archive([(x,b'a,b\n1,2\n') for x in names])
   with zipfile.ZipFile(io.BytesIO(payload)) as z:self.assertEqual([x.orig_filename for x in z.infolist()],names)
   with self.subTest(names=names),self.assertRaises(ValueError):self.parser()(payload)
 def test_no_csv_or_bad_archive_is_not_validated(self):
  for payload in [b'<html>login</html>',archive([('report.xlsx',b'not csv')])]:
   with self.subTest(payload=payload[:20]),self.assertRaises(ValueError):self.parser()(payload)
 def test_zero_rows_and_size_budget_rejected(self):
  with self.assertRaises(ValueError):self.parser()(archive([('a.csv',b'a,b\n')]))
  with self.assertRaises(ValueError):self.parser()(archive([('a.csv',b'a,b\n1,2\n')]),max_uncompressed=3)
 def test_unicode_extra_member_copies_by_verified_index(self):
  stream=io.BytesIO();info=zipfile.ZipInfo('old.csv')
  payload=b'\x01'+struct.pack('<I',zlib.crc32(b'old.csv'))+'상권.csv'.encode('utf8')
  info.extra=struct.pack('<HH',0x7075,len(payload))+payload
  with zipfile.ZipFile(stream,'w') as z:z.writestr(info,b'a,b\n1,2\n')
  with tempfile.TemporaryDirectory() as directory:
   root=Path(directory);p=root/'source.zip';p.write_bytes(stream.getvalue());inspection=self.parser()(p)
   importlib.import_module('rentlab.bulk_sources').materialize_tables(p,inspection,root)
   self.assertEqual((root/'table_000.csv').read_bytes(),b'a,b\n1,2\n')
 def test_explicit_sbiz_readme_csv_retained_as_nondata(self):
  payload=archive([('[필독]파일열람방법.csv','\n파일 열람 방법 설명\n'.encode('utf8')),('a.csv',b'a,b\n1,2\n')])
  r=self.parser()(payload,source_id='SBIZ_STORES')
  self.assertEqual(r['rows'],1);self.assertEqual(len(r['non_data_members']),1)
  self.assertEqual(r['non_data_members'][0]['decoded_member'],'[필독]파일열람방법.csv')
  with self.assertRaises(ValueError):self.parser()(payload)
  with self.assertRaises(ValueError):self.parser()(archive([('[필독]파일열람방법.csv',b'notes')]),source_id='SBIZ_STORES')
