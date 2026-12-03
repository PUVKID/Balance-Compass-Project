import csv,io,unittest
from rentlab.sbiz_recovery import parse_record, detect_encoding

class SbizRecoveryTests(unittest.TestCase):
    def header(self):
        return '상가업소번호 상호명 지점명 상권업종대분류코드 상권업종대분류명 상권업종중분류코드 상권업종중분류명 상권업종소분류코드 상권업종소분류명 표준산업분류코드 표준산업분류명 시도코드 시도명 시군구코드 시군구명 행정동코드 행정동명 법정동코드 법정동명 지번코드 대지구분코드 대지구분명 지번본번지 지번부번지 지번주소 도로명코드 도로명 건물본번지 건물부번지 건물관리번호 건물명 도로명주소 구우편번호 신우편번호 동정보 층정보 호정보 경도 위도'.split()
    def line(self,building='ABC',broken=False):
        cells=['value']*39;cells[30]=building;f=io.StringIO(newline='');csv.writer(f,quoting=csv.QUOTE_ALL).writerow(cells);s=f.getvalue()
        return s.replace('"ABC"','"AB"C"') if broken else s
    def test_valid_quoted_commas_and_escaped_quotes_preserved(self):
        row,n=parse_record(self.line('A,"B"'),self.header());self.assertEqual(row[30],'A,"B"');self.assertEqual(n,0)
    def test_only_unescaped_inner_building_quote_repaired(self):
        row,n=parse_record(self.line(broken=True),self.header());self.assertEqual(row[30],'AB"C');self.assertEqual(n,1)
        self.assertEqual(row[:30]+row[31:],['value']*38)
    def test_broken_other_fields_rejected(self):
        for index in [0,29,31,38]:
            cells=['value']*39;cells[30]='ABC';cells[index]='ERR';f=io.StringIO(newline='');csv.writer(f,quoting=csv.QUOTE_ALL).writerow(cells)
            with self.subTest(index=index),self.assertRaises(ValueError):parse_record(f.getvalue().replace('"ERR"','"ER"R"'),self.header())
    def test_ambiguous_field_boundary_and_multiline_rejected(self):
        for middle in ['"AB","C"','"AB" C"','AB"C','"AB\nC"']:
            with self.subTest(middle=middle),self.assertRaises(ValueError):parse_record(self.line().replace('"ABC"',middle),self.header())
    def test_missing_field_and_unsupported_header_rejected(self):
        for line,h in [(self.line().split(',',1)[1],self.header()),(self.line(),['x']*39),(self.line(),self.header()[:30])]:
            with self.assertRaises(ValueError):parse_record(line,h)

    def test_encoding_probe_accepts_incomplete_terminal_character(self):
        payload='건물명,경도,위도\n한글'.encode('utf-8-sig')
        for cut in [0,1,2]:
            self.assertEqual(detect_encoding(payload if cut==0 else payload[:-cut]),'utf-8-sig')
        self.assertEqual(detect_encoding('건물명,경도,위도'.encode('cp949')),'cp949')
        with self.assertRaises(UnicodeError):detect_encoding(b'\xff\xff')
