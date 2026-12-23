"""Independent finite matrix checks for R76. No external data or files."""
from fractions import Fraction
from itertools import combinations
from math import comb
import numpy as np

def near(x, y=0):
    assert np.max(np.abs(x-y)) < 2e-11

def comm(a,b):
    return a@b-b@a

def mix(a,p,v):
    return v*(a@p)+(1-v)*(p@a)

def signed(a,p,k):
    return mix(a,p,(1-1j*k)/2)

def ordered(a,p,k):
    return mix(a,p,(1+k)/2)

def positive(a):
    near(a,a.conj().T)
    return np.linalg.eigvalsh(a).min() >= -2e-12

def direct(a,b,p):
    # Two output ports. Difference of ordinary prices on subnormalized branches.
    plus,minus=(a+b)/2,(a-b)/2
    return plus.conj().T@p@plus - minus.conj().T@p@minus

def contrast(p,u,v):
    return (np.vdot(u,p@u)-np.vdot(v,p@v)).real

def audit(a,b,p,k):
    first=signed(a,signed(b,p,k),k)
    reverse=signed(signed(p,b,k),a,k)
    expected=(1-k*k)/4 * comm(a,comm(b,p))
    near((first+reverse)/2-direct(a,b,p),expected)
    near(ordered(ordered(a,b,k),p,k)-ordered(a,ordered(b,p,k),k),
         (1-k*k)/4 * comm(b,comm(a,p)))
    even=(signed(a,p,k)+signed(p,a,k))/2
    odd=(signed(a,p,k)-signed(p,a,k))/2
    near(even+1j*odd,ordered(a,p,k))
    near(signed(a,signed(a,p,k),k),(1-k*k)*p/2+(1+k*k)*(a@p@a)/2)

rng=np.random.default_rng(76121)
gains=(-2.,-1.,-.5,0.,.5,1.,2.)
count=0
for n in (2,4,7):
    def matrix():
        return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    for _ in range(12):
        def frame():
            u=np.linalg.qr(matrix())[0]
            return u@np.diag([1]+[-1]*(n-1))@u.conj().T
        a,b=frame(),frame()
        g=matrix()
        p=g.conj().T@g
        p/=np.linalg.eigvalsh(p)[-1]
        for k in gains:
            audit(a,b,p,k)
            count+=1
print(count,"matrix tests of both insertion orders, reflection and the associator.")

I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
E=(I+X)/2
xplus,xminus=np.array([1.,1.])/np.sqrt(2),np.array([1.,-1.])/np.sqrt(2)
yplus,yminus=np.array([1.,1j])/np.sqrt(2),np.array([1.,-1j])/np.sqrt(2)
print("Gain     lowest output    active contrast     ordered defect")
for k in gains:
    q=signed(Z,signed(Z,E,k),k)
    near(np.linalg.eigvalsh(q)[0],(1-k*k)/2)
    assert positive(q)==(abs(k)<=1)
    if k:
        inv=(I-X/(k*k))/2
        near(signed(Z,signed(Z,inv,k),k),E)
        assert positive(inv)==(abs(k)>=1)
    ab=signed(Z,signed(-Z,E,k),k)
    c=contrast(ab,xplus,xminus)
    near(c,k*k)
    near(contrast(signed(Z,E,k),yplus,yminus),k)
    near(contrast(Z@(-Z)@E,xplus,xminus),-1.)
    near(contrast(direct(Z,-Z,E),xplus,xminus),1.)
    defect=ordered(ordered(Z,Z,k),E,k)-ordered(Z,ordered(Z,E,k),k)
    near(defect,(1-k*k)*X/2)
    print("%5.1f       %+7.3f           %7.3f           %+7.3f" %
          (k,np.linalg.eigvalsh(q)[0],c,defect[0,1]))
    if abs(k)<=1:
        # The isometry retains a flag. Reading it permits reversal.
        t=(1-k*k)/2
        V=np.vstack([np.sqrt(t)*I,np.sqrt(1-t)*Z])
        near(V.T@V,I)
        near(V.T@np.kron(I,E)@V,q)
        recover=np.block([[I,np.zeros_like(I)],[np.zeros_like(I),Z]])
        near(recover@V,np.vstack([np.sqrt(t)*I,np.sqrt(1-t)*I]))
print("Flag dilation checks passed. Joint parity contrast -1, direct two-arm contrast +1.")

# Build an actual small scheduling clock rather than a generic two-state model.
m=4
words=list(combinations(range(2*m),m))
N=len(words)
idx={w:i for i,w in enumerate(words)}
d=[]
for w in words:
    h=0
    row=[0]
    for j in range(2*m):
        h+=1 if j in w else -1
        row.append(max((j+1)%2,h))
    d.append(row)
z=np.diff(d)
assert N==70 and np.all(abs(z)==1)
gates=[np.zeros((N,N)) for _ in range(2*m)]
for k,w in enumerate(words):
    for j in w:
        if j==0 or j-1 in w: continue
        f=idx[tuple(i if i!=j else i-1 for i in w)]
        gates[j][k,f]=gates[j][f,k]=1
A=np.diag(z[:,m-1])
B=np.diag(z[:,m])
P=(np.eye(N)+gates[m])/2
full=(np.eye(N)+(gates[m]+gates[m+1])/2)/2
near(comm(A@B,P))
assert positive(P) and positive(np.eye(N)-P) and positive(full)
assert np.max(abs(comm(A@B,full)))>.1
for k in gains:
    audit(A,B,P,k)
    audit(A,B,full,k)
    even=(P+A@P@A)/2
    odd=P-even
    near(signed(A,signed(B,P,k),k),A@B@(even-k*k*odd))
    near(direct(A,B,P),A@B@(even-odd))
    if abs(k)==1:
        assert np.max(abs(signed(A,signed(B,full,k),k)-direct(A,B,full)))>.1
print("70 configurations. One selected gate preserves parity. Its neighbor breaks the single-order identity.")

# Count active and idle subblocks exactly in the full 36-slope clock.
active=idle=0
for j in range(1,36):
    i=j-18
    for r in range(j):
        if not 0<=17-r<=35-j: continue
        paths=comb(j-1,r)*comb(35-j,17-r)
        h=2*r-j
        a=max(h,i%2)
        b=max(h+2,i%2)
        t=max(h+1,(i-1)%2)
        assert abs(a-t)==1 and abs(b-t)==1
        left,right=np.diag([a-t,b-t]),np.diag([t-a,t-b])
        near(left@right,-I)
        if b==a:
            idle+=paths
            for k in gains:
                near(signed(left,signed(right,E,k),k),-E)
        else:
            active+=paths
            for k in gains:
                near(signed(left,signed(right,E,k),k),(-I+k*k*X)/2)
assert active+idle==35*comb(34,17)
print("36 slopes. Selected gate blocks by prefix count:",active,"active and",idle,"idle.")

for i in range(65):
    p=Fraction(i,64)
    freq={1:p,-1:1-p}
    m=2*p-1
    for length in range(1,7):
        same=sum(freq[r]*r**length for r in freq)
        fresh=sum(freq[r]*r for r in freq)**length
        assert same==(1 if length%2==0 else m) and fresh==m**length
    independent=sum(freq[r]*freq[s]*r*s for r in freq for s in freq)
    assert 1-independent==4*p*(1-p)
    for wrapper,goal in (("shared",1),("fresh",float(independent))):
        q=sum(float(freq[r]*(freq[s] if wrapper=="fresh" else int(s==r)))
              *signed(Z,signed(-Z,E,s),r) for r in freq for s in freq)
        near(contrast(q,xplus,xminus),goal)
print("65 exact sign mixtures. At equal weights the single contrast is 0, shared is 1, refreshed is 0.")
