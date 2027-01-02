"""Order fractions for event cones. Standard library exact calculations, NumPy synthetic controls."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import factorial as fac, gamma, exp, pi
import numpy as np

def halfgamma(m):
    """Gamma(m/2) = f * sqrt(pi)^e for m a positive integer."""
    if m%2==0:
        return F(fac(m//2-1)),0
    j=m//2
    return F(fac(2*j),4**j*fac(j)),1

def interval(r,edges):
    """A conservative rational enclosure, including for impossible T-algebra patterns."""
    coeff=F(2)
    exponent=0
    for i in range(r):
        a=2+sum(j==i for _,j in edges)
        b=2+sum(i in pair for pair in edges)
        for s,m in ((2,a+b),(-1,a),(-1,a+2*b)):
            f,e=halfgamma(m)
            coeff*=f**s
            exponent+=s*e
    assert exponent%2==0
    return sorted([coeff*h**(exponent//2) for h in (F(3),F(22,7))])

def lorentz(n):
    return gamma(n+1)*gamma(n/2)/(2*gamma(3*n/2))

def upper(n):
    return F(2*fac(2*n-1)**2,fac(n-1)*fac(3*n-1))

def enumerate_shapes():
    expected={1:[F(1)],2:[F(1,2)],3:[F(8,35),F(1,4)],
              4:[F(1,10),F(4,35),F(1,8)]}
    for n in range(1,7):
        row=[]
        for rank in range(1,n+1):
            edges=list(combinations(range(rank),2))
            for e in combinations_with_replacement(edges,n-rank):
                low,high=interval(rank,e)
                if n<=4:
                    assert low==high and low in expected[n]
                if n==4:assert (low==F(1,10))==(rank==2)
                if n>=5:assert high<=F(1,16)
                row.append((low,high))
        if n<=4:
            assert sorted(set(l for l,h in row))==expected[n]
        print('n',n,'patterns',len(row),'upper',max(h for l,h in row),
              'exact set' if n<=4 else 'conservative bound',
              ' '.join(map(str,expected.get(n,[]))))
    assert upper(7)<F(1,16)
    print('radial ceiling n >= 7',upper(7))
    for n in range(2,23):
        l,h=interval(2,[(0,1)]*(n-2))
        assert float(l)<=lorentz(n)+1e-12 and float(h)>=lorentz(n)-1e-12
        assert upper(n+1)<upper(n)
    print('Lorentz comparison and decreasing ceilings through n=22')

def delay(x,y):
    return (x/y).max(axis=-1)

def score(x,y,past):
    return np.mean(past(x-y)|past(y-x))

def lor_sample(rng,N,n):
    # A uniform point in the unit proper-time interval.
    t=rng.random(N)**(1/n)*.5
    r=t*rng.random(N)**(1/(n-1))
    v=rng.normal(size=(N,n-1))
    v*= (r/np.linalg.norm(v,axis=1))[:,None]
    return np.column_stack((np.where(rng.random(N)<.5,t,1-t),v))

def lor_past(x):
    return x[:,0]>=np.linalg.norm(x[:,1:],axis=1)

def vin_past(x):
    # w,u,v,p,q with w>0, u>p^2/w and v>q^2/w
    w,u,v,p,q=x.T
    return (w>0)&(u*w>p*p)&(v*w>q*q)

def vin_sample(rng,N):
    # Given w, p and q are sampled independently with densities
    # proportional to 1 - p^2/(w*(1-w)) on the allowed interval.
    w=rng.beta(2,2,size=N)
    y=(2*rng.beta(2,2,size=(N,2))-1)*np.sqrt(w*(1-w))[:,None]
    lo=y*y/w[:,None]
    hi=1-y*y/(1-w)[:,None]
    return np.column_stack((w,lo+rng.random((N,2))*(hi-lo),y))

def controls():
    rng=np.random.default_rng(590)
    N=160000
    def test(name,value,true):
        print('%-19s measured %.7f  formula %.7f'%(name,value,true))
        assert abs(value-true)<.0045
    for n in (3,4,5):
        x=lor_sample(rng,N,n)
        y=lor_sample(rng,N,n)
        test('Lorentz '+str(n),score(x,y,lor_past),lorentz(n))
        if n==3:
            f=lambda z:lor_past(z[:,1:])&(z[:,0]>=0)
            xx=np.column_stack([rng.random(N),x])
            yy=np.column_stack([rng.random(N),y])
            test('ray times Lorentz 3',score(xx,yy,f),4/35)
    for n in (4,5):
        f=lambda z:(z>=0).all(axis=1)
        test('orthant '+str(n),score(rng.random((N,n)),rng.random((N,n)),f),2.**(1-n))
    x=vin_sample(rng,N)
    y=vin_sample(rng,N)
    truth=interval(3,[(0,2),(1,2)])
    assert truth==[F(27,5120)*a*a for a in (F(3),F(22,7))]
    test('Vinberg completion',score(x,y,vin_past),27*pi**2/5120)
    print('completion-cone exact fraction 27 pi^2 / 5120')
    S=np.array([[1.,0,0,0,0],[.49,1.,0,1.4,0],[.09,0,1.,0,-.6],
                [.7,0,0,1.,0],[-.3,0,0,0,1.]])
    assert abs(np.linalg.det(S)-1)<1e-14
    assert np.array_equal(vin_past(x-y),vin_past((x-y)@S.T))
    assert np.array_equal(vin_past(y-x),vin_past((y-x)@S.T))
    print('Vinberg shear, 160000 pairs unchanged in both directions')
    p=np.array([4,2,1,1.])
    q=np.array([1,4,2,1.])
    r=np.array([2,1,4,1.])
    cw=delay(p,q)*delay(q,r)*delay(r,p)
    ccw=delay(p,r)*delay(r,q)*delay(q,p)
    assert cw/ccw==8
    print('orthant triangle multiplier ratio',int(cw/ccw))


def clock_checks():
    # Matrix action on light-front coordinates u,v,z1,z2.
    b=.25
    s=16.
    c=np.array([.25,-.5])
    B=s**(-b)*np.diag([s,1/s,1.,1.])
    N=np.eye(4)
    N[1,0]=c@c
    N[1,2:]=2*c
    N[2:,0]=c
    A=N@B
    p=np.array([1.,1.,0.,0.])
    def Q(x):
        return x[0]*x[1]-x[2:]@x[2:]
    def tick(x):
        return Q(x)**((1-b)/2)*x[0]**b
    assert np.isclose(tick(A@p),1)
    assert np.isclose(np.linalg.det(A),1/16)
    assert np.isclose(Q(A@p)**2,1/16)
    assert np.isclose(Q(A@p)/(A@p)[0]**2,1/s**2)
    assert np.allclose((A@p)[2:]/(A@p)[0],c)
    for k in range(-4,5):
        v=np.linalg.matrix_power(B,k)@p
        assert np.isclose(tick(v),1)
        assert np.isclose(Q(v)**2,16.**(-k),atol=0.)
    print('anisotropic unit tick, volume ratios at powers -4 and +4',16**4,'and 1/65536')

if __name__=='__main__':
    enumerate_shapes()
    controls()
    clock_checks()
    for N,bias in [(60000,0.),(110000,.002)]:
        risk=2*exp(-2*N*(1/140-bias)**2)
        assert risk<.01
        print('disjoint pairs %d, fraction error budget %.3f, tail %.7f'%(N,bias,risk))
