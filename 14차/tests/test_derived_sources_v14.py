import copy,csv,hashlib,json,tempfile,unittest
from pathlib import Path
from rentlab.feature_store import validate_feature_manifest


class DerivedSourceTests(unittest.TestCase):
    def fixture(self,root,strict=False):
        h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
        def put(name,value):
            p=root/name;p.write_bytes(value if isinstance(value,bytes) else json.dumps(value).encode());return dict(path=name,sha256=h(p))
        refs={};refs['original_zip']=put('raw.zip',b'preserved original bytes')
        receipt=dict(source_id='SBIZ_STORES',raw_sha256=refs['original_zip']['sha256'],status='acquired_historical_candidate' if strict else 'failed_acquisition_or_validation',
                     acquired_at='2026-12-02T00:00:00+00:00',selected_history=dict(snapshot_date='2021-12-31'))
        refs['source_receipt']=put('receipt.json',receipt)
        source_csv=root/'aggregate.csv';source_csv.write_text('snapshot,district_code,district_names,store_rows\n20211231,11110,서울특별시 종로구,3\n',encoding='utf8')
        refs['transform_code']=put('transform.py',b'# frozen transformation')
        entry=dict(snapshot='20211231',path='aggregate.csv',sha256=h(source_csv),district_rows=1,source_rows=3,
                   source_kind='strict_csv_existing_aggregate' if strict else 'normalized_derivative_candidate',historical_availability_proven=False,feature_approved=False)
        index=dict(status='candidate_vintage_aggregates_not_feature_manifest',created_at='2026-12-02T01:00:00+00:00',files=[entry],historical_availability_proven=False,feature_approved=False)
        if strict:
            refs['strict_quality_report']=put('quality.json',dict(complete=True,sources=[dict(snapshot='20211231',raw_sha256=refs['original_zip']['sha256'],manifest_sha256=refs['source_receipt']['sha256'],rows=3)]))
            index['existing_strict_quality_report_sha256']=refs['strict_quality_report']['sha256']
        else:
            norm=dict(status='normalized_source_candidate',snapshot='20211231',source_manifest_sha256=refs['source_receipt']['sha256'],source_zip_sha256=refs['original_zip']['sha256'],rows=3,historical_availability_proven=False,feature_approved=False)
            refs['normalization_manifest']=put('normalized.json',norm)
            refs['original_value_audit']=put('audit.json',dict(complete=True,all_examined_passed=True,sources=[dict(snapshot='20211231',passed=True,manifest_sha256=refs['normalization_manifest']['sha256'],rows=3,feature_approved=False,historical_availability_proven=False)]))
            refs['aggregation_report']=put('aggregation.json',dict(status='completed_count_candidates_only',script_sha256=refs['transform_code']['sha256'],audited_source_report_sha256=refs['original_value_audit']['sha256'],raw_quarantine_reversed=False,historical_availability_proven=False,feature_approved=False,snapshots=[dict(snapshot='20211231',source_rows=3,source_manifest_sha256=refs['normalization_manifest']['sha256'],output_sha256=h(source_csv),source_raw_csv_quarantine_retained=True)]))
            index['normalization_aggregation_report_sha256']=refs['aggregation_report']['sha256']
        refs['aggregate_index']=put('index.json',index)
        refs['independent_review']=put('review.json',dict(verdict='PASS',open_actionable_findings=[],input_code_report_sha256={r['path']:r['sha256'] for k,r in refs.items() if k in ['aggregate_index','transform_code','original_value_audit','aggregation_report','strict_quality_report']}))
        lineage=dict(schema_version=1,kind='sbiz_count_aggregate',snapshot='20211231',original_csv_status='strict_validated' if strict else 'quarantined',original_csv_approved=strict,
                     historical_availability_proven=False,feature_approved=False,availability_time_semantics='derived_artifact_available_at_not_original_publication',validity_semantics='nominal_snapshot_analysis_window_not_verified_historical_validity',references=refs)
        obs=root/'observations.csv'
        with obs.open('w',encoding='utf8',newline='') as f:
            w=csv.writer(f);w.writerow(['entity_key','feature','value','valid_from','valid_to','published_at','source_id','record_id']);w.writerow(['서울특별시 종로구','regional_store_count',3,'2022-01-01','2022-04-01','2026-12-02T02:00:00+00:00','s','one'])
        return dict(status='verified_feature_snapshot',path=obs.name,sha256=h(obs),rows=1,features=['regional_store_count'],key_column='region',historical_availability_proven=False,allowed_modes=['retrospective_snapshot'],
                    sources=[dict(source_id='s',path=source_csv.name,sha256=h(source_csv),rows=1,source_url='https://www.data.go.kr/data/15083033/fileData.do',status='verified_derived_snapshot',acquired_at='2026-12-02T02:00:00+00:00',derived_lineage=lineage)])

    def test_valid_derived_branches_do_not_approve_original_or_history(self):
        for strict in [False,True]:
            with self.subTest(strict=strict),tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);d=self.fixture(root,strict);before=copy.deepcopy(d)
                self.assertEqual(len(validate_feature_manifest(d,root)),1);self.assertEqual(d,before)
                self.assertFalse(d['historical_availability_proven'])

    def test_missing_refs_and_source_status_laundering_rejected(self):
        for mutation in ['reference','lineage','current','quarantine']:
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);d=self.fixture(root);s=d['sources'][0]
                if mutation=='reference':del s['derived_lineage']['references']['original_zip']
                elif mutation=='lineage':del s['derived_lineage']
                elif mutation=='current':s['status']='acquired_current_snapshot'
                else:s['status']='failed_acquisition_or_validation'
                with self.assertRaises(ValueError):validate_feature_manifest(d,root)

    def test_false_approval_and_wrong_output_metadata_rejected(self):
        for mutation in ['history','source_history','original','feature','descriptor_feature','snapshot','rows']:
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);d=self.fixture(root);s=d['sources'][0];lineage=s['derived_lineage']
                if mutation=='history':d['historical_availability_proven']=True
                elif mutation=='source_history':lineage['historical_availability_proven']=True
                elif mutation=='original':lineage['original_csv_approved']=True
                elif mutation=='feature':lineage['feature_approved']=True
                elif mutation=='descriptor_feature':d['feature_approved']=True
                elif mutation=='snapshot':lineage['snapshot']='20241231'
                else:s['rows']=2
                with self.assertRaises(ValueError):validate_feature_manifest(d,root)

    def test_actual_aggregate_semantics_even_when_all_declared_hashes_agree(self):
        edits=[('20211231,11110','20241231,11110'),('snapshot,','removed_snapshot,'),
               ('11110','abcde'),('서울특별시 종로구',''),('서울특별시 종로구','종로구'),
               (',3\n',',-1\n'),(',3\n',',1.5\n'),(',3\n',',999\n')]
        for strict in [False,True]:
            for old,new in edits:
                with self.subTest(strict=strict,new=new),tempfile.TemporaryDirectory() as tmp:
                    root=Path(tmp);d=self.fixture(root,strict);source=d['sources'][0]
                    p=root/source['path'];p.write_text(p.read_text().replace(old,new))
                    source['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
                    refs=source['derived_lineage']['references']
                    if not strict:
                        p=root/refs['aggregation_report']['path'];agg=json.loads(p.read_text());agg['snapshots'][0]['output_sha256']=source['sha256']
                        p.write_text(json.dumps(agg));refs['aggregation_report']['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
                    p=root/refs['aggregate_index']['path'];index=json.loads(p.read_text());index['files'][0]['sha256']=source['sha256']
                    if not strict:index['normalization_aggregation_report_sha256']=refs['aggregation_report']['sha256']
                    p.write_text(json.dumps(index));refs['aggregate_index']['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
                    p=root/refs['independent_review']['path'];review=json.loads(p.read_text())
                    for key in review['input_code_report_sha256']:
                        review['input_code_report_sha256'][key]=hashlib.sha256((root/key).read_bytes()).hexdigest()
                    p.write_text(json.dumps(review));refs['independent_review']['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
                    with self.assertRaises(ValueError):validate_feature_manifest(d,root)

    def test_corrupt_evidence_and_out_of_root_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);d=self.fixture(root);(root/'audit.json').write_text('{}')
            with self.assertRaises(ValueError):validate_feature_manifest(d,root)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);d=self.fixture(root);d['sources'][0]['derived_lineage']['references']['original_zip']['path']='../raw.zip'
            with self.assertRaises((ValueError,OSError)):validate_feature_manifest(d,root)

    def test_earlier_availability_and_other_feature_rejected(self):
        for mutation in ['earlier_source','earlier_observation','other_feature','allowed_mode']:
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);d=self.fixture(root)
                if mutation=='earlier_source':d['sources'][0]['acquired_at']='2025-01-01T00:00:00+00:00'
                elif mutation=='allowed_mode':d['allowed_modes']=['strict_asof']
                else:
                    p=root/'observations.csv';text=p.read_text()
                    if mutation=='earlier_observation':text=text.replace('2026-12-02T02:00:00+00:00','2022-01-01T00:00:00+00:00')
                    else:text=text.replace('regional_store_count','population');d['features']=['population']
                    p.write_text(text);d['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
                with self.assertRaises(ValueError):validate_feature_manifest(d,root)

    def test_review_fail_and_unbound_hash_rejected(self):
        for mutation in ['fail','finding','unbound']:
            with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as tmp:
                root=Path(tmp);d=self.fixture(root);ref=d['sources'][0]['derived_lineage']['references']['independent_review'];p=root/ref['path'];review=json.loads(p.read_text())
                if mutation=='fail':review['verdict']='FAIL'
                elif mutation=='finding':review['open_actionable_findings']=['unresolved']
                else:review['input_code_report_sha256']['index.json']='0'*64
                p.write_text(json.dumps(review));ref['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
                with self.assertRaises(ValueError):validate_feature_manifest(d,root)
