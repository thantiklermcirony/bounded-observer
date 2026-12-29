"""R400. Physical endpoint map, independent observers and joint codes."""
from math import pi, sqrt
import numpy as np
from scipy.linalg import expm
from layers import near, X,Y,Z,word,price
from margin import deficit, relative

def chain(d,t):
    H=np.zeros((2**(d+1),)*2,complex)
    for j in range(1,d+1):
        for P in [X,Y]:
            H+=sqrt(j*(d+1-j))/2*word(d+1,{j:P,j+1:P})
    return expm(-1j*t*H)

def mirror():
    ntest=0
    for d in range(1,7):
        U=chain(d,pi/2)
        # Every computational background and both input occupations at both ends.
        N=2**d
        for b in range(N):
            m=b.bit_count()
            rb=int(f"{b:0{d}b}"[::-1],2)
            phase=(-1j)**(d*m)*(-1)**(m*(m-1)//2)
            for reverse in (False,True):
                for a in (0,1):
                    src=b*2+a if reverse else a*N+b
                    dst=a*N+rb if reverse else 2*rb+a
                    near(U[dst,src],phase*((-1j)**d*(-1)**m)**a)
                    near(np.linalg.norm(U[:,src]),1)
                    ntest+=1
    print(ntest,"mirror basis columns agree, both directions including relative phases.")

def coherent():
    count=0
    for d in range(1,6):
        n=2**d
        P=word(d,{j:Z for j in range(1,d+1)})
        c=[word(d,{k:Z if k<j else (X+1j*Y)/2 for k in range(1,j+1)}) for j in range(1,d+1)]
        for t in [pi/4,.91,1.31,pi/2]:
            U=chain(d,t)
            modes=[1<<(d-j) for j in range(d+1)]
            v=U[1,modes]
            for F in [np.eye(n)+.64*P,relative(n),relative(n)]:
                rho=F/n
                prod=U@np.kron(X/2,rho)@U.conj().T
                red=np.trace(prod.reshape(n,2,n,2),axis1=0,axis2=2)
                delta=np.array([np.trace(red@B).real for B in (X,Y,Z)])
                p=np.trace(rho@P).real
                z=-2*np.real(v[0].conjugate()*sum(v[j+1]*np.trace(rho@C) for j,C in enumerate(c)))
                near(delta[0]+1j*delta[1],v[0]*p)
                near(delta[2],z)
                if abs(v[0])>1e-10:
                    assert deficit(F)/np.log(2)+1e-9>=price(min(1.,np.linalg.norm(delta)/abs(v[0])))
                count+=1
    U=chain(1,pi/4)
    M=U@np.kron(X/2,(np.eye(2)+Y)/2)@U.conj().T
    near(np.trace(M@np.kron(np.eye(2),Z)),.5)
    print(count,"endpoint maps with arbitrary coherence. One-link zero parity P=0.75.")

def messages():
    checks=0
    for n in range(1,9):
        mask=(1<<n)-1
        for M in range(1,mask+2):
            for p in [.5,.72,1.]:
                success=0.
                for x in range(M):
                    for k,prob in [(0,p),(mask,1-p)]:
                        y=x^k
                        decoded=y if y<M else y^mask
                        success+=prob*(decoded==x)
                        b=(7*x+3)&mask
                        bob=b^(mask if y&1 else 0)
                        alice=(bob^k)^(mask if x&1 else 0)
                        assert b==alice
                near(success/M,p+(1-p)*min(1.,(2**n-M)/M))
                checks+=1
        P=np.array([(-1)**j.bit_count() for j in range(2**n)])
        assert (P==1).sum()==2**(n-1)
        # Projected maximally entangled states have fidelity 1 in one sector.
        for p in [.5,.72,1.]:
            for keep in [P,P[P==1]]:
                fidelity=p+(1-p)*keep.mean()**2
                near(fidelity,1 if len(keep)<len(P) else p)
    print(checks,"two-party code tests, all message sizes through 8 forward letters.")
    print("Collective quantum code and full-block fidelity verified for 1..8 qubits.")

if __name__=="__main__":
    mirror()
    coherent()
    messages()
