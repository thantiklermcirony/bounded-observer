"""Grid proof audit. One-pulse residuals, signed coordinates and controlled comparison."""
from clocks import measure
from root import adj, n2, flow, close, eye, kron, frame, assemble, herm, sqrt
from ports import shared
import numpy as np

rng = np.random.default_rng(40599)


def audit(U,F,P,A):
    d,m = len(F[0]),len(F)
    n,b = P.shape
    from root import components
    B,C = components(U,F,n)
    At,D,L,N = measure(U,F,P)
    E = kron(eye(d),P)
    J = sqrt(m)*np.hstack([kron(eye(d),c@P) for c in C])
    O = kron(adj(np.hstack(F))/sqrt(m),eye(b))
    Z = kron(eye(d),A)
    Y = eye(d*b)-Z@Z
    vals,V = np.linalg.eigh(Y)
    S = (V*np.sqrt(np.maximum(vals,0)))@adj(V)
    R = (U+adj(U))@E-2*E@Z
    T = U@E-E@Z-J@O
    dark = eye(d*b*m)-O@adj(O)
    errors = np.array([n2(R),n2(T),n2((U-eye(d*n))@J@dark),n2(adj(E)@J)])
    close(errors,[4*d*(D+n2(At-A)),d*(L+n2(At-A)),4*m*d*(m-1)*N,
                  d*m*n2(adj(P)@C@P)])
    close(U@J@O,J@O@Z-E@Y+T@Z+U@R-U@T)
    close(adj(U)@J@O,J@O@Z+E@Y+T@Z-R@Z-adj(U)@T)
    middle = eye(d*b*m)+O@(Z-eye(d*b))@adj(O)
    model = np.block([[Z,-S@adj(O)],[O@S,middle]])
    close(adj(model)@model,eye(len(model)))
    return np.sqrt(errors),model


def separated(U,F,P,A,steps):
    (r,l,h,w),model = audit(U,F,P,A)
    n,b = P.shape
    d,m = len(F[0]),len(F)
    # Visible plus private reference, retained through every control.
    hidden = model.shape[0]//d
    order = np.arange(d*hidden).reshape(m+1,d,b).transpose(1,0,2).ravel()
    target = model[np.ix_(order,order)]
    init = rng.normal(size=(2*d*b,2))+1j*rng.normal(size=(2*d*b,2))
    init /= sqrt(n2(init))
    x = kron(eye(2*d),P)@init
    y = kron(eye(2*d),eye(hidden)[:,:b])@init
    for _ in range(steps):
        gate = flow(herm(2*d),1.2)
        x = kron(gate,eye(n))@kron(eye(2),U)@x
        y = kron(gate,eye(hidden))@kron(eye(2),target)@y

    def trace_out(u):
        a = u.reshape(2*d,-1)
        return a@adj(a)
    tv = np.abs(np.linalg.eigvalsh(trace_out(x)-trace_out(y))).sum()/2
    k = 2*steps
    bound = k*(r+l+w)+k*(k-1)/2*(r+2*l+h)
    assert tv<min(1,bound)+2e-10
    return tv,bound


def main():
    for d in (2,3):
        F,_ = frame(d)
        b = 2
        Y = herm(b)
        _,Q = np.linalg.eigh(Y)
        for freqs in ([0.,1.],[1e-6,3.14159],[.55,2.2]):
            X = (Q*np.array(freqs)**2)@adj(Q)
            V,P,_ = shared(X,d)
            H = assemble(F,np.zeros((len(P),len(P))),V)
            A = (Q*np.cos(freqs))@adj(Q)
            for eps in (0.,1e-6,1e-4):
                U = flow(H+eps*herm(len(H)),1.)
                for steps in (1,3,5):
                    obs,limit = separated(U,F,P,A,steps)
                    if eps==0:
                        assert obs<1.1e-7
                    else:
                        assert limit<1 and obs>1e-10
            print(f"d={d}, frequencies {freqs}: last trace distance={obs:.7f}, bound={limit:.7f}.")
    print("54 record comparisons passed. Nontrivial bounds on all 36 perturbed trials.")
    print("Checked both signed recursions, measurement formulas and external reference. Synthetic only.")


if __name__ == '__main__':
    main()
