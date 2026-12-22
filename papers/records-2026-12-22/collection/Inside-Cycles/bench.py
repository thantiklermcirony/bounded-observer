"""Tensor calculations, probe basis as in Dual.lean. No experimental samples."""
import numpy as np
from scipy.linalg import expm,block_diag
from math import pi,sin,sqrt,sinh,cosh

def same(a,b):
    np.testing.assert_allclose(a,b,atol=3e-11,rtol=1e-10)

def run(n):
    I=np.eye(n**3)
    U=np.kron(np.eye(n),np.eye(n).reshape(-1,1)/sqrt(n))
    S=I.reshape(n,n,n,-1).swapaxes(0,2).reshape(I.shape)
    V=S@U
    P,Q=U@U.T,V@V.T
    same(U.T@V,np.eye(n)/n)
    def three(a,b,t):
        R=expm(-1j*t*(a*P+b*Q+0.637*I))
        def prob(M,N):
            out=M.T@R@N
            z=np.vdot(out,out).real/len(out)
            same(out.conj().T@out,z*np.eye(len(out)))
            return z
        same(prob(U,V),prob(V,U))
        return np.array([prob(V,U),1-prob(U,U),1-prob(V,V)])
    def estimate(row,sign=1):
        q,A,B=row
        return q-sign*sqrt(abs(A*B))

    X=np.array([[0,1],[1,0]])
    O=np.kron(X,I)
    C=block_diag(I,S)
    L=block_diag(U,U)
    K=P+Q-I
    H=np.kron(X,K)
    x=1/n
    same(C@C,np.eye(2*n**3))
    same(K@U,x*V)
    same(K@V,x*U)
    for t in (0.41,1.21,3*pi,6*pi):
        D=C@expm(-1j*t*H)@C
        same(D.conj().T@D,np.eye(2*n**3))
        same(D@L,L@np.kron(expm(-1j*t*x*X),np.eye(n)))
        if t==1.21:
            bad=C@expm(-1j*t*(H+O))@C@L
            assert np.linalg.norm(bad-L@(L.T@bad))>0.01
    for s in (0.4,2.0,4.1):
        rho=C@expm(-s*H)@C
        z=2*n*cosh(s*x)+(n**3-2*n)*cosh(s)
        same(np.trace(rho),2*z)
        m=np.trace(O@rho)/(2*z)
        same(m,(n*n*sinh(s)-2*n*sinh(s*x))/z)
        assert m>0
    t=1.21
    d=sqrt((0.25-x*x)/(1-x*x))
    W=K+d*(P-Q)
    psi=(C@expm(-1j*t*np.kron(X,W))@C@L)[:,:n]
    flip=np.linalg.norm(psi[n**3:])**2/n
    leak=np.linalg.norm(psi-L@(L.T@psi))**2/n
    same(flip,sin(t/2)**2)
    same(leak,d*d*(1-x*x)*flip/0.25)
    a,b=0.74,1.22
    mix=sum(w*three(a*c,b*c,t0)
            for w,t0,c in [(0.2,0.44,1),(0.5,2.5,1),(0.3,1.9,0.8)])
    same(estimate(mix),x*x)
    wrong=three(-a,b,t)
    same(estimate(wrong,-1),x*x)
    assert estimate(wrong)<x*x
    drift=(three(a,b,t)+three(b,a,t))/2
    assert estimate(drift)<x*x
    if n==2:
        same(estimate((three(0,1,pi)+three(1,0,pi))/2),-1/8)
    print(f'{n} {d:.7f} {flip:.7f} {leak:.7f} {estimate(mix):.7f} {estimate(drift):.7f} {m:.7f}')

if __name__=='__main__':
    print('n imbalance flip leakage recovered_p ratio_drift_p unrestricted_m_at_4.1')
    for n in (2,3,4):
        run(n)
    print('Every column restored at all four sample times. Uncentered pulse fails.')
    print('First and second flip probabilities at 6 pi and 3 pi')
    for n,F,G in [(2,0,1),(3,0,0),(4,1,0.5)]:
        same(sin(6*pi/n)**2,F)
        same(sin(3*pi/n)**2,G)
        print(n,F,G)
    print('PASS')
