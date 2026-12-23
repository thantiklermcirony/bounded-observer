"""Reconstruct the constant visible controls and check the general autonomous law."""
from math import pi,sqrt,cos,sin
from itertools import product
import numpy as np
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
I=np.eye(2)
plus=np.array([1.,1.])/sqrt(2)
minus=Z@plus
g=1/(2*sqrt(3))
T=sqrt(3)/2
def kron(*args):
    r=1.
    for a in args:r=np.kron(r,a)
    return r
def ev(F,t):
    w,U=np.linalg.eigh(F)
    return (U*np.exp(2j*pi*t*w))@U.conj().T
def close(a,b,tol=1e-11):
    assert abs(np.asarray(a)-b).max()<tol
def ops(shared):
    return kron(Z,I),kron(X,I) if shared else kron(I,Z)
def G(S,L,q=g):
    return (kron(Z,I,S+L)+kron(I,Z,S-L))/4+q*kron(kron(X,I)-kron(I,X),np.eye(len(S)))
def recover(shared,q):
    # Restore all five qubits including idle site Y from the fresh example.
    S,L=ops(shared)
    x,y,z=np.array(list(product([1,-1],repeat=3))).T
    d=kron(np.diag((1+x+y*z)/4),np.eye(4))
    F=d+(kron(np.diag(x+z),S)+kron(np.diag(x-z),L))/4
    drive=q*kron(kron(X,I,I)-kron(I,I,X),np.eye(4))
    return F-d+drive
def ket(a,b,d):
    return kron(a[:,None],b[:,None],np.eye(d))
def gates(U):
    d=len(U)//4
    return [ket(a,b,d).conj().T@U@ket(plus,plus,d) for a,b in product([plus,minus],repeat=2)]
def f(t,q):
    R=sqrt(.25+q*q)
    a,b=2*pi*t*q,2*pi*t*R
    return sin(a)*cos(b)-q/R*cos(a)*sin(b)
def channel(U):
    d=len(U)//4
    V=U.reshape(4,d,4,d)
    return np.einsum("ahbi,chdi->acbd",V,V.conj()).reshape(16,16)/d
def run():
    for mode in (False,True):
        A=recover(mode,g)
        close(np.linalg.eigvalsh(A),np.repeat([-3*g,-g,g,3*g],8))
        U=ev(A,T)
        close(U@U,-np.eye(32))
        initial=kron(plus[:,None],I,plus[:,None],np.eye(4))
        b=minus if mode else plus
        target=kron(b[:,None],I,b[:,None],1j*ops(mode)[0]@ops(mode)[1])
        close(U@initial,target)
    print("Two full 32 by 32 matrices. Both full spectra, arbitrary inputs on Y and hidden sites, full return at 2T.")
    print("g %.9f   T %.9f   width times T %.9f"%(g,T,6*g*T))
    W=(kron(X,I)+kron(I,X))/2
    P=kron(Z,Z)
    n=0
    for q,t in product([0,.01,.15,g,1,2.7],list(np.linspace(0,2,20))+[T]):
        U,V=[ev(G(*ops(m),q),t) for m in (False,True)]
        R=sqrt(.25+q*q)
        for m in (False,True):
            close(np.linalg.eigvalsh(G(*ops(m),q)),np.repeat([-R-q,-R+q,R-q,R+q],4))
        close(channel(V)-channel(U),f(t,q)**2*(kron(P@W,P@W)-kron(W,W)))
        n+=1
    print(n,"full reduced channel comparisons and two spectra at each setting.")
    print("t/T    separate --    shared --    one flipped (both models)   best guess")
    for a in [0,.25,.5,.75,1,1.25,1.5,1.75,2]:
        p=sin(pi*a/2)**2
        for m in (False,True):
            K=gates(ev(G(*ops(m)),a*T))
            v=[np.trace(L.conj().T@L).real/4 for L in K]
            close(v[3],m*p**3)
            close(v[1]+v[2],3*p*(1-p))
            close(v[0],(1-p)**3+(1-m)*p**3)
        print("%4.2f   %.9f    %.9f    %.9f                   %.9f"%(a,0,p**3,3*p*(1-p),(1+p**3)/2))
    rng=np.random.default_rng(4301)
    n=0
    for d in (1,2,3,4,7,9):
        def inv():
            w=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            return (w*rng.choice([-1,1],d))@w.conj().T
        for _ in range(5):
            S,L=inv(),inv()
            C=(S@L+L@S)/2
            D=(S@L-L@S)/2
            H=G(S,L)
            K=gates(ev(H,T))
            for a,b in zip(K,[1j*C,0,0,1j*D]):close(a,b)
            close(ev(H,2*T),-np.eye(4*d))
            for q,t in rng.uniform(.02,2,(4,2)):
                R=sqrt(.25+q*q)
                A=G(S,L,q)
                close(np.linalg.eigvalsh(A),np.repeat([-R-q,-R+q,R-q,R+q],d))
                close(gates(ev(A,t))[3],-1j*f(t,q)*D)
                n+=1
    print(n,"general involution tests of the signed transition matrix and spectrum.")
    for n in range(1,7):
        for m in range(n):
            t=sqrt(n*n-(m+.5)**2)
            q=(m+.5)/(2*t)
            close(f(t,q)**2,1)
            assert t>T-1e-12
            assert 2*t*(sqrt(.25+q*q)+q)>=1.5-1e-12
    print("21 exact resonance settings checked numerically.")
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
