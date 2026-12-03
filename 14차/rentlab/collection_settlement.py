"""완료된 원본 취득과 CSV 검사 통과를 서로 다른 분자로 정산한다."""
from .runtime import now

def settle_progress(records):
    if not isinstance(records,list) or not records:raise ValueError('정산할 자료 목록 필요')
    names=set();sources=[];processed=normalized=rows=0
    for record in records:
        name=record.get('name')
        if not isinstance(name,str) or not name.strip() or name in names:raise ValueError('자료명 누락/중복')
        names.add(name)
        if type(record.get('download_verified')) is not bool or type(record.get('csv_validated')) is not bool:raise ValueError('검사 상태는 명시적 논리값 필요')
        for key in ['downloaded_bytes','total_bytes','rows']:
            if type(record.get(key)) is not int or record[key]<0:raise ValueError('정산 분모/분자 오류')
        if not record['download_verified'] or record['downloaded_bytes']!=record['total_bytes'] or record['total_bytes']==0:raise ValueError('완전 취득과 해시가 검증된 원본만 최종 정산')
        if not record['csv_validated'] and record['rows']!=0:raise ValueError('격리 표 행을 검증 완료 합계로 집계 금지')
        processed+=1;normalized+=int(record['csv_validated']);rows+=record['rows']
        sources.append(dict(name=name+(' · CSV 격리' if not record['csv_validated'] else ''),stage='validated' if record['csv_validated'] else 'quarantined',downloaded_bytes=record['downloaded_bytes'],total_bytes=record['total_bytes']))
    quarantined=len(records)-normalized
    return dict(stage='completed_with_quarantine' if quarantined else 'completed',processed=processed,normalized=normalized,total=len(records),rows=rows,quarantined=quarantined,unit='자료묶음',source_label='선택한 원본 ZIP 확보',normalization_label='CSV 구조 검사 통과',scope_note=f'목록 {len(records)}개 원본 확보·해시 확인. CSV 통과 {normalized}개,격리 {quarantined}개.전체 국내자료/특징 승인/연구 완료율 아님.행수는 시점·속성 중복 포함.',sources=sources,updated_at=now())
