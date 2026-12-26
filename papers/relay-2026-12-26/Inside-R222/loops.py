"""R222, closed routes with unknown internal frames. No external input."""
from math import sqrt, sin, asin, ceil, pi
from itertools import combinations
import numpy as np
from scipy.linalg import expm

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def check(x,y):
    assert np.max(np.abs(x-y)) < 3e-11

def dag(A):
    return A.conj().T

def ring_model(N,edges,j):
    """One stored end per directed incidence, then inaccessible padded ends."""
    dim=edges[0][2].shape[0]
    s=sin(pi/(4*j+2))
    if abs(s-.5)<1e-14:s=.5
    deg=np.zeros(N,int)
    for a,b,_ in edges:
        deg[a]+=1
        deg[b]+=1
    assert np.all(s*deg<=1)
    pads=np.where(s*deg<1)[0]
    size=2*dim*(len(edges)+len(pads))
    S=np.zeros((size,size),complex)
    E=[np.zeros((size,dim),complex) for _ in range(N)]
    for t,(a,b,U) in enumerate(edges):
        A=slice(2*t*dim,(2*t+1)*dim)
        B=slice((2*t+1)*dim,(2*t+2)*dim)
        S[B,A]=U
        S[A,B]=dag(U)
        E[a][A,:]=sqrt(s)*np.eye(dim)
        E[b][B,:]=sqrt(s)*np.eye(dim)
    for t,a in enumerate(pads,len(edges)):
        A=slice(2*t*dim,(2*t+1)*dim)
        B=slice((2*t+1)*dim,(2*t+2)*dim)
        S[B,A]=S[A,B]=np.eye(dim)
        E[a][A,:]=sqrt(1-s*deg[a])*np.eye(dim)
    check(S@S,np.eye(size))
    check(S,dag(S))
    union=np.hstack(E)
    check(dag(union)@union,np.eye(N*dim))
    return S,E

def route(S,E,j,path):
    """Propagate all input columns. Every free step is forward."""
    V=-1j*S
    f=E[path[0]].copy()
    def flip(a,v):
        return v-2*E[a]@(dag(E[a])@v)
    for a,b in zip(path,path[1:]):
        f=V@f
        for _ in range(j):
            f=V@flip(a,V@flip(b,f))
        check(E[b]@(dag(E[b])@f),f)
    return dag(E[path[-1]])@f

def detect(U):
    return 1-abs(np.trace(U)/len(U))**2

def basic():
    N,d=7,2
    I=np.eye(d)
    Z=np.diag([1.,-1.])
    theta=.71
    twist=expm(1j*theta*Z)
    plain=[(a,(a+1)%N,I) for a in range(N)]
    curved=[(a,b,expm(1j*theta*Z/N)) for a,b,_ in plain]
    S0,E0=ring_model(N,plain,1)
    S,E=ring_model(N,curved,1)
    path=list(range(N))+[0]
    F=route(S,E,1,path)
    check(F,(-1j)**N*twist)
    check(route(S,E,1,path[::-1])@F,(-1.)**N*I)
    check(detect(F),sin(theta)**2)
    check(detect(route(S0,E0,1,path)),0.)
    U=curved[0][2]
    # Every proper nonempty subset has a dictionary, depending on the cut.
    count=0
    for k in range(1,N):
        for subset in combinations(range(N),k):
            cut=next(i for i in range(N) if i not in subset)
            frames={i:np.linalg.matrix_power(U,(i-cut)%N) for i in subset}
            A=np.hstack([E[i]@frames[i] for i in subset])
            B=np.hstack([E0[i] for i in subset])
            check(dag(A)@A,dag(B)@B)
            check(dag(A)@S@A,dag(B)@S0@B)
            count+=1
    assert count==2**N-2
    for t in (.12,1.1,3.4):
        Y=expm(-1j*t*S)
        for a in range(N):
            check(dag(E[a])@Y@E[a],np.cos(t)*I)
    discrepancy=np.linalg.norm(S-S0,2)
    check(discrepancy,2*sin(theta/(2*N)))
    print(f"Ring {N}, all {count} proper nonempty subsets matched in their own frames.")
    print("Uniform edge error %.8f, full return rejection %.8f"%(discrepancy,detect(F)))

def branching():
    I=np.eye(2)
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    V,W=expm(1j*pi*X/4),expm(1j*pi*Z/4)
    p=[0,1,2,0]
    q=[0,3,4,0]
    for second,goal in [(W,.75),(V,0.)]:
        graph=[(0,1,I),(1,2,I),(2,0,V),(0,3,I),(3,4,I),(4,0,second)]
        S,E=ring_model(5,graph,3)
        A,B=route(S,E,3,p),route(S,E,3,q)
        check(detect(A),.5)
        check(detect(B),.5)
        route_order=q[::-1]+p[::-1][1:]+q[1:]+p[1:]
        R=route(S,E,3,route_order)
        check(R,V@second@dag(V)@dag(second))
        check(detect(R),goal)
        print("Two individual loops %.6f %.6f, commutator %.6f"%
              (detect(A),detect(B),abs(detect(R))))

def amplification():
    # One altered eigenlabel. The same formula applies to an arbitrary
    # conjugation, since the launch has maximally mixed particle marginal.
    for dim in (2,7,64,256):
        worst=1.
        for eta in (.01,.13,.6,1.,1.99,2.):
            a=2*asin(eta/2)
            K,M=ceil(4/eta),ceil(4*sqrt(dim))
            z=np.exp(1j*np.arange(1,K+1)*a)
            sep=abs(1-z)**2
            p=(dim-1)*sep/dim**2
            assert np.mean(sep)>=1-1e-13
            assert np.mean(sep>=.5)>=1/7
            beta=np.arcsin(np.sqrt(np.clip(p,0,1)))
            frac=.5*p+.5*np.mean(np.sin(np.outer(beta,2*np.arange(M)+1))**2,axis=1)
            assert np.mean(frac)>=1/56
            assert (1-np.mean(frac))**64<1/3
            worst=min(worst,np.mean(frac))
        print("d=%d minimum one-round detection on six alternatives %.7f"%(dim,worst))
    # Cross-check signed reflection product on the actual bipartite state.
    d=3
    v=np.eye(d).ravel()/sqrt(d)
    R=np.eye(d*d)-2*np.outer(v,v)
    U=np.kron(np.diag([1.,np.exp(.52j),np.exp(-.87j)]),np.eye(d))
    y=U@v
    beta=asin(sqrt(1-abs(np.vdot(v,y))**2))
    for h in range(10):
        check(1-abs(np.vdot(v,y))**2,sin((2*h+1)*beta)**2)
        y=U@R@dag(U)@R@y

def alias():
    # D=5, k=1 positive time. Both energy laws agree at that time.
    levels=np.array([-1.,-.55,-.3,.6,1.25])
    p=np.ones(5)/5
    A=np.array([np.ones(5),np.cos(levels),np.sin(levels)])
    h=np.linalg.svd(A,full_matrices=True)[2][-1]
    assert min(p-.1*abs(h))>0
    diff=lambda t:abs(.2*h@np.exp(-1j*t*levels))
    assert diff(1)<1e-13 and diff(2)>1e-5
    print("Single sample matched. Second sample splits the two labels.")
if __name__=="__main__":
    basic()
    branching()
    amplification()
    alias()
    print("All loop checks passed.")
