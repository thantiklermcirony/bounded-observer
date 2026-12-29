"""Compare stationary KMS, physical Born probabilities and inappropriate flat norms."""
import numpy as np
from numpy.linalg import norm,solve
from inside import I,X,Z,A,B,vec,superop,kron,mul,ham,jump,noise
assert __debug__
rng=np.random.default_rng(3319)
def maxnorm(t):
    return np.linalg.svd(t,compute_uv=False)[0]
def example(locked,run):
    p=rng.uniform(.58,.95)
    prob=np.array([p,1-p])
    rho=kron(I/2,np.diag(prob))
    f=np.array([[0,1/np.sqrt(1-p)],[1/np.sqrt(p),0.]])
    # Gains are adjoints of the state updates. This one is balanced at rho, not trace.
    M=kron(I if locked else Z,f)
    N=kron(I,np.diag(rng.uniform(.1,.9,2)))
    J=jump(M)+jump(N)
    k=M.T@M+N.T@N
    assert norm(J.conj().T@vec(rho)-vec(rho@k))<1e-12
    h=kron(X,I)@k/2+(.0 if locked else .45)*kron(Z,I)
    D=ham(h)+noise(kron(I,f))*.25
    assert norm(D.conj().T@vec(rho))<1e-12
    K=mul(k)
    mu=np.trace(rho@k)
    T=solve(K-D,J)
    assert norm(T@vec(np.eye(4))-vec(np.eye(4)))<1e-12
    # Square root of the KMS metric in the basis of matrix units
    W=(np.outer(np.diag(rho),np.diag(rho))**.25).reshape(-1)
    S=np.sqrt(np.diag(K).real)
    def change(t):return (W[:,None]*t)/W[None,:]
    H=change(S[:,None]*solve(K-D,np.diag(S)))
    bare=J/np.outer(S,S)
    V=change(bare)
    U=2*H-np.eye(16)
    u=W*S*vec(A)/np.sqrt(mu)
    assert abs(norm(u)-1)<1e-11 and norm(V@u-u)<1e-11
    assert maxnorm(U)<1+1e-10 and maxnorm(V)<1+1e-10
    Jsharp=(J.conj().T*(W[None,:]**2))/(W[:,None]**2)
    double=np.block([[-K,J],[Jsharp,-K]])
    weights=np.tile(W,2)
    herm=(double*weights[:,None])/weights[None,:]
    assert norm(herm-herm.conj().T)<1e-11 and max(np.linalg.eigvalsh(herm))<1e-10
    s=vec(rho@k)/mu
    c=[]
    for n in range(1,10):
        Q=np.linalg.matrix_power(T,n)
        exact=np.vdot(s,mul(A)@Q@vec(A)).real
        reduced=np.vdot(u,np.linalg.matrix_power(H@V,n)@u).real
        assert abs(exact-reduced)<1e-11
        mass=0
        avg=0
        for i in [-1,1]:
            proj=(np.eye(4)+i*A)/2
            for j in [-1,1]:
                prob=np.vdot(vec(proj@(rho@k)@proj)/mu,Q@vec((np.eye(4)+j*A)/2)).real
                mass+=prob
                avg+=i*j*prob
                assert prob>=-1e-10
        assert abs(avg-exact)+abs(1-mass)<1e-10
        c.append(exact)
    if locked:
        assert max(abs(x-(((1+1j)/2)**n).real) for n,x in enumerate(c,1))<1e-11
    else:
        assert c[2]>-.25+1e-6
    if run==0:
        print('locked',locked,'p',round(float(p),6),'V norm flat / KMS',
              format(maxnorm(bare),'.6f'),format(maxnorm(V),'.6f'),
              'third match',format((1+c[2])/2,'.8f'))
    return maxnorm(bare)
mx=max(example(locked,i) for locked in [True,False] for i in range(60))
assert mx>2
print('120 devices, 1080 comparisons. Maximum raw flat norm',format(mx,'.6f'))
