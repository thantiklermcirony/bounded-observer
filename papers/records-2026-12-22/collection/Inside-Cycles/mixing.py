"""Exact conservative thermalization bounds and a separate finite channel calculation.
Python 3 with NumPy. No quantum simulation package or random sampling.
"""
from fractions import Fraction as F
from itertools import permutations
from math import log, sqrt, pi
import numpy as np


def exact():
    # n=2, s=2 log 3. 1/M over operator x nonnegative frequency,
    # then a 1/2 hold. sin(theta)^2=1 at theta=pi/2.
    print("n=2 s=2*ln(3), target absolute pointer error 0.02")
    print("N contacts slots spectral_lower rho_min attempts Gibbs_m")
    for N in [2,4]:
        D,d,W = {2:(2,1,0), 4:(14,5,4)}[N]
        ch1,sh1 = F(41,9),F(40,9)
        ch2,sh2 = F(5,3),F(4,3)
        Z=2*(2*d*ch2+(D-2*d)*ch1)
        beta=F(1,3 if N==2 else 9)/Z
        m=2*(W*sh1-2*d*sh2)/Z
        assert m=={2:-F(4,5),4:F(20,157)}[N]
        # lambda_path=2-sqrt(2) for 4, 2-sqrt(2+sqrt(2)) for 8.
        L={2:F(58,100),4:F(15,100)}[N]
        if N==2:
            assert (2-L)**2>2
        else:
            assert (2-L)**2>2 and ((2-L)**2-2)**2>2
        M=(2*N+1)*5
        gamma=L/(4*M*(9 if N==2 else 81))
        # exp(x) >= 1+x. Use a binomial lower bound for exp(k gamma).
        k={2:9000,4:710000}[N]
        assert (1+k*gamma/256)**512*beta>50**2
        print(N,2*N+1,M,str(gamma),str(beta),k,m)
        # A common frequency menu across n=2,3,4 needs 9 slots per contact.
        universal={F(x,r) for r in (2,3,4) for x in (0,2,r-1,r+1,2*r)}
        assert len(universal)==9
        gp=gamma*F(5,9)
        kp=k*9//5
        assert (1+kp*gp/256)**512*beta>50**2
        print(N,2*N+1,(2*N+1)*9,str(gp),str(beta),kp,m)


def matter(n,N):
    # Normalized matching vectors, quotienting redundant matchings by their Gram matrix.
    words=list(permutations(range(N)))
    index={w:i for i,w in enumerate(words)}
    def inner(p,q):
        r=[p.index(q[i]) for i in range(N)]
        seen=set()
        count=0
        for i in range(N):
            if i not in seen:
                count+=1
                while i not in seen:
                    seen.add(i)
                    i=r[i]
        return n**(count-N)
    W=np.array([[inner(p,q) for q in words] for p in words])
    w,Q=np.linalg.eigh(W)
    keep=w>1.e-9
    assert np.min(w)>-1.e-10
    frame=(Q[:,keep]*np.sqrt(w[keep])).T
    right=Q[:,keep]/np.sqrt(w[keep])
    I=np.eye(len(frame))
    def send(action):
        T=np.zeros_like(W,dtype=float)
        for i,w in enumerate(words):
            z,c=action(list(w))
            T[index[tuple(z)],i]=c
        a=frame@T@right
        assert np.linalg.norm(a@frame-frame@T)<1.e-10
        assert np.linalg.norm(a-a.T)<1.e-10
        return (a+a.T)/2
    def swap(w,j,left):
        a,b=(j,j+1) if left else (w.index(j),w.index(j+1))
        w[a],w[b]=w[b],w[a]
        return w,1.
    def project(w,i):
        a=w.index(0)
        w[a],w[i]=w[i],w[a]
        return w,(1. if a==i else 1./n)
    rails=[send(lambda w:swap(w,j,left)) for left in (True,False) for j in range(N-1)]
    A=send(lambda w:project(w,0))
    B=send(lambda w:project(w,1))
    return rails,2*A-I,2*B-I,A+B-I


def settings(n,N,s):
    rails,A,B,K=matter(n,N)
    # Rotate pointer X into Z.
    Z=np.diag([1.,-1.])
    X=np.array([[0.,1.],[1.,0.]])
    vals,R=np.linalg.eigh(np.kron(K,Z))
    E=np.rint(vals*n).astype(int)
    assert max(abs(E/n-vals))<1.e-10
    I=np.eye(len(K))
    def rot(matrix):
        return R.T@matrix@R
    rho=np.exp(-s*E/n)
    rho/=rho.sum()
    obs=rot(np.kron(rails[0],Z))
    m=np.diag(obs)@rho
    code=(I-K@K)/(1-1/n**2)
    assert np.linalg.norm(code@code-code)<1e-10
    tail=1-np.diag(rot(np.kron(code,np.eye(2))))@rho
    ops=[rot(np.kron(v,np.eye(2))) for v in rails+[A,B]]
    ptr=[rot(np.kron(I,p)) for p in [X,Z]]
    if abs(tail)<1.e-12:
        tail=0.
    return E,rho,m,tail,ops,ptr


def kraus(v,E,n,s,gaps):
    # Heisenberg collision Phi(O) = sum L^T O L, grouped by equal gaps.
    diff=E[None,:]-E[:,None]
    jumps=[]
    for k in gaps:
        a=np.where(diff==k,v,0.)
        if np.linalg.norm(a)<1.e-12:
            continue  # identity collision, denominator still includes this slot
        u,t,r=np.linalg.svd(a)
        assert max(t)<1+1.e-10
        c=np.cos(t*pi/2)
        g=(u*np.sin(t*pi/2))@r
        p=1/(1+np.exp(-s*k/n))
        jumps.append([sqrt(p)*(r.T*c)@r,sqrt(p)*g,
                      sqrt(1-p)*(u*c)@u.T,sqrt(1-p)*g.T])
    return jumps


def channel(n,N,s,mode):
    E,rho,m,tail,ops,ptr=settings(n,N,s)
    v={'bridge':ops[:-1], 'rails':ops[:-2], 'active':ops[-2:]}[mode]+ptr
    gaps=sorted({0,2,n-1,n+1,2*n})
    M=len(v)*len(gaps)
    ks=sum([kraus(r,E,n,s,gaps) for r in v],[])
    freq=E[:,None]-E[None,:]
    spectrum=[]
    for d in np.unique(freq):
        if d<0: continue
        i,j=np.where(freq==d)
        a=np.eye(len(i))*len(ks)
        for channels in ks:
            for K in channels:
                a-=K[np.ix_(i,i)].T*K[np.ix_(j,j)].T
        a/=2*M
        a*=np.sqrt(rho[j,None]/rho[None,j])
        assert np.max(abs(a-a.T))<1.e-11
        if d==0:
            assert np.linalg.norm(a@((i==j)*np.sqrt(rho[j])))<1.e-11
        eig=np.linalg.eigvalsh((a+a.T)/2)
        spectrum.extend(list(eig)*(2 if d>0 else 1))
    assert len(spectrum)==len(E)**2
    ev=np.sort(spectrum)
    assert ev[0]>-1.e-11 and ev[-1]<1+1.e-11
    kernel=sum(abs(ev)<1.e-10)
    D=len(E)//2
    d=np.count_nonzero(abs(E)==1)//4
    predicted={'bridge':1,'rails':2 if N==2 else 1,'active':d*d+(D-2*d)**2}
    assert kernel == predicted[mode]
    if n==2:
        assert abs(m-(-.8 if N==2 else 20/157))<1.e-12
        if mode=='bridge':
            assert ev[1]>=(29/45000 if N==2 else 1/97200)
    if kernel==1:
        gap=ev[1]
        runs=int(np.ceil(log(50/sqrt(min(rho)))/gap))
        vals=f'{gap:.8f} {runs}'
    else:
        vals='no-global-limit'
    print(n,N,len(E)//2,mode,M,kernel,f'{tail:.7f}',f'{m:+.7f}',vals)


if __name__=='__main__':
    exact()
    print('Numerical, s=2*ln(3), same theta and hold, gaps adapted to n.')
    print('n N D_N mode slots fixed_dim Gibbs_outside Gibbs_m gap attempts_sufficient')
    for n in [2,3,4]:
        for N in [2,4]:
            for mode in ['active','rails','bridge']:
                channel(n,N,2*log(3),mode)
    print('PASS matching quotient, detailed balance, fixed dimensions and analytic bounds.')

