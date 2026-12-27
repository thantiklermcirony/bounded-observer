"""R292. Instruments, private orientation and hidden reference experiments."""
from fractions import Fraction as F
from itertools import product
import numpy as np
from recover import unitary

def orbit():
    H=np.array([[1.,1],[1,-1]])/np.sqrt(2)
    S=np.diag([1.,1j])
    result=[np.eye(2,dtype=complex)]
    for U in result:
        for G in (H,S):
            W=U@G
            if not any(abs(np.vdot(W,V))>2-1.e-10 for V in result):result.append(W)
    assert len(result)==24
    return result

def J(Ks):
    m=len(Ks[0])
    return sum(np.outer(K.flatten(),K.flatten().conj()) for K in Ks)/m

def phi(m):
    return J([np.eye(m)])

def analyze(Ks,group):
    M=J(Ks)
    m=len(Ks[0])
    P=phi(m)
    w=np.trace(M).real
    t=np.vdot(P,M).real/w
    dep=(np.eye(m*m)-P)/(m*m-1)
    avg=0.
    for U in group:
        R=J([U.conj().T@K@U for K in Ks])
        assert abs(np.trace(P@R)-w*t)<1.e-11
        avg+=R/len(group)
    assert np.linalg.norm(avg-w*(t*P+(1-t)*dep))<1.e-11
    return w,t,avg

def test_two():
    rng=np.random.default_rng(292)
    group=orbit()
    states=[]
    for _ in range(24):
        # Trace-decreasing branches of randomly dilated instruments.
        V=unitary(8,rng)[:,:2]
        total=0.
        for U in (V[:4],V[4:]):
            w,t,R=analyze([U[:2],U[2:]],group)
            total+=w
            states.append((w,t,R))
        assert abs(total-1)<1.e-11
    P=phi(2)
    Q=(np.eye(4)-P)/3
    for l,r in zip(states[::2],states[1::2]):
        w,t,L=l
        v,u,R=r
        Z=unitary(16,rng)[:,:5]
        A=Z@Z.conj().T
        h=np.array([[np.trace(A@np.kron(x,y)).real for y in (P,Q)] for x in (P,Q)])
        prob=np.trace(A@np.kron(L,R)).real
        assert abs(prob-w*v*np.array([t,1-t])@h@[u,1-u])<1.e-11
        # The matching process stores the two reference pairs.
        D=np.eye(4)-P
        B=sum(h[i,j]*np.kron(x,y) for i,x in enumerate((P,D)) for j,y in enumerate((P,D)))
        assert abs(np.trace(B@np.kron(L,R))-prob)<1.e-11
    for a in (.2,.5,.1,0):
        w,t,_=analyze([np.diag(np.sqrt([a,1-a]))],group)
        assert abs(w-.5)<1.e-11 and abs(t-.5-np.sqrt(a*(1-a)))<1.e-11
    print("24 private orientations, 48 random branches, 24 two-slot checks and four strengths.")

def hidden():
    t=F(9,10)
    for n in (1,2,3,4,5,6,7,10):
        a=t**n
        gap=min(F(1),(1-a)/a)
        # Device zero has p=0. Its output away from the reference
        # ray agrees exactly in population with the second device.
        q=gap*a/(1-a)
        assert 0<=q<=1 and a*gap==(1-a)*q
        print("cuts %2d   clean weight %.9f   possible gap %.9f"%(n,float(a),float(gap)))
    assert t**7<F(1,2)<t**6
    # Mixed identifiable and unidentifiable positions, exact arithmetic.
    for depth in range(1,8):
        inputs=list(product((0,1),repeat=depth))
        p={b:F((17*i+3)%41,41) for i,b in enumerate(inputs)}
        for j in range(depth):
            assert all(0<=v<=1 for v in p.values())
            t,u=F(9,10),F(4,5)
            new={}
            for b in product((0,1),repeat=depth-j-1):
                x,y=p[(0,)+b],p[(1,)+b]
                a=t*x+(1-t)*y
                c=u*x+(1-u)*y
                new[b]=((1-u)*a-(1-t)*c)/(t-u)
                assert new[b]==x
            p=new
        assert p[()]==F(3,41)
    print("Two strengths invert the full table at depths one through seven.")

if __name__=='__main__':
    test_two()
    hidden()
