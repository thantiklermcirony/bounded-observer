"""Regenerate optional witnesses. This search does not certify its guesses.
python -B search.py PATH_TO_R341 NEW_OUTPUT_DIRECTORY
"""
from pathlib import Path
import sys
from math import comb
import csv
import os
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1")
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from cert import NAMES
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import eigh
from phase import load

def factor(x,n,half=False):
    G=np.cos((x[:,None]-x[None,:])/(4 if half else 2))**n
    s,X=eigh(G,driver='evd')
    keep=s>max(1.e-10,s.max()*1e-13)
    B=np.sqrt(s[keep])[:,None]*X[:,keep].T
    return G,B

def fit(name,n,limit=2.999,reg=.001,mi=1850,frac=.5,half=False):
    x,y,e=load(name)
    G,B=factor(x,n,half)
    w=np.zeros(len(y)*2)
    def opt(w,end=False):
        v=w[:len(y)]-w[len(y):]
        A=(B*v)@B.T
        z,O=eigh(A,driver='evd')
        t=np.clip(z+frac,0,1)
        q=np.sum((O.T@B)**2*t[:,None],axis=0)
        val=np.dot(t,z)-np.dot(t-frac,t-frac)/2-y@v+np.tile(limit*e,2)@w
        dual=(y@v-z.clip(min=0).sum())/(e@abs(v)+1.e-22)
        if end:return max(abs(q-y)/e),dual,w,v,A,(O*t)@O.T,q
        grad=np.r_[q-y,y-q]+np.tile(limit*e,2)
        return val+reg/2*(w@w),grad+reg*w
    # Minimize a smooth spectral dual with nonnegative split weights.
    for a in (reg,reg*.01,reg*.0001,reg*.000001,reg*1.e-8,reg*1.e-10):
        reg=a
        f=minimize(opt,w,jac=True,bounds=[(0,None)]*len(w),method='L-BFGS-B',options={'maxiter':mi,'gtol':1.e-11,'ftol':1.e-15,'maxcor':40})
        upper,lower,w,v,A,E,q=opt(f.x,True)
        print(name,n,len(E),a,f.nit,'%.8f %.8f %.2f'%(upper,lower,max(abs(w))),flush=True)
        if upper<3 or lower>3:break
    return upper,lower,v,B,E,G,q


def balanced(total=4138,limit=2.99925,reg=.001,mi=6000,frac=.5):
    x,y,e=load("Bao60")
    G=np.cos((x[:,None]-x[None,:])/4)**total
    L=np.sin((x[:,None]-x[None,:])/4)**total
    factors=[]
    for parity in (1,-1):
        lam,O=eigh((G+parity*L)/2,driver='evd')
        assert min(lam)>0
        factors.append((O*np.sqrt(lam))@O.T)
    w=np.zeros(len(y)*2)
    def opt(w,end=False):
        v=w[:len(y)]-w[len(y):]
        val=-y@v+np.tile(limit*e,2)@w
        q=np.zeros(len(y))
        E=[]
        for B in factors:
            z,O=eigh((B*v)@B.T,driver='evd')
            t=np.clip(z+frac,0,1)
            q+=np.sum((O.T@B)**2*t[:,None],axis=0)
            val+=np.dot(t,z)-np.dot(t-frac,t-frac)/2
            E.append((O*t)@O.T)
        if end:return max(abs(q-y)/e),w,E,q
        grad=np.r_[q-y,y-q]+np.tile(limit*e,2)
        return val+reg/2*(w@w),grad+reg*w
    for a in (reg,reg*.01,reg*.0001,reg*.000001,reg*1.e-8,reg*1.e-10):
        reg=a
        f=minimize(opt,w,jac=True,bounds=[(0,None)]*len(w),method='L-BFGS-B',options={'maxiter':mi,'gtol':1.e-11,'ftol':1.e-15,'maxcor':40})
        upper,w,E,q=opt(f.x,True)
        print("balanced",a,f.nit,upper,max(abs(w)),flush=True)
        if upper<limit+.0003:break
    return upper,w,E,q

def sym(M):
    return (M.T+M)/2

def save(path,M):
    with path.open('x',newline='',encoding='utf8') as stream:
        w=csv.writer(stream,lineterminator='\n')
        for i,row in enumerate(M):
            w.writerow([format(x,'.17f') for x in row[:i+1]])

def export(path):
    path.mkdir(exist_ok=False)
    for name,n in zip(NAMES[:-1],[1,1,1,2,2,3,1]):
        x,y,e=load(name)
        u,_,_,B,E,_,_=fit(name,n,limit=2.998,mi=600)
        assert u<3
        V=np.array([np.cos(x/2)**(n-i)*np.sin(x/2)**i for i in range(n+1)])
        T=B@np.linalg.pinv(V)
        D=np.diag([comb(n,j) for j in range(n+1)])
        save(path/(name+'.csv'),(1-1.e-7)*sym(T.T@E@T)+5.e-8*D)
    _,l,v,B,_,_,_=fit('Bao60',1034)
    assert l>3
    v=v/max(abs(v))
    values,T=eigh((B*v)@B.T,driver='evd')
    K=np.linalg.solve(B,T*np.sqrt(np.maximum(values,0)))
    save(path/'dual.csv',sym(K@K.T)+1.e-9*np.eye(len(v)))
    save(path/'weights.csv',v[:,None])
    u,_,_,B,E,G,_=fit('Bao60',1035)
    assert u<3
    save(path/'yes.csv',(1-1.e-7)*sym(B.T@E@B)+5.e-8*G)

    _,lower,v,B,_,_,_=fit('Bao60',4137,limit=2.9998,mi=2200,half=True)
    assert lower>3
    v=v/max(abs(v))
    z,M=eigh((B*v)@B.T,driver='evd')
    K=np.linalg.solve(B,M*np.sqrt(np.maximum(z,0)))
    save(path/'relative-dual.csv',sym(K@K.T)+1.e-10*np.eye(len(v)))
    save(path/'relative-weights.csv',v[:,None])
    u,_,E,_=balanced()
    assert u<3
    for M,name in zip(E,['even','odd']):
        save(path/(name+'.csv'),(1-1.e-8)*sym(M)+5.e-9*np.eye(122))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    export(Path(sys.argv[2]))
