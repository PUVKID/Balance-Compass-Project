"""Compare actual saved prediction identities without replaying or fitting contracts."""
import csv
import hashlib
import json
import math
from pathlib import Path

IDENTITY=('actual_won','date','region','cluster_id')
EXPANDED=('prediction_full_won','prediction_basic_won','prediction_without_local_context_won','external_matched')

def _read(path,expanded):
    rows={}
    with Path(path).open(encoding='utf-8-sig',newline='') as stream:
        reader=csv.DictReader(stream,strict=True)
        if not reader.fieldnames or len(reader.fieldnames)!=len(set(reader.fieldnames)):
            raise ValueError('duplicate/missing prediction header')
        required={'source_row_id',*IDENTITY,*EXPANDED} if expanded else {'source_row_id',*IDENTITY}
        if not required.issubset(reader.fieldnames or []):raise ValueError('prediction identity/comparison columns missing')
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError('ragged prediction CSV row')
            key=row['source_row_id']
            if not key or key in rows:raise ValueError('duplicate/missing prediction identity')
            values=tuple(row[name] for name in IDENTITY)
            if any(value is None for value in values) or not row['date'] or not row['region']:
                raise ValueError('prediction identity value missing')
            if not math.isfinite(float(row['actual_won'])):raise ValueError('nonfinite actual target')
            if expanded:
                if row['external_matched']!='True':raise ValueError('unmatched external test row')
                if any(not math.isfinite(float(row[name])) for name in EXPANDED[:3]):
                    raise ValueError('nonfinite comparison prediction')
            rows[key]=values
    if not rows:raise ValueError('empty prediction set')
    return rows

def _digest(rows):
    digest=hashlib.sha256()
    for key,value in sorted(rows.items()):
        digest.update(json.dumps([key,*value],ensure_ascii=False,separators=(',',':')).encode('utf8')+b'\n')
    return digest.hexdigest()

def compare_prediction_rows(main,held,expanded,expanded_held,*,region):
    ordinary=_read(main,False);seoul=_read(held,False)
    subset={key:value for key,value in ordinary.items() if value[2]==region or value[2].startswith(region+' ')}
    if not subset or seoul!=subset:raise ValueError('held rows are not the exact general Seoul subset')
    if _read(expanded,True)!=ordinary:raise ValueError('general main/exploratory prediction identities differ')
    if _read(expanded_held,True)!=seoul:raise ValueError('held main/exploratory prediction identities differ')
    return dict(general_rows=len(ordinary),held_rows=len(seoul),
        unknown_clusters=sum(not value[3].strip() for value in ordinary.values()),
        held_unknown_clusters=sum(not value[3].strip() for value in seoul.values()),
        identity_sha256=_digest(ordinary),held_identity_sha256=_digest(seoul),
        identity_columns=['source_row_id',*IDENTITY],external_test_all_matched=True,
        scope='saved_test_rows_only_not_training_identity_replay_or_scientific_result_approval')
