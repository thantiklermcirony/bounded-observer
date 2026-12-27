"""Finite Fourier tests for the scalar rate Hamiltonian. Requires NumPy."""
import math
from functools import lru_cache
from collections import Counter
import numpy as np

def root(A, power=.5):
    vals, U = np.linalg.eigh(A)
    assert min(vals) > 0
    return (U * (vals**power)) @ U.T

def width(A, B):
    R = root(A)
    X = root(A, -.5)
    P = X @ root(R @ B @ R) @ X
    assert np.max(abs(P @ A @ P - B)) < 1e-7
    return P

def gap(A, P, X):
    d = P-X
    return np.trace(A @ d @ np.linalg.solve(X, d)) / 4

def overlap_loss(P, X):
    t = np.linalg.eigvalsh(root(X, -.5) @ P @ root(X, -.5))
    return np.log(np.cosh(.5*np.log(t))).sum()/2

def block(limit, q, a, b, harmon=1):
    # Transverse squared momentum q. Canonical oscillator matrices on real modes
    # complexified by the unitary Fourier transform. Trace counts real DOF.
    m = math.isqrt(limit*limit-q)
    k = np.arange(-m, m+1)
    if q==0:
        k = k[k!=0]
    T = np.eye(len(k))
    F = (abs(k[:, None]-k[None,:])==harmon)/2
    X = np.diag(np.sqrt(k*k+q))
    A = T + a*F
    B = (np.outer(k,k)+q)*(T+b*F)
    P = width(A, B)
    d = gap(A, P, X)
    D = gap(T, X, P)
    H, L = A+T, B+X@X
    Y = width(H, L)
    common = gap(T, X, Y) + gap(A, P, Y)
    assert abs(common - np.trace(H@Y-A@P-X)/2)<2e-8
    assert abs(d-(np.trace(X)-np.trace(A@P))/2)<2e-8
    assert common <= min(d,D)+1e-9
    return np.array([d, common, overlap_loss(P, X)])

def test_homogeneous():
    for z in [.25, .9, 1., 1.6, 3.5]:
        for v in [.3, .8, 1.5]:
            X=np.diag([1.,2.,3.,9.])
            I=np.eye(len(X))
            H=v/z * I
            B=v*z * X @ X
            P=width(H,B)
            s=.5*math.log(z)
            assert abs(gap(H,P,X)-v*np.trace(X)*math.sinh(s)**2)<1e-11
            assert abs(overlap_loss(P,X)-len(X)*math.log(math.cosh(s))/2)<1e-11

@lru_cache(None)
def transverse(n):
    # Multiplicity of each q inside a round 3D cutoff.
    R=range(-n,n+1)
    return Counter(i*i+j*j for i in R for j in R if i*i+j*j<=n*n)

def angular():
    # Independent sphere moments and heat-coefficient contraction.
    z,w=np.polynomial.legendre.leggauss(8)
    angles=2*math.pi*np.arange(16)/16
    ni=np.c_[np.cos(angles),np.sin(angles)]
    for k in range(1,9):
        h=np.array([[k,1,k-2],[1,-k/2,0],[k-2,0,3.]])
        t=np.trace(h)
        u=np.trace(h@h)
        total=0.
        for x,wt in zip(z,w):
            n=np.c_[math.sqrt(1-x*x)*ni,np.full(16,x)]
            total+=wt*np.mean((t-np.diag(n @ h @ n.T))**2)/2
        assert abs(total-(6*t*t+2*u)/15)<2e-12
        heat=(5*4*t*t-2*(t*t+u)+2*4*u)/360
        assert abs(total/8-heat)<2e-12
    print('8 angular tensors and heat-coefficient identities passed.')

def tests():
    angular()
    test_homogeneous()
    print('15 homogeneous overlap and excess-energy identities passed.')
    c=.75
    for n in [3,6,12,24]:
        assert np.max(abs(block(n,0,c,c)))<1e-10
        assert np.min(block(n,0,c,c,2))>1e-6
    print('Circular common-vacuum exception and second-harmonic controls passed.')
    def alpha(a):
        return math.pi/30*(1/math.sqrt(1-a*a)-1)
    known=alpha(c)
    shared=known-2*alpha(c/2)
    print('Profile 1 + 0.75 cos(x). Coefficients of log cutoff, hbar = 1.')
    print('predicted  bare %.7f   common %.7f'%(known,shared))
    print('cutoff     bare      common    -log overlap     bare slope    common slope')
    prev=None
    for n in [4,8,16,32,64]:
        cost=sum(count*block(n,q,c,c) for q,count in transverse(n).items())
        line='%4d   %10.6f %10.6f    %10.7f'% (n,*cost)
        if prev is not None:
            diff=(cost-prev)/math.log(2)
            line+='      %10.7f   %10.7f'%tuple(diff[:2])
        print(line)
        prev=cost
    assert abs(diff[0]-known)<.03*known
    assert abs(diff[1]-shared)<.03*shared
    # Opposite cosine profiles sum to 2 times the bare Hamiltonian.
    for n in [3,5,8]:
        for q in [0,1,2]:
            k=np.arange(-n,n+1)
            if q==0:
                k=k[k!=0]
            X=np.diag(np.sqrt(k*k+q))
            F=(abs(k[:,None]-k[None,:])==1)/2
            T=np.eye(len(k))
            A=T+c*F
            B=A*(np.outer(k,k)+q)
            P=width(A,B)
            A1=T-c*F
            B1=A1*(np.outer(k,k)+q)
            P1=width(A1,B1)
            shared=width(A+A1,B+B1)
            assert np.max(abs(shared-X))<1e-9
            assert abs(gap(A,P,shared)-gap(A1,P1,shared))<1e-9
            assert np.max(abs(P-width(1.7*A,1.7*B)))<1e-9
    print('9 profile pairs with opposite perturbations and scaled controls passed.')
    print('Impedance changes. Profile a=1+0.75 cos(x), b=1.')
    print('cutoff      bare/L^4    common/L^4    -log overlap/L^3')
    for n in [4,8,16,32]:
        cost=sum(count*block(n,q,c,0.) for q,count in transverse(n).items())
        print('%4d      %.7f    %.7f       %.7f'%(n,cost[0]/n**4,cost[1]/n**4,cost[2]/n**3))

    print('Shrinking step 1/N, Lambda=N. Matched and mismatched common costs')
    prev=None
    for n in [4,8,16,32]:
        c=1/n
        good=sum(count*block(n,q,c,c) for q,count in transverse(n).items())
        bad=sum(count*block(n,q,c,0.) for q,count in transverse(n).items())
        print('%4d  %.8f  %.8f'%(n,good[1],bad[1]))
        if prev is not None:
            assert good[1] < prev[0] and bad[1]>prev[1]
        prev=(good[1],bad[1])

if __name__ == '__main__':
    tests()
