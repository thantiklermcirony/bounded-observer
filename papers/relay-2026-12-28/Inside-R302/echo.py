"""Exact tradeoff arithmetic and numerical 252-column realizations for R302."""
from fractions import Fraction as F
from math import comb, sqrt, acos, sin, cos
import numpy as np

D,S=252,1012
r=(252,210,210,120,120,45,45,10)
m=(64,64,64,32,32,0,0,0)
q=tuple(i-j for i,j in zip(r,m))
group=(1,2,2,3,3,4,4,4)
c=F(D,S)
f=tuple(F(j,i) for i,j in zip(r,m))
b=F(sum(m),S)
gap=64-256*c
G=sum(a*(t-b)**2 for a,t in zip(r,f))
Ks=[sum(mi*(1-fi) for mi,fi,gi in zip(m,f,group) if gi==g) for g in (1,2,3)]
K=sum(Ks)
scales=[G]+Ks
assert G==F(603392,79695) and K==F(57856,315)
assert G+K==256*(1-b)

def parameters(shares):
    assert sum(shares)==1 and min(shares)>=0
    z=[gap*t for t in shares]
    mean=[c+z[0]*(t-b)/G for t in f]
    diff=[z[g]/scales[g] if g<4 else F(0) for g in group]
    lo=[a+(1-t)*u for a,t,u in zip(mean,f,diff)]
    hi=[a-t*u for a,t,u in zip(mean,f,diff)]
    assert min(hi)>0 and max(lo)<1
    assert lo[0]+2*lo[1]+lo[3]==1
    assert sum(n*w for n,w in zip(q,hi))==188
    assert sum(n*w for n,w in zip(m,lo))==64
    assert sum(n*w for n,w in zip(r,mean))==D
    for mi,qi,x,y,u in zip(m,q,lo,hi,mean):
        assert mi*x+qi*y==(mi+qi)*u
    A=sum(v*v/k for v,k in zip(z,scales))
    assert sum(a*x*x+h*y*y for a,h,x,y in zip(m,q,lo,hi))/D==c+A/D
    return lo,hi,A/D

def arithmetic():
    p=[gap*gap/k/D for k in scales]
    print('Mean, silence, two singles, two medium sectors. Excess at vertices:')
    print(' '.join(map(str,p)))
    assert gap**2/(D*(G+K))==F(4,3012471)
    assert gap**2/(D*K)==F(10,7233017)
    assert gap**2/(D*(K-Ks[0]))==F(80,42822021)
    print('Unrestricted, fixed means, fixed means plus flat silence:',
          F(4,3012471),F(10,7233017),F(80,42822021))
    for j in range(4):
        lo,w,h=parameters([int(i==j) for i in range(4)])
        if j==0:
            assert [a*2357 for a in w]==[587,591,591,588,588,567,567,567]
            print('Mean-shift vertex units of 1/2357:',*(a*2357 for a in w))
        else:
            assert (1-w[0])>=3*max(w[1:])
            assert 20*(1-w[0])<61*min(w[1:])
    count=0
    for i in range(21):
        for j in range(21-i):
            for k in range(21-i-j):
                parameters([F(v,20) for v in (i,j,k,20-i-j-k)])
                count+=1
    print(count,'simplex points checked by rational arithmetic.')
    for size in range(1,95):
        for delta in range(-3*size,4*size+1):
            if delta>0: assert F(size**2,4)-4*size+100*delta>0
            if 20*delta<size: assert F(size**2,4)-88*delta>0
    print('All small-cut integer margins and both extremal echoes verified.')

def high_rows(w,nsteps=1300):
    """Projection sum minimization for display, independent of the proof."""
    weights=list(map(float,w))
    rng=np.random.default_rng(1)
    n=[42,42,88,88,45,45,10]
    def ortho(x):
        return x@np.linalg.inv(np.linalg.cholesky(x.T@x).T)
    coeff=[a*4*sign for sign,a in zip((-1,-1,1,1,1,1,1),weights[1:])]
    scale=4*(1-weights[0]-weights[1]-weights[2])
    I=np.eye(188)
    X=[np.linalg.qr(rng.standard_normal((188,d)),mode='reduced')[0] for d in n]
    Y=[x.copy() for x in X]
    for j in range(nsteps):
        F0=sum(k*(x@x.T) for x,k in zip(X,coeff))-scale*I
        P=[ortho(x-.18*k*(F0@x)) for x,k in zip(X,coeff)]
        X=[ortho(u+(j/(j+4))*(u-v)) for u,v in zip(P,Y)]
        Y=P
    return [I]+[(np.linalg.qr(x,mode='complete')[0][:,42:] if j<2 else x).T
                for j,x in enumerate(X)]

def demo(shares):
    lo,hi,ex=parameters(shares)
    rows=high_rows(hi,4000 if shares[0]==1 else 1300)
    vv=[]
    for i,W in enumerate(rows):
        B=np.eye(64) if i<3 else np.eye(64)[:32] if i==3 else (
            np.eye(64)[32:] if i==4 else np.empty((0,64)))
        T=np.zeros((r[i],252))
        T[:m[i],:64]=sqrt(lo[i])*B
        T[m[i]:,64:]=sqrt(hi[i])*W
        vv.append(T)
    V=np.vstack(vv)
    err=np.linalg.norm(V.T@V-np.eye(252))
    assert err<5.e-5,err
    V=V@np.linalg.inv(np.linalg.cholesky(V.T@V).T)
    assert np.linalg.norm(V.T@V-np.eye(252))<1.e-10
    cells=np.split(V,np.cumsum(r)[:-1])
    ret=sum(np.linalg.norm(v@v.T)**2 for v in cells)/252
    assert abs(ret-float(c+ex))<1e-10
    for i,v in enumerate(cells):
        assert np.linalg.norm(v@v.T-np.diag([float(lo[i])]*m[i]+[float(hi[i])]*q[i]))<5e-5
    print("Reverse return %.8f. Target eigenvalue block errors below 5e-5."%ret)
    return V

def clock(M,x):
    t=np.arange(M)
    theta=acos(2*float(c)-1)
    G=np.exp(1j*np.outer(t,[theta,-theta]))/sqrt(M)
    H=np.exp(1j*t*acos(2*x-1))/sqrt(M)
    proj=G@np.linalg.solve(G.conj().T@G,G.conj().T@H)
    return float(np.linalg.norm(H-proj)**2)

def trials():
    M=2048
    floor=1-(F(1012,M)**2+F(2,M)**2)/(1-F(2,M))
    assert floor>F(3,4)
    assert clock(M,float(c))<1e-20
    for a in np.linspace(.25,1.,31):
        assert clock(M,a)>=floor
    print("Clock lower bound %.9f. Flag at 1/4 %.9f."%(floor,clock(M,.25)))
    for i,shares in enumerate([[F(x,G+K) for x in scales],[0,1,0,0],[0]+[x/K for x in Ks]]):
        lo,hi,_=parameters(shares)
        flag=sum(a*float(x)*clock(M,float(x))+h*float(y)*clock(M,float(y))
                 for a,h,x,y in zip(m,q,lo,hi))/D
        assert flag>1/42
        print('Ideal flag %.8f'%flag)
    assert F(64,253)-c>F(1,1012) and c-F(2945,11891)>F(1,1012)
    assert (1-c*F(3,4))**34<F(1,1000)
    print('34 runs with optimal silence miss cap %.9f'%float((1-c*F(3,4))**34))
    def low(p):return sum(comb(500,k)*p**k*(1-p)**(500-k) for k in range(3))
    false=1-low(F(1,10000))
    miss=low(F(1,42)-F(1,10000))
    assert F(41,42)**287<F(1,1000)
    assert false<F(2,100000) and miss<F(535,1000000)
    print('287 runs miss cap %.9f'%float(F(41,42)**287))
    print('500 independent trials. False flag bound %.9f. Miss bound %.9f.'%(false,miss))

if __name__=='__main__':
    arithmetic()
    trials()
    for plan in [[x/(G+K) for x in scales],[0]+[x/K for x in Ks],[1,0,0,0]]:
        demo(plan)
