"""Real Gram program for two clock readings. No asymptotic formula in the objective."""
import warnings
from math import sqrt,comb,pi,cos
import numpy as np
import cvxpy as cp

def solve(N,M,lam):
    i=np.arange(N+1)
    p=np.array([comb(N,j) for j in i],float)/2**N
    sig=(-1.)**i
    E=range(-N,M+N+1)
    size=1+2*(N+1)
    R=cp.Variable(M+1,nonneg=True)
    G={}
    constraints=[cp.sum(R)==1]
    for e in E:
        cols=[]
        if 0<=e<=M:
            col=np.eye(size)[0]
            for j in i:
                if M==0 or e+j in (0,N+M):
                    col[1+j]=sqrt(p[j])
            cols.append(col)
        for j in i:
            if 0<e+j<M+N and M>0:
                cols.extend([np.eye(size)[1+j],np.eye(size)[N+2+j]])
        if not cols:
            G[e]=cp.Constant(np.zeros((size,size)))
            continue
        B=np.stack(cols,axis=1)
        H=cp.Variable((len(cols),len(cols)),symmetric=True)
        constraints.append(H>>0)
        G[e]=B@H@B.T
        if 0<=e<=M:constraints.append(H[0,0]==R[e])
    for t in range(1,M+N if M else 1):
        source=[j for j in i if 0<=t-j<=M]
        mass=sum(p[j]*R[t-j] for j in source)
        cross=sum(p[j]*sig[j]*R[t-j] for j in source)
        constraints.append(sum(G[t-j][1+j,1+j]+G[t-j][N+2+j,N+2+j] for j in i)==mass)
        constraints.append(sum(sqrt(p[j])*sig[j]*G[t-j][0,1+j] for j in source)==cross)
    z=np.r_[0.,lam*np.sqrt(p),sqrt(1-lam**2)*np.sqrt(p)]
    obj=sum(cp.sum(cp.multiply(np.outer(z,z),G[e])) for e in E)
    task=cp.Problem(cp.Maximize(obj),constraints)
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='Solution may be inaccurate')
        val=task.solve(solver='CLARABEL',tol_gap_abs=2e-10,tol_gap_rel=2e-10,tol_feas=2e-10,max_iter=250)
    assert task.status in ('optimal','optimal_inaccurate')
    assert max(np.max(c.violation()) for c in constraints)<1e-6
    return 1-val,R.value

def moments(N,M,lam):
    low=(1-lam)**2/sum(comb(N,j)*comb(M,j)**2 for j in range(min(N,M)+1))
    p=np.array([comb(N,j) for j in range(N+1)],float)/2**N
    r=np.array([comb(M,j) for j in range(M+1)],float)/2**M
    W=np.convolve(p,r)
    Z=np.convolve(p*(-1.)**np.arange(N+1),r)
    c=np.clip((Z/W)**2,0.,1.)
    high=1-(W@(lam*c+np.sqrt((1-c)*(1-lam**2*c))))**2
    return low,high

def main():
    for lam in [0.,.5,cos(pi/12)]:
        print('label overlap %.8f'%lam)
        print(' N M    floor         SDP error     construction')
        for N,M in [(1,0),(1,1),(1,2),(1,4),(2,1),(2,2),(2,3),(3,2),(4,1)]:
            lo,hi=moments(N,M,lam)
            e,r=solve(N,M,lam)
            assert lo-2e-6<=e<=hi+2e-6
            assert np.max(np.abs(r-r[::-1]))<5e-4
            if M==0:assert abs(e-(1-lam**2))<2e-6
            if lam==0 and N==1 and M==2:assert abs(e-(8*sqrt(2)-11))<2e-6
            print('%2d %1d    %.6f      %.6f      %.6f'%(N,M,lo,e,hi))
    print('27 finite accuracy checks passed. Values rounded to six places.')
if __name__=='__main__':main()
