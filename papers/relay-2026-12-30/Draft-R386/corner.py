"""Synthetic checks for the square reader and the finite lead."""
from collections import Counter
from itertools import combinations_with_replacement
from math import pi, sqrt, sin, cos, exp, comb
import numpy as np


def placement(L):
    def xy(p,q):
        assert (p+q)%2==0
        return ((p+q)//2%L,(p-q)//2%L)
    cells={}
    left=[]
    edges=[]
    for i in range(1,L+1):
        for j in range(1,L+1):
            p=i if (i+j)%2 else i-1
            a,b=(p,j-1),(2*i-1-p,j)
            cells[i,j]={a,b}
            u,v=xy(*a),xy(*b)
            assert sum(min((x-y)%L,(y-x)%L) for x,y in zip(u,v))==1
            edges.append(tuple(sorted((u,v))))
            left.append(u)
    for (i,j),c in cells.items():
        for n in [(i+1,j),(i,j+1)]:
            if n in cells:assert len(c & cells[n])==1
    assert max(Counter(left).values())<=2
    assert max(Counter(edges).values())<=4
    return len(set(left)),max(Counter(edges).values())


def clock(n):
    rows=[r[::-1] for r in combinations_with_replacement(range(n+1),n)]
    ndx={r:i for i,r in enumerate(rows)}
    K=len(rows)
    assert K==comb(2*n,n)
    H=np.zeros((K,K))
    for ix,r in enumerate(rows):
        for i,q in enumerate(r):
            if q==n or (i>0 and r[i-1]<=q):continue
            z=r[:i]+(q+1,)+r[i+1:]
            j=ndx[z]
            x=n+q-i
            H[ix,j]=H[j,ix]=sqrt(x*(2*n-x))/n
    return H,np.array([sum(row) for row in rows])


def test_walk(n):
    H,A=clock(n)
    eig,U=np.linalg.eigh(H)
    d=n*n
    for t in np.linspace(0,pi,29):
        vec=U@(np.exp(-1j*n*t*eig)*U[0])
        law=np.bincount(A,weights=abs(vec)**2,minlength=d+1)
        pred=[comb(d,j)*sin(t)**(2*j)*cos(t)**(2*(d-j)) for j in range(d+1)]
        assert max(abs(law-pred))<2e-11
        assert abs(vec[0]-cos(t)**d)<2e-11
    return len(A)

def lead(n):
    # Tridiagonalise the known spectral law at the first site.
    j=np.arange(1-n,n)
    lam=2*j/n
    v=np.sqrt(n-abs(j))/n
    m=len(lam)
    Q=np.zeros((m,m))
    Q[:,0]=v
    for k in range(1,m):
        u=lam*Q[:,k-1]
        for _ in range(2):u-=Q[:,:k]@(Q[:,:k].T@u)
        Q[:,k]=u/np.linalg.norm(u)
    H=Q.T@(lam[:,None]*Q)
    assert abs(H-np.triu(np.tril(H,1),-1)).max()<1e-10
    eig,U=np.linalg.eigh(H)
    for u in np.linspace(.01,pi*n/2,91):
        f=U[0]**2 @ np.exp(-1j*eig*u)
        assert abs(f-(sin(u)/(n*sin(u/n)))**2)<1e-11
    return H


def combined(n, coupling, leak=.08):
    # One toy field qubit, two sign sectors and a record line.
    H,A=clock(n)
    d=len(A)
    B=lead(4*n)
    q=2*d+len(B)
    J=np.zeros((q,q))
    J[:d,:d]=H
    J[d:2*d,d:2*d]=H
    J[2*d:,2*d:]=B
    for ix,sign in [(0,1),(d,-1)]:
        J[ix,2*d]=J[2*d,ix]=leak*sign/sqrt(2)
    V=np.diag(np.r_[A,-A,np.zeros(len(B))])
    field=np.diag([0.,.03])
    X=np.array([[0.,1.],[1.,0.]])
    op=np.kron(J,np.eye(2))+np.kron(np.eye(q),field)-np.kron(V,coupling*X)
    e,U=np.linalg.eigh(op)
    alpha=(U[0]+U[2*d])/sqrt(2)
    def prob(t):
        state=U@(alpha*np.exp(-1j*t*e))
        assert abs(np.linalg.norm(state)-1)<1e-11
        return float(np.linalg.norm(state[4*d:])**2)
    return np.array([prob(pi*n*u) for u in (.5,.8,1.,1.1,1.2,1.25)])

def bounds(L):
    S=512
    a=S*(S+1)
    s=.003
    w=20*pi/s
    c=.08
    assert sin(S*s)*sqrt(.98/3)>.56
    assert a+20*w < 1e6
    assert 2*s*S/pi<1
    assert (1-5/18+1/30)*2>1.51
    integral=sqrt(2*pi)+1/L
    variation=3/L+sqrt(13*a)*s*sqrt(2*pi)/(sqrt(w)*L**1.5)
    feedback=c*c*pi/2*integral
    spread=2.5*s*(sqrt(462/L)+256/L)
    energy=2.5*s*sqrt(13*a*sqrt(2)/3)*sqrt(.0001875)*L**(-.75)
    slow=2.5*s/L
    assert integral<2.52 and variation<.013 and feedback<.0254
    assert spread<.0176 and energy<.0021 and slow<.00003
    fast=c*(1.51*.56-variation)-feedback-spread-energy
    assert fast>.02
    assert 15000*slow**2<.000014 and exp(-15000*fast**2)<.0025
    return spread,energy,feedback,fast,slow


print("L   distinct ports   maximum clock terms on one bond")
for L in (4,6,8,16,32,64,128,256):print(L,*placement(L))
for n in (2,3,4,5,6):
    print("clock side",n,"states",test_walk(n),"29 whole distributions matched")
lead(128)
print("Triangular spectrum and return checked for 255 line sites.")
print("Toy qubit, complete joint evolution. P(record) at T times .5,.8,1,1.1,1.2,1.25")
for n in [2,4]:
    positive=combined(n,2*1.536/(pi*n**3))
    quiet=combined(n,0.)
    broken=combined(n,2*1.536/(pi*n**3),0.)
    assert max(quiet)<1e-18 and max(broken)<1e-18 and positive[-1]>.005
    print(n," ".join(f"{p:.7f}" for p in positive))
print("Control cases with no field drive or with record disconnected below 1e-18.")
print("Bounds for the large model. L  spread  energy  feedback  fast lower  slow upper")
for k in range(8,31):
    L=2**k
    b=bounds(L)
    if k in (8,9,10,12,16,20,30):print(L," ".join(f"{p:.9f}" for p in b))
print("The full L>=256 spin system was not simulated.")
