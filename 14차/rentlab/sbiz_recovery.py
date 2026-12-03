"""상권39열 단일행 중 건물명 내부의 명확한 미이스케이프 따옴표만 복원.

원본 취득/검사기를 완화하지 않는다. 다른 열·경계 모호성·다중행은 거부한다.
복원 결과도 특징 승인/역사적 진실성 인증이 아니다.
"""
import csv,io,codecs

def _read(text):
    # csv.reader(strict=True) still accepts quote characters inside unquoted fields.
    if _prefix_end(text+',',39)!=len(text)+1:raise ValueError('정확히39개 명확한 CSV 열 필요')
    try:rows=list(csv.reader(io.StringIO(text,newline=''),strict=True))
    except csv.Error as error:raise ValueError('엄격 CSV 문법 오류') from error
    if len(rows)!=1:raise ValueError('단일 물리행 필요')
    return rows[0]

def _prefix_end(text,count):
    pos=0
    for _ in range(count):
        if pos>=len(text):raise ValueError('경계 열 누락')
        if text[pos]=='"':
            pos+=1
            while pos<len(text):
                if text[pos]=='"':
                    if pos+1<len(text) and text[pos+1]=='"':pos+=2;continue
                    pos+=1;break
                pos+=1
            else:raise ValueError('경계 열 닫는 따옴표 누락')
        else:
            while pos<len(text) and text[pos]!=',':
                if text[pos]=='"':raise ValueError('다른 열의 따옴표 오류')
                pos+=1
        if pos>=len(text) or text[pos]!=',':raise ValueError('경계 구분자 오류')
        pos+=1
    return pos

def parse_record(line,header):
    if not isinstance(header,list) or len(header)!=39 or len(set(header))!=39 or header[30]!='건물명' or header[-2:]!=['경도','위도']:raise ValueError('검토한 상권39열 형식만 지원')
    if not isinstance(line,str):raise ValueError('문자열 행 필요')
    body=line.removesuffix('\n').removesuffix('\r')
    if '\r' in body or '\n' in body or '\x00' in body:raise ValueError('다중행/NUL 복원 금지')
    try:
        row=_read(body)
        if len(row)!=39:raise ValueError('CSV 열 수 오류')
        return row,0
    except ValueError:pass
    left=_prefix_end(body,30);right=_prefix_end(body[::-1],8);end=len(body)-right
    middle=body[left:end]
    if len(middle)<3 or middle[0]!='"' or middle[-1]!='"':raise ValueError('건물명 외곽 경계 불명확')
    inner=middle[1:-1];fixed=[];count=0;pos=0
    while pos<len(inner):
        char=inner[pos]
        if char=='"':
            if pos+1<len(inner) and inner[pos+1]=='"':fixed.append('""');pos+=2;continue
            if pos==0 or pos+1==len(inner) or not inner[pos-1].isalnum() or not inner[pos+1].isalnum():raise ValueError('건물명 따옴표 경계 모호;복원 거부')
            fixed.append('""');count+=1
        else:fixed.append(char)
        pos+=1
    if not count:raise ValueError('복원 가능한 내부 따옴표 없음')
    repaired=body[:left]+'"'+''.join(fixed)+'"'+body[end:]
    row=_read(repaired)
    if len(row)!=39:raise ValueError('복원 후 열 수 오류')
    return row,count


def detect_encoding(sample):
    """Probe strictly, allowing only an incomplete character at the sample boundary.

    The complete stream must still decode strictly; this does not repair bytes.
    """
    for encoding in ['utf-8-sig','cp949']:
        try:
            codecs.getincrementaldecoder(encoding)(errors='strict').decode(sample,final=False)
            return encoding
        except UnicodeError:
            pass
    raise UnicodeError('지원 인코딩으로 해독할 수 없는 표본')
