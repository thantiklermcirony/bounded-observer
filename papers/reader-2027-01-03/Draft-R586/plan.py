"""Design once. Verify the published 43 settings over the rationals."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
from math import isqrt,pi
import sys,json
import numpy as np
from hidden import near,C
file=Path(__file__).with_name('plan.json')
pts=[(1,0,1),(8,-15,17),(-4,-3,5),(-1,0,1),(-4,3,5),(8,15,17)]
date=[-np.angle((a+1j*b)/h)%(2*pi)*5/(2*pi) for a,b,h in pts]
def label(x):return x.bit_count(),sum(i for i in range(5) if x>>i&1)
pairs=[(a,b) for a,b in combinations(range(32),2) if label(a)==label(b)]
def frame():
    diag=[np.diag([(-1)**(x&p).bit_count() for x in range(32)]) for p in range(1,32)]
    for a,b in pairs:
        D=np.zeros((32,32),complex);D[a,b]=4
        diag.extend([D+D.T,1j*(D-D.T)])
    return np.array(diag)
basis=frame()
near(basis.reshape(43,-1).conj()@basis.reshape(43,-1).T,32*np.eye(43))
def mats():
    ax=[]
    for a,b,h in pts:
        z=(a+1j*b)/h
        l=sum(z**(i-2)*C[i] for i in range(5))/np.sqrt(5)
        ax.append(dict(I=np.eye(32),X=l+l.conj().T,Y=-1j*(l-l.conj().T),Z=np.eye(32)-2*l.conj().T@l))
    return ax
def word(A,s):
    W=np.eye(32)
    for j,ch in enumerate(s[:-1]):W=A[j][ch]@W
    return W if s[-1]=='R' else -1j*W
def design():
    ax=mats();keys=[];cols=[]
    for w in product('IXYZ',repeat=6):
        if w.count('I') in [0,6] or (w.count('X')+w.count('Y'))%2:continue
        W=word(ax,''.join(w)+'R')
        for k in ['R','J']:
            R=(basis.reshape(43,-1)@W.T.reshape(-1))/32
            keys.append(''.join(w)+k)
            cols.append(R.real if k=='R' else R.imag)
    R=np.stack(cols)
    chosen=[]
    for i in range(43):
        d=np.sum(R*R,axis=1)
        allowed=[j for j,k in enumerate(keys) if (k.count('I')>=2)==(i<39)]
        j=max(allowed,key=lambda k:round(d[k],12))
        assert d[j]>1.e-7
        u=R[j]/np.sqrt(d[j])
        R-=(R@u)[:,None]*u
        chosen.append(keys[j])
    return chosen

def times(U,V):
    a,b=U;c,d=V
    return a@c-b@d,a@d+b@c
def exact_mats():
    C0=np.array(C.real,dtype=int).astype(object)
    Id=np.eye(32,dtype=int).astype(object)
    ax=[]
    for a,b,h in pts:
        assert a*a+b*b==h*h
        H=h*h
        R=(a*a-b*b)*(C0[0]+C0[4])+a*h*(C0[1]+C0[3])+H*C0[2]
        J=2*a*b*(C0[4]-C0[0])+h*b*(C0[3]-C0[1])
        X=(R+R.T,J-J.T)
        Y=(J+J.T,R.T-R)
        Z=times((R.T,-J.T),(R,J))
        ax.append(dict(X=(X,H,1),Y=(Y,H,1),Z=((5*H*H*Id-2*Z[0],-2*Z[1]),5*H*H,0)))
    return ax
def row(ax,w):
    I=np.eye(32,dtype=int).astype(object)
    V=(I,I*0)
    h=1;r=0
    assert len(w)==7 and w[-1] in 'RJ'
    for j,ch in enumerate(w[:-1]):
        if ch=='I':continue
        U,t,c=ax[j][ch]
        V=times(U,V);h*=t;r+=c
    assert r%2==0
    h*=32*5**(r//2)
    a,b=V if w[-1]=='R' else (V[1],-V[0])
    vals=[sum((-1)**(k&p).bit_count()*a[k,k] for k in range(32)) for p in range(1,32)]
    for i,j in pairs:vals.extend([4*(a[i,j]+a[j,i]),4*(b[i,j]-b[j,i])])
    return [F(x,h) for x in vals]
def invert(A):
    n=len(A)
    R=[a+[F(i==j) for j in range(n)] for i,a in enumerate(A)]
    for i in range(n):
        k=next(j for j in range(i,n) if R[j][i])
        R[i],R[k]=R[k],R[i]
        v=R[i][i]
        R[i]=[a/v for a in R[i]]
        for j in range(n):
            if i!=j and (w:=R[j][i]):
                R[j]=[a-w*b for a,b in zip(R[j],R[i])]
    assert all(R[i][j]==(i==j) for i,j in product(range(n),repeat=2))
    return [r[n:] for r in R]

def decode(data,chosen,R,J):
    """Return the trace-one linear estimate and an error bound before any projection."""
    if data["settings"]!=chosen:raise ValueError("Settings or order do not match plan.json")
    values=np.array(data["means"],float)
    bounds=np.broadcast_to(np.array(data["radius"],float),(43,))
    if values.shape!=(43,) or np.any(~np.isfinite(values)) or np.max(abs(values))>1:
        raise ValueError("Expected 43 real means in [-1,1]")
    if not np.all(np.isfinite(bounds)) or np.min(bounds)<0:raise ValueError("Bad radius")
    ref=mats()
    offsets=np.array([np.trace(word(ref,w)).real/32 for w in chosen])
    x=np.array(J,dtype=float)@(values-offsets)
    rho=(np.eye(32)+np.tensordot(x,basis,axes=1))/32
    near(np.trace(rho),1)
    near(np.array(R,dtype=float)@x+offsets,values)
    return rho,8.75*np.linalg.norm(bounds)

def main():
    if '--design' in sys.argv:
        assert not file.exists()
        file.write_text(json.dumps(dict(phases=pts,settings=design()),indent=2)+'\n',encoding='utf8',newline='\n')
    plan=json.loads(file.read_text(encoding='utf8'))
    assert [tuple(k) for k in plan['phases']]==pts
    chosen=plan['settings']
    assert len(chosen)==len(set(chosen))==43
    assert sum(w.count('I')==1 for w in chosen)==4
    assert all(w.count('I')>0 for w in chosen)
    if "--decode" not in sys.argv:print("Ticks",*(f"{v:.8f}" for v in date))
    if "--decode" not in sys.argv:print("Counts by length",[(n,sum(6-w.count('I')==n for w in chosen)) for n in range(1,6)])
    ax=exact_mats()
    R=[row(ax,s) for s in chosen]
    assert all(type(q.numerator) is int and type(q.denominator) is int for r in R for q in r)
    J=invert(R)
    assert all(sum(v*w for v,w in zip(j,k))==(a==b)
               for a,j in enumerate(J) for b,k in enumerate(zip(*R)))
    norm=max(sum(abs(sum(u*v for u,v in zip(j,k))) for k in zip(*J)) for j in zip(*J))
    # Outward upper bounds, no floating-point square root used.
    K=isqrt((norm*10000).numerator//(norm*10000).denominator)+1
    assert F(K*K,10000)>norm
    if '--decode' in sys.argv:
        assert F(K,100)<=F(35,2)
        data=json.loads(Path(sys.argv[sys.argv.index('--decode')+1]).read_text(encoding='utf8'))
        rho,b=decode(data,chosen,R,J)
        print(json.dumps(dict(real=rho.real.tolist(),imag=rho.imag.tolist(),
                min_eigenvalue=float(np.linalg.eigvalsh(rho).min()),trace_norm_error_over_two=float(b))))
        return
    print("Exact rank 43. 1849 inverse entries checked")
    print("Spectral norm of inverse below",f"{K//100}.{K%100:02}")
    print("Five visits",*chosen[-4:])
    A=mats()
    Q=[word(A,s) for s in chosen]
    data=np.array([(basis.reshape(43,-1)@W.T.flatten()).real/32 for W in Q])
    near(data,np.array(R,dtype=float))
    rng=np.random.default_rng(58604)
    for _ in range(20):
        W=rng.normal(size=(32,32))+1j*rng.normal(size=(32,32))
        W*=np.array([[label(i)==label(j) for i in range(32)] for j in range(32)])
        rho=W@W.conj().T;rho/=np.trace(rho)
        y=np.array([np.trace(q@rho).real-np.trace(q).real/32 for q in Q])
        x=np.array(J,dtype=float)@y
        recovered=(np.eye(32)+np.tensordot(x,basis,axes=1))/32
        near(recovered,rho)
        means=[np.trace(q@rho).real for q in Q]
        checked,bound=decode(dict(means=means,radius=0.,settings=chosen),chosen,R,J)
        near(checked,rho);assert bound==0.
    noise=rng.uniform(-.0001,.0001,size=43)
    checked,bound=decode(dict(means=np.array(means)+noise,radius=.0001,settings=chosen),chosen,R,J)
    assert sum(abs(np.linalg.eigvalsh(checked-rho)))/2<bound
    print("20 blind stationary preparations recovered")
    print("Simultaneous mean error 0.0001, trace error upper bound",f"{bound:.7f}")
if __name__=='__main__':main()
