"""Exact positivity on short horizons, numerical tests and direct swap check."""
from fractions import Fraction as F
from math import comb,log,expm1
import numpy as np

def add(a,b,s=1):
    n=max(len(a),len(b))
    return [(a[i] if i<len(a) else 0)+s*(b[i] if i<len(b) else 0) for i in range(n)]
def scale(a,k):
    return [v*k for v in a]
def polynomials(m):
    # u=(1-cos(theta))/2. T_j(1-2u)=cos(j theta).
    a,b=[1],[1,-2]
    out=[]
    for _ in range(m):
        out.append(add([1],b,-1))
        a,b=b,add(add(scale(b,2),[0]+scale(b,-4)),a,-1)
    return out
def positive(c):
    # de Casteljau at 1/2. The polynomial lies between the smallest and
    # largest Bernstein coefficients on each subinterval.
    n=len(c)-1
    coefficients=[sum(F(c[j]*comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
    def split(a,depth):
        if min(a)>=0: return (1,depth)
        assert depth<16
        left,right=[],[]
        while a:
            left.append(a[0])
            right.append(a[-1])
            a=[(x+y)/2 for x,y in zip(a,a[1:])]
        u,d=split(left,depth+1)
        v,e=split(right[::-1],depth+1)
        return u+v,max(d,e)
    return split(coefficients,0)
def exact():
    for m in range(1,7):
        terms=polynomials(m)
        total=[0]
        for t in terms: total=add(total,t)
        coeff=F(2) if m==2 else F(6*m*m,(m+1)*(2*m+1))
        certs=[positive(add(scale(total,coeff),t,-m)) for t in terms]
        print('M',m,'inside',str(coeff),'leaf counts and depths',certs)
def bound(m,k):
    return 2 if m==2 and k<=2 else 6*max(m,k)**2/((m+1)*(2*m+1))
def swap_loss(u):
    # One qutrit and a second subsystem, with a local exchange on two copies.
    d=len(u)
    z=np.kron(u,u).reshape(3,d//3,3,d//3,3,d//3,3,d//3)
    err=z.swapaxes(0,2)-z.swapaxes(4,6)
    p=(np.linalg.norm(err)/(2*d))**2
    b=u.reshape(3,d//3,3,d//3).transpose(0,2,1,3).reshape(9,-1)/np.sqrt(d)
    s=np.linalg.svd(b,compute_uv=False)
    assert abs(2*p-1+sum(s**4))<1e-11
    return p
def examples():
    rng=np.random.default_rng(545)
    for d in [3,6,9,12]:
        for _ in range(5):
            u,_=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
            p=[swap_loss(np.linalg.matrix_power(u,k)) for k in range(1,38)]
            for m in range(1,21):
                avg=sum(p[:m])/m
                assert all(x<=bound(m,k)*avg+1e-11 for k,x in enumerate(p,1))
    print('Direct two-copy and singular value checks: 20 gates, 37 powers, 20 training horizons')
    h=np.kron([1.,1.,-1.],[1.,-1.])
    for w in [0.002,1.2,np.pi]:
        for k in [1,2,3,7]:
            u=np.diag(np.exp(1j*k*w*h/4))
            assert abs(swap_loss(u)-2*np.sin(k*w/2)**2/9)<1e-11
    for m in [1,2,3,4,5,6,7,8,20,60,100,256]:
        x=np.linspace(1e-7,np.pi,8193)
        vals=np.sin(np.arange(1,m+1)[:,None]*x/2)**2
        avg=vals.mean(axis=0)
        assert np.max(vals.max(axis=0)/avg)<bound(m,m)+1e-6
        for k in [m+1,m+3,2*m,3*m]:
            ratio=np.sin(k*x/2)**2/avg
            assert max(ratio)<=bound(m,k)+1e-9
            assert ratio[0]>=bound(m,k)*(1-1e-8)
    print('12 frequency grids checked, sharp example reached in the limit')
    p=-expm1(log(.05)/600)
    print('Zero of 600, 95 percent upper mean %.9f'%p)
    for k in [100,101,120,200]:
        print('Through count %d, factor %.9f, upper failure %.9f'%(k,bound(100,k),bound(100,k)*p))

def origins():
    def horizon(M,L):
        weights=np.sqrt(2/(L+1))*np.sin(np.pi*np.arange(1,L+1)/(L+1))
        assert abs(weights@weights-1)<1e-12
        corr=np.correlate(weights,weights,mode='full')[L-1:]
        c=bound(M,2*M)
        base=(1-corr[1:M+1]).mean()/2
        extra=(c*base-(1-corr[2*M])/2)/corr[2*M]
        print('Sine preparation M=%d L=%d at gap %d: extra %.9f, mean multiplier %.7f'%
              (M,L,2*M,extra,c/corr[2*M]))
        return weights,corr
    for L in [500,1000,2000,4000]:
        horizon(100,L)
    M,L=10,40
    a,corr=horizon(M,L)
    for r in [0,1,2,3,4,5]:
        rng=np.random.default_rng(5450+r)
        u,_=np.linalg.qr(rng.normal(size=(7,7))+1j*rng.normal(size=(7,7)))
        s,_=np.linalg.qr(rng.normal(size=(7,7))+1j*rng.normal(size=(7,7)))
        v=rng.normal(size=7)+1j*rng.normal(size=7)
        v/=np.linalg.norm(v)
        ops=[np.linalg.matrix_power(u,b) for b in range(L)]
        y=np.array([b.conj().T@s@b@v for b in ops])
        # Compute the two sides in independent ways.
        seq=np.zeros((2*L,len(v)),complex)
        seq[:L]=y*a[:,None]
        qs=[]
        for k in range(1,L):
            obs=np.array([np.linalg.norm((s@ops[k]-ops[k]@s)@b@v)**2/4 for b in ops[:-k]])
            p=(a[k:]*a[:-k])@obs/corr[k]
            q=np.linalg.norm(seq-np.roll(seq,k,axis=0))**2/4
            assert abs(q-(1-corr[k])/2-corr[k]*p)<1e-12
            qs.append(q)
        assert all(q<=bound(M,k)*np.mean(qs[:M])+1e-10 for k,q in enumerate(qs,1))
    print('Nonstationary origins: 6 devices, 39 lags, both routes agree')
    for m in [1,2,10,100]:
        u=np.roll(np.eye(m+2),1,axis=0)
        s=np.eye(m+2)
        s[-1,-1]=-1
        v=np.eye(m+2)[0]
        a=v
        for k in range(1,m+2):
            a=u@a
            assert np.isclose(np.linalg.norm(s@a-a)**2/4, int(k==m+1))
    print('Timer: all earlier losses zero, next loss one')

if __name__=='__main__':
    exact()
    examples()
    origins()
