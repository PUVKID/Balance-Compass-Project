"""공식 무인증 ZIP 원본 취득과 CSV 구조 검사. 특징·역사 판본·학습 승인 아님."""
from __future__ import annotations
import argparse,csv,hashlib,io,json,re,shutil,tempfile,time
from pathlib import Path,PurePosixPath
from zipfile import ZipFile,BadZipFile
import requests
from urllib.parse import urlsplit
from .runtime import atomic_json,now
from .source_history import parse_history,select_snapshot

SOURCES={'15083033':'SBIZ_STORES','15051059':'HIRA_FACILITIES'}
BASE='https://www.data.go.kr'
MAX_ARCHIVE=2_000_000_000

def verify_official_response(response):
    if not 200<=response.status_code<300:raise ValueError('공식 응답 이동/오류 상태;자동 이동 금지')
    for item in [*response.history,response]:
        url=urlsplit(item.url)
        if url.scheme!='https' or url.hostname!='www.data.go.kr' or url.port not in (None,443) or url.username or url.password:
            raise ValueError('검토하지 않은 원본/메타데이터 이동 경로')

def verify_file_identity(info,attachment,sn,snapshot=None):
    metadata=info['fileDataRegistVO']
    if attachment and info.get('atchFileId')!=attachment:raise ValueError('요청과 응답 첨부파일 식별자 불일치')
    if str(info.get('fileDetailSn'))!=str(sn):raise ValueError('요청과 응답 파일 순번 불일치')
    if metadata.get('atchFileId')!=info.get('atchFileId') or str(metadata.get('fileDetailSn'))!=str(info.get('fileDetailSn')):raise ValueError('파일 명세 내부 식별자 불일치')
    if snapshot and not re.search(r'_'+re.escape(snapshot)+r'$',str(metadata.get('dataNm',''))):raise ValueError('선택한 과거판과 원본 기준일 불일치')

def inspect_archive(payload,max_uncompressed=6_000_000_000,source_id=None):
    """압축을 디스크에 풀지 않고 CSV를 순차 검사한다. 메모리에 전수 행을 쌓지 않는다."""
    if type(max_uncompressed) is not int or max_uncompressed<=0:raise ValueError('압축 확장량 한도 오류')
    try:
        with ZipFile(io.BytesIO(payload) if isinstance(payload,bytes) else payload) as archive:
            members=archive.infolist();seen=set();decoded_seen=set();size=0;tables=[];non_data=[]
            for member_index,member in enumerate(members):
                name=member.orig_filename;path=PurePosixPath(name)
                if not name or name in seen or path.is_absolute() or '..' in path.parts or chr(92) in name or ':' in name or chr(0) in name:
                    raise ValueError('압축 파일 경로/중복 오류')
                seen.add(name);size+=member.file_size
                decoded=member.filename;decoded_path=PurePosixPath(decoded)
                if not decoded or decoded in decoded_seen or decoded_path.is_absolute() or '..' in decoded_path.parts or any(x in decoded for x in (chr(92),':',chr(0))):raise ValueError('압축 해석 경로/중복 오류')
                decoded_seen.add(decoded)
                if size>max_uncompressed or member.file_size>1_000_000_000:raise ValueError('압축 확장량 한도 초과')
                if member.flag_bits&1 or (member.external_attr>>16)&0o170000==0o120000:raise ValueError('암호화/연결 압축 파일 거부')
                if member.is_dir() or path.suffix.lower()!='.csv':continue
                if source_id=='SBIZ_STORES' and decoded=='[필독]파일열람방법.csv':
                    # This exact observed member is instructions, despite its .csv suffix.
                    with archive.open(member) as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
                    non_data.append(dict(member=name,decoded_member=decoded,member_index=member_index,uncompressed_bytes=member.file_size,sha256=digest,reason='검토한 상권 파일 열람 설명문;원본 ZIP에 보존'))
                    continue
                result=None
                for encoding in ('utf-8-sig','cp949'):
                    try:
                        with archive.open(member) as raw,io.TextIOWrapper(raw,encoding=encoding,newline='') as stream:
                            reader=csv.reader(stream,strict=True);header=next(reader,None);count=0
                            if not header or len(header)<2 or len(set(header))!=len(header) or any(not x.strip() or chr(0) in x for x in header):raise ValueError('CSV 머리글 오류')
                            for row in reader:
                                if len(row)!=len(header) or any(chr(0) in x for x in row):raise ValueError('CSV 행 구조 오류')
                                count+=1
                            if not count:raise ValueError('빈 CSV 표')
                        result=dict(member=name,decoded_member=decoded,member_index=member_index,rows=count,columns=header,encoding=encoding,uncompressed_bytes=member.file_size);break
                    except UnicodeError:continue
                if result is None:raise ValueError('CSV 인코딩 미지원')
                tables.append(result)
            if not tables:raise ValueError('검증 가능한 CSV가 없는 압축 파일')
            return dict(rows=sum(x['rows'] for x in tables),tables=tables,non_data_members=non_data,uncompressed_bytes=size,
                        scope='CSV구조검사만;정답/대표성/과거판본/특징승인아님')
    except (BadZipFile,csv.Error,RuntimeError,EOFError,NotImplementedError) as error:
        raise ValueError('압축/CSV 검사 실패: '+str(error)) from error

def materialize_tables(archive_path,inspection,output):
    """Unicode 경로 추가필드 해석과 무관하게 검증한 ZipInfo 순번으로 원문을 복사한다."""
    output=Path(output)
    with ZipFile(archive_path) as archive:
        members=archive.infolist()
        for index,table in enumerate(inspection['tables']):
            member=members[table['member_index']]
            if member.orig_filename!=table['member'] or member.filename!=table['decoded_member'] or member.file_size!=table['uncompressed_bytes']:raise ValueError('검사 후 압축 멤버 변경')
            target=output/f'table_{index:03}.csv';h=hashlib.sha256()
            with archive.open(member) as source,target.open('xb') as destination:
                for chunk in iter(lambda:source.read(1024*1024),b''):destination.write(chunk);h.update(chunk)
            table.update(data_path=target.name,data_sha256=h.hexdigest())

def collect(public_id,output,snapshot=None):
    if public_id not in SOURCES:raise ValueError('검토한 공식 자료 ID만 허용')
    output=Path(output).resolve()
    if output.exists():raise ValueError('새 출력 폴더 필요')
    output.parent.mkdir(parents=True,exist_ok=True)
    stage=Path(tempfile.mkdtemp(prefix='.bulk-',dir=output.parent));progress=stage/'progress.json'
    record=dict(schema_version=1,source_id=SOURCES[public_id],source_url=f'{BASE}/data/{public_id}/fileData.do',
                status='starting',training_started=False,historical_availability_proven=False,downloaded_bytes=0,total_bytes=None)
    def state(**values):record.update(values,updated_at=now());atomic_json(progress,record)
    def evidence(name,response):
        verify_official_response(response)
        (stage/name).write_bytes(response.content)
        record.setdefault('response_urls',{})[name]=response.url
        return hashlib.sha256(response.content).hexdigest()
    try:
        with requests.Session() as session:
            session.headers['User-Agent']='BalanceCompassResearch/14 (official keyless data)'
            page=session.get(record['source_url'],timeout=(10,30),allow_redirects=False);page.raise_for_status();record['page_sha256']=evidence('source_page.html',page)
            pattern=r"fn_fileDataDown\('"+public_id+r"',\s*'([^']+)',\s*'([^']*)',\s*'([^']*)',\s*'([^']*)'\)"
            matches=list(dict.fromkeys(re.findall(pattern,page.text)))
            if snapshot is not None:
                current=re.search(r'id="publicDataDetailPk"[^>]+value="([^"]+)',page.text)
                if not current:raise ValueError('공식 현재판 식별자 없음')
                history=session.post(BASE+'/tcs/dss/selectHistAndCsvData.do',data=dict(publicDataPk=public_id,publicDataDetailPk=current[1],url='/tcs/dss/selectHistAndCsvData.do'),timeout=(10,30),allow_redirects=False);history.raise_for_status()
                record['history_sha256']=evidence('source_history.html',history)
                selected=select_snapshot(parse_history(history.text),snapshot);record['selected_history']=selected
                popup=session.post(BASE+'/tcs/dss/selectDpkDetailInfo.do',data=dict(publicDataDetailPk=selected['detail_pk'],publicDataHistSn=selected['history_sn']),timeout=(10,30),allow_redirects=False);popup.raise_for_status()
                record['history_popup_sha256']=evidence('history_popup.html',popup)
                matches=list(dict.fromkeys(re.findall(pattern,popup.text)))
                if matches and any(x[0]!=selected['detail_pk'] for x in matches):raise ValueError('과거판 다운로드 식별자 불일치')
            if len(matches)!=1:raise ValueError('다운로드 원본이 하나로 확인되지 않음')
            dpk,atch,sn,hist=matches[0]
            response=session.get(BASE+'/tcs/dss/selectFileDataDownload.do',params=dict(publicDataPk=public_id,publicDataDetailPk=dpk,atchFileId=atch,fileDetailSn=sn,publicDataTyCode='PR0051'),timeout=(10,30),allow_redirects=False);response.raise_for_status();info=response.json();record['metadata_sha256']=evidence('download_metadata.json',response)
            if info.get('status') is not True:raise ValueError('공식 다운로드 메타데이터 오류')
            verify_file_identity(info,atch,sn,snapshot)
            params=dict(atchFileId=info['atchFileId'],fileDetailSn=info['fileDetailSn'])
            check=session.post(BASE+'/cmm/cmm/check-limit.json',data=params,timeout=(10,30),allow_redirects=False);check.raise_for_status();record['limit_sha256']=evidence('download_limit.json',check)
            if check.json().get('needCaptcha') is not False:raise ValueError('추가 인증/캡차 필요;자동 취득 중단')
            metadata=info['fileDataRegistVO'];params['dataNm']=metadata['dataNm'];record['source_file_name']=metadata.get('orginlFileNm')
            digest=hashlib.sha256();size=0;last=0
            with session.get(BASE+'/cmm/cmm/fileDownload.do',params=params,stream=True,timeout=(10,60),allow_redirects=False) as response:
                response.raise_for_status()
                verify_official_response(response);record['download_response_url']=response.url
                if 'html' in response.headers.get('Content-Type','').lower():raise ValueError('원본 대신 HTML 응답')
                length=response.headers.get('Content-Length');expected=int(length) if length and length.isdecimal() else None
                if expected and expected>MAX_ARCHIVE:raise ValueError('다운로드 크기 한도 초과')
                state(status='downloading_archive',total_bytes=expected,acquired_at=now())
                with (stage/'source.zip.part').open('xb') as stream:
                    for chunk in response.iter_content(1024*1024):
                        if not chunk:continue
                        size+=len(chunk)
                        if size>MAX_ARCHIVE:raise ValueError('다운로드 크기 한도 초과')
                        stream.write(chunk);digest.update(chunk)
                        if time.monotonic()-last>=1:state(downloaded_bytes=size);last=time.monotonic()
                if not size or (expected is not None and size!=expected):raise ValueError('다운로드 바이트 수 불일치')
            (stage/'source.zip.part').rename(stage/'source.zip');state(status='validating_archive',downloaded_bytes=size,raw_sha256=digest.hexdigest())
        inspection=inspect_archive(stage/'source.zip',source_id=SOURCES[public_id])
        # Stable numeric output names avoid extracting any archive-supplied pathname.
        materialize_tables(stage/'source.zip',inspection,stage)
        state(status='acquired_historical_candidate' if snapshot else 'acquired_current_snapshot',inspection=inspection,completed_at=now(),limitations=[
            '현재 원본의 CSV구조만 검사. 과거 존재/운영 이력·공표시각·좌표 정답·특징 결합과 학습 승인은 별도.',
            '표별 행의 합계는 동일 기관의 여러 속성표를 중복 포함할 수 있어 고유 기관 수가 아님.'])
        atomic_json(stage/'manifest.json',record);stage.rename(output);return record
    except BaseException as error:
        state(status='failed_acquisition_or_validation',error=type(error).__name__+': '+str(error))
        # Preserve downloaded bytes/evidence on failure, never label them a verified source.
        atomic_json(stage/'manifest.json',record);stage.rename(output)
        raise

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--id',required=True,choices=SOURCES);parser.add_argument('--output',type=Path,required=True);parser.add_argument('--snapshot',help='공식 목록에서 정확히 식별할 YYYYMMDD 과거판');args=parser.parse_args(argv)
    try:result=collect(args.id,args.output,args.snapshot);print(json.dumps(result,ensure_ascii=False));return 0
    except (ValueError,OSError,requests.RequestException,KeyError,TypeError) as error:print('취득/검사 중단: '+type(error).__name__+': '+str(error));return 2

if __name__=='__main__':raise SystemExit(main())
