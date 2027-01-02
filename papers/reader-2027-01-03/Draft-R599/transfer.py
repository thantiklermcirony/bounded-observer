"""Carrier enclosures by time-local Taylor matrices and a balanced product.
Uses binary64 center/radius products with explicit allowances. See Transfer.md.
"""
from pathlib import Path
import sys,os
for v in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[v]='1'
import numpy as np
from math import comb,isfinite
here=Path(__file__).resolve().parent
root=here.parent if (here.parent/'Draft-R597').is_dir() else here.parents[1]/'outputs'
sys.path[:0]=[str(root/'Draft-R597'),str(root/'Draft-R595')]
from adjoint import I,U,Q,CASES,equations,C,initial,AVG,CUT,start
from fluid import bounds,val,check
from spectrum import HIGH
unit=Q(1,128)
# Sparse exact polynomials in 24 background fields, f (#24), 25 perturbation coordinates.
class Poly(dict):
    def __neg__(s):return Poly({k:-x for k,x in s.items()})
    def __add__(s,t):
        if isinstance(t,C):return t+s
        if not isinstance(t,Poly):t=Poly({():Q(t)})
        w=Poly(s)
        for k,x in t.items():w[k]=w.get(k,0)+x
        return w
    __radd__=__add__
    def __sub__(s,t):return s+(-t)
    def __rsub__(s,t):return -s+t
    def __mul__(s,t):
        if isinstance(t,C):return t*s
        if not isinstance(t,Poly):return Poly({k:x*t for k,x in s.items()})
        r=Poly()
        for u,x in s.items():
            for v,y in t.items():
                k=tuple(sorted(u+v))
                r[k]=r.get(k,0)+x*y
        return r
    __rmul__=__mul__
def symbolic(beta):
    z=[Poly({(i,):Q(1)}) for i in range(50)]
    A,s=equations(z[:24],z[24],z[25:],beta)
    out={}
    for i,row in enumerate(A+[s]):
        if row==0:continue
        for m,v in row.items():
            if not v:continue
            assert m[-1]>=25 and (len(m)==1 or m[-2]<25)
            j=m[-1]-25;p=m.count(24)
            assert p<=2
            out[i,j,p,m[:len(m)-1-p]]=v
    return out
def reciprocal(x):
    r=[x[0].inv()]
    for j in range(1,len(x)):
        r.append(-r[0]*sum(x[i]*r[j-i] for i in range(1,j+1)))
    return r
def extend(y):
    D=y[8];n=len(D)
    mu=[AVG*(3*sum(D[k]*D[i-k] for k in range(i+1))-4*CUT*D[i]) for i in range(n)]
    mu[0]=mu[0]+Q(999,1024)+AVG*CUT*CUT
    return y+[reciprocal(y[3]),reciprocal(y[4]),reciprocal(mu),reciprocal(D)]
def jet(y,beta,n):
    # Reference background, with derivative enclosures on the full slab.
    from fluid import taylor,rhs
    dt=I(unit)
    box=[x+I(-10*U,10*U)*dt for x in y]
    reach=[x+p*I(0,dt.b) for x,p in zip(y,rhs(box,beta,mean=AVG,cut=CUT))]
    assert all(r.within(z) for r,z in zip(reach,box))
    assert min(z.a for z in box[2:6]+box[8:10]+[box[14],box[18]])>0
    assert sum(box[:3]).a>0
    a=extend(taylor(y,beta,n-1,AVG,CUT))
    b=extend(taylor(box,beta,n,AVG,CUT))
    return a,b
def multiply(a,b):
    c=[]
    for i in range(len(a)):
        lo=hi=0
        for j in range(i+1):
            p=a[j];q=b[i-j]
            e,f,g,h=p.a*q.a,p.a*q.b,p.b*q.a,p.b*q.b
            lo+=min(e,f,g,h);hi+=max(e,f,g,h)
        c.append(I(lo//U,-((-hi)//U)))
    return c
def matrix_series(pols,y):
    one=I(1);zero=I(0)
    cache={():[one]+[zero]*(len(y[0])-1)}
    def prod(m):
        if m not in cache:
            if len(m)==1:cache[m]=y[m[0]]
            else:cache[m]=multiply(prod(m[:-1]),y[m[-1]])
        return cache[m]
    out={}
    for (i,j,p,key),v in pols.items():
        w=prod(key);k=(i,j,p)
        if v!=1:
            c=I(v);w=[x*c for x in w]
        if k in out:w=[a+b for a,b in zip(out[k],w)]
        out[k]=w
    return out
def coefficients(beta,n=13):
    # [0,1] time parameter for every complete and final partial slab.
    pols=symbolic(beta)
    y=list(map(I,start()+[0]));dt=I(unit);data=[]
    cut=[l for l in (root/'Draft-R595'/'fluid.txt').read_text().splitlines()
         if l.startswith('Fluid '+str(beta)+' ')]
    assert len(cut)==1
    import re
    T=I(*map(int,re.findall(r'\[(\d+),(\d+)\]',cut[0])[0]))
    for k in range(70):
        assert y[8].a>CUT*U
        check(y,beta,AVG,CUT)
        a,b=jet(y,beta,n)
        length=T-k*dt
        assert length.a>0
        last=length.b<=dt.a
        if not last:assert length.a>dt.b
        step=length if last else dt
        A=matrix_series(pols,a);B=matrix_series(pols,b)
        powers=[step]
        for _ in range(n):powers.append(powers[-1]*step)
        data.append({key:[c*v for c,v in zip(powers,row+[B[key][-1]])] for key,row in A.items()})
        y=[val(c+[r[-1]],step) for c,r in zip(a[:20],b[:20])]
        if last:
            assert y[8].a<=CUT*U<=y[8].b
            break
    else:raise ArithmeticError
    return data

def interval(f,data):
    # Coefficients of dZ/dtau for the state (fields, A, integral), scaled by powers of two.
    assert isinstance(f,int) and 0<=f<=500
    z=128 if f>=200 else 64 if f>=64 else 1
    w=np.array([z]*5+[1]*5+[z,z,1,1]*3+[z,1,1,1],dtype=float)
    n=len(next(iter(data[0].values())))-1
    mid=np.zeros((n+1,len(data),26,26))
    rad=np.zeros_like(mid)
    for j,g in enumerate(data):
        ag={}
        for (a,b,k),row in g.items():
            if k:row=[I(t.a*f**k,t.b*f**k) for t in row]
            if (a,b) in ag:row=[s+t for s,t in zip(ag[a,b],row)]
            ag[a,b]=row
        for (a,b),row in ag.items():
            mid[:,j,a,b]=[(t.a+t.b)/(2*U) for t in row]
            rad[:,j,a,b]=[(t.b-t.a)/(2*U) for t in row]
    fac=w[:,None]/w[None,:]
    mid*=fac;rad*=fac
    rad+=2.0**-50*(abs(mid)+rad)
    return w,mid,rad

inflate=1+2.**-36
tiny=1.e-240
# Return a power series on each substep, and absolute perturbation summed across orders.
def split(mid,rad,parts):
    assert parts in (1,2,4,8)
    d=len(mid)-1
    assert d<=16
    # Highest coefficient is a derivative remainder, variable in time.
    y=np.arange(parts)/parts
    s=np.zeros((d,len(mid[0]),parts,26,26))
    e=np.zeros_like(s[0])
    for j in range(len(mid)):
        e+=(rad[j]+(abs(mid[j]) if j==d else 2.**-45*abs(mid[j])))[:,None]/parts
        if j==d:break
        for k in range(j+1):
            f=comb(j,k)*y**(j-k)/parts**(k+1)
            s[k]+=mid[j][:,None]*f[None,:,None,None]
    return s.reshape((d,-1,26,26)),e.reshape((-1,26,26))*inflate+tiny

def steps(B,E,degree):
    # Approximate propagator polynomial. Certify from its equation defect.
    assert 12<=degree<=48
    P=[np.broadcast_to(np.eye(26),E.shape)]
    for k in range(degree):
        z=B[0]@P[k]
        for i in range(1,min(k+1,len(B))):z+=B[i]@P[k-i]
        P.append(z/(k+1))
    Y=np.sum(P,axis=0)
    A=np.sum(abs(B),axis=0)
    S=np.sum(np.abs(P),axis=0)
    R=(E+2.**-43*A)@S
    tail=np.zeros_like(S)
    for i in range(len(B)):
        tail+=abs(P[degree-i])
        R+=abs(B[i])@tail/(degree+1)
    R=(R*inflate+tiny)
    # Bound error by exp(entrywise ODE majorant) times integrated absolute defect.
    D=(A+E)*inflate+tiny
    assert np.max(D.sum(axis=-1))<12
    T=D/32
    # exp(D/32) <= (I-D/32)^-1; instead use a short positive Taylor series with a tail.
    W=np.broadcast_to(np.eye(26),E.shape)
    for j in range(15,0,-1):W=np.eye(26)+(T@W)/j
    W=(W+2.**-60)*inflate
    for _ in range(5):W=(W@W)*inflate+tiny
    rad=(W@R+2.**-45*S)*inflate+tiny
    assert np.isfinite(Y).all() and np.isfinite(rad).all()
    return Y,rad
def compose(X,r):
    while len(X)>1:
        n=len(X)//2
        A=X[1:2*n:2];B=X[:2*n:2]
        a=r[1:2*n:2];b=r[:2*n:2]
        size=(abs(A)@b+a@(abs(B)+b)+2.**-46*(abs(A)@abs(B)))*inflate+tiny
        X=np.concatenate((A@B,X[2*n:]))
        r=np.concatenate((size,r[2*n:]))
    assert np.isfinite(X).all() and np.isfinite(r).all()
    return X[0],r[0]
def flow(f,data,parts=2,degree=26,debug=False):
    w,x,r=interval(f,data)
    B,E=split(x,r,parts)
    p,t=steps(B,E,degree)
    X,R=compose(p,t)
    if debug:print('local and global widths',t.max(),R.max(),R[-1].max(),X.max())
    # From the scaled final action row to the unscaled initial coordinates.
    return [I(float(a)*c)+I(-I(float(b)*c).b,I(float(b)*c).b)
            for a,b,c in zip(X[-1,:25],R[-1,:25],w)]

def examine(beta):
    from spectrum import trig_mid
    A=coefficients(beta)
    row=flow(0,A)
    pole=(row[5]+row[6])*Q(1,2)-row[9]
    lines=[];q=I(0);q0=I(0)
    pi=I(I(Q('3.141592653589793238462643383279')).a,I(Q('3.141592653589793238462643383280')).b)
    for f in [125,250,375,500]:
        v,_=initial(beta,I(f),flow(f,A))
        x=pi*Q(f,1000);W=trig_mid(x)[0]*x.inv();c=trig_mid(2*x)[1]
        L=v[0]*-160000000;Cost=v[1]*80000000
        weight=(HIGH/3200000)**2*W*W
        T=9-8*c;G=13248*c+Q(2449,2)
        if f in [125,375]:q=q+G*T*weight*L
        if f==250:q0=q0+2*W*W*T*T*Cost
        lines.append((f,L,Cost))
    return lines,pole,q,q0
def compact(x,n):
    return (x.a*n//U,-((-x.b*n)//U))
def main():
    from concurrent.futures import ProcessPoolExecutor
    print('Transfer matrices. Integer outward endpoints.')
    print('beta l Lambda C | pole times 10^12, angle times 10^6, 250-cost')
    with ProcessPoolExecutor(max_workers=3) as pool:
        for b,(rows,p,q,q0) in zip(CASES,pool.map(examine,CASES)):
            for f,y,z in rows:print(b,f,*compact(y,1),*compact(z,1))
            print('summary',b,*compact(p,10**12),*compact(q,10**6),*compact(q0,1))
if __name__=='__main__':main()
