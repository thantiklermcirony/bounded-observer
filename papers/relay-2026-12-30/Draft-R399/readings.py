"""R399. Check the one-launch test and two indispensable qualifications."""
import numpy as np
from math import pi, sin, cos
from scipy.linalg import expm, block_diag
from reach import near
from threshold import cube

def test(H, labels):
    n = max(labels)+1
    G = np.eye(n)[labels].T
    r = G.sum(axis=1)
    P = lambda t: (G@(abs(expm(-1j*t*H))**2)@G.T)/r[None,:]
    w = 4*P(pi/4)
    defect = (w*(1-w)).sum(axis=0)
    near(defect,4-16*np.sum(P(pi/4)**2,axis=0))
    near(w.sum(axis=0),4)
    edge = G@abs(H)@G.T>1e-10
    near(P(pi/2)[edge|np.eye(n,dtype=bool)],0)
    for t in (.4,1.67,2.26):
        near(np.diag(P(t)),cos(t)**4)
    for x in range(n):
        rho = r.max()/r[x]
        for y in range(n):
            for z in range(n):
                assert w[z,y]*w[y,x] <= 2*(rho-w[y,x]+w[z,x])+1e-10
        # directed best bottleneck from x by repeated relaxation
        good = np.eye(n)[x].copy()
        for _ in range(n):
            good = np.maximum(good, np.minimum(w,good[None,:]).max(axis=1))
        eta = good.min()
        margin = eta-2*(rho-1)-(4+2*eta)*defect[x]
        assert eta > 0
        assert (margin > 1e-9)==(n==4)
    return w,defect

if __name__ == '__main__':
    q = cube(2)
    w,d = test(q,list(range(4)))
    near(d,0)
    print("Square: all four launch tests pass, D=0, eta=1.")
    w,d = test(block_diag(q,q),[0,1,2,3,0,4,5,6])
    near(d,[1.5,0,0,0,0,0,0])
    print("Two squares with a shared label: D=0 at six sites, 1.5 at the junction.")
    for b in (.67,.03,.001,.00001):
        c,s = cos(b),sin(b)
        v = np.array([[c,-s],[s,c]])
        B = np.tile(v,(2,2))
        Z = np.zeros_like(B)
        w,d = test(np.block([[Z,B],[B.T,Z]]),list(range(8)))
        near(d,4*c*c*s*s)
        near(w[4:,0].min(),s*s)
    print("Four rotated eight-site systems fail full test, even at beta=1e-5.")
    print("All ordered triples in all six systems satisfy the overlap inequality.")
