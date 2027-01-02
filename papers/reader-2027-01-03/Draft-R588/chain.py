"""Independent state-amplitude evaluation of the three-time record.
Joint outcomes of all edge parities leave two complementary strings.
"""
import numpy as np
from math import pi,cos,sin,sqrt,comb
from functools import reduce
from itertools import product
I=np.eye(2)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
def unit(v,t):
    w=np.linalg.norm(v)
    if not w:return I
    H=v[0]*X+v[1]*Y+v[2]*Z
    return cos(w*t)*I-1j*sin(w*t)*H/w
def bloch(U):
    M=U.conj().T@Z@U
    return np.array([np.trace(M@A).real/2 for A in (X,Y,Z)])
def formula(us):
    d=len(us)-1
    total=(-1)**d
    z=np.array([0.,0.,1.])
    for j,u in enumerate(us):
        a,b=bloch(u),bloch(u@u)
        if j in (0,d):total*=z@np.cross(a,b)
        else:total*=(a@z)**2-b@z
    return total

def mean(us,mode='keep'):
    # Direct branch amplitudes in big-endian product order.
    W=reduce(np.kron,us)
    n=len(us);N=2**n
    m=0.
    sgn=np.array([(-1)**j.bit_count() for j in range(N)])
    weights=sgn[:,None]*sgn[None,:]
    for j in range(N//2):
        k=N-1-j
        marker=(-1)**((j>>0&1)^(j>>(n-1)&1))
        c=W[:,j,None]*W[None,j,:]
        f=W[:,k,None]*W[None,k,:]
        p=abs(c+f)**2 if mode=='keep' else abs(c-f)**2 if mode=='kick' else abs(c)**2+abs(f)**2
        m+=marker*(weights*p).sum()
    return m/N

def main():
    rng=np.random.default_rng(588)
    for n in range(2,8):
        for _ in range(9):
            us=[unit(rng.normal(size=3),rng.uniform(0,pi)) for i in range(n)]
            expected=formula(us)
            assert abs(mean(us)-expected)<2.e-12
            assert abs(mean(us,'kick')+expected)<2.e-12
            assert abs(mean(us,'bits'))<2.e-12
    print('54 arbitrary local evolutions, full probability laws with three middle controls')
    end=np.array([sqrt(2/3),0.,sqrt(1/3)])
    for n in range(2,10):
        for a,b in product((1,-1),repeat=2):
            us=[unit(np.array(v),pi/3) for v in [a*end]+[[.75,0.,0.]]*(n-2)+[b*end]]
            assert abs(formula(us)-a*b*(-1)**(n-1))<1.e-11
            if n<=8:
                assert abs(mean(us)-a*b*(-1)**(n-1))<1.e-11
                assert abs(mean(us,'bits'))<1.e-11
        print('sites',n,'same sign product',(-1)**(n-1),'opposite',(-1)**n)
    print('independent stored bit error p=1 percent')
    for d in [1,2,4,8,16,32,64]:
        r=.98**(3*d+2)
        print('edges %d contrast %.8f success %.8f'%(d,r,(1+r)/2))
if __name__=='__main__':main()
