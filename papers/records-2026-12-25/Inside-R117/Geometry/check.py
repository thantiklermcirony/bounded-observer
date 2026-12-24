"""All numbers are predictions of finite matrices. No fitted angles."""
from itertools import product
import numpy as np
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
E=np.eye(4)
W=E[:,:2]
def adj(M):return M.conj().T
def gen(U):
    return np.block([[I*0,adj(U)],[U,I*0]])
A=np.stack([gen(U) for U in (I,1j*X,1j*Y,1j*Z)])
axes=np.eye(4)
def mat(n):return np.einsum('a,aij->ij',n,A)
def check(a,b,eps=2.e-11):
    assert np.max(np.abs(a-b))<eps,(a,b)
def K(n,t):
    # Two physical speeds 1 and 2. Select the offset to center the angles.
    k=np.arcsin(abs(t))
    theta=np.pi/4+k*(np.array([1.,2.])-1.5)
    c,d=np.cos(theta) if t>=0 else np.sin(theta)
    return (c+d)*E/2+(c-d)*mat(n)/2
def word(seq):
    M=E
    u,x,p=1.,np.zeros(4),1.
    for n,t in seq:
        check(n@n,1.)
        M=K(n,t)@M
        g=1/np.sqrt(1-t*t)
        old=u
        z=n@x
        u,x=g*(u+t*z),x+((g-1)*z+g*t*old)*n
        check(u*u-x@x,1.,5.e-8)
        check((x@n)/u,(z/old+t)/(1+t*z/old))
        p*=.5/g
        check(M@adj(M),p*(u*E+mat(x)))
        check(adj(W)@adj(M)@M@W,p*u*I)
    return M,p*u
def loop(i,j,t,s,verbose=False):
    a,b=axes[i],axes[j]
    ga,gb=[(1-r*r)**(-.5) for r in (t,s)]
    direction=ga*t*a+ga*gb*s*b
    c=-direction/np.linalg.norm(direction)
    h=np.sqrt(1-(ga*gb)**(-2))
    prob=0
    for sign in product([-1,1],repeat=3):
        M,p=word(zip((a,b,c),np.array([t,s,h])*sign))
        prob+=p
    check(prob,1.)
    q=t/(1+1/ga)*s/(1+1/gb)
    U=(E+q*A[j]@A[i])/np.sqrt(1+q*q)
    check(M, np.sqrt(p)*U)
    check(p,1/(8*(ga*gb)**2))
    v=adj(W)@U@W
    check(U@W,W@v)
    check(adj(v)@v,I)
    witness=0.
    for k,B in enumerate([X,Y,Z],1):
        R=(E-1j*A[k])/np.sqrt(2)
        eff=adj(W)@adj(R)@(E/2+A[0]/4)@R@W
        check(eff,I/2+B/4)
        drop=.75-np.trace(eff@v@((I+B)/2)@adj(v)).real
        check(drop,np.linalg.norm(v@B-B@v)**2/16)
        witness+=drop
    check(witness,1-abs(np.trace(v))**2/4)
    if verbose:
        y=(adj(v)@Y@v)[0,0].real
        check(y,(1 if i else -1)*2*q/(1+q*q))
        print(f'Order {i} {j}, third contrast {h:.9f}, P(+++) {p:.9f}')
        print(f'P(flip | +++) {abs(v[1,0])**2:.9f}, <Y> {y:+.9f}, analyzer {0.5+y/4:.9f}')
        print(f'Three analyzer deficits sum to {witness:.9f}')
    return v
a=loop(0,1,.5,.5,True)
b=loop(1,0,.5,.5,True)
check(a,adj(b))
rng=np.random.default_rng(117)
for _ in range(400):
    i,j=rng.choice(4,2,replace=False)
    loop(i,j,*rng.uniform(.01,.92,size=2))
for _ in range(500):
    n=rng.normal(size=(8,4))
    n/=np.linalg.norm(n,axis=1)[:,None]
    word(zip(n,rng.uniform(-.68,.68,size=8)))
print('402 triangles, all 3216 signed paths, 500 eight-port sequences passed.')
