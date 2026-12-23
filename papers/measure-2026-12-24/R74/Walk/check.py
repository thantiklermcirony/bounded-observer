"""Moving-clock diagnostics. Exact ladder checks and small direct dynamics."""
from itertools import combinations
from fractions import Fraction as F
from math import comb,pi,sqrt,sin,cos
import numpy as np
from scipy.linalg import expm
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply

def paths(m):
    return sorted(combinations(range(2*m),m),key=sum,reverse=True)
def moves(m,words):
    ix={x:k for k,x in enumerate(words)}
    for k,x in enumerate(words):
        for j in x:
            if j==0 or j-1 in x:continue
            y=tuple(t if t!=j else t-1 for t in x)
            yield k,ix[y],j
def ladder(m):
    words=paths(m)
    r=len(words)
    M=m*m
    rank=np.array([sum(words[0])-sum(x) for x in words])
    U=np.zeros((r,r))
    for k,l,j in moves(m,words):
        U[l,k]=sqrt(j*(2*m-j))
    assert np.max(abs(U.T@U-U@U.T-np.diag(M-2*rank)))<1e-11
    for t in [0.3,pi/4,1.31,pi/2]:
        v=expm(-1j*t*(U+U.T))[:,0]
        p=np.bincount(rank,abs(v)**2)
        theory=np.array([comb(M,k)*sin(t)**(2*k)*cos(t)**(2*M-2*k) for k in range(M+1)])
        assert max(abs(p-theory))<1e-11
        assert max(abs((v*1j**rank).imag))<1e-12
        for k,l,j in moves(m,words):
            assert abs((v[k]*v[l].conjugate()).real)<1e-12
    # Remove all calibration. Does the uniform chain still transfer at pi/2?
    W=(U>0).astype(float)
    p=abs(expm(-1j*pi/2*(W+W.T))[-1,0])**2
    assert p<0.8
    print("m=%d  cuts=%d  rank law, local means and exact-time transfer passed. Uniform weights %.9f"%(m,r,p))

def dress():
    m=3
    n=2*m
    words=paths(m)
    D=2**n
    eye=np.eye(D,dtype=complex)
    V={0:eye}
    rng=np.random.default_rng(742)
    H=np.zeros((len(words)*D,)*2,dtype=complex)
    def block(k):return slice(k*D,(k+1)*D)
    gates={}
    tests=0
    for k,l,j in moves(m,words):
        # A pair gate depends only on the bond and local height.
        h=2*sum(i<j for i in words[k])-j
        if (j,h) not in gates:
            gen=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            G=expm(0.25j*(gen+gen.conj().T))
            gates[j,h]=np.kron(np.eye(2**(j-1)),np.kron(G,np.eye(2**(n-1-j))))
        g=gates[j,h]
        new=g@V[k]
        if l in V:
            assert np.linalg.norm(new-V[l])<1e-11
            tests+=1
        V[l]=new
        H[block(l),block(k)]=sqrt(j*(n-j))*g
        H[block(k),block(l)]=sqrt(j*(n-j))*g.conj().T
    assert len(gates)==m*m and tests>0
    vec=rng.normal(size=D)+1j*rng.normal(size=D)
    vec/=np.linalg.norm(vec)
    init=np.zeros(len(H),dtype=complex)
    init[:D]=vec
    aim=V[len(words)-1]@vec
    result=expm_multiply(csr_matrix(-1j*pi/2*H),init)
    assert np.linalg.norm(result[-D:]-(-1j)**(m*m)*aim)<1e-11
    assert abs(np.vdot(aim,vec))<0.9
    print("Direct dressed evolution, dimension %d, %d local gates, %d repeated arrivals, target norm error <1e-11."%(len(H),len(gates),tests))

def transfer(m):
    N=2*m
    gen=np.zeros((N,N))
    for j in range(1,N):
        gen[j-1,j]=gen[j,j-1]=sqrt(j*(N-j))
    out=expm(-1j*pi/2*gen)
    assert np.max(abs(out-(-1j)**(N-1)*np.eye(N)[::-1]))<1e-11
    assert abs(abs(np.linalg.det(out[m:,:m]))**2-1)<1e-10
    B=F(1,1024)
    rate=B/(12*m)
    for s in range(64):
        ids=[j for j in range(1,N) if j%64==s]
        assert len(ids)<=3 and len(ids)*rate*m<=B/4
        assert all(j*(N-j)<=m*m for j in ids)
    t=pi/(2*float(rate))
    sd=sqrt(2)*float(rate)*m
    assert abs(sd*t-pi*m/sqrt(2))<1e-10
    print("m=%d  gamma=%s  T=%.6f  paired rms=%.10f  rms*T=%.8f"%(m,rate,t,sd,sd*t))

for m in (2,3,4,5):ladder(m)
dress()
for m in (18,32,64,96):transfer(m)
print("Exact scalar coefficients checked as rational budgets. Dynamics are floating-point diagnostics.")
