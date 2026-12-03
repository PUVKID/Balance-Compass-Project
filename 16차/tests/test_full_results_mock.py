import hashlib,io,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import numpy as np
from bandlab import all_results as results
from bandlab.plan import FAMILIES,candidates,variants

class FullResultMatrixMock(unittest.TestCase):
    def test_5670_rows_42_contexts_industries_and_three_inference_calls_without_real_fit(self):
        all_days=np.arange(np.datetime64('2019-01-01'),np.datetime64('2026-10-01'))
        days=all_days[np.is_busday(all_days)];dates=np.char.replace(days.astype('U10'),'-','')
        returns=np.zeros((len(dates),49));rf=np.zeros(len(dates))
        def packet(mask):
            ix=np.flatnonzero(mask)
            return dict(target_indices=ix,origin_indices=ix-2,target_dates=dates[ix],
                pred=returns[ix].copy(),y=returns[ix].copy(),sigma=np.full((len(ix),49),.01),rf_origin=np.zeros(len(ix)))
        dev=packet((dates>='20200101')&(dates<'20240101'))
        later=packet(dates>='20240101')
        catalog=candidates();collected={c['id']:[dev] for c in catalog}
        selected={family:next(c['id'] for c in catalog if c['family']==family) for family in FAMILIES}
        collected.update({'selected_'+family:[later] for family in FAMILIES})
        collected.update({v['id']:[later] for v in variants()})
        selection=dict(selected=selected,primary_family='ridge',mae={c['id']:0. for c in catalog})
        publications={};calls=[]
        def fake_account(r,rf,target,mu,width,origin_rf,**kwargs):
            n=len(r)
            return dict(wealth=np.ones(n),net_returns=np.zeros(n),gross_returns=np.zeros(n),fees=np.zeros(n),turnover=np.zeros(n),
                trades=[dict(kind='entry'),dict(kind='liquidation')],
                decisions=[dict(trade=i==0,scheduled=i%kwargs['every']==0,expected_gain=0.,risk_margin=0.) for i in range(n)])
        with tempfile.TemporaryDirectory() as directory:
            output=Path(directory);(output/'run_identity.json').write_text(json.dumps({'mock_only':True}),encoding='utf8')
            needed={'ridge|ridge|normalized252|test|band_0|5|5','ridge|ridge|none|test|ai|5|5'}
            def fake_store(folder,key,arrays,identity):
                calls.append((Path(folder).name,key));buffer=io.BytesIO();np.savez(buffer,net_returns=arrays.get('net_returns',np.zeros(1)))
                raw=buffer.getvalue();path=output/(hashlib.sha256(key.encode()).hexdigest()+'.npz')
                if key in needed:path.write_bytes(raw)
                return dict(path=str(path),sha256=hashlib.sha256(raw).hexdigest())
            with patch.object(results,'simulate_band',side_effect=fake_account),patch.object(results,'_store_arrays',side_effect=fake_store),\
                    patch.object(results,'atomic_json',side_effect=lambda p,v:publications.__setitem__(Path(p).name,v)),\
                    patch.object(results,'conditional_intervals',side_effect=lambda *a,**k:dict(mock_only=True,block=k['block'])) as inference:
                summary=results.evaluate_all(collected,selection,dates,returns,rf,output,lambda:True,assets=[f'Industry{i}' for i in range(49)])
            self.assertEqual(summary['visible_comparison_rows'],5670)
            self.assertEqual(summary['point_interval_contexts'],42)
            self.assertEqual(inference.call_count,3)
            self.assertEqual([c.kwargs['block'] for c in inference.call_args_list],[20,10,40])
            rows=publications['all_comparison_rows.json']['rows']
            self.assertEqual(len({r['id'] for r in rows}),5670)
            self.assertTrue(all(r['selected_lambda']==0. for r in rows))
            metrics=publications['all_prediction_metrics.json']
            self.assertEqual(len(metrics['development_candidates']),17)
            self.assertTrue(all(len(ctx['industries'])==49 for ctx in metrics['contexts']))
            self.assertTrue(all(len(ctx['date_metrics']['dates'])==len(ctx['date_metrics']['mae']) for ctx in metrics['contexts']))
            self.assertFalse(any('coverage' in g for r in rows for g in r['descriptive_groups']))

if __name__=='__main__':unittest.main()
