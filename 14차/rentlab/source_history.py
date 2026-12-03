"""공식 과거판 목록의 식별자와 날짜를 보존한다. 등록일을 최초 공표 인증으로 간주하지 않는다."""
from datetime import date
from html.parser import HTMLParser
import re

class _HistoryParser(HTMLParser):
    def __init__(self):
        super().__init__();self.rows=[];self.current=None;self.in_link=False;self.in_cell=False
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='tr':self.current=dict(text=[],cells=[])
        if tag=='a' and self.current is not None and 'data-public-pk' in attrs:
            self.current.update(detail_pk=attrs['data-public-pk'],history_sn=attrs.get('data-public-detail-sn'));self.in_link=True
        if tag=='td' and self.current is not None:self.in_cell=True;self.current['cells'].append('')
    def handle_data(self,data):
        if self.current is not None:
            if self.in_link:self.current['text'].append(data)
            if self.in_cell:self.current['cells'][-1]+=data
    def handle_endtag(self,tag):
        if tag=='a':self.in_link=False
        if tag=='td':self.in_cell=False
        if tag=='tr' and self.current is not None:
            if 'detail_pk' in self.current:
                name=''.join(self.current['text']).strip();cells=self.current['cells']
                self.rows.append(dict(detail_pk=self.current['detail_pk'],history_sn=self.current['history_sn'],name=name,registered_date=cells[-1].strip() if cells else ''))
            self.current=None

def parse_history(html):
    parser=_HistoryParser();parser.feed(html);return parser.rows

def select_snapshot(rows,snapshot):
    if not isinstance(snapshot,str) or not re.fullmatch(r'\d{8}',snapshot):raise ValueError('과거판 날짜 형식 오류')
    when=date.fromisoformat(f'{snapshot[:4]}-{snapshot[4:6]}-{snapshot[6:]}')
    matches=[r for r in rows if re.search(r'_'+re.escape(snapshot)+r'\s*$',r['name'])]
    if len(matches)!=1:raise ValueError('공식 과거판이 하나로 식별되지 않음')
    row=matches[0].copy();registered=date.fromisoformat(row['registered_date'])
    if registered<when:raise ValueError('공식 목록의 등록일이 자료 기준일보다 빠름;날짜 불일치 격리')
    if not row['detail_pk'].startswith('uddi:') or not str(row['history_sn']).isdecimal():raise ValueError('과거판 식별자 오류')
    row.update(snapshot_date=when.isoformat(),historical_availability_proven=False,
               availability_note='현재 공식 목록의 등록일;최초 공표·당시 원문 불변성 추가 확인 필요')
    return row
