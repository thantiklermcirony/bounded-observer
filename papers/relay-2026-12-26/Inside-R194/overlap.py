"""Synthetic checks of the closed transition and finite detuning bounds."""
import numpy as np
rng=np.random.default_rng(941)
def unit(n):
    v=rng.normal(size=n)+1j*rng.normal(size=n)
    return v/np.linalg.norm(v)
def stats(H,x):
    u=H@x
    a=np.vdot(x,u).real
    return a,np.linalg.norm(u-a*x)

for n in range(2,10):
    for trial in range(60):
        q=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        d=rng.normal(size=n)
        H=(q*d)@q.conj().T
        U=(q*np.exp(-1j*rng.normal()*d))@q.conj().T
        x,y=unit(n),unit(n)
        for A,z,eq in [(H,U@x,False),(np.eye(n)-np.outer(x,x.conj()),x,True)]:
            a,s=stats(A,x)
            b,t=stats(A,y)
            assert np.linalg.norm(np.subtract(stats(A,z),(a,s)))<1e-10
            p=abs(np.vdot(z,y))**2
            gap=(s+t)**2-p*((a-b)**2+(s+t)**2)
            assert gap>=-1e-10 and (not eq or abs(gap)<1e-10)
            e,f=rng.normal(size=2)
            R=np.linalg.norm(A@x-e*x)+np.linalg.norm(A@y-f*y)
            assert p*(e-f)**2<=R**2+1e-10
print("480 complex closed transitions, 480 equality cases and 960 residual checks passed.")
for g in [1.,.1,.01,.001]:
    for delta in [0.,.1,1.,3.]:
        H=np.array([[0.,g],[g,delta]])
        d,q=np.linalg.eigh(H)
        t=np.pi/np.sqrt(delta**2+4*g*g)
        W=(q*np.exp(-1j*d*t))@q.T
        p=abs(W[1,0])**2
        assert abs(p-4*g*g/(delta**2+4*g*g))<1e-10
        assert abs(p*(delta**2+4*g*g)-4*g*g)<1e-10
print("16 first maxima of detuned two-level evolution saturate the probability bound.")
# Two output states both light the same flag. One costs energy, one is degenerate.
H=np.diag([0.,0.,1.])
U=np.eye(3)[[1,0,2]]
assert np.linalg.norm(U@H-H@U)==0
v=U[:,0]
assert np.linalg.norm(v[1:])==1 and v[2]==0
print("Coarse success 1, specified energy-raising target 0.")
