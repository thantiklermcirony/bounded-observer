"""Pair forecast inequalities and countermodels. No laboratory observations."""
from inside import kron,X,Z,I,solve,norm,vec,tr
import numpy as np
from math import sqrt
assert __debug__
rng=np.random.default_rng(4376)
def orth(d):
    q,r=np.linalg.qr(rng.normal(size=(d,d)))
    return q*np.sign(np.diag(r))

def check(U,V):
    d=len(U)
    u=np.eye(d)[:,0]
    H=(np.eye(d)+U)/2
    T=H@V
    seq=[u]
    for _ in range(88):
        seq.append(T@seq[-1])
    c=np.array([x[0] for x in seq])
    ideal=np.array([((1+1j)/2)**j for j in range(len(c))]).real
    a,b,z=c[1:4]
    eps=1+4*z
    assert eps>=-1e-12 and a>0
    assert z>=a*(a-1)+b*b/a-1e-12
    R=sqrt(8*max(0,eps))
    bound=(sqrt(R*R+2*R)+R/2)/2
    q=T@T-T+np.eye(d)/2
    assert max(norm(q@u),norm(q.T@u))<=bound+1e-8
    residual=np.convolve(c-ideal,[1,-2,2,-1,.25])[:len(c)]
    assert max(abs(residual[4:]))<=bound**2+1e-12
    total=100/9*max(bound**2,2*sqrt(max(0,eps))+eps/4)
    assert max(abs(c-ideal))<=total+1e-10
    return max(abs(c-ideal)),min(total,2)

def probes():
    for _ in range(300):
        d=int(rng.integers(3,12))
        U=orth(d)@np.diag(rng.uniform(.1,1,d))
        V=np.eye(d)
        V[1:,1:]=orth(d-1)@np.diag(rng.uniform(.1,1,d-1))
        check(U,V)
    for e in [.01,.001,.0001,.00001]:
        z=np.exp(1j*(np.pi/2+e))
        error,bound=check(np.array([[z.real,-z.imag],[z.imag,z.real]]),np.eye(2))
        print('angle shift',format(e,'.5f'),'max discrepancy n=0..88 / bound',
              format(error,'.8f'),format(bound,'.8f'))
    print('300 contraction models and four near rotations passed.')

def labels():
    # Distinct hidden supports for pure labels. The sign reads different qubits there.
    P,Q=(I+Z)/2,(I-Z)/2
    def three(a,b,c):return kron(a,kron(b,c))
    L1=three(P,I,I)
    L2=three(Q,I,I)*sqrt(3)
    A0=three(P,X,I)+three(Q,I,X)
    h0=-(three(P,Z,I)+3*three(Q,I,Z))/2
    flip=three(X,I,I)
    n=8
    def sup(fn):
        return np.column_stack([vec(fn(e.reshape(n,n))) for e in np.eye(n*n)])
    D=sup(lambda a:1j*(h0@a-a@h0)+flip@a@flip-a)
    F=D.copy()
    js=[]
    for l in [L1,L2]:
        k=l@l
        js.append(sup(lambda a:l@a@l))
        F+=js[-1]-sup(lambda a:(a@k+k@a)/2)
    for t in [0,1,1/3,2/3]:
        j=t*js[0]+(1-t)*js[1]
        k=t*(L1@L1)+(1-t)*(L2@L2)
        T=solve(j-F,j)
        c=np.vdot(vec(k@A0),T@T@T@vec(A0)).real/tr(k)
        if t==0 or t==1:
            assert abs(c+.25)<1e-12
        else:
            assert c>-.25+.001
        print('label weight',format(t,'.4f'),'third match',format((1+c)/2,'.8f'))
    for rate in [1,100,10000,1000000]:
        z=.8/3
        k=np.array([[1,z],[z,1]])
        T=solve(k+np.diag([-1j,2*rate-1j]),k)
        c=np.real((np.array([1,z])@T@T@T)[0])
        print('fast switch rate',rate,'intensity difference 1.6, third match',format((1+c)/2,'.10f'))
    assert abs(c+.25)<1e-6
if __name__=='__main__':
    probes()
    labels()
