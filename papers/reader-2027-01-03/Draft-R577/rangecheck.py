"""What a finite twist grid can miss and a Parseval control with known range."""
from itertools import product
import numpy as np
if not __debug__:raise RuntimeError()
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
plus=np.ones(2)/np.sqrt(2.)
P=np.outer(plus,plus)
def rot(A,t):return np.cos(t)*I+1j*np.sin(t)*A
def inverse(M):return M.conj().T
def check(x,y):assert np.max(abs(x-y))<1e-10
def wrap(A,D):return A@D@inverse(A)@inverse(D)
def hidden(y,n):
    theta=np.pi/(2**(n-1))
    A=rot(X,4*y)
    D=A@rot(np.cos(theta)*X+np.sin(theta)*Y,-4*y)
    for _ in range(n-1):D=wrap(A,D)
    return D
def sym(k,D):
    x,y,z=k
    r,s,t=rot(X,x),rot(Y,y),rot(Z,z)
    return np.block([[0*I,r@s@t],[t@s@r,0*I]])@(np.kron(P,I)+np.kron(I-P,D))
def ret(y,D):
    U=[sym((x,y,0),D) for x in [0,2*np.pi/3,-2*np.pi/3]]
    start=np.kron(plus[:,None],I)
    amp=inverse(start)@sum(u@u for u in U)@start/3
    return abs(np.trace(amp)/2)**2
for n in range(1,7):
    for x,y,z in product([0.,np.pi/2,np.pi,3*np.pi/2],repeat=3):
        D=hidden(y,n)
        check(D,I)
        check(sym((x,y,z),D),sym((x,y,z),I))
    y=3*np.pi/8
    check(hidden(y,n),-I)
    p=ret(y,hidden(y,n))
    check(p,np.sin(y)**4)
    check(ret(y,I),0.)
    # Ring average from the complete phase symbol.
    print('order',n,'range at most',1+8*(2**n-1),'all 64 grid symbols agree, launch return at 3pi/8 %.9f'%p)
rng=np.random.default_rng(256)
def mix(t):
    r=rng.normal(size=3)
    r/=np.linalg.norm(r)
    return r[0]*X+r[1]*Y+r[2]*Z
for R in range(1,13):
    for j in range(6):
        axes=[mix(i) for i in range(R-1)]
        D0=rot(Y,0.125*j)
        def score(y):
            D=D0
            for A in axes:D=D@rot(A,y)
            return (1-np.trace(D).real/2)/2
        def mean(n):return np.mean([score(2*np.pi*i/n) for i in range(n)])
        check(mean(R),mean(4*R+1))
for N in range(1,13):
    for j in range(N):
        check(rot(Z,N*2*np.pi*j/N),I)
    check(rot(Z,N*np.pi/N),-I)
print('72 band-limited averages matched, and 12 next-range obstructions passed.')

for y in np.linspace(0,np.pi/2,361):
    check(ret(y,hidden(y,1)),np.sin(y)**4*np.sin(4*y)**4)
print('361 angular graph points matched full launch projections.')
