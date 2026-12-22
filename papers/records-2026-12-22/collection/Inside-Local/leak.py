"""Weak coupling can hide near-perfect transport from a two-return comparison."""
import numpy as np
from math import acos, asin, cos, pi, sin, sqrt
if not __debug__:raise RuntimeError('Enable assertions.')

def make(d,N,a):
    # Coin acts identically at every site on a two-colour excitation. Two
    # disjoint edge layers, even then odd. Work entirely in the invariant
    # one-excitation subspace. Empty input stays empty in the full model.
    t=pi/(2*N)
    m=d+1
    c=cos(t*sqrt(d))
    alpha=acos(a/c)
    R=np.array([[cos(alpha),-sin(alpha)],[sin(alpha),cos(alpha)]])
    layers=[]
    for start in (0,1):
        V=np.eye(m,dtype=complex)
        for i in range(start,d,2):
            q=t*sqrt((i+1)*(d-i))
            V[i:i+2,i:i+2]=[[cos(q),-1j*sin(q)],[-1j*sin(q),cos(q)]]
        layers.append(V)
    U=layers[1]@layers[0]
    W=np.kron(U,R)
    assert np.max(abs(W.conj().T@W-np.eye(2*m)))<2e-14
    assert abs(W[0,0]-a)<1e-14
    g2=(W@W)[0,0]
    b=c*c-(1-c*c)*cos(t*sqrt(2*(d-1)))
    assert abs(g2-b*cos(2*alpha))<2e-14
    residual=np.linalg.norm(W[:,0]+W.conj().T[:,0]-2*a*np.eye(len(W))[:,0])
    gap=g2.real-(2*a*a-1)
    assert abs(residual**2-2*gap)<5e-14
    # Singular defect of the centered two-column Krylov projection.
    E=np.column_stack([W.conj().T[:,0],np.eye(len(W))[:,0]])
    Q=np.linalg.qr(E)[0]
    eps=np.linalg.norm(W@Q-Q@(Q.conj().T@W@Q),ord=2)
    g=np.array([1,W[0,0],g2])
    T=np.array([[g[j-i] if j>=i else g[i-j].conjugate() for j in range(3)] for i in range(3)])
    ratio=np.linalg.det(T).real/(1-a*a)**2
    assert abs(eps*eps-ratio)<1e-11
    return W,gap,residual,eps

def trial(d,N,a):
    W,gap,residual,eps=make(d,N,a)
    states=np.eye(len(W))[:,0]
    first=None
    for k in range(1,N+1):
        states=W@states
        p=np.linalg.norm(states[-2:])**2
        if p>=.5 and first is None:first=k
        if 2*k<d:assert p<1e-24
        # Empty receiver is rank one. Both projected reference states stay
        # away from it. Event probability is a squared leakage bound.
        assert p<=sin(min(pi/2,k*asin(min(1.,eps))))**2+1e-11
        assert p<=(k*residual/sqrt(1-a*a))**2+1e-11
    assert abs(np.linalg.norm(states)-1)<1e-11
    return gap,residual,eps,first,p

if __name__=='__main__':
    a=299047/3125000
    print('First amplitude fixed at %.8f. Last-site probability on occupied input.'%a)
    print('d   N    second excess     residual      leakage       first >=.5   final arrival')
    for d in [5,7,11]:
        for N in [32,128,512,2048,8192]:
            gap,r,e,k,p=trial(d,N,a)
            assert k is not None
            print('%2d %5d    %.5e    %.6e  %.6e   %6d       %.10f'%(d,N,gap,r,e,k,p))
            if N==8192:assert p>1-1e-8 and gap<1e-6
    for a in (.1,.45,.9):
        for d in range(3,10):
            trial(d,128,a)
    print('21 additional settings passed. Bounds checked on every tick.')

def rounded_check():
    # d=5, n=2, orders 2 and 3. The rounded limit is 4, whereas the
    # sum of the two outward radii is 6. Simulate the full six-qubit line.
    from charge import pulse, swap_angle
    rng=np.random.default_rng(205203)
    base=np.eye(64,dtype=complex)
    y=(base[:,0]+base[:,1])/sqrt(2)
    x=base[:,32]
    joint=(base[:,32]+base[:,33])/sqrt(2)
    def space(W,z,r):
        U=np.column_stack([np.linalg.matrix_power(W,j)@z for j in range(-(r//2),r-r//2)])
        G=U.conj().T@U
        q=np.linalg.qr(U)[0]
        M=q.conj().T@W@q
        l,_,rt=np.linalg.svd(M)
        V=q@l@rt@q.conj().T
        e=np.linalg.norm(W@q-q@M,2)
        h=2*sin(asin(min(1.,e))/2)
        C=1 if r%2 else sqrt(r/np.linalg.eigvalsh(G)[0])
        assert abs(np.linalg.norm(W@q-V@q,2)-h)<2e-11
        return V,h,C
    def bob(z):
        g=z.reshape(32,2)
        return g.T@g.conj()
    num=0
    valid=0
    for ang in [.03,.4,1.1]:
        for step in [.0002,.003,.04,.3]:
            H=[]
            for j in [1,3]:
                a=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
                h=np.zeros((4,4),dtype=complex)
                h[1:,1:]=step*(a+a.conj().T)/4
                H.append((j,h))
            W=pulse(base,[[(0,swap_angle(ang)),(2,swap_angle(.53)),(4,swap_angle(.82))],H])
            V,h,C=space(W,x,2)
            T,g,_=space(W,y,3)
            assert np.max(abs(W.conj().T@W-base))<2e-14
            a,b,z,w=x,y,joint,y
            for k in range(1,33):
                a,b,z,w=V@a,T@b,W@z,W@w
                # Check both reference spaces are confined to their own half.
                left=a.reshape(8,8)[:,0]
                right=b.reshape(8,8)[0,:]
                ideal=np.kron(left,right)
                assert abs(np.linalg.norm(ideal)-1)<2e-11
                assert np.linalg.norm(z-ideal)<=k*(h+C*g)+2e-11
                contrast=np.linalg.norm(bob(z)-bob(w),ord=2)
                assert contrast<=min(1.,k*(h+C*g+g))+2e-11
                if k*(h+C*g+g)<1: valid+=1
                num+=1
            if step==.003:
                print('Angle %.2f, C %.4f, one-step contrast cap %.6f'%(ang,C,h+C*g+g))
    assert valid>100
    print(num,'two-input tests at the rounded threshold,',valid,'with bounds below one.')
if __name__=='__main__':
    rounded_check()
