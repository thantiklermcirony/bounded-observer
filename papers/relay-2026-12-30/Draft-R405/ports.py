"""Synthetic experiments with actual pairs and multiple shared preparations."""
import numpy as np
from root import (frame, herm, adj, eye, kron, n2, close, flow, assemble, components,
                  squares, sqrt, pi, star)


def shared(M,d):
    b = len(M)
    e,v = np.linalg.eigh(M)
    assert min(e)>-1e-10
    W = (v*np.sqrt(np.maximum(0,e)))@adj(v)
    V = np.array([kron(a,W) for a in star(d*d-1)])
    return V, eye(b*d*d)[:,:b], (v,np.sqrt(np.maximum(0,e)))


def binary(F,H,x,t):
    d,n = len(F[0]),len(x)
    m = d*d-1
    # Direct coherent Bell measurement with reference first.
    Q = kron(eye(d).reshape(-1,1)/sqrt(d),eye(n))
    phi = Q@x
    W = flow(H,t)
    R = kron(eye(d),W)
    yes = adj(Q)@R@phi
    u = adj(Q)@R@Q@yes
    v = adj(Q)@R@(R@phi-Q@yes)
    a,f,U,V,e = map(n2,[yes,u+v,u,v,u-v])
    close(e,2*(U+V)-f)
    B,C = components(W,F,n)
    blocks = C[:,None]@C[None,:]@x
    close(v,np.trace(blocks,axis1=0,axis2=1))
    c = n2(B@yes)+n2(B@C@x)
    close(n2(blocks-eye(m)[:,:,None,None]*v/m),U-a-c+1-V/m)
    return a,f,V,e


def single():
    for d in (2,3):
        F,T = frame(d)
        for n in (3,6):
            H = herm(n*d)
            for t in (.16,.7,2.5):
                binary(F,H,eye(n)/sqrt(n),t)
    print("Direct binary Bell projectors: 12 generic checks, including mixed preparations.")
    F,T = frame(2)
    m = len(F)
    for shift,hop in [(1.,0.),(0.,1.),(.6,.8)]:
        L = np.array([[shift,hop],[hop,-.7]])
        D = np.zeros((3,3))
        D[0,1] = D[1,0] = 1
        D[1:,1:] = L
        K = np.zeros((7,7))
        K[1:,1:] = kron(L,eye(m))
        V = np.pad(star(m),((0,0),(0,3),(0,3)))
        x = eye(7)[:,:1]
        mu,delta = squares(K,V,T,x)
        close([mu,delta],[1,.5])
        H = assemble(F,K,V)
        for t in (1.,.23,.003):
            a,f,p,e = binary(F,H,x,t)
            W = flow(D,t)
            close(p,abs((W@W)[0,0]-W[0,0]**2)**2)
            Q = np.array([eye(3)[0],W[:,0],(W@W)[:,0]]).T
            close((1-a)**2-p,np.linalg.det(adj(Q)@Q))
            u = 1-(a+sqrt(p))**2
            v = f-(a-sqrt(p))**2
            close(u+v,1-e)
            assert min(u,v)>-2e-10
        close([u/t**4,v/t**4],[hop**2,shift**2],.0004)
        print(f"Same mu=1, deficit=0.5. Propagation {hop**2:.2f}, phase {shift**2:.2f} verified.")
    vals = 2*pi*np.array([0,1,1/sqrt(2)])
    q = []
    for t in (1,sqrt(2),sqrt(3)):
        z = np.exp(-1j*t*(vals-vals.mean()))
        q.append(n2(np.linalg.det(np.stack([z**i for i in range(3)])/sqrt(3))))
    assert max(q[:2])<1e-24 and q[2]>.001
    print(f"Three-energy alias determinants: zero, zero, {q[-1]:.7f}.")


def multi():
    count = 0
    for d,b in [(2,2),(2,4),(3,3)]:
        F,T = frame(d)
        m = len(F)
        Y = herm(b)
        for M in (Y@Y, eye(b)-np.ones((b,b))/b):
            V,P,(v,w) = shared(M,d)
            n = len(P)
            for noise in (0.,.05):
                K = np.zeros((n,n),complex)
                K[b:,b:] = noise*herm(n-b)
                pert = V+noise*np.array([herm(n) for _ in range(m)])
                S = np.sum(pert@pert,axis=0)
                M0 = adj(P)@S@P
                H = assemble(F,K,pert)
                for i in range(b):
                    x = P[:,i:i+1]
                    mu,delta = squares(K,pert,T,x)
                    R = n2(M0[:,i])-mu**2
                    slack = delta-(1+1/m)*R
                    assert slack>=-1e-10
                    if noise==0:
                        close(slack,0.)
                    else:
                        assert slack>1e-6
                    count += 1
                for t in (.16,.83,1.93):
                    B,_ = components(flow(H,t),F,n)
                    if noise==0:
                        close(B@P,P@(v*np.cos(w*t))@adj(v))
                B,_ = components(flow(H,.0007),F,n)
                off = lambda X: X-np.diag(np.diag(X))
                close(-2*off(adj(P)@B@P)/.0007**2,off(M0),.001)
    print(f"Shared transport: {count} port checks. Singular matrices, complex weights and perturbed controls passed.")
    print("Qubit at R=1/2: separate-site gamma=5/12, common-port upper limit=0.")
    close((2/3-1/4,2/3-4/3/2),(5/12,0.))


if __name__ == '__main__':
    single()
    multi()
