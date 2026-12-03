"""Read-only fail-closed authorization and frozen-file gate."""
import hashlib,json
from pathlib import Path

def validate_gate(gate,root,verified_buffers=None):
    if gate.get('status')!='approved_for_one_run' or gate.get('user_execution_authorized') is not True or gate.get('stability_exception_for_round15') is not True or gate.get('fit_budget')!=188:
        raise ValueError('one-run round15 authorization and188-fit contract required')
    files=gate.get('files')
    if not isinstance(files,dict) or not files:raise ValueError('empty frozen manifest')
    root=Path(root).resolve()
    for name,expected in files.items():
        path=(root/name).resolve()
        if not path.is_relative_to(root) or not path.is_file():raise ValueError('manifest path invalid')
        content=path.read_bytes()
        if not isinstance(expected,str) or len(expected)!=64 or hashlib.sha256(content).hexdigest()!=expected:
            raise ValueError('frozen file mismatch: '+name)
        if verified_buffers is not None and name in verified_buffers:verified_buffers[name]=content
    return True

def read_control(path):
    try:
        state=json.loads(Path(path).read_text(encoding='utf-8-sig'))
        return (state.get('status')=='running' and state.get('targets')==[]
            and state.get('intent') is None and not state.get('stop_requested')
            and not state.get('paused') and not state.get('mirror_stop'))
    except (OSError,ValueError,TypeError,AttributeError):return False

def assert_resume_identity(previous,run_id,gate_sha):
    if previous.get('run_id')!=run_id or previous.get('approved_gate_sha256')!=gate_sha:
        raise ValueError('resume approved gate/runtime identity mismatch; no new fit')
