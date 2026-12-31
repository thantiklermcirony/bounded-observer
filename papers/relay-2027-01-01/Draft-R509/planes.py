"""Two signs, four illustrative source rays, then independent noisy copies."""
import numpy as np


def proj(v):
    return np.outer(v,v.conj())/np.vdot(v,v)


def compare(x,y,sign):
    C=(x+y+sign*(x@y+y@x))/4
    p=C.trace().real
    assert p>0
    return C/p,p


def run(a,noise,rounds,emit):
    x,y,z=np.eye(3)
    def source(v):
        return (1-noise)*proj(v)+noise*np.eye(3)/3
    P,p=compare(source(x),source(x+a*z),-1)
    Q,q=compare(source(y),source(y+a*z),-1)
    W=(P+Q)/2
    cost=1/p+1/q
    if noise==0:
        assert abs(p-a*a/(2*(1+a*a)))<1e-13
        assert np.allclose(W,np.diag([.25,.25,.5]))
    if emit:
        print(f"angle parameter {a:g}, minus probability {p:.9f}, largest target fraction in sources {a*a/(1+a*a):.9f}")
    for j in range(rounds+1):
        eigen=np.linalg.eigvalsh(W)
        assert eigen.min()>-1e-10 and abs(eigen.sum()-1)<1e-10
        if emit and j in [0,1,4,8,12,16,20,21]:
            print(f"{j:2} target {W[2,2]:.9f} purity {np.sum(eigen**2):.9f} expected source copies {cost:.3e}")
        if j==rounds:
            return W[2,2],cost
        W,s=compare(W,W,1)
        cost*=2/s


for a in [1,.5,.1]:
    hit,cost=run(a,0,21,True)
    assert hit>.99999 and run(a,0,20,False)[0]<.99999
for e in [.0001,.005,.05,.2]:
    hit,cost=run(.1,e,30,False)
    print(f"source depolarization {e:.4f} after 30 rounds target {hit:.8f}")
    assert 0<=hit<=1.0000001

# A qubit input set in a closed octant. Directly check the vector rule.
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
def bloch(v):
    return (np.eye(2)+sum(a*b for a,b in zip(v,[X,Y,Z])))/2
rng=np.random.default_rng(509)
for _ in range(500):
    r,s=rng.random((2,3))
    r=r/(1+np.linalg.norm(r))
    s=s/(1+np.linalg.norm(s))
    w=2*(r+s)/(3+r@s)
    a,_=compare(bloch(r),bloch(s),1)
    b,_=compare(bloch(r),bloch(s),-1)
    assert min(w)>=0 and np.linalg.norm(w)<=1
    assert np.allclose(a,bloch(w)) and np.allclose(b,np.eye(2)/2)
print("500 qubit pairs verified inside the positive octant.")
