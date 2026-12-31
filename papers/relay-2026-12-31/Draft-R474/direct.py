"""Independent basis replay, full memory with no restriction to dressed states."""
from itertools import product
import numpy as np

I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
gx,gy,gz,gw=[np.kron(a,b) for a,b in ((Y,X),(Y,Y),(Z,I),(Y,Z))]
chi=gx@gy@gz@gw
v=np.array([2.,1,1,1,1])/np.sqrt(8)
coin=(np.eye(5)-1j*(2*np.outer(v,v)-np.eye(5)))/2
rng=np.random.default_rng(20261231)


def test(tape):
    n=5 if tape else 9
    states=list(product((0,1,-1),repeat=n)) if tape else [(0,),(1,)]
    count=len(states)
    ids={s:i for i,s in enumerate(states)}
    phi=np.arccos(2/3)
    seq=np.array([0,1,0,-1,1]) if tape else np.arange(n)%3-1
    initial=tuple(seq.tolist()) if tape else (0,)
    # Explicit permutation on every position and memory string.
    total=n*count
    dest=np.empty(total,dtype=int)
    angles=np.empty(total)
    for j in range(n):
        for b,s in enumerate(states):
            m=list(s)
            if tape:
                angles[j*count+b]=phi*m[j]
                m[j]*=-1
            else:
                angles[j*count+b]=phi*seq[j]
                if j==2:
                    m[0]=1-m[0]
            dest[j*count+b]=((j+1)%n)*count+ids[tuple(m)]
    inverse=np.argsort(dest)
    assert np.array_equal(dest[inverse],np.arange(total))
    orbit=[ids[initial]]
    for _ in range(2*n):
        orbit.append(dest[orbit[-1]])
    assert orbit.pop()==orbit[0] and len(set(orbit))==2*n
    assert np.max(abs(angles[orbit]-phi*np.r_[seq,-seq if tape else seq]))<1e-12
    if not tape:
        assert all(states[k%count][0]==int((j-3)%(2*n)<n) for j,k in enumerate(orbit))
    def reflect(w):
        out=np.empty_like(w)
        out[0]=chi@w[0]
        out[1:3]=-chi@w[1:3]
        f=(np.eye(4)+gz)@w[3][:,inverse]/2
        b=(np.eye(4)-gz)@w[3][:,dest]/2
        out[3]=-chi@(f+b)
        out[4]=-chi@(np.cos(angles)*w[4]+1j*np.sin(angles)*(gw@w[4]))
        return out
    def tick(w):
        return (coin@(w+1j*reflect(w)).reshape(5,-1)).reshape(w.shape)
    def lift(x):
        y=np.zeros((4,total),complex)
        for j in (0,1):
            y[2*j,orbit]=x[j]
        return v[:,None,None]*y
    theta=angles[orbit]
    def H(x):
        u,b=x
        m=2-np.cos(theta)
        s=np.sin(theta)
        return np.array([s*u+m*b-np.roll(b,-1),m*u-s*b-np.roll(u,1)])/8
    def state(g,j):
        return lift(1j*g-(1+1j)*j)+reflect(lift(g))
    g,j=(rng.normal(size=(2,2*n))+1j*rng.normal(size=(2,2*n)) for _ in range(2))
    w=state(g,j)
    unit=np.linalg.norm(w)
    assert np.max(abs(reflect(reflect(w))-w))<1e-12
    for t in range(41):
        assert np.max(abs(w-state(g,j)))<1e-10
        f=1j*g-(1+1j)*j
        density=(abs(f)**2+.875*abs(g)**2+2*np.real(np.conj(f)*H(g))).sum(axis=0)
        density+=(np.roll(abs(g[0])**2,1)+np.roll(abs(g[1])**2,-1))/8
        actual=(abs(w)**2).sum(axis=(0,1))
        assert np.max(abs(actual[orbit]-density))<1e-10
        assert abs(actual.sum()-unit**2)<1e-9
        w=tick(w)
        g,j=j,j+H(j)-g
    print("three-state tape" if tape else "link bit",total*20,
          "components, 41 full states and all site probabilities match")


if __name__=="__main__":
    assert np.array_equal(chi,np.kron(X,I))
    test(True)
    test(False)
