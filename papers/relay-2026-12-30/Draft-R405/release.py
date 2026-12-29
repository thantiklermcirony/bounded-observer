"""Release theorem. Evolve two independent mixed systems and bound the hidden dimension."""
from root import frame, n2, eye, adj, flow, close, kron, assemble, sqrt, pi, herm, star
from ports import shared
from exchange import upper
import numpy as np


def two(U,d,x):
    # Result as Y[output pair, final memory, input pair]
    n = len(x)
    u = U.reshape(d,n,d,n)
    a = u@x
    return np.einsum('bjcx,axr->abjrc',u,a).reshape(d*d,n,d*d)


def output(Y):
    v = Y.reshape(Y.shape[0],-1)
    return v@adj(v)/Y.shape[2]


def parity(d):
    W = eye(d*d).reshape(d,d,d*d).swapaxes(0,1).reshape(d*d,d*d)
    return (eye(d*d)-W)/2


def shift(d,k):
    # k memory slots plus one visible input
    n = d**(k+1)
    axes = list(range(1,k+1))+[0,k+1]
    return eye(n).reshape([d]*(k+1)+[n]).transpose(axes).reshape(n,n)


def main():
    psi = np.array([0,1,-1,0])/sqrt(2)
    P = parity(2)
    close(P,np.outer(psi,psi))
    count = 0
    for d in (2,3,4):
        F,_ = frame(d)
        m = len(F)
        H = assemble(F,np.zeros((m+1,m+1)),star(m))
        h = d*(d*d-2)/m**2
        Y = herm(3)
        V,Q,(Z,w) = shared(Y@Y,d)
        G = assemble(F,np.zeros((len(Q),len(Q))),V)
        for t in (.1,1.,pi/3,pi/2,2*pi/3,pi,4*pi/3):
            U = flow(H,t)
            A = two(U,d,eye(d*d)[:,0])
            M = output(A)
            p = np.trace(M@parity(d)).real
            c = np.cos(t)
            close(p,(d-1)/(2*d)+h*(1-c*c)*(1-c)**2)
            L = c*c*eye(d*d)-(1-c*c)/m*sum(kron(a,a) for a in F)
            close(A[:,0,:],L)
            assert np.linalg.matrix_rank(M)>=d*(d-1)//2
            count += 1
            if t==2*pi/3:
                print(f"d={d}: output minus rate {p:.8f}, rank {np.linalg.matrix_rank(M)}.")
            if d==2 and t in (2*pi/3,4*pi/3):
                W = np.vstack([psi]+[1j*np.sign(np.sin(t))*psi@kron(eye(2),f) for f in F])
                close(adj(W)@W,eye(4))
                close(A,psi[:,None,None]*W[None,:,:])
                T = kron(eye(2),W)
                C = shift(2,2)
                close(adj(T)@U@T,C)
                close(adj(T)@H@T,1j*np.sign(np.sin(t))*(C-adj(C))/sqrt(3))
                close(M,P)
            if d==2:
                for f in F:
                    R = two(flow(f,t),d,np.ones(1))
                    close(output(R),eye(4)/4)
        for t in (1.1,2.2,3.3):
            U = flow(G,t)
            for i in range(3):
                Y = two(U,d,Q[:,i])
                a = lambda s: abs(Z[i])**2@np.cos(w*s)**2
                b = 5/4-a(t/2)-a(t)+a(1.5*t)-a(2*t)/4
                close(np.trace(parity(d)@output(Y)),(d-1)/(2*d)+h*b)
                count += 1
    print(f"{count} two-output predictions, including 27 four-time calibrations.")
    print("Full input isometries and shift Hamiltonians checked for both qubit extrema.")
    for _ in range(6):
        R = flow(herm(2),1.1)
        x = adj(kron(R,R))@psi
        C = kron(R,eye(4))@shift(2,2)
        W = flow(herm(4),2)
        T = kron(eye(2),W)
        U = T@C@adj(T)
        close(two(U,2,W@x),psi[:,None,None]*W[None,:,:])
        # 3 uses on a pure input. Contraction with the first singlet must give R acting on a.
        a,b,c = eye(2)[1],eye(2)[0],eye(2)[1]
        Z = np.einsum('jkr,r->jk',two(U,2,W@x),kron(a,b))
        last = np.array([U@kron(c,row) for row in Z])
        close(last,psi[:,None]*kron(R@a,W@kron(b,c)))
    C = shift(2,3)
    x = kron(psi,eye(2)[0])
    close(output(two(C,2,x)),P)
    a,b,c = eye(2)[1],eye(2)[0],eye(2)[1]
    close(C@kron(c,kron(eye(2)[0],kron(a,b))),kron(eye(2)[0],kron(a,kron(b,c))))
    print("Six minimum-memory devices passed. The larger shift passes but delays the return.")
    for D in (1,2,3,4,6):
        U = flow(herm(D*2),1.7)
        for r in range(1,D+1):
            p = sum(np.trace(P@output(two(U,2,x))).real for x in eye(D)[:r])/r
            assert p<=D/(4*r)+1e-9
    for p in (.52,.77,.90,.93,.98):
        print(f"P[at least 111 of 128 | p={p:.2f}] = {upper(128,111,p):.10g}")
    assert upper(128,111,.77)<.01
    print("Binomial design and synthetic matrices only.")


if __name__ == '__main__':
    main()
