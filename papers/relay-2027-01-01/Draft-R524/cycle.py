"""Synthetic controller cycles and three-reading signs. No experimental inputs."""
from math import comb
from fractions import Fraction as F
import numpy as np


def memory(Q,pi,z,t):
    G=np.sign(z[None,:]-z[:,None])
    n=len(t)
    assert np.allclose(pi@Q,pi)
    assert np.allclose(pi,pi[t]) and np.all(z==z[t])
    v=pi[:,None]*Q
    assert np.allclose(v,v[t,:][:,t].T)
    m=(Q*G).sum(1)
    even=(m+m[t])/2
    odd=(m-m[t])/2
    W=(pi@(Q*G))@((Q*G)@np.ones(n))
    assert abs(W-pi@(odd**2-even**2))<1.e-10
    return W


def directed(L,p):
    n=2*L
    ages=np.arange(n)
    theta=(-ages)%n
    z=np.minimum(ages,theta)
    P=np.roll(np.eye(n),1,axis=1)
    r=np.ones(n)
    r[L]=(1-p)/((2*L-1)*p)
    mean=(1/r).sum()
    pi=1/(r*mean)
    Q=r[:,None]*(P-np.eye(n))
    assert np.allclose(pi@Q,0)
    assert np.allclose((pi[:,None]*Q)[theta,:][:,theta].T,pi[:,None]*Q)
    assert abs(pi[L]-p)<1.e-10
    assert abs(mean-(2*L-1)/(1-p))<1.e-9
    assert abs(memory(P,np.ones(n)/n,z,theta)-(1-2/L))<1e-10
    # Kinetic times, independently solving both killed equations
    def passage(start,goal):
        use=np.arange(n)!=goal
        out=np.zeros(n)
        out[use]=np.linalg.solve(-Q[use,:][:,use],np.ones(n-1))
        return out[start]
    T=passage(0,L)
    C=T+passage(L,0)
    assert abs(T-L)<1.e-9 and abs(C-mean)<1.e-9


def ordinary(L):
    n=L+1
    M=np.zeros((n,n))
    for i in range(L):
        M[i,i+1]=M[i+1,i]=1
    pi=M.sum(1)/M.sum()
    Q=M/M.sum(1)[:,None]
    assert abs(memory(Q,pi,np.arange(n),np.arange(n))+1/L)<1.e-10
    vals,v=np.linalg.eigh(M-np.diag(M.sum(1)))
    for dt in [.1,1.,4.]:
        A=(v*np.exp(vals*dt))@v.T
        for labels in [np.arange(n),np.arange(n)%3,np.arange(n)//2]:
            assert memory(A,np.ones(n)/n,labels,np.arange(n))<1e-9


def coherent():
    rng=np.random.default_rng(8524)
    count=0
    for n in (3,6,9):
        for _ in range(50):
            a=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
            U=a.T@a
            D=[np.diag([int(k%3==j) for k in range(n)]) for j in range(3)]
            g=np.sign(np.arange(3)[None,:]-np.arange(3)[:,None])
            mean=np.zeros((n,n),dtype=complex)
            W=0
            for i in range(3):
                for j in range(3):
                    A=D[j]@U@D[i]
                    mean+=g[i,j]*A.conj().T@A
                    for k in range(3):
                        W+=g[i,j]*g[j,k]*np.linalg.norm(D[k]@U@A)**2/n
            even=(mean+mean.conj())/2
            odd=(mean-mean.conj())/2
            assert abs(W-np.trace(odd@odd-even@even)/n)<1.e-10
            if n==3: assert W<=1e-10
            count+=1
    print(count,"three-reading quantum comparisons passed")


def tail(p):
    return sum(comb(12,i)*p**i*(1-p)**(12-i) for i in range(10,13))


if __name__=="__main__":
    for L in range(1,31):
        for p in (.1,.5,.75,.95):
            directed(L,p)
        ordinary(L)
    print("120 turn cycles, 30 ordinary chains and 270 sampled controls passed")
    coherent()
    null,alt=tail(F(51,100)),tail(F(11,12))
    print("12 trials, at least 10 aligned signs",f"null <= {float(null):.8f}",f"alternative {float(alt):.8f}")
    assert null<F(23,1000) and alt>F(92,100)
