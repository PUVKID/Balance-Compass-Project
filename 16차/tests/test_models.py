import tempfile,unittest,warnings
import numpy as np
from bandlab.models import build_model, fit_checkpointed
from bandlab.plan import candidates

class ActualModelHooks(unittest.TestCase):
    def fixture(self):
        rng=np.random.default_rng(11)
        x=np.column_stack([rng.normal(size=(98,12)),np.tile(np.eye(49),(2,1))])
        y=np.tile(np.arange(49)*.0001,2)+np.repeat([-.001,.001],49)
        return x,y

    def test_industry_mean_is_original_unit_group_mean(self):
        x,y=self.fixture();model=build_model(candidates()[0],42)
        model.fit(x,y)
        np.testing.assert_allclose(model.predict(x),np.tile(np.arange(49)*.0001,2),atol=1e-16)

    def test_each_family_predicts_original_units_and_actual_restore_skips_factory(self):
        x,y=self.fixture()
        seen=set()
        for candidate in candidates():
            if candidate['family'] in seen:continue
            seen.add(candidate['family'])
            with self.subTest(family=candidate['family']),tempfile.TemporaryDirectory() as directory:
                counters=dict(new_fits=0,reused_fits=0)
                model,events=fit_checkpointed(directory,{'toy':True,'runtime':'fixture'},candidate,42,x,y,counters)
                before=model.predict(x[:3])
                self.assertEqual(counters,dict(new_fits=1,reused_fits=0))
                restored,events2=fit_checkpointed(directory,{'toy':True,'runtime':'fixture'},candidate,42,x,y,counters,
                    factory_override=lambda:(_ for _ in ()).throw(AssertionError('restore called factory')))
                np.testing.assert_array_equal(restored.predict(x[:3]),before)
                self.assertEqual(counters,dict(new_fits=1,reused_fits=1))
                self.assertTrue(np.isfinite(before).all())
                self.assertLess(np.max(np.abs(before)),.1)
                self.assertEqual([e for e in events2 if e['source']=='fit'],[e for e in events if e['source']=='fit'])

    def test_target_inverse_transform_returns_constant_not_standardized_zero(self):
        x,y=self.fixture();y[:]=.017
        ridge=next(c for c in candidates() if c['family']=='ridge')
        model=build_model(ridge,42);model.fit(x,y)
        np.testing.assert_allclose(model.predict(x[:2]),.017,atol=1e-15)

if __name__=='__main__':unittest.main()
