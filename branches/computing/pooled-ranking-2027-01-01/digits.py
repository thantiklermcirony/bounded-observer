"""Prepare held-out digit margins locally. Choose any scratch .npz path."""
import os
import sys
for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
import sklearn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

if __name__=='__main__':
    print(sklearn.__version__,np.__version__)
    data=load_digits()
    train,test,u,y=train_test_split(data.data/16., (data.target==8).astype(int),
                                    test_size=.35,random_state=47)
    preds=[]
    for cols,alpha in ((64,1.),(32,1.),(64,10.)):
        model=LogisticRegression(max_iter=300,alpha=alpha).fit(train[:,:cols],u)
        preds.append(model.decision_function(test[:,:cols]).astype('f4'))
    print('Rows',len(y),'positives',y.sum(),'unique scores',*[len(np.unique(s)) for s in preds])
    with open(sys.argv[1],'xb') as f:
        np.savez(f,y=y,a=preds[0],b=preds[1],c=preds[2])
