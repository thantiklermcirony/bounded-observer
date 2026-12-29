"""R399. Reconstruct the active support of dressed flips and test distant signs."""
import numpy as np
from itertools import product
from scipy.linalg import expm
from reach import op, X, Y, Z, near

def device(n, edges, t=.71):
    H0 = sum(op(n,{i:X}) for i in range(n))
    W = sum((i+1)/7*op(n,{i:Z}) for i in range(n))
    for i,j,angle in edges:
        W += angle*op(n,{i:Z,j:Z})
    phases = np.exp(-.5j*np.diag(W))
    H = phases[:,None]*H0*phases.conj()[None,:]
    U = expm(-1j*t*H)
    near(abs(U)**2,abs(expm(-1j*t*H0))**2)
    for i in range(n):
        S = op(n,{i:Z})
        A = (H-S@H@S)/2
        near(A@A,np.eye(len(H)))
        near(A@H,H@A)
        evolved = U@S@U.conj().T
        near(evolved,np.cos(2*t)*S-1j*np.sin(2*t)*A@S)
        for j in range(n):
            if j==i or any({i,j}=={u,v} for u,v,_ in edges):
                continue
            for T in [X,Y,Z]:
                B = op(n,{j:T})
                near(evolved@B,B@evolved)
    # Pauli expansion uniquely reveals interaction supports.
    supports = set()
    for s in product(range(4),repeat=n):
        supp = tuple(i for i,k in enumerate(s) if k)
        P = op(n,{i:[None,X,Y,Z][s[i]] for i in supp})
        if abs(np.vdot(P,H)/len(H))>1e-10:
            supports.add(supp)
    return supports

def main():
    s = device(5,[(0,3,.63),(2,4,1.06)])
    assert {q for q in s if len(q)>=2} == {(0,3),(2,4)}
    t = device(3,[(0,1,.53),(1,2,.71)])
    assert (0,1,2) in t
    print("Five physical bits: 32 labels, exactly two disjoint interacting pairs.")
    print("Three physical bits: shared middle flip requires a three-body term.")
    print("Both devices: all transition probabilities match independent flips.")
    # Exhaust a finite subset of affine rows of modulus one on two spectators.
    # Spectator coefficients of a nonzero two-edge row must be in quadrature.
    phases = [1,-1,1j,-1j]
    rows = [(a,b) for a,b in product(phases,repeat=2) if (a*b.conjugate()).real==0]
    count = 0
    for (a,b),(c,d),(e,f) in product(rows,repeat=3):
        assert not (a*d==c*b and b*f==e*a and d*e==f*c)
        count += 1
    print(f"{count} discrete candidate triangles rejected. General case in Local.md.")

if __name__ == "__main__":
    main()
