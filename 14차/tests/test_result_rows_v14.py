import csv
from pathlib import Path
import tempfile
import unittest
from rentlab.result_rows import compare_prediction_rows

class ResultRowsTests(unittest.TestCase):
    def test_duplicate_header_and_ragged_csv_rejected(self):
        for corruption in ('duplicate','extra','short'):
            with tempfile.TemporaryDirectory() as folder:
                paths=self.paths(Path(folder));lines=paths[0].read_text(encoding='utf8').splitlines()
                if corruption=='duplicate':
                    lines[0]+=',actual_won';lines[1]+=',100';lines[2]+=',200'
                elif corruption=='extra':lines[1]+=',unexpected'
                else:lines[1]=lines[1].rsplit(',',1)[0]
                paths[0].write_text('\n'.join(lines)+'\n',encoding='utf8')
                with self.assertRaises(ValueError):compare_prediction_rows(*paths,region='서울특별시')

    def write(self,p,rows,expanded=False):
        fields=['source_row_id','actual_won','date','region','cluster_id']
        if expanded:fields+=['prediction_full_won','prediction_basic_won','prediction_without_local_context_won','external_matched']
        with p.open('w',encoding='utf8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
            for row in rows:
                d=dict(zip(fields[:5],row))
                if expanded:d.update(prediction_full_won=1,prediction_basic_won=2,prediction_without_local_context_won=2,external_matched=True)
                writer.writerow(d)
    def paths(self,p,normal=None,held=None):
        normal=normal or [('a','100','2025-01-01','서울특별시 강남구',''),('b','200','2025-01-02','부산광역시 중구','c')]
        held=held if held is not None else normal[:1]
        paths=[p/str(i) for i in range(4)]
        for path,rows,expanded in zip(paths,[normal,held,normal,held],[False,False,True,True]):self.write(path,rows,expanded)
        return paths
    def test_same_rows_unknown_clusters_and_seoul_subset(self):
        with tempfile.TemporaryDirectory() as folder:
            result=compare_prediction_rows(*self.paths(Path(folder)),region='서울특별시')
            self.assertEqual((result['general_rows'],result['held_rows'],result['unknown_clusters']),(2,1,1))
    def test_changed_target_region_cluster_and_ids_rejected(self):
        for column,value in enumerate(['x','999','2025-02-01','제주특별자치도','fabricated']):
            with tempfile.TemporaryDirectory() as folder:
                p=Path(folder);paths=self.paths(p);changed=['a','100','2025-01-01','서울특별시 강남구',''];changed[column]=value
                self.write(paths[2],[changed,('b','200','2025-01-02','부산광역시 중구','c')],True)
                with self.assertRaises(ValueError):compare_prediction_rows(*paths,region='서울특별시')
    def test_duplicate_missing_or_wrong_subset_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);paths=self.paths(p,held=[('b','200','2025-01-02','부산광역시 중구','c')])
            with self.assertRaises(ValueError):compare_prediction_rows(*paths,region='서울특별시')
            paths=self.paths(p);self.write(paths[2],[('a','100','2025-01-01','서울특별시 강남구','')]*2,True)
            with self.assertRaises(ValueError):compare_prediction_rows(*paths,region='서울특별시')
    def test_unmatched_external_row_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            paths=self.paths(Path(folder));paths[2].write_text(paths[2].read_text().replace('True','False'),encoding='utf8')
            with self.assertRaises(ValueError):compare_prediction_rows(*paths,region='서울특별시')

if __name__=='__main__':unittest.main()
