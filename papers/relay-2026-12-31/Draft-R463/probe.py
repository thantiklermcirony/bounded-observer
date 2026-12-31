"""R463. Coherent phase tests and the cost of a missing phase reference."""
from math import exp
import numpy as np
from budget import capacity, close

rng = np.random.default_rng(463)
def random(n):
    return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))

def phase(V,a,j,z):
    F=V.copy()
    F[:,:a]*=z
    return np.linalg.matrix_power(F,j)[:,:a]

def coherence(F,R,G):
    return np.trace(F@R@G.conj().T)

def sample(V,a,j,R,M):
    # Frequency two with a protected third level or known opposite phases.
    # Frequency one with just one relative phase.
    ans=np.zeros(3,dtype=complex)
    reference=phase(V,a,j,1.)
    for z in np.exp(2j*np.pi*np.arange(M)/M):
        f=phase(V,a,j,z)
        g=phase(V,a,j,z.conjugate())
        m=phase(V,a,j,z*z)
        ans+=[coherence(f,R,g)/z**2,coherence(f,R,reference)/z,
              coherence(m,R,reference)/z**2]
    return ans/M

def routed(V,a,j,R,z):
    # Clock x data x dummy. Use diag(z,z^-1,1) unconditionally once.
    # Controlled swaps route it to data in P and to dummy in Q.
    D=len(V)
    I=np.eye(3)
    C=np.eye(D*9)
    C[9*a:,9*a:]=np.kron(np.eye(D-a),np.eye(9).reshape(3,3,3,3).swapaxes(0,1).reshape(9,9))
    W=np.kron(V,np.eye(9))@C@np.kron(np.eye(D),np.kron(np.diag([z,1/z,1]),I))@C
    rho=np.zeros((D,D),complex)
    rho[:a,:a]=R
    init=np.kron(np.array([1,1,0])/np.sqrt(2.),I[2])
    Y=np.linalg.matrix_power(W,j)
    final=Y@np.kron(rho,np.outer(init,init))@Y.conj().T
    return 2*np.einsum("abcadc->bd",final.reshape(D,3,3,D,3,3))[0,1]

def examples():
    n=bad=routes=0
    L=11
    for D in range(2,9):
        for a in range(1,D):
            V=np.linalg.qr(random(D))[0]
            R=random(a)
            R=R@R.conj().T
            R/=np.trace(R)
            S=V[a:,:a]
            for j in range(2,L+1):
                p=coherence(S,R,S).real
                opp,relative,missing=sample(V,a,j,R,2*L-1)
                close(opp,p)
                assert abs(relative)**2<=p+1.e-9
                close(missing,relative)
                if j==2:
                    close(relative,p)
                if abs(relative-p)>.0001:
                    bad+=1
                if j in (2,5) and D<=6:
                    z=np.exp(1j*(D+a)*.27)
                    close(routed(V,a,j,R,z),coherence(phase(V,a,j,z),R,phase(V,a,j,1/z)))
                    routes+=1
                S=V[a:,a:]@S
                n+=1
    assert bad>0
    print("phase contrasts",n,"three-level routing checks",routes)
    print("ordinary one-phase contrasts disagreeing by over .0001",bad)
    # Analytic counterexample. Balanced Hadamard clock.
    V=np.array([[1,1],[1,-1]],complex)/np.sqrt(2)
    v=sample(V,1,3,np.ones((1,1)),5)
    print("Hadamard clock at third tick",*[round(x.real,6) for x in v])
    close(v[0],.25)
    close(v[1],0.)

def bounds():
    m=12000
    print("mean for d<=50 with p<=.56",round(capacity(50,100,.56)/100,6))
    risk=exp(-m*.03**2/2)
    print("one-sided tail at gap .03",round(risk,7),"two tails",round(2*risk,7))
    assert 2*risk<.01
    # Consider one relative phase only.
    d=next(d for d in range(1,1000) if capacity(d,999,.501)>=.499+998*.499**2)
    print("one relative phase requires at least",d,"inactive levels")
    t=d-1
    assert (10**6*t-499000-998*499**2)**t*1000**999 < 499**999*(10**6*t)**t

if __name__=="__main__":
    examples()
    bounds()
