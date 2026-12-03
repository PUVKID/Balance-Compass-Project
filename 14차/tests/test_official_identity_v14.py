import unittest
from types import SimpleNamespace
from rentlab.bulk_sources import verify_official_response,verify_file_identity

class OfficialIdentityTests(unittest.TestCase):
    def test_source_and_redirect_origin(self):
        good=SimpleNamespace(url='https://www.data.go.kr/file',history=[],status_code=200)
        verify_official_response(good)
        for url in ['http://www.data.go.kr/file','https://other.invalid/file','https://www.data.go.kr:444/file','https://user@www.data.go.kr/file']:
            with self.subTest(url=url),self.assertRaises(ValueError):verify_official_response(SimpleNamespace(url=url,history=[],status_code=200))
        with self.assertRaises(ValueError):verify_official_response(SimpleNamespace(url=good.url,history=[SimpleNamespace(url='https://other.invalid/')],status_code=200))
        with self.assertRaises(ValueError):verify_official_response(SimpleNamespace(url=good.url,history=[],status_code=302))
    def info(self):return dict(atchFileId='FILE_A',fileDetailSn='1',fileDataRegistVO=dict(atchFileId='FILE_A',fileDetailSn='1',dataNm='상권정보_20231231'))
    def test_file_and_snapshot_identity(self):
        verify_file_identity(self.info(),'FILE_A','1','20231231')
        for atch,sn,date in [('FILE_B','1','20231231'),('FILE_A','2','20231231'),('FILE_A','1','20241231')]:
            with self.subTest(atch=atch,sn=sn,date=date),self.assertRaises(ValueError):verify_file_identity(self.info(),atch,sn,date)
        info=self.info();info['fileDataRegistVO']['atchFileId']='FILE_B'
        with self.assertRaises(ValueError):verify_file_identity(info,'FILE_A','1')
