"""Exact specification simulated with dense matrices. No external device used."""
import numpy as np
from itertools import product


def outer(x):
    return np.outer(x, x.conj())


def reference(phi, t):
    return np.array([1, np.exp(-1j*t), np.exp(1j*(phi-2*t))])/np.sqrt(3)


def experiment():
    X = np.eye(9)
    u = X[:,4]  # |11>
    v = (X[:,2]+X[:,6])/np.sqrt(2)  # (|02> + |20>)/sqrt(2)
    Y = np.array([[0,-1j],[1j,0]])
    J = 1j*(np.outer(v,u)-np.outer(u,v))
    B = np.kron(Y,J)
    E = np.diag([i+j for _,i,j in product(range(2),range(3),range(3))])
    I = np.eye(18)
    P = [(B@B+B)/2, (B@B-B)/2, I-B@B]
    for p in P:
        assert np.max(abs(p.imag)) < 1e-14
        for residual in (p-p.T.conj(), p@p-p, E@p-p@E):
            assert np.max(abs(residual)) < 1e-14
    assert np.max(abs(sum(P)-I)) < 1e-14
    print("Real, orthogonal, energy-preserving detector. Outcome ranks",
          [int(round(p.trace().real)) for p in P])
    n=0
    for s in [1,-1]:
        path = np.array([1,s*1j])/np.sqrt(2)
        for phi in [0,np.pi/2,-np.pi/2,np.pi,0.32]:
            for t1,t2 in [(0.,0.),(.1,.1),(1.,1.),(.3,1.9)]:
                signal = np.kron(path,np.kron(reference(phi,t1),reference(phi,t2)))
                vals = np.array([np.vdot(signal,p@signal).real for p in P])
                mu = s*2*np.sqrt(2)*np.sin(phi)*np.cos(t1-t2)/9
                active = (1+2*np.cos(t1-t2)**2)/9
                expected = np.array([(active+mu)/2,(active-mu)/2,1-active])
                assert np.max(abs(vals-expected))<1e-13
                n+=1
    print(n,"signed and delayed examples passed.")
    # Contrast under common and independent unknown delays, by explicit mixtures.
    ts = np.arange(5)*2*np.pi/5
    states = [reference(np.pi/2,t) for t in ts]
    path = outer(np.array([1,1j])/np.sqrt(2))
    for label,pairs in [('shared',[(a,a) for a in states]),
                        ('independent',list(product(states,repeat=2)))]:
        ref = sum(outer(np.kron(a,b)) for a,b in pairs)/len(pairs)
        val = (np.kron(path,ref)@B).trace().real
        target = 2*np.sqrt(2)/9 if label=='shared' else 0.
        assert abs(val-target)<1e-13
        print(label, "mean", format(abs(val),".9f"))
    for phi in (np.pi/2, -np.pi/2, 0.):
        mu=2*np.sqrt(2)*np.sin(phi)/9
        print("phase in quarter turns",round(2*phi/np.pi),
              "outcomes", " ".join(f"{v:.8f}" for v in [(1/3+mu)/2,(1/3-mu)/2,2/3]))
    print("Synthetic matrix checks. No hardware results.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions execute.")
    experiment()
