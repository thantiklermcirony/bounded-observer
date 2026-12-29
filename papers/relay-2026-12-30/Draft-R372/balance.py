"""Two readings of the same finite equilibrium transfer. No input data."""
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import expm
from functools import reduce

def tensor(*ops):
    return reduce(np.kron,ops)
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Z=np.diag([1.,-1.])
num=(I-Z)/2
U=np.eye(4)
o,b,d,a=U[0],(U[1]+U[2])/np.sqrt(2),U[3],(U[1]-U[2])/np.sqrt(2)
q=tensor(num,I)+tensor(I,num)
E=2.5*q-np.outer(U[1],U[2])-np.outer(U[2],U[1])-3*tensor(num,num)
dim=128
identity=np.eye(dim)
numbers=np.array([tensor(*[num if j==i else I for j in range(7)]) for i in range(7)])
Q=sum(numbers)
R=tensor(np.eye(32),E)
L=tensor(E,np.eye(32))
P=np.eye(7)-np.ones((7,7))/7
ey=np.eye(7)
s=ey[2]-ey[4]
c=ey[3]
f=ey[:3].sum(axis=0)
K=32*np.diff(ey,axis=0).T@np.diff(ey,axis=0)
G=np.linalg.pinv(K)
xi=3.
delta=c@G@c
eta=xi**2*s@G@s
assert abs(s@G@c)<1e-12
def site_matrices(mu):
    N=np.zeros((7,dim,dim))
    N[1]=L+mu*(numbers[0]+numbers[1])
    N[5]=R+mu*(numbers[5]+numbers[6])
    for i in range(2,5):
        N[i]=(1+mu)*numbers[i]
    N[2]-=0.2*numbers[1]@numbers[2]
    N[4]-=0.2*numbers[4]@numbers[5]
    N[3]-=0.3*numbers[2]@numbers[3]@numbers[4]
    return N
H=sum(site_matrices(0))
def packet(A,B):
    return tensor(A,np.eye(8)[2],B)
def equilibrium(y):
    b0=1-c@G@y
    t=xi*s@G@y
    assert b0>max(2*delta,eta)
    def grad(w):
        return (b0-delta)*w/np.sqrt(1-w*w)+(delta-eta)*w-t
    w=brentq(grad,-1+1.e-13,1-1.e-13,xtol=1.e-14)
    z=np.sqrt(1-w*w)
    x=G@(y+(1-z)*c+xi*w*s)
    assert np.max(np.abs(x))<1
    # Independently check the physical ground vector at the recovered clock readings.
    _,V=np.linalg.eigh((1-x[3])*(np.eye(2)-Z)-xi*(s@x)*X)
    g=V[:,0]
    assert abs(g@X@g-w)<1e-10 and abs(g@Z@g-z)<1e-10
    assert np.linalg.norm(K@x-P@(y+(1-z)*c+xi*w*s))<1e-10
    return x,w,z
def check(mu,A,B,charge):
    u,v=packet(A,B),packet(B,A)
    N=site_matrices(mu)
    assert np.allclose(sum(N),H+mu*Q)
    plus=(u+v)/np.sqrt(2)
    Y=1j*(np.outer(v,u)-np.outer(u,v))
    T=identity-np.outer(u-v,u-v)
    pulse=sum(N[:3])
    def order(t):
        kick=expm(-1j*t*pulse)
        l=kick@T@plus
        r=T@kick@plus
        return ((l.conj()@Y@l-r.conj()@Y@r)/2).real
    h=0.0001
    slope=(order(h)-order(-h))/(2*h)
    answers=[]
    for state in (u,v):
        assert np.allclose(Q@state,3*state)
        y=state@N@state
        assert np.allclose(N@state,y[:,None]*state)
        answers.append(equilibrium(y))
    (x,w,z),(xp,wp,zp)=answers
    assert np.allclose(x,xp[::-1]) and abs(w+wp)+abs(z-zp)<1e-10
    raw=f@K@(x-xp)
    correction=xi*(w-wp)
    m=raw-correction
    assert abs(m-2-mu*charge)<1e-11 and abs(slope-m)<1e-7
    assert abs(m-(u@pulse@u-v@pulse@v))<1e-11
    print(f"{mu:5.2f}   {charge}   {raw:10.6f}  {correction:10.6f}  {m:10.6f} {slope:11.7f}    {max(abs(x)):.5f}")
    return m

if __name__=="__main__":
    print("Seven matter sites and one neutral qubit. Both experiments have Q=3.")
    print(f"delta={delta:.7f}, eta={eta:.7f}")
    print("   mu   dQ     raw cut     material   corrected    local pulse  max |x|")
    for mu in [-.25,0,.75]:
        m0=check(mu,a,b,0)
        m2=check(mu,d,o,2)
        assert abs((m2-m0)/2-mu)<1e-10
    print("All six nonlinear ground responses and 12 packet equilibria passed.")
