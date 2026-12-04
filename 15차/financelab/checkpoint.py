"""Actual fit hook. A validated completed checkpoint skips factory and fit entirely."""
from pathlib import Path
import hashlib,json,os,time,uuid,stat
import joblib
import numpy as np

class ControlBlocked(RuntimeError):pass

def guard_path(path,store=None):
 path=Path(path).absolute()
 for item in (path,*path.parents):
  try:info=item.lstat()
  except FileNotFoundError:continue
  if stat.S_ISLNK(info.st_mode) or getattr(info,'st_file_attributes',0)&stat.FILE_ATTRIBUTE_REPARSE_POINT:
   raise ValueError('Checkpoint symlink/junction/reparse path refused')
 if store is not None and not path.resolve().is_relative_to(Path(store).resolve()):
  raise ValueError('Checkpoint path escapes store')
 return path
def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf8')
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def array_digest(value):
 a=np.asarray(value)
 if a.dtype.kind not in 'fiu' or not np.isfinite(a).all():raise ValueError('Finite numeric fit arrays required')
 h=hashlib.sha256(canonical({'shape':list(a.shape),'dtype':str(a.dtype)}));h.update(np.ascontiguousarray(a).view(np.uint8));return h.hexdigest()
def check(control):
 if control is not None and control() is not True:raise ControlBlocked('User pause/stop or execution gate blocks fit and reuse')
def fit_or_restore(store,contract,factory,X,y,counters,control=None):
 check(control);store=guard_path(store);store.mkdir(parents=True,exist_ok=True);guard_path(store)
 if np.ndim(X)!=2 or np.ndim(y)!=1 or len(X)!=len(y) or len(y)==0:raise ValueError('Invalid fit dimensions')
 payload={'contract':contract,'X_sha256':array_digest(X),'y_sha256':array_digest(y),'format_version':1}
 key=hashlib.sha256(canonical(payload)).hexdigest();folder=store/key;lock=store/(key+'.lock');token=uuid.uuid4().hex
 guard_path(folder,store);guard_path(lock,store)
 with lock.open('x',encoding='utf8') as f:
  json.dump({'pid':os.getpid(),'token':token,'created_unix':time.time(),'key':key},f);f.flush();os.fsync(f.fileno())
 temporary=None
 try:
  check(control)
  if folder.exists():
   receipt=folder/'receipt.json';model_file=folder/'model.joblib'
   guard_path(receipt,store);guard_path(model_file,store)
   if not receipt.is_file() or not model_file.is_file():raise ValueError('Incomplete checkpoint: no automatic refit')
   record=json.loads(receipt.read_text(encoding='utf8'))
   if record.get('key')!=key or record.get('payload')!=payload or record.get('status')!='complete' or digest(model_file)!=record.get('model_sha256'):
    raise ValueError('Checkpoint integrity mismatch: no automatic refit')
   check(control);model=joblib.load(model_file);check(control)
   counters['reused_fits']+=1;return model
  if list(store.glob(key+'.tmp.*')):raise ValueError('Interrupted checkpoint exists: inspect before any new fit')
  check(control);model=factory();model.fit(X,y);counters['new_fits']+=1
  temporary=store/(key+'.tmp.'+token);guard_path(temporary,store);temporary.mkdir()
  model_file=temporary/'model.joblib'
  with model_file.open('wb') as f:joblib.dump(model,f,compress=3);f.flush();os.fsync(f.fileno())
  record={'status':'complete','key':key,'payload':payload,'model_sha256':digest(model_file),'fit_returned':True}
  with (temporary/'receipt.json').open('x',encoding='utf8') as f:json.dump(record,f,ensure_ascii=False,sort_keys=True,allow_nan=False);f.flush();os.fsync(f.fileno())
  # Preserve an already returned fit before honoring a newly arrived stop.
  guard_path(temporary,store);guard_path(folder,store);os.replace(temporary,folder);temporary=None;check(control)
  return model
 finally:
  # Preserve incomplete directories for inspection; remove only this process's lock.
  try:
   own=json.loads(lock.read_text(encoding='utf8'))
   if own.get('token')==token:lock.unlink()
  except (OSError,ValueError):pass
