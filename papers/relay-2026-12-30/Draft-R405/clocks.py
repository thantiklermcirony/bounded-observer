"""Direct calculations for Clocks. Synthetic finite matrices, no device data."""
import numpy as np
from root import (frame, herm, adj, eye, kron, n2, close, flow, assemble, components,
                  sqrt, pi, star)
from ports import shared, binary


def measure(U,F,P):
    m,d = len(F),len(F[0])
    n,b = P.shape
    B,C = components(U,F,n)
    A = adj(P)@B@P
    A = (A+adj(A))/2
    # Operational real-part readings at b^2 inputs.
    y = lambda x: (adj(x)@adj(P)@B@P@x).real
    Z = np.diag([y(x) for x in eye(b)]).astype(complex)
    for i in range(b):
        for j in range(i):
            r = (Z[i,i]+Z[j,j])/2
            u,v = eye(b)[i],eye(b)[j]
            Z[i,j] = y((u+v)/sqrt(2))-r-1j*(y((u+1j*v)/sqrt(2))-r)
            Z[j,i] = Z[i,j].conjugate()
    close(Z,A)
    A2 = adj(P)@components(U@U,F,n)[0]@P
    D = (b+np.trace(A2).real)/2-n2(A)
    L = n2(B@P)-n2(A)
    X = (U+adj(U))/2
    E = kron(eye(d),P)
    close(D,n2(X@E-E@kron(eye(d),A))/d)
    close(L,n2(B@P-P@A))
    # Orthonormal kernel tuples. Columns of F include all m labels.
    row = np.hstack(F)
    _,_,Vh = np.linalg.svd(row,full_matrices=True)
    basis = adj(Vh)[:,d:]
    q = d*(m-1)
    close(row@basis,0.)
    xi = basis.T.reshape(q,m,d)
    filt = xi.transpose(0,2,1).reshape(q*d,m)/sqrt(q)
    close(n2(filt),1)
    # Apply filter to the joint record, then take the minus output amplitude.
    out = (filt@(C@P).reshape(m,n*b)).reshape(q,d*n,b)
    N = n2((U-eye(d*n))@out)/4
    J = sqrt(m)*np.hstack([kron(eye(d),c@P) for c in C])
    dark = kron(basis@adj(basis),eye(b))
    close(n2((U-eye(d*n))@J@dark),4*m*q*N)
    return A,D,L,N


def test():
    ticks = [1.,sqrt(2),sqrt(3)]
    count = 0
    for d,b in [(2,3),(3,3),(2,4)]:
        F,_ = frame(d)
        Z = herm(b)
        _,v = np.linalg.eigh(Z)
        omega = np.array([0,pi,pi/sqrt(2),31.9])[:b]
        M = (v*omega**2)@adj(v)
        V,P,(w,r) = shared(M,d)
        n = len(P)
        H = assemble(F,np.zeros((n,n)),V)
        for t in ticks:
            U = flow(H,t)
            A,D,L,N = measure(U,F,P)
            close([D,L,N],0.)
            close(A,(v*np.cos(t*omega))@adj(v))
            count += 1
            for _ in range(2):
                G = herm(n*d)
                U = flow(G,t)
                A,D,L,N = measure(U,F,P)
                assert min(D,L,N)>1e-9
                # Chebyshev stability without reconstructing the Hamiltonian.
                e,R = np.linalg.eigh(A)
                E = kron(eye(d),P)
                for k in (1,2,4,7):
                    X = np.linalg.matrix_power(U,k)
                    T = (R*np.cos(k*np.arccos(np.clip(e,-1,1))))@adj(R)
                    err = n2((X+adj(X))@E/2-E@kron(eye(d),T))/d
                    assert err<=k**4*D+1e-9
    print(f"Passed {count} canonical clock tests and {count*2} random alternatives.")
    print("Included a null mode, single-time aliases and complex coherent preparations.")
    F,_ = frame(2)
    V,P,_ = shared(eye(1),2)
    H = assemble(F,np.zeros((4,4)),V)
    for t in ticks:
        _,D,L,N = measure(flow(F[0],t),F,eye(1))
        close([D,L],0.)
        assert N>.001
        print(f"Visible-only impostor t={t:.6f}: D=L=0, filter minus probability={N:.8f}.")
    t = 1.
    B,C = components(flow(H,t),F,len(P))
    pairs = C[:,None]@C[None,:]@P
    bad = n2(pairs-eye(3)[:,:,None,None]*np.trace(pairs,axis1=0,axis2=1)/3)
    assert bad>.005
    print(f"Ideal star: rejected stronger two-pair zero. E(1)={bad:.8f}.")
    # A root-only hidden drift fools ordinary success, yet violates one of the two checks.
    A,D,L,N = measure(flow(eye(2),.73),F,eye(1))
    close([D,N],0.)
    assert L>.2
    print("Common phase drift fails the calibrated test. All inputs synthetic.")


if __name__ == '__main__':
    test()
