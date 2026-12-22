"""Direct integration at the forest epoch from the fixed Chapter 36 laws."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'Flow'))
from weyl import (A,C,B,C0,R,W,RD,AS,NS,opacity,seed,prepare,matrix,check,late,X,
                  rhs,Y,solve_ivp)
from transport import chi
from math import log,sqrt
from concurrent.futures import ProcessPoolExecutor
import numpy as np
Z=2.34
hh=2997.92458*sqrt(A+C+R)/RD
coeff=[np.array(l.split()[1:],float).reshape(3,-1) for l in
       (root.parent/'Flow/longer.txt').read_text().splitlines()]
def modes(b):
    def initial(c):
        d=chi*np.arange(1,c.shape[1]+1)/c.shape[1]
        return (c@(np.cos(b*d)-1)+[1,0,0])@np.eye(7)[[0,4,5]]
    return [initial(c) for c in coeff]

def solve(args,base=False):
    b,n,step,tol,z=args
    d,e=matrix(b,W,n)
    finish=-log(1+z)
    mesh=np.r_[X[X<finish],finish]
    h=sqrt(A/(1+z)**2+C*(1+z)+R*(1+z)**2)
    def model(t0,st):
        calls=0
        def budget(*a):
            nonlocal calls
            calls+=1
            if calls>180000:raise RuntimeError((b,t0,calls))
            return rhs(*a)
        sol=solve_ivp(budget,(-log(t0),mesh[0]),st,method='LSODA',
                      args=(b,W,d,e,opacity,True),rtol=tol,atol=1.e-3*tol,t_eval=[mesh[0]])
        assert sol.success
        _,end=late(mesh,b,sol.y[:,-1].copy(),n,d,e,opacity,W,step)
        res=check(1+z,b,n,end)
        return [res[1],res[3],end[3]+3*h*end[4]/b,res[4]]
    if base:return np.array([model(Y,prepare(b,n,m)) for m in np.eye(7)[[0,4,5]]])
    return np.array([model(1.e6,seed(1.e6,b,n))]+[model(Y,prepare(b,n,m)) for m in modes(b)])

def mesh():
    return np.r_[np.arange(1,41)*.05,np.arange(11,501)*.2]

def basis(args):return solve(args,True)

def collect(b,n=24,step=.45,tol=1.e-7,z=Z,workers=4,worker=solve):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        a=np.stack(list(pool.map(worker,[(j,n,step,tol,z) for j in b])))
    assert np.all(np.isfinite(a))
    return np.column_stack([b,a.reshape(len(b),-1)])

def main():
    a=collect(mesh())
    print('# b, then total density, baryon convergence, baryon density, constraint for each of Early Cos4 Cos6')
    np.savetxt(sys.stdout,a,fmt='%.10e')
if __name__=='__main__':main()
