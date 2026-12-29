"""R365. Interaction distance, cut prices, controlled weak signals. NumPy only."""
from itertools import combinations,product
from math import pi,sin,cos,factorial
import numpy as np

I,X,Y,Z = (np.array(m,complex) for m in ([[1,0],[0,1]],[[0,1],[1,0]],
                                             [[0,-1j],[1j,0]],[[1,0],[0,-1]]))
pauli = [I,X,Y,Z]
def tensor(blocks):
    x=np.eye(1)
    for b in blocks:
        x=np.kron(x,b)
    return x

def string(s):
    return tensor([pauli["IXYZ".index(l)] for l in s])

def evolve(H,t):
    a,V=np.linalg.eigh(H)
    return (V*np.exp(-1j*t*a))@V.conj().T

def check_weights():
    # All labelled simple graphs through 5 sites with a fixed positive price per pair.
    count=0
    for n in range(2,6):
        pairs=list(combinations(range(n),2))
        for flags in product([0,1],repeat=len(pairs)):
            edges=[(i,j,1+(2*i+j)%5) for (i,j),s in zip(pairs,flags) if s]
            dist=[0]+[1000]*(n-1)
            for _ in range(n-1):
                for i,j,w in edges:
                    dist[i]=min(dist[i],dist[j]+w)
                    dist[j]=min(dist[j],dist[i]+w)
            for target in range(1,n):
                D=dist[target]
                if D==1000:continue
                count+=1
                x=target
                use=[]
                while x:
                    for i,j,w in edges:
                        if x in (i,j) and dist[i+j-x]+w==dist[x]:
                            use.append((i,j,w))
                            x=i+j-x
                            break
                    else:raise AssertionError("no predecessor")
                assert sum(w for i,j,w in use)==D
                def crosses(e,k):
                    i,j,_=e
                    return (dist[i]<=k)!=(dist[j]<=k)
                assert all(sum(crosses(e,k) for e in use)==1 for k in range(D))
                assert all(sum(crosses(e,k) for k in range(D))<=e[2] for e in edges)
    print(count,"connected target tests. All graph cuts and shortest-path charges agreed.")


def two_links():
    # A commuting network. Without control, no signal reaches the far site.
    h=string("ZZI")+.7*string("IZZ")
    local=tensor([I,(X+Z)/np.sqrt(2),I])
    read=string("IIX")
    y=np.array([1.,1j])/np.sqrt(2)
    states=[tensor([v[None,:] for v in [e,y,y]]).ravel() for e in I]
    def contrast(U):
        p,q=[np.vdot(U@v,read@(U@v)).real for v in states]
        return (p-q)/2
    print("t       passive bias      absolute controlled bias")
    for t in [1.,.5,.25,.125,.0625,.03125,.015625]:
        U=evolve(h,t/2)
        passive=contrast(U@U)
        controlled=contrast(U@local@U@local)
        assert abs(passive)<1e-12
        assert abs(controlled+sin(t)*sin(.7*t))<1e-12
        print("%7.5f       0             %.10f"%(t,abs(controlled)))


def signed_path():
    # Independently weighted Pauli conjugations. Each stage acts on four sites.
    # Two adjacent hyperedges overlap twice. Interactions not on the path remain on.
    names=["ZZZI","IZZZ","XIII","IIIX","IZII","IIXI","ZIXI"]
    coeff=np.array([1.,.75,-.3,.1,-.2,.25,.13])
    P=[string(s) for s in names]
    H=sum(a*b for a,b in zip(coeff,P))
    norm=np.linalg.norm(H,2)
    basis=[string(''.join(s)) for s in product('IXYZ',repeat=4)]
    B=tensor([I,(Z+X)/np.sqrt(2),I,I])
    # First coupling becomes ZXZI and second IZZZ. Observer reads IIIX.
    # Nested commutator is -4 times ZYIY, ignoring the two coefficients.
    rho=string("ZYIY")/16
    def stage(O,t,link):
        U=evolve(H,t/2)
        S=B if link==0 else np.eye(16)
        out=np.zeros((16,16),complex)
        for C in basis:
            sign=round(np.trace(C@P[link]@C@P[link]).real/16)
            V=S@C@U@C@S.conj().T
            out+=sign*(V.conj().T@O@V)
        return out/len(basis)
    print("Signed result over 65536 pulse pairs per duration, factored into two averages.")
    for t in [.02,.01,.005,.0025]:
        O=stage(stage(string("IIIX"),t,1),t,0)
        g=np.trace(rho@O).real
        err=(2*norm*t)**3/factorial(3)
        assert abs(g+.75*t*t)<err
        print("t %.4f, signed / t^2 = %.8f, predicted -0.75000000"%(t,g/t**2))


def challenge():
    def rotate(x):
        return np.array([[cos(x),-sin(x)],[sin(x),cos(x)]])
    n=0
    for e,a in product(np.linspace(0,pi/4,21),repeat=2):
        t=pi/4-e
        p=0
        for b in [0,1]:
            # Conditional pair in basis |00>, |11>. The factor 1/sqrt(2) is prior.
            branch=np.array([cos(t),sin(t)])[::1-2*b]/np.sqrt(2)
            assert abs(branch@branch-.5)<1e-12
            p+=(rotate((2*b-1)*min(a,t))@branch)[b]**2
        assert abs(p-cos(max(0,t-a))**2)<1e-12
        n+=1
    print(n,"calibration and rotation equality cases with fair marginal challenge.")
    print("32 passes at pi/8 mean allowance: %.12g"%cos(pi/8)**64)


if __name__=="__main__":
    check_weights()
    two_links()
    signed_path()
    challenge()
