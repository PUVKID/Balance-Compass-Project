import tempfile,unittest,warnings
import numpy as np
from sklearn.base import BaseEstimator,RegressorMixin
from sklearn.preprocessing import StandardScaler
from bandlab.models import WarningRecordedTargetRegressor,fit_checkpointed

class WarnOnFit(RegressorMixin,BaseEstimator):
    def fit(self,X,y):
        warnings.warn('fixture iteration cap reached',UserWarning)
        self.constant_=float(np.mean(y));return self
    def predict(self,X):return np.full(len(X),self.constant_)

class WarningDurability(unittest.TestCase):
    def test_completed_checkpoint_preserves_original_warning_without_refit(self):
        with tempfile.TemporaryDirectory() as directory:
            c=dict(new_fits=0,reused_fits=0);x=np.ones((6,2));y=np.arange(6.)
            candidate=dict(id='fixture',family='fixture',params={})
            factory=lambda:WarningRecordedTargetRegressor(regressor=WarnOnFit(),transformer=StandardScaler())
            model,first=fit_checkpointed(directory,{'toy':True},candidate,42,x,y,c,factory_override=factory)
            restored,second=fit_checkpointed(directory,{'toy':True},candidate,42,x,y,c,
                factory_override=lambda:(_ for _ in ()).throw(AssertionError('refit')))
            self.assertEqual(c,dict(new_fits=1,reused_fits=1))
            self.assertEqual(first,second)
            self.assertEqual(first,[dict(source='fit',category='UserWarning',message='fixture iteration cap reached')])
            self.assertEqual(restored.fit_warning_records_,model.fit_warning_records_)

if __name__=='__main__':unittest.main()
