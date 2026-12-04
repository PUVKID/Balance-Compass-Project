"""Atomic per-family evaluation receipt, explicit reuse, and partial-save refusal."""
import json,os,uuid,hashlib
from pathlib import Path
import numpy as np
from .checkpoint import guard_path,digest,canonical
from .engine import write_json

def load_completed(output,family,contract):
    output=guard_path(output);folder=guard_path(output/(family+'_evaluation'),output)
    if not folder.exists():
        if list(output.glob(family+'_evaluation.tmp.*')):raise ValueError('incomplete evaluation preserved; inspect before retry')
        return None
    receipt=guard_path(folder/'receipt.json',output);arrays=guard_path(folder/'arrays.npz',output)
    if not receipt.is_file() or not arrays.is_file():raise ValueError('incomplete evaluation; no automatic recompute')
    record=json.loads(receipt.read_text(encoding='utf8'))
    if record.get('status')!='complete' or record.get('contract')!=contract or record.get('arrays_sha256')!=digest(arrays):
        raise ValueError('evaluation identity mismatch')
    summary=record.get('summary')
    if not isinstance(summary,dict) or not summary or record.get('summary_sha256')!=hashlib.sha256(canonical(summary)).hexdigest():
        raise ValueError('evaluation summary schema/hash mismatch')
    return summary

def save_completed(output,family,contract,arrays,summary):
    output=guard_path(output);folder=guard_path(output/(family+'_evaluation'),output)
    if folder.exists() or list(output.glob(family+'_evaluation.tmp.*')):raise ValueError('existing evaluation must be explicitly validated')
    temp=guard_path(output/(family+'_evaluation.tmp.'+uuid.uuid4().hex),output);temp.mkdir()
    with (temp/'arrays.npz').open('xb') as f:
        np.savez_compressed(f,**arrays);f.flush();os.fsync(f.fileno())
    if not isinstance(summary,dict) or not summary:raise ValueError('nonempty evaluation summary required')
    summary_sha=hashlib.sha256(canonical(summary)).hexdigest()
    write_json(temp/'receipt.json',{'status':'complete','contract':contract,'arrays_sha256':digest(temp/'arrays.npz'),'summary_sha256':summary_sha,'summary':summary})
    guard_path(folder,output);guard_path(temp,output);os.replace(temp,folder)
