"""Root and Control. Pure NumPy synthetic checks. No random inputs from devices."""
import numpy as np
from math import sqrt, sin, cos, pi

rng = np.random.default_rng(40501)
eye = np.eye
kron = np.kron


def adj(a):
    return a.conj().T


def n2(a):
    return float(np.vdot(a,a).real)


def close(a,b,tol=3e-10):
    np.testing.assert_allclose(a,b,atol=tol,rtol=tol)


def herm(n):
    u = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (u+adj(u))/(2*sqrt(n))


def flow(H,t):
    vals,R = np.linalg.eigh(H)
    return (R*np.exp(-1j*t*vals))@adj(R)


def frame(d):
    f = []
    for i in range(1,d):
        u = np.zeros(d)
        u[:i],u[i] = 1.,-i
        f.append(np.diag(u)*sqrt(d/(i*(i+1))))
        for j in range(i):
            a = np.outer(eye(d)[i],eye(d)[j])
            f.extend([(a+adj(a))*sqrt(d/2),1j*(a-adj(a))*sqrt(d/2)])
    F = np.array(f)
    m = len(F)
    T = np.einsum('iab,jbc,lca->ijl',F,F,F,optimize=True)/d
    close(T.reshape(m,-1) @ adj(T.reshape(m,-1)),(m-1)*eye(m))
    close(np.einsum('ijj->i',T),0)
    return F,T


def assemble(F,K,V):
    H = kron(eye(F.shape[-1]),K)
    for f,v in zip(F,V):
        H = H+kron(f,v)
    return H


def components(W,F,n):
    d = F.shape[-1]
    w = W.reshape(d,n,d,n)
    return np.trace(w,axis1=0,axis2=2)/d, np.einsum('jab,ahbk->jhk',F.conj(),w)/d


def squares(K,V,T,x):
    m,n,_ = V.shape
    S = np.sum(V@V,axis=0)
    mu = n2(V@x)
    product = V[:,None]@V[None,:]
    R = product - (mu/m)*eye(m)[:,:,None,None]*eye(n)
    J = K@V-V@K+np.einsum('ijk,jkab->iab',T,product)
    E = n2(R@x)
    var = n2((S-mu*eye(n))@x)
    delta = E+var+0.5*n2(J@x)
    close(delta,n2((product-eye(m)[:,:,None,None]*S/m)@x)
          +(1+1/m)*var+0.5*n2(J@x))
    assert n2((K@V-V@K)@x) <= (m+1)*delta+1e-10
    return mu,delta


def rates(F,H,x,t):
    n = len(x)
    m = len(F)
    W = flow(H,t)
    B,C = components(W,F,n)
    u = B@B@x
    blocks = C[:,None] @ C[None,:] @ x
    v = np.trace(blocks,axis1=0,axis2=1)
    y,z = u+v,u-v
    a = n2(B@x)
    f = n2(y)
    c = n2(u)+n2(B@C@x)
    close(f,n2(components(W@W,F,n)[0]@x))
    # Direct fresh pair agreement from the true hidden reduced state
    d = F.shape[-1]
    vis = W @ kron(eye(d),x)
    q = vis.reshape(d,n,d,-1)
    tau = np.einsum('aibc,ajbc->ij',q,q.conj())/d
    close(c,np.trace(B@tau@adj(B)))
    G = a+c-1-sqrt(f)
    k,r = 1-1/m,sqrt(f)
    E = n2(blocks-eye(m)[:,:,None,None]*v/m)
    lost = 1-n2(z)
    assert lost>=-3e-11
    err = 0 if r==0 else n2(y/r-z)
    close(k/4*(1-r)**2-G,E+(k+(2-k)*r)/4*lost+(2-k)*r/4*err)
    return np.array([a,f,c,G])


def star(m,g=1.,eta=0.):
    V = np.zeros((m,m+1,m+1),complex)
    for i in range(m):
        V[i,0,i+1] = V[i,i+1,0] = g/sqrt(m)
    V[0,0,0] = eta
    return V


def test_control(F,K,V,x,mu,delta):
    d,m,n = len(F[0]),len(F),len(K)
    r = mu/m
    P = x.shape[1]
    J = np.stack([x.ravel()]+[(v@x).ravel()/sqrt(r) for v in V],axis=1)
    assert np.linalg.norm(adj(J)@J-eye(m+1),2) <= sqrt((1+4*m)*delta)/r+1e-9
    H = assemble(F,K,V)
    # x is the positive square root in the stationary tests.
    Hg = kron(H,eye(P))-kron(eye(d*n),K.T)
    H0 = assemble(F,np.zeros((m+1,m+1)),star(m,sqrt(mu)))
    A = kron(eye(d),J)
    assert np.linalg.norm(Hg@A-A@H0,2) <= sqrt(d*(m+2)*delta/r)+1e-9
    for t in (.08,.6,1.5,4.1):
        a,f,c,G = rates(F,H,x,t)
        assert abs(a-cos(sqrt(mu)*t)**2) <= 2*delta*min(t**4/3,3*t*t/mu)+1e-9
        if delta<1e-18:
            u = cos(sqrt(mu)*t)
            close([a,c],[u*u,u**4+(1-u*u)*((m-1+u)/m)**2])


def drift(F,T):
    m=len(F)
    g=sqrt(7.)
    V=np.array([np.kron(np.diag([1.,g]),v) for v in star(m)])
    K=kron(np.array([[0.,1.],[1.,0.]]),np.diag([1.]+[g]*m))
    x=eye(len(K))[:,0:1]
    mu,delta=squares(K,V,T,x)
    close([mu,delta],[1.,0.])
    a=rates(F,assemble(F,K,V),x,pi/2)[0]
    close(a,1.)
    print(f"d={F.shape[-1]} moving root: delta=0, true agreement={a:.6f}, stationary prediction=0.")


def demo():
    checks=0
    for d in (2,3,4):
        F,T=frame(d)
        m=len(F)
        drift(F,T)
        for it in range(16):
            n=it%4+2
            K=herm(n)
            V=np.array([herm(n) for i in range(m)])/sqrt(m)
            x=herm(n)
            x/=np.linalg.norm(x)
            mu,delta=squares(K,V,T,x)
            H=assemble(F,K,V)
            k=1-1/m
            for t in (.04,.3,1.4,-.08):
                rates(F,H,x,t)
                checks+=1
            # Even Richardson estimate removes fifth- and sixth-order bias.
            def estimate(t):
                return (rates(F,H,x,t)[-1]+rates(F,H,x,-t)[-1])/(2*t**4)
            observed=(4*estimate(.0125)-estimate(.025))/3
            close(observed,k*mu**2-delta,2e-5)
            if it<3:
                test_control(F,K,V,eye(n)/sqrt(n),*squares(K,V,T,eye(n)/sqrt(n)))
        K=np.zeros((m+1,m+1))
        x=np.diag([1.]+[0.]*m)
        for eta in (0.,.03,.003,.0003):
            V=star(m,sqrt(1-eta**2),eta)
            mu,delta=squares(K,V,T,x)
            close(mu,1.)
            test_control(F,K,V,x,mu,delta)
            if eta==0: close(delta,0.)
        print(f"d={d}: fourth-order expansion, exact star, stationary and perturbed bounds passed.")
    print(f"Finite-time identity at {checks} generic settings. 48 independent coefficient estimates.")
    print("All examples synthetic.")


if __name__ == "__main__":
    demo()
