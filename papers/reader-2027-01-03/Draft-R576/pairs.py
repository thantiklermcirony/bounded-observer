"""A fixed Bell detector for the blinded relational benchmark. Integer and fraction checks."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import runpy,io,contextlib
from math import log,sqrt,ceil
import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    core=runpy.run_path(str(Path(__file__).with_name('observe.py')))
B=core['bell']
U=np.kron(B,B)
assert np.array_equal(U.T@U,4*np.eye(16))
cost={};Btot=0
for z in product((-1,1),repeat=4):
    D,_=core['raw'](z)
    W=np.diag(U.T@D@U).reshape(4,4)
    assert np.all(W%4==0)
    W=W//4
    assert np.all(W.sum(axis=0)==0) and np.all(W.sum(axis=1)==0)
    name='equal' if abs(sum(z))==4 else ('three-one' if sum(z) else
                     ('like' if z[0]==z[1] else 'crossed'))
    if name not in cost:
        print(name,'score lookup',W.tolist())
    y=int(abs(W).sum())
    assert y==dict(equal=288,like=96,crossed=96,**{'three-one':0})[name]
    cost[name]=cost.get(name,0)+1
    Btot+=y
    # Completely random replacement of either Bell label kills the signal on that label.
    for v in [0,5,9,10]:
        noise=4*v*np.eye(4,dtype=int)+(10-v)*np.ones((4,4),dtype=int)
        assert np.array_equal(noise@W@noise.T,(4*v)**2*W)
assert F(Btot,16*96)==F(3,4)
print(cost,'fixed Bell fraction',F(Btot,16*96))
for a in (F(2,5),F(1,2)):
    local=F(1,2)+9*a**4/64
    bell=F(1,2)+3*a**4/16
    best=F(1,2)+a**4/4
    print('a',a,'separable',local,'Bell',bell,'full',best)
    # One-sided equal error guard using the midpoint threshold.
    N=ceil(2*log(20)/float(bell-local)**2)
    print('independent batches sufficient for each 5% error guarantee, ideal',N)
print('At equal preparation visibility, Bell label retention must exceed %.9f'%sqrt(.75))
