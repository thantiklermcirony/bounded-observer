"""A conditional comparison of a boundary purity and a transfer-energy coefficient.
This finite test supplies the geometries, coupling and neutral preparation."""
from math import log,exp,pi,sqrt
from itertools import product
from collections import Counter,defaultdict
import numpy as np
assert __debug__

def cells(l,p,q):
    # Surface of the l by l by l cube. Keys use geometric vertices only.
    faces=set()
    for fixed in range(3):
        for h in (0,l):
            for a,b in product(range(l),repeat=2):
                F=set()
                for u,v in product((0,1),repeat=2):
                    z=[a+u,b+v]
                    z.insert(fixed,h)
                    F.add(tuple(z))
                faces.add(frozenset(F))
    val=Counter(x for f in faces for x in f)
    edges=defaultdict(list)
    for j,f in enumerate(sorted(faces,key=lambda y:tuple(sorted(y)))):
        for a,b in product(f,repeat=2):
            if a<b and sum(abs(x-y) for x,y in zip(a,b))==1:
                edges[(a,b)].append(j)
    assert len(faces)==6*l*l and len(edges)==2*len(faces)
    assert all(len(w)==2 for w in edges.values())
    assert set(val.values())<={3,4} and sum(z==3 for z in val.values())==8
    assert len(val)==len(faces)+2
    B=len(faces)*p*q
    # Plaquettes from sphere, mixed edges, or torus. Only last type has variable valence.
    hist=Counter({4:(len(faces)+2*len(edges))*p*q})
    for k in val.values():hist[k]+=p*q
    assert sum(k*v for k,v in hist.items())==24*B
    assert sum(hist.values())==6*B+2*p*q
    flat=np.zeros((len(faces),len(faces)))
    for i,j in edges.values():
        flat[i,j]=flat[j,i]=-1
    ring=np.eye(p)
    R=np.roll(ring,1,axis=1)
    F=6*np.eye(len(faces)*p)+np.kron(flat,ring)-np.kron(np.eye(len(faces)),R+R.T)
    assert F.shape==(216,216) and np.all(F.sum(axis=1)==0)
    return F,(sum(hist.values())-6*B)//q,hist,B

def evolve(K,t,y):
    e,Q=np.linalg.eigh(K)
    return Q@(np.exp(-1j*t*e)*(Q.T@y))

def measure(delta,g,t):
    v=evolve(np.array([[0.,g],[g,delta]]),t,np.array([1.,0.]))
    P=abs(v[1])**2
    x=2*(v[0].conjugate()*v[1]).real
    assert abs(delta*P+g*x)<1e-11
    return P,x

def test():
    print("S^2 x S^1 x time circle: spatial cubes 216, time length 4")
    F=[];c=[]
    for l,p in [(1,36),(2,9),(3,4)]:
        A,C,hist,B=cells(l,p,4)
        assert B==864
        F.append(A);c.append(C)
        print(f"l={l} p={p:2}   squares {sum(hist.values())}   valence 3: {hist[3]:4}   excess/slice {C}")
    assert c==[72,18,8]
    pairs=[(0,1),(1,2),(0,2)]
    dx=[c[j]-c[i] for i,j in pairs]
    g=4.
    t=.27
    bias=.19
    E=np.eye(216)
    u=np.ones(216)/sqrt(216)
    init=np.r_[u,0*u]
    def read(D,eta,full=False):
        res=[]
        for (i,j),a in zip(pairs,dx):
            delta=bias+a*eta
            P,x=measure(delta,g,t)
            if full:
                K=np.block([[F[i],g*E],[g*E,F[j]+delta*E]])
                y=evolve(K,t,init)
                assert abs(np.linalg.norm(y[216:])**2-P)<1e-10
                assert abs(2*np.vdot(y[:216],y[216:]).real-x)<1e-10
                assert abs(np.vdot(y,K@y))<1e-10
            assert P>1e-6
            res.append(-g*x/P)
        inferred=(res[0]-res[1])/(dx[0]-dx[1])
        offset=res[0]-inferred*dx[0]
        third=abs(res[2]-(offset+dx[2]*inferred))
        assert third<1e-9 and abs(offset-bias)<1e-9
        swap=(1-1/D)/2
        mismatch=abs(inferred-log(1-2*swap))
        print(f"D={D}  inferred slope {inferred:+.7f}   third pass    edge mismatch {mismatch:.7f}")
        return mismatch
    print("Identical weight in transfer and on the edge")
    for D in (1,2,3):assert read(D,-log(D),True)<1e-9
    print("Countermodels that fit all three clock readings separately")
    assert read(2,0.)>.69
    assert read(2,-log(2)+.2)>.19
    assert read(1,-log(2))>.69
    # An exact blind time: coupled gap tuned to one complete turn.
    delta=sqrt(4*((pi/t)**2-g*g))
    p,x=measure(delta,g,t)
    assert p<1e-24 and abs(x)<1e-12
    # Opposite detunings have identical probabilities, opposite coherences.
    for delta in np.linspace(.05,30.,120):
        p,x=measure(delta,g,t)
        r,y=measure(-delta,g,t)
        assert abs(p-r)<1e-12 and abs(x+y)<1e-12
    print("9 full 432-dimensional evolutions, 3 mismatched controls, blind time and 120 sign tests passed")
if __name__=='__main__':test()
