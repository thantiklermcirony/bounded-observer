"""R291. The rounded table and the arithmetic of the whole clock."""
import numpy as np
from integer import links
from ledger import bill

def samples():
    h=np.diag(np.array(links)/10000,1)
    e,v=np.linalg.eigh(h+h.T)
    t=np.arange(401)*.4
    p=abs(np.exp(-1j*t[:,None]*e)@(v[0]*v[-1]))**2
    assert .9997174452<p[288]<.9997174453
    q=np.sin(t/96)**192
    rows=np.round(np.column_stack([t,p,q]),13).tolist()
    clocks=[]
    for n in range(4,17):
        for r in range(1,n//2+1):
            d,b=bill(n,r)
            if n%2==0 and 2*r<n:b=max(float(b),1+2/n)
            clocks.append([n,r,d,n*d,float(b)])
    from block import error
    from fractions import Fraction as F
    costs=[]
    for j in range(81):
        h=F(j,20)
        ceiling=min([F(1)]+[1-(1-error(12,m,h)**2)/m for m in range(1,7)])
        floor=max(F(0),1-error(12,6,h)**2)
        costs.append([j/10,float(ceiling),float(floor)])
    return dict(rows=rows,clocks=clocks,costs=costs)
