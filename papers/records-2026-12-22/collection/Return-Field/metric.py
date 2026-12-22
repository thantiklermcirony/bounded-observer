"""Checks for Metric.md. Run with Python 3.12 and NumPy."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, pi
import numpy as np

def close(x,y,tol=1e-10):
    assert np.allclose(x,y,atol=tol,rtol=tol), (x,y)

def tau(H):
    return np.trace(H)/len(H)

def q(H,a=1,b=1):
    return a*tau(H@H).real+(b-a)*tau(H).real**2

def plus(H,J):
    return np.kron(H,np.eye(len(J)))+np.kron(np.eye(len(H)),J)

def block(A,B):
    return np.block([[A,np.zeros((len(A),len(B)))],[np.zeros((len(B),len(A))),B]])

def herm(d,rng):
    x=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return (x+x.conj().T)/2

def random_tests():
    rng=np.random.default_rng(28)
    count=0
    for d,e in product(range(1,5),repeat=2):
        for trial in range(6):
            H,G=herm(d,rng),herm(e,rng)
            a,b=rng.uniform(0,2,size=2)
            V=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            close(q(V@H@V.conj().T,a,b),q(H,a,b))
            close(q(np.kron(H,np.eye(e)),a,b),q(H,a,b))
            close(q(block(H,H*0),a,b)-q(H,a,b)/2,(a-b)*tau(H)**2/4)
            close(q(plus(H,G),a,b)-q(H,a,b)-q(G,a,b),2*b*tau(H)*tau(G))
            close(q(block(H,-H.conj()),1,0),q(H))
            close((q(plus(H,G))+q(plus(H,-G.conj())))/2,q(H)+q(G))
            # Finite increments from spectra, not from an assumed quadratic form.
            t=1.e-3
            vals=np.linalg.eigvalsh(H)
            real=2*(1-np.cos(t*vals).mean())/t**2
            proj=(1-abs(np.exp(1j*t*vals).mean())**2)/t**2
            assert abs(real-q(H))<t*t*np.max(abs(vals))**4/12+2e-9
            assert abs(proj-q(H,1,0))<t*t*np.ptp(vals)**4/24+2e-9
            count+=1
    print(count,'random Hermitian pairs passed calibration and finite-step tests.')
    I=np.eye(2)
    assert q(plus(I,-I))==0 and q(plus(I,I))==4
    print('Two unit scalar rates: separate 2, parallel 4, opposite 0.')

def faithful(k):
    return np.vstack((np.zeros((1,k),int),np.eye(k,dtype=int),-np.eye(k,dtype=int)))

def local(k):
    return np.array([[(-1)**((i&j).bit_count()) for j in range(1,k+1)]
                     for i in range(1<<k.bit_length())])

def enumerate_small(k,m):
    # Exhaust all balanced ternary columns up to sign and column permutation.
    # The rows stay labelled. Count those passing the local and sign tests.
    cols=[v for v in product((-1,0,1),repeat=m) if sum(v)==0 and next((x for x in v if x),0)==1]
    dot=lambda x,y:sum(t*r for t,r in zip(x,y))
    adj=[{j for j in range(i+1,len(cols)) if dot(a,cols[j])==0
          and dot(a,a)==dot(cols[j],cols[j])} for i,a in enumerate(cols)]
    masks=[sum((x%2)<<i for i,x in enumerate(v)) for v in cols]
    def run(candidates,picked):
        if len(picked)==k:
            sums={0,2**m-1}
            for i in picked:
                sums|={v^masks[i] for v in sums}
            return 1,int(len(sums)==2**(k+1))
        r=p=0
        for i in candidates:
            a,b=run(candidates&adj[i],picked+[i])
            r+=a
            p+=b
        return r,p
    return run(set(range(len(cols))),[])

def variance_in_blocks(S,Hs):
    # Explicit matrix generators in all routes, including non-real off-diagonals.
    z=[]
    for row in S:
        total=np.zeros((1,1))
        for sign,H in zip(row,Hs):
            total=plus(total,H if sign==1 else -H.conj() if sign==-1 else H*0)
        z.append(total)
    v=np.mean([tau(A@A) for A in z])-np.mean([tau(A) for A in z])**2
    mu=np.array([tau(A).real for A in Hs])
    within=np.array([q(A,1,0) for A in Hs])
    close(v,np.mean(S*S,axis=0)@within+np.var(S@mu))
    return v.real

def routes():
    for k in range(1,4):
        hist=[enumerate_small(k,m) for m in range(1,2*k+2)]
        assert all(j==0 for _,j in hist[:-1]) and hist[-1][1]>0
        assert all(i==0 for i,_ in hist[:k])
        print('k=%d, local/sign counts for m=1..%d:'%(k,2*k+1),
              ' '.join('%d/%d'%r for r in hist))
    rng=np.random.default_rng(73)
    for k in range(1,32):
        I=np.eye(k,dtype=int)
        for S,p in ((local(k),1.),(faithful(k),2/(2*k+1))):
            close(S.sum(axis=0),np.zeros(k))
            close(S.T@S,p*len(S)*I)
            if k<=4:
                Hs=[herm(2,rng) for _ in range(k)]
                close(variance_in_blocks(S,Hs),p*sum(q(h) for h in Hs))
                variance_in_blocks(rng.integers(-1,2,size=S.shape),Hs)
        assert (2*k).bit_length()==k.bit_length()+1
    # Finite scalar sign returns. A two-arm local reference loses the sign.
    for k in (1,2,3,4):
        for x in product((0,1),repeat=k):
            visible=lambda S:len(set((S@x)%2))>1
            assert not visible(local(k)) and visible(faithful(k))==any(x)
    print('Binary and sparse designs tested for 1..31 factors. Matrix blocks tested for 1..4.')

def weights(m):
    ans=[F(0)]*(m+1)
    for j in range(1,m+1):
        c=F(2*4**j,j*j*comb(2*j,j))
        for n in range(j+1):
            ans[n]+=c*F((2 if n else 1)*(-1)**n*comb(2*j,j-n),4**j)
    assert sum(ans)==0
    assert sum(n*n*w for n,w in enumerate(ans))==-2
    assert sum(abs(w) for w in ans)<F(314159,100000)**2
    return np.array(list(map(float,ans)))

def finite():
    for m in (1,3,5,9,15):
        w=weights(m)
        vals=np.linspace(0,pi/2,1001)
        bias=vals**2-w@np.cos(np.outer(np.arange(m+1),vals))
        assert np.min(bias)>-1.e-12 and np.max(bias)<=pi**2/2**(m+1)
    w=weights(9)
    bias_bound=pi**2/2048
    delta=2*exp(-2*165000*.04**2/pi**4)
    assert bias_bound<.00482 and delta<.009
    print('9-step variance bound %.8f, tail bound %.8f at 165000 trials.'%(bias_bound,delta))
    for rates in ([0,pi/2],[0,0,pi/3],[-.7,-.2,.33,.8]):
        z=np.array(rates)
        P=abs(np.exp(1j*np.outer(np.arange(10),z)).mean(axis=1))**2
        est=w@P/2
        assert -1e-12<=np.var(z)-est<=bias_bound
        print('d=%d variance %.8f, expected estimate %.8f'%(len(z),np.var(z),est))
    z=np.array([0.,2*pi])
    close(abs(np.exp(1j*np.outer(np.arange(10),z)).mean(axis=1))**2,np.ones(10))
    close(np.var(z),pi**2)
    print('Aliasing check passed: identical finite steps, variances 0 and pi^2.')

if __name__=='__main__':
    random_tests()
    routes()
    finite()
