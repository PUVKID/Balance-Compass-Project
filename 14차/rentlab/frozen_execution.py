"""Read-only gate for the fixed v14 execution plan; never trains or creates output."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re

from .runtime import research_code_snapshot

PROTOCOL = {
    'hypotheses':8, 'evaluations':15, 'alpha':0.1, 'family_size':15,
    'conformal_alpha':0.1, 'exploratory_confidence':0.95,
    'exploratory_family_adjustment':'none_pointwise',
    'hgb_random_state':42, 'bootstrap_seed':20261126, 'bootstrap_replicates':9999,
    'train':'2022-01-01/2023-12-31', 'validation':'2024-01-01/2024-06-30',
    'calibration':'2024-07-01/2024-12-31', 'test':'2025-01-01/2025-12-31',
    'holdout_region':'서울특별시',
}
HOLD_IDS = {
    'REB_MONTHLY_REGION_CODE_DISAGREEMENT', 'UNSOLD_2025_COMPLETED_TOTAL_DISAGREEMENT',
    'SBIZ_SINGLE_20241231_NOT_ASOF', 'SBIZ_TEMPORAL_MISSING_COMPONENTS_AND_PUBLICATION',
}
PROTECTED_STOP_PATH = '실제 실험/1차/학습진행.json'
PROTECTED_STOP_SHA256 = 'd6c97e248362b999a03518b3275ba9fa8732c65f19c5f6b0bac7ab6f9ac7135a'

def require(condition, message):
    if not condition: raise ValueError(message)

def file_sha256(path):
    digest=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024), b''): digest.update(block)
    return digest.hexdigest()

def check_resources(policy, *, available_memory_bytes, free_disk_bytes):
    """Operational starting thresholds, not a peak-memory or training-success guarantee."""
    require(isinstance(policy,dict),'resource policy missing')
    require(policy.get('cpu_threads')==2 and type(policy.get('cpu_threads')) is int,
            'CPU thread policy changed')
    require(policy.get('project_model_concurrency')==1 and type(policy.get('project_model_concurrency')) is int,
            'model concurrency changed')
    memory_waived=policy.get('memory_start_threshold_waived_by_user',False)
    require(type(memory_waived) is bool,'memory waiver must be an explicit boolean')
    for name,minimum,current in (
        ('min_available_memory_bytes',16*1024**3,available_memory_bytes),
        ('min_free_disk_bytes',20*1024**3,free_disk_bytes)):
        limit=policy.get(name)
        require(type(limit) is int and limit>=minimum,'resource threshold missing or weakened')
        require(type(current) is int and current>=0,'invalid resource observation: '+name)
        if name=='min_available_memory_bytes' and memory_waived:
            continue
        require(current>=limit,'insufficient resource: '+name)

def load_frozen_plan(root, manifest, expected_sha256, *, require_new_output=True):
    """Verify actual bytes against an externally supplied freeze digest.

    Prior independent reviews remain bounded evidence. This gate does not replay raw
    contracts or establish historical availability, location truth, or model results.
    Run again between training steps; the caller must own the shared execution lock.
    """
    root=Path(root).resolve(strict=True)
    def local(value):
        path=(root/str(value)).resolve()
        require(path.is_relative_to(root) and path!=root,'path outside project')
        return path
    manifest=local(manifest)
    require(isinstance(expected_sha256,str) and re.fullmatch('[0-9a-f]{64}',expected_sha256),
            'external freeze SHA256 required')
    raw=manifest.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==expected_sha256,'freeze digest changed')
    plan=json.loads(raw.decode('utf-8-sig'))
    require(plan.get('schema_version')==1 and type(plan.get('schema_version')) is int,
            'freeze schema')
    require(plan.get('status')=='frozen_execution_conditions' and plan.get('training_authorized') is True,
            'execution not frozen/authorized')
    require(plan.get('mode')=='retrospective_snapshot','unapproved execution mode')
    require(plan.get('approved_features')==['regional_store_count'],'unapproved feature set')
    protocol=plan.get('protocol',{})
    for name,value in PROTOCOL.items():
        require(type(protocol.get(name)) is type(value) and protocol.get(name)==value,
                'fixed protocol changed: '+name)
    output=local(plan['output_root'])
    require(output.is_relative_to(root/'실제 실험/14차'),'output must belong to round 14')
    require(not require_new_output or not output.exists(),'new output folder required')
    policy=plan.get('resource_policy')
    require(isinstance(policy,dict),'resource policy missing')
    # Validate the declared thresholds here; the launcher must check actual resources too.
    check_resources(policy,available_memory_bytes=policy.get('min_available_memory_bytes'),
                    free_disk_bytes=policy.get('min_free_disk_bytes'))
    research=local(plan['research_root'])
    require(research_code_snapshot(research)==plan.get('code_sha256'),'research code changed')
    checked={}
    def reference(ref):
        require(isinstance(ref,dict) and isinstance(ref.get('path'),str),'file reference missing')
        path=local(ref['path']);expected=ref.get('sha256')
        require(isinstance(expected,str) and re.fullmatch('[0-9a-f]{64}',expected),'file digest missing')
        require(path not in checked or checked[path]==expected,'conflicting file references')
        require(file_sha256(path)==expected,'frozen file changed: '+ref['path'])
        checked[path]=expected
        return path
    def document(ref):
        path=reference(ref);payload=path.read_bytes()
        require(hashlib.sha256(payload).hexdigest()==ref['sha256'],'JSON changed while reading')
        return json.loads(payload.decode('utf-8-sig'))
    refs=plan.get('references',{})
    required={'contract_manifest','feature_manifest','hold_register','join_report','join_review','protected_stop'}
    require(isinstance(refs,dict) and required.issubset(refs),'required execution evidence missing')
    scientific={'science_hypotheses','science_bib','science_design','science_formulas'}
    require(scientific.issubset(refs),'required scientific evidence missing')
    stop_ref=refs['protected_stop']
    require(local(stop_ref.get('path',''))==local(PROTECTED_STOP_PATH) and
            stop_ref.get('sha256')==PROTECTED_STOP_SHA256,'protected stop path/digest changed')
    documents={name:document(refs[name]) for name in required}
    # Scientific Markdown/BibTeX and other byte evidence are not JSON documents.
    for name,ref in refs.items():
        if name not in required:reference(ref)
    dependencies=plan.get('frozen_dependencies')
    require(isinstance(dependencies,list),'frozen dependency inventory missing')
    for ref in dependencies:reference(ref)
    descriptor=documents['feature_manifest']
    observation_path=reference(descriptor)
    require(descriptor.get('status')=='verified_feature_snapshot','unverified feature input')
    require(descriptor.get('features')==['regional_store_count'] and descriptor.get('key_column')=='region',
            'held or unknown features/keys')
    require(descriptor.get('allowed_modes')==['retrospective_snapshot'],'feature mode qualification changed')
    sources=descriptor.get('sources',[])
    require(isinstance(sources,list) and bool(sources),'feature sources missing')
    identifiers=[]
    for source in sources:
        identifier=source.get('source_id')
        require(isinstance(identifier,str) and re.fullmatch('SBIZ_COUNT_[0-9]{8}',identifier),
                'unapproved source')
        require(source.get('status')=='verified_derived_snapshot','unverified derived source')
        reference(source)
        lineage=source.get('derived_lineage',{}).get('references')
        require(isinstance(lineage,dict),'source lineage closure missing')
        for ref in lineage.values():reference(ref)
        identifiers.append(identifier)
    require(len(identifiers)==len(set(identifiers)),'duplicate source')
    holds=documents['hold_register'].get('holds',[])
    require(HOLD_IDS.issubset({item.get('id') for item in holds}),'hold register incomplete')
    report=documents['join_report']
    require(report.get('status')=='actual_feature_store_join_checked_not_training_approval',
            'actual integration missing')
    for name,value in {'raw_rows':4845086,'eligible_rows':2857449,
                       'strict_asof_matched_rows':0,'unknown_cluster_rows':31}.items():
        require(type(report.get(name)) is int and report.get(name)==value,'integration count changed: '+name)
    for name in ('original_columns_preserved','missing_candidates_not_zero_filled','held_statistics_absent'):
        require(report.get(name) is True,'integration preservation missing: '+name)
    population=documents['contract_manifest'].get('rows')
    require(type(population) is int and population==4845086,'contract population changed')
    # Close actual contract/feature input references instead of trusting an optional manual list.
    contract_parent=local(refs['contract_manifest']['path']).parent
    contract_files=documents['contract_manifest'].get('files')
    require(isinstance(contract_files,list) and len(contract_files)==48,'contract input closure missing')
    contract_paths=set();contract_digests=set();contract_rows=0
    for entry in contract_files:
        path=(contract_parent/str(entry.get('path',''))).resolve()
        require(path.is_relative_to(contract_parent) and path!=contract_parent,'contract path outside input')
        require(path not in contract_paths and entry.get('sha256') not in contract_digests,'duplicate contract input')
        require(type(entry.get('rows')) is int and entry['rows']>0,'contract row metadata missing')
        reference({'path':str(path.relative_to(root)),'sha256':entry['sha256']})
        contract_paths.add(path);contract_digests.add(entry['sha256']);contract_rows+=entry['rows']
    require(contract_rows==population,'contract metadata row total changed')
    consumed=report.get('parsed_input_sha256')
    require(isinstance(consumed,dict) and bool(consumed),'consumed input fingerprints missing')
    consumed_paths={}
    for name,digest in consumed.items():
        path=reference({'path':name,'sha256':digest})
        require(path not in consumed_paths,'duplicate consumed path')
        consumed_paths[path]=digest
    consumer_code={research/'rentlab'/name for name in (
        'engine.py','input_contracts.py','feature_store.py','vintage_counts.py')}
    consumer_code.add(research/'rust_money/target/release/bc-money.exe')
    required_consumed=consumer_code|contract_paths|{observation_path}|{
        local(refs[name]['path']) for name in ('contract_manifest','feature_manifest','hold_register')}
    require(required_consumed.issubset(consumed_paths),'consumed input/code closure missing')
    # New launch-only modules may extend the snapshot; already consumed code may not be rebased.
    for name in ('contract_manifest','feature_manifest','hold_register'):
        require(consumed_paths[local(refs[name]['path'])]==refs[name]['sha256'],
                'consumed input digest does not bind '+name)
    review=documents['join_review']
    require(review.get('verdict')=='PASS' and review.get('open_actionable_findings')==[],
            'independent integration review missing/open')
    bindings=review.get('input_code_report_sha256',{})
    require(isinstance(bindings,dict),'review bindings missing')
    reviewed_paths={}
    for name,digest in bindings.items():
        path=reference({'path':name,'sha256':digest})
        require(path not in reviewed_paths,'duplicate review binding path')
        reviewed_paths[path]=digest
    for name in ('join_report','feature_manifest','contract_manifest'):
        require(reviewed_paths.get(local(refs[name]['path']))==refs[name]['sha256'],
                'review does not bind '+name)
    require(documents['protected_stop'].get('status')=='stopped_by_user','protected stop changed')
    # Recheck parsed evidence and code before returning the approved paths to a caller.
    require(all(file_sha256(path)==digest for path,digest in checked.items()),'input changed during gate')
    require(manifest.read_bytes()==raw and research_code_snapshot(research)==plan['code_sha256'],
            'freeze/code changed during gate')
    return plan
