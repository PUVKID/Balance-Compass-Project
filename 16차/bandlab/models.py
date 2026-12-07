"""Declared estimators, train-only transforms, and actual per-fit checkpoint hook."""
import warnings
import numpy as np
from sklearn.base import BaseEstimator, RegressorMixin
from sklearn.compose import TransformedTargetRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge, ElasticNet
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor, ExtraTreesRegressor
from sklearn.neural_network import MLPRegressor
from threadpoolctl import threadpool_limits
from baseline15.checkpoint import fit_or_restore,canonical,array_digest
import hashlib

class WarningRecordedTargetRegressor(TransformedTargetRegressor):
    """Fit warnings become durable model state before the checkpoint is published."""
    def fit(self,X,y,**params):
        with warnings.catch_warnings(record=True) as events:
            warnings.simplefilter('always')
            super().fit(X,y,**params)
        self.fit_warning_records_=[dict(source='fit',category=e.category.__name__,message=str(e.message)) for e in events]
        return self

class IndustryMean(RegressorMixin,BaseEstimator):
    def fit(self,X,y):
        X=np.asarray(X,dtype=float);y=np.asarray(y,dtype=float)
        if X.ndim!=2 or X.shape[1]!=61 or y.shape!=(len(X),) or not np.isfinite(X).all() or not np.isfinite(y).all():
            raise ValueError('Mean baseline requires finite full 61-column features')
        codes=X[:,-49:]
        if not np.isin(codes,[0.,1.]).all() or not np.equal(codes.sum(axis=1),1.).all():
            raise ValueError('Invalid industry one-hot codes')
        counts=codes.sum(axis=0)
        if (counts==0).any():raise ValueError('Missing training industry')
        self.means_=codes.T@y/counts
        self.n_features_in_=61
        return self
    def predict(self,X):
        X=np.asarray(X,dtype=float)
        if X.ndim!=2 or X.shape[1]!=61 or not np.isfinite(X).all():raise ValueError('Invalid prediction features')
        return X[:,-49:]@self.means_

def build_model(candidate,seed):
    family=candidate['family'];params=dict(candidate['params'])
    if family=='mean':estimator=IndustryMean()
    elif family=='ridge':estimator=Ridge(**params)
    elif family=='elastic':estimator=ElasticNet(**params,random_state=seed)
    elif family=='hgb':estimator=HistGradientBoostingRegressor(**params,random_state=seed)
    elif family=='rf':estimator=RandomForestRegressor(**params,random_state=seed)
    elif family=='extra':estimator=ExtraTreesRegressor(**params,random_state=seed)
    elif family=='mlp':
        params['hidden_layer_sizes']=tuple(params['hidden_layer_sizes'])
        estimator=MLPRegressor(**params,random_state=seed)
    else:raise ValueError('Undeclared model family')
    if family in ('ridge','elastic','mlp'):
        estimator=Pipeline([('train_only_X_scaler',StandardScaler()),('estimator',estimator)])
    return WarningRecordedTargetRegressor(regressor=estimator,transformer=StandardScaler(),check_inverse=True)

def checkpoint_contract(contract,candidate,seed):
    return dict(contract,candidate=candidate,seed=seed,target_transform='train_only_StandardScaler_inverse',
        X_transform='train_only_StandardScaler' if candidate['family'] in ('ridge','elastic','mlp') else 'none')

def checkpoint_key(contract,candidate,seed,X,y):
    payload=dict(contract=checkpoint_contract(contract,candidate,seed),X_sha256=array_digest(X),y_sha256=array_digest(y),format_version=1)
    return hashlib.sha256(canonical(payload)).hexdigest()

def fit_checkpointed(store,contract,candidate,seed,X,y,counters,control=None,factory_override=None):
    bound=checkpoint_contract(contract,candidate,seed)
    factory=factory_override if factory_override is not None else lambda:build_model(candidate,seed)
    with warnings.catch_warnings(record=True) as events,threadpool_limits(limits=2):
        warnings.simplefilter('always')
        model=fit_or_restore(store,bound,factory,X,y,counters,control)
    if not hasattr(model,'fit_warning_records_'):
        raise ValueError('Checkpoint does not preserve original fit warning state')
    records=list(model.fit_warning_records_)+[dict(source='checkpoint',category=e.category.__name__,message=str(e.message)) for e in events]
    return model,records
