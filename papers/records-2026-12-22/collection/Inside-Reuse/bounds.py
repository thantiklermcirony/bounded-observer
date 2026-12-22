"""Exact timing, rational long returns and benchmark. Random complex hidden sectors."""
from fractions import Fraction as F
from math import comb,cos,acos,sin,pi
import numpy as np
if not __debug__:raise RuntimeError('Enable assertions.')

def mode(n,m):
    v=F(2*n*m,n*n+m*m)
    return 1-(1+v*v)*(1+3*v*v)/8

def after(a):
    return (1+(1-a*a)**2)/2

def single(a):
    t=((1-a*a)**2+(a*a*(1+a*a)-1)**2)/2
    assert t==1-2*a*a+a**6+a**8/2
    return t

def polys(x,k):
    if k==0:return F(1),x
    a,b=polys(x,k//2)
    t=2*a*b-x
    if k%2:return t,2*b*b-1
    return 2*a*a-1,t

def guarantee(a,k):
    x=polys(a,k)[0]
    y=polys(a*a,k)[0]
    return ((1-x)**2+(x+y)**2)/8

def upper(p,n,k):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))

def trial():
    a=mode(3,4)
    assert a==F(299047,3125000) and mode(1,2)==F(2007,5000)
    assert after(F(7,8))==F(4321,8192)
    assert 1-2*F(7,8)**16>F(3,4)
    print('Two pulses. Signed score assumes silence after pulse one.')
    print('ratio  copies   effective a    plus-only lower    signed exact')
    for u,v in [(3,4),(1,2),(1,4),(1,12)]:
        for k in (1,2,8):
            t=mode(u,v)**k
            assert F(0)<t<=F(7,8)
            assert after(t)>=F(4321,8192)
            assert single(t)<=after(t)
            assert guarantee(t,2)==single(t)
            print('%d:%-3d   %d       %.9f     %.9f        %.9f'%(u,v,k,float(t),float(single(t)),float(after(t))))
    print('Squared return residual floor for four columns with both contrasts zero: %.9f'%float((1-a*a)**4/2))
    print('Long waits, universal plus-only success floor')
    for t,k,lo in [(a,360,99253),(a,1885,99973),(a,7031,99990),(mode(1,2),350,99656)]:
        p=guarantee(t,k)
        assert F(lo,100000)<p<=1
        print('a=%.8f k=%d floor=%.11f'%(float(t),k,float(p)))
    for n,k in [(16,14),(24,20)]:
        null=upper(F(1,2),n,k)
        assert n!=16 or null==F(137,65536)
        print('n=%d threshold=%d fair-null pass=%.11f'%(n,k,float(null)))
        for p in (single(a),after(a),F(95,100)):
            print('  p=%.9f miss=%.11f'%(float(p),float(1-upper(p,n,k))))

def stress():
    # W is a direct sum of rotations, conjugated away from the clean columns.
    rng=np.random.default_rng(129)
    I=np.eye(4)
    plus=np.kron(np.eye(2),np.ones((2,2))*.5)
    def random_unitary():
        return np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
    def probabilities(U,P,t):
        live=np.linalg.matrix_power(U,t)[:,:4]
        p=[]
        for i in (0,2):
            p.append([np.linalg.norm(P@(live[:,i]+z*live[:,i+1]))**2/2 for z in (1,-1)])
        return (p[1][0]-p[1][1])-(p[0][0]-p[0][1])
    contrasts=[]
    for i in range(320):
        a,b=rng.uniform(-1,1,2)
        if i%3==0:a,b=.5,.7
        T=np.diag([1,b,a,a*b])
        S=np.sqrt(I-T@T)
        Q=random_unitary()
        M=random_unitary()
        R=np.diag([j<i%5 for j in range(4)])
        P=np.kron(np.diag([1,0]),plus)+np.kron(np.diag([0,1]),M@R@M.conj().T)
        W=np.block([[T,-S@Q.conj().T],[Q@S,Q@T@Q.conj().T]])
        h=(1-a*a)*(1-b*b)
        def check(U):
            assert np.max(abs(U.conj().T@U-np.eye(8)))<1e-12
            u,v=[probabilities(U,P,k) for k in (1,2)]
            return u,v,abs(v-4*a*a*b*u-2*h)
        u,v,gap=check(W)
        if i%3==0:contrasts.append(u)
        assert gap<1e-12
        # Right rotation only on hidden inputs. Keeps first columns unchanged.
        V=W.copy()
        V[:,4:]=W[:,4:]@random_unitary()
        u,v,gap=check(V)
        r=np.linalg.norm((V@V)[:,:4]-2*V[:,:4]@T+np.eye(8)[:,:4],axis=0)
        assert gap<=r[2]+r[3]+r[1]**2/2+1e-12
    assert max(contrasts)-min(contrasts)>.5
    print('320 complex completions and 320 perturbed controls passed at 1e-12.')
    print('At a=.5 b=.7 the first contrasts span more than .5.')
if __name__=='__main__':
    trial()
    stress()
