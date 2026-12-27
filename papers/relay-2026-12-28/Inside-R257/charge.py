"""Oriented link phases on octahedra. Local signed projectors versus full bands."""
from itertools import product
import numpy as np
from graph import star,G,M

def oriented(frames):
    total=0.
    for signs in product([-1,1],repeat=3):
        a,b,c=(frames[j,d] for j,d in enumerate(signs))
        def phase(x,y):
            d=np.linalg.det(x.conj().T@y)
            assert abs(d)>.001
            return d/abs(d)
        face=np.angle(phase(a,b)*phase(b,c)*phase(c,a))*np.prod(signs)
        assert abs(face)<.95*np.pi
        total+=face
    return total/(2*np.pi)

def sub(A,negative=True):
    e,V=np.linalg.eigh(A)
    assert np.min(abs(e))>1.e-7
    return V[:,e<0 if negative else e>0]

def charge(corner,pole,hand):
    fields=[{}, {}, {}]
    for j,d in product(range(3),[-1,1]):
        t=corner*np.pi+.5*d*np.eye(3)[j]
        h=star(t,pole,hand=hand)
        for output,frame in zip(fields,(sub(h),sub(h[2:,2:]),sub(G(h),False))):
            output[j,d]=frame
    values=[oriented(field) for field in fields]
    assert abs(values[0]-values[1]-values[2])<1.e-9
    q=hand*(-1)**sum(corner)
    assert np.allclose(values,[q,0,q] if pole else [0,-q,q],atol=1.e-9)
    return tuple(int(round(k)) for k in values)

def run():
    rng=np.random.default_rng(257)
    for _ in range(250):
        t=rng.uniform(-np.pi,np.pi,3)
        z=rng.normal()+1j*rng.uniform(.01,1.)
        for model in [0,1]:
            a,b=[np.linalg.inv(z*np.eye(16)-star(t,model,hand=h))[:2,:2] for h in [1,-1]]
            assert np.max(abs(np.diag(a-b)))<1.e-9
            assert np.max(abs(a-b.T))<1.e-9
    print("500 port resolvent pairs. Both diagonals invariant under reversal of one internal axis.")
    print("Corner in units of pi. Each triple = full, complement, measured.")
    sums=np.zeros((2,3),int)
    for corner in product([0,1],repeat=3):
        p,z=(charge(np.array(corner),b,1) for b in [True,False])
        for b,q in [(True,p),(False,z)]:assert charge(np.array(corner),b,-1)==tuple(-v for v in q)
        sums+=[p,z]
        print(''.join(map(str,corner)),p,z)
    assert not np.any(sums)
    print("All six total charges vanish. All reverse signs checked.")

if __name__=='__main__':run()
