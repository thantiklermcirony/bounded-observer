from pathlib import Path
import math as m, numpy as np,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Locality'))
from rates import table
from scipy.optimize import minimize_scalar
from scipy.special import logsumexp
def tau(n,A):
 x,b,p,z,L=table(n,A)
 w=b[:,None]+b[None,:]+(n*A)*np.outer(x,x)
 w=np.exp(w-logsumexp(w))
 t=np.cumsum(np.cumsum(w,0),1)
 return 2*(np.sum(w[1:,1:]*t[:-1,:-1])-np.sum(w[1:,:-1]*(t[:-1,-1:]-t[:-1,:-1])))

from peak import finite
from scipy.integrate import quad
from scipy.optimize import brentq
menu=[1.,1.03510124,1.043122863,1.05,1.1025]
def J(d):
    if d==1:return m.log(2.)
    return .5*((1+d)*m.log1p(d)+(1-d)*m.log1p(-d))
def perfect(bits,c):
    return .5+.5*brentq(lambda d:J(d)-bits*m.log(2)/c,0,1)
def scores(n):
    return [(a,finite(n)(a)[0],(1+tau(n,a))/2,perfect(finite(n)(a)[0],m.ceil(m.log2(n+1)))) for a in menu]
def Astat(p,W,H):
    R=p/(W*(1-p))
    k=np.arange(H+1)
    Z=R[:,None]**k
    weights=Z.sum(1)
    v=(1-p)*W/(1+W)/2
    out=weights*2*len(p)/(len(p)-1)
    exitH=(Z[:,:-1]@(H-k[:-1]))/v+out
    return weights/weights.sum(),R,Z/Z.sum(),exitH,out
def station(p,W,H):
    n=len(p)
    weights,R,stat,full,empty=Astat(p,W,H)
    idx=np.arange(n*(H+1)).reshape(n,H+1)
    P=np.zeros((idx.size,idx.size))
    for i,row in enumerate(idx):
        P[row[0],idx[:,0]]=1/(2*n)
        P[row[:-1],row[1:]]=p[i]/(1+W)/2
        P[row[1:],row[:-1]]=(1-p[i])*W/(1+W)/2
    P+=np.diag(1-P.sum(1))
    assert np.min(P)>=0 and np.max(abs(stat.ravel()@P-stat.ravel()))<1e-13
    assert np.max(abs(stat.ravel()[:,None]*P-stat.ravel()[None,:]*P.T))<1e-13
    if H<=16:
        for i,row in enumerate(idx):
            sol=np.linalg.solve(np.eye(len(row))-P[np.ix_(row,row)],np.ones(len(row)))
            assert abs(sol[0]/empty[i]-1)<1e-9 and abs(sol[-1]/full[i]-1)<1e-9
    print('H',H,'stationary %',*(f'{100*t:.6f}' for t in weights))
    print('mean rounds from empty until switch',*(f'{t:.5g}' for t in empty))
    if H==64:
        initial=np.zeros(idx.size);initial[idx[:,0]]=1/n
        for nsteps in (100,10000,1000000,100000000):
            now=initial@np.linalg.matrix_power(P,nsteps)
            assert abs(sum(now)-1)<1e-7
            print('after',nsteps,'rounds %',*(f'{100*t:.4f}' for t in now.reshape(idx.shape).sum(1)))
def limit(lam):
    f=lambda u:m.exp(lam*u*u-u**4/6)
    Z=2*quad(f,0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
    return Z,2*quad(lambda u:u*u*f(u),0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]/Z

if __name__=='__main__':
    r=m.sqrt(2)
    lam=brentq(lambda x:r*limit(r*x)[1]-2*limit(x)[1],.6,.9)
    print('quartic shift %.11f, scaled comparison loss %.11f'%(lam,4/m.sqrt(m.pi)*2**(-.25)*limit(r*lam)[0]/limit(lam)[0]**2))
    for n in (20,50,100,200,450,900):
        a=minimize_scalar(lambda A:-tau(n,A),bounds=(.7,2.5),method='bounded',options={'xatol':1e-8})
        grid=np.unique(np.r_[np.arange(0.,3.01,.1),np.linspace(1.,1.12,25)])
        assert all(tau(n,x)<=-a.fun+1e-10 for x in grid)
        print('n %d, candidate A %.7f, shift %.6f, tau %.8f, scaled loss %.6f'%(n,a.x,(a.x-1)*np.sqrt(n),-a.fun, (1+a.fun)*n**.25))
    rows=scores(450)
    print('A bits P2 Plong Pmicro(450 bits) logit2 logitLong')
    for a,I,p,q in rows:
        print('%.9f %.9f %.9f %.9f %.9f %.9f %.9f'%(a,I,p,q,perfect(I,450),m.log(p/(1-p)),m.log(q/(1-q))))
    for i,W in [(2,15),(3,3)]:
        print('column',i,'load factor',W)
        p=np.array([row[i] for row in rows])
        for H in (16,64,256):station(p,W,H)
