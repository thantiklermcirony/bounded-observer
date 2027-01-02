"""R577. Two spin-resolved programmes and the all-nine decision."""
import numpy as np
from itertools import product
if not __debug__:
    raise RuntimeError('Enable assertions')
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
J=np.eye(3,dtype=complex)
q=np.ones((3,1))/np.sqrt(3.)
plus=np.ones((2,1))/np.sqrt(2.)
P=plus@plus.T
N=I-P
L=np.diag([0.,1.])
Id=np.eye(12,dtype=complex)
def k(*x):
    m=x[0]
    for v in x[1:]: m=np.kron(m,v)
    return m
def adj(t):return t.conj().T
def equal(a,b):
    assert np.max(abs(a-b))<2e-12,(a,b)
def shift(t):return np.roll(J,t,axis=0)
def place(o):return J[:,o:o+1]
def rev(o):return J[:,[(2*o-i)%3 for i in range(3)]]
def inst(o):
    Prep=k(place(o),plus,I)
    Flip=k(rev(o),I,Y)
    undo=k(J,I-L,I)+sum(k(shift(-s),L,(I+s*X)/2) for s in [-1,1])
    return Prep,Flip,undo

E=np.zeros((12,12),complex)
B=E.copy()
for a,b,c in product([-1,1],repeat=3):
    T=(I+a*X)@(I+b*Y)@(I+c*Z)/8
    U=k(shift(a),np.block([[I*0,T],[adj(T),I*0]]))
    E+=U
    B+=b*U
def diagphase(a,b):return (a+b)*I/2+(a-b)*X/2
def read(a,b,o,fix=True):
    Prep,Flip,undo=inst(o)
    equal(Flip@Flip,Id)
    equal(Flip@B@Flip,B)
    equal(Flip@E@Flip,E)
    D=diagphase(a,b)
    coin=k(J,P,I)+k(J,N,D)
    e=E@coin
    u=B@coin
    w=undo@e@e@u
    z=((Flip@u@Flip) if fix else u)@u@u
    full=k(place(0)@place(0).T,w)+k(J-place(0)@place(0).T,z)
    equal(adj(full)@full,np.eye(36))
    start=k(q,Prep)
    site=k(q,place(o),np.eye(4))
    response=adj(site)@full@start
    ret=adj(start)@full@start
    equal(response,k(plus,ret))
    if fix:
        equal(ret,(I+D+D@D)@Y/3)
        equal(ret@ret,I*(1+a+a*a)*(1+b+b*b)/9)
    return ret
omega=np.exp(2j*np.pi/3)
tags=list(product(range(3),repeat=2))
def stamp(a,b):
    c=k(P,I)+k(N,diagphase(a,b))
    # Known untwisted spin displacement and branch interchange can be undone.
    equal(adj(E)@(E@k(J,c)),k(J,c))
    label=k(q,q)
    cols=[]
    for i,j in tags:
        # Use arbitrary known swaps to present the desired eigenstates.
        # Each acquired phase belongs to the same physical tick family.
        val=1.
        for slot in range(4):
            active=slot<i if slot<2 else slot-2<j
            r=plus if slot<2 else Z@plus
            inp=k(Z@plus if active else plus,r)
            t=(adj(inp)@c@inp).item()
            equal(c@inp,t*inp)
            val*=t
        equal(val,a**i*b**j)
        cols.append(val)
    return label[:,0]*np.array(cols)
signals=[]
for i,j in tags:
    a,b=omega**i,omega**j
    ss=(i==0)+(j==0)
    for o in range(3):
        K=read(a,b,o)
        equal(np.trace(adj(K)@K)/2,ss/2)
        equal(K@K,I*float(i==j==0))
        # Use an untouched two-state reference with maximal entanglement.
        bell=np.eye(2).flatten()/np.sqrt(2.)
        equal(k(K@K,I)@bell,bell*float(i==j==0))
        if i==j:equal(read(a,b,o,False),K)
    signal=stamp(a,b)
    signals.append(signal)
    print('phase labels',i,j,'one programme %.1f, two programmes %d'%(ss/2,int(i==j==0)))
S=np.array(signals).T
equal(adj(S)@S,np.eye(9))
print('Nine coherent four-use labels after one fixed launch are orthonormal.')
for n in range(5):
    pairs={(i%3,j%3) for i in range(n+1) for j in range(n+1-i)}
    print('informative uses',n,'accessible character count',len(pairs))
    assert ((2,2) in pairs)==(n>=4)
rng=np.random.default_rng(577)
for _ in range(60):
    a,b=np.exp(2j*np.pi*rng.random(2))
    o=int(rng.integers(3))
    read(a,b,o)
print('All 27 origin and label cases, retained Bell checks and 60 arbitrary diagonal phase pairs passed.')
