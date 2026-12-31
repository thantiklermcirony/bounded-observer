"""Countermodels and positive checks for the clock refinement theorem.
No random draws. Python 3.11, NumPy. Word discovery is not needed to replay them.
"""
from math import pi,cos,sin,sqrt
import numpy as np
from numpy.linalg import matrix_power as power, norm

X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
I=np.eye(2)
P=(I+(X+Y+Z)/sqrt(3))/2
w=np.exp(2j*pi/3)
A=P+w*(I-P)
def equal(a,b):
    assert norm(a-b)<1e-10

def counter(n,N):
    # m=n block-cyclic control on the partner
    r=N//n
    e=1 if r%3==1 else 2
    assert r%3!=0 and e*r%3==1
    S=np.roll(np.eye(n),1,axis=0)
    V=S.astype(complex)
    V[0,-1]=w**e
    G=np.kron(P,S)+np.kron(I-P,V)
    equal(G.conj().T@G,np.eye(2*n))
    equal(power(G,N),np.kron(A,np.eye(n)))
    # Reduction over F3 at the wrap. Only the coefficient remains there.
    R=S.astype(np.int64)
    B=np.zeros_like(R)
    B[0,-1]=1
    mats=[power(R,k) for k in range(n)]
    assert np.array_equal(sum(mats[k]@B@mats[n-1-k] for k in range(n)),np.eye(n))
    T=R-np.eye(n,dtype=np.int64)
    L=np.eye(n,dtype=np.int64)
    for _ in range(n-1):L=L@T%3
    assert np.array_equal(L,np.ones((n,n)))
    assert not np.any(L@T%3)
    print(f"N={N:2d}  partner={n:2d}   wrap power={e}   exact last image mod 3 = constant vectors")

def rank_mod3(a):
    a=a.copy()%3
    i=0
    for j in range(a.shape[1]):
        if i==a.shape[0]:break
        row=next((k for k in range(i,a.shape[0]) if a[k,j]),None)
        if row is None:continue
        a[[i,row]]=a[[row,i]]
        a[i]=a[i]*a[i,j]%3
        v=a[:,j].copy();v[i]=0
        a=(a-v[:,None]*a[i])%3
        i+=1
    return i

def partitions(q,cap):
    if not q:
        yield ()
        return
    for r in range(1,min(q,cap)+1):
        for rest in partitions(q-r,r):
            yield (r,)+rest

def equations(n,q,p):
    T=np.diag([1 if j not in np.cumsum(p) else 0 for j in range(1,q)],1)
    R=(T+np.eye(q,dtype=int))%3
    mats=[np.eye(q,dtype=int)]
    for _ in range(n):mats.append(mats[-1]@R%3)
    assert np.array_equal(mats[n],mats[0])
    operator=sum(np.kron(mats[i],mats[n-1-i].T) for i in range(n))%3
    rhs=np.eye(q,dtype=int).reshape(-1,1)
    return rank_mod3(operator)==rank_mod3(np.hstack([operator,rhs]))

def finite_field():
    checks=passing=0
    for n in (3,9):
        for q in range(1,10):
            for p in partitions(q,n):
                yes=equations(n,q,p)
                assert yes == all(i==n for i in p)
                checks+=1
                passing+=yes
    print("Independent linear systems over F3",checks,"solvable",passing)

def words():
    axes=[X+Y+Z,X-Y-Z,-X+Y-Z,-X-Y+Z]
    h=pi/9
    gates=[cos(h)*I-1j*sin(h)*a/sqrt(3) for a in axes]
    gates += [g.conj().T for g in gates]
    equal(power(gates[0],3)*np.exp(1j*pi/3),A)
    a=gates[0]
    for i,u in enumerate([I,X,Y,Z]):
        equal(u@a@u,gates[i])
    # Digits in mathematical product order. Global phases do not affect the action.
    for name,word,target,cap in [
        ('phase45','034743054760',cos(pi/8)*I-1j*sin(pi/8)*Z,.00044),
        ('exchange axes','016507050635',-1j*(X+Z)/sqrt(2),.0028),
        ('oblique','203430507636',cos(.7)*I-1j*sin(.7)*(X+2*Y+3*Z)/sqrt(14),.0011)]:
        U=I
        for digit in word:U=U@gates[int(digit)]
        err=min(norm(U-target,2),norm(U+target,2))
        assert err<cap
        print(f"{name:<14} {word}   operator error {err:.9f}")

def score():
    p=(0.9986775)
    assert p**2264 < .05 < p**2263
    assert cos(pi/9)**50 < .05 < cos(pi/9)**48
    print(f"2264 coarse tests {p**2264:.8f}, 25 two-carrier tests {cos(pi/9)**50:.8f}")

if __name__=="__main__":
    for n,N in ((1,2),(1,5),(3,3),(3,6),(3,15),(9,9),(9,18),(27,27),(27,54)):
        counter(n,N)
    finite_field()
    words()
    score()
