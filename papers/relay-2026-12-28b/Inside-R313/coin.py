"""R313. Deterministic replay of the one-query construction. Python and NumPy."""
from fractions import Fraction as F
from math import sqrt, comb
import numpy as np

assert __debug__
n=16
w=[F(1)+j*F(1489,27000) for j in range(9)]
x=F(1,4)
assert all(y==1+j*((1-x)**-3+(1+x)**-3-2)/n for j,y in enumerate(w))
center=w[4]
z=[(y-center)/(y+center) for y in w]
r=max(map(abs,z))
assert 4*r/(1-r)<1

def threshold(rows,cols):
    m=len(rows)
    a=[[q/(q+u) for q in cols]+[F(i==j) for j in range(m)] for i,u in enumerate(rows)]
    for j in range(m):
        pivot=a[j][j]
        assert pivot
        a[j]=[u/pivot for u in a[j]]
        for i in range(m):
            if i==j: continue
            f=a[i][j]
            a[i]=[v-f*u for u,v in zip(a[j],a[i])]
    return 1/(m*max(sum(map(abs,u[m:])) for u in a))

def basis(d):
    out=[]
    for i in range(1,d):
        a=np.zeros(d)
        a[:i]=1
        a[i]=-i
        out.append(np.diag(a)/sqrt(i*(i+1)))
    for i in range(d):
        for j in range(i):
            for v in [1,1j]:
                a=np.zeros((d,d),dtype=complex)
                a[i,j]=v/sqrt(2)
                a[j,i]=a[i,j].conjugate()
                out.append(a)
    result=np.stack(out)
    assert np.max(abs(np.einsum("ijk,lkj->il",result,result)-np.eye(d*d-1)))<1e-14
    return result

def features(t,scale,knots):
    v=[]
    prod=1.
    for a in knots:
        v.append(scale*prod*sqrt(1-a*a)/(1-a*t))
        prod*=(t-a)/(1-a*t)
    return np.array(v)

def matrices():
    d=3
    roots=[float(y)/sqrt(r) for y in z]
    knots=[a for a in roots if a]
    H=basis(d)
    def embed(u):
        return np.einsum('i,ijk->jk',u,H)
    I=np.eye(d)
    kap=sqrt(2/d)
    states=[I/d+kap*embed(features(t,t,knots)) for t in roots]
    assert min(np.min(np.linalg.eigvalsh(rho)) for rho in states)>0.05
    assert all(abs(np.trace(rho)-1)<1e-14 for rho in states)
    for q in np.geomspace(1e-6,1e6,257):
        p=q/(q+float(center))
        v=features(sqrt(r)*(2*p-1),sqrt(r),knots)
        E=p*I-2*p*(1-p)*embed(v)/kap
        assert np.min(np.linalg.eigvalsh(E))>0
        assert np.min(np.linalg.eigvalsh(I-E))>0
        for W,rho in zip(w,states):
            assert abs(np.trace(rho@E)-q/(q+float(W)))<3e-15
    print('9 normalized qutrit states x 257 admissible binary effects passed.')
    print('Minimum state eigenvalue',format(min(np.min(np.linalg.eigvalsh(y)) for y in states),'.6f'))

    # Two unknown inputs. Each row is a power series for one orthonormal coordinate.
    T=64
    prod=np.zeros(T)
    prod[0]=1
    U=[]
    for a in knots:
        geom=a**np.arange(T)
        U.append(sqrt(1-a*a)*np.convolve(prod,geom)[:T])
        B=(1-a*a)*np.r_[0.,geom[:-1]]
        B[0]=-a
        prod=np.convolve(prod,B)[:T]
    U=np.array(U)
    assert np.max(abs(U@U.T-np.eye(len(knots))))<1e-13
    G=np.einsum('ia,ijk->ajk',U,H)
    rho_r=float(r)
    coin=np.eye(d*d,dtype=complex)/2
    coin+=sqrt(rho_r)/(2*kap)*(np.kron(I,G[0])-np.kron(G[0],I))
    for a in range(1,T):
        coin+=rho_r**(a+.5)/(2*kap**2)*(np.kron(G[a-1],G[a])-np.kron(G[a],G[a-1]))
    margin=sqrt(rho_r)+rho_r**1.5/(1-rho_r)
    assert margin<0.5 and np.max(abs(np.linalg.eigvalsh(coin)-.5))<=margin
    print('Two unknown blocks. Binary effect spectrum from %.6f to %.6f.' % tuple(np.linalg.eigvalsh(coin)[[0,-1]]))
    for A,first in zip(w,states):
        for B,second in zip(w,states):
            assert abs(np.trace(coin@np.kron(first,second))-float(B/(A+B)))<4e-15
    print('81 ordered pairs passed. Analytic deviation bound %.6f.' % margin)

matrices()
print('Middle weight',center,'radius',r,'positivity test',4*r/(1-r))
for m in [2,3,4,5,9]:
    rows=[w[round(i*8/(m-1))] for i in range(m)]
    cols=[center*F(i+1,m-i) for i in range(m)]
    print(m,'entrywise rank threshold',format(float(threshold(rows,cols)),'.6g'))

print('Nine equal-size continuation blocks',format(float(threshold(w,w)),'.6g'))
def approx(k):
    # k labels count positives in k-1 signs. Choose random order given count.
    L=k-1
    assert r <= F(1,3)
    def prod(l,j):
        return sum(F((-1)**(l-i)*comb(j,i)*comb(L-j,l-i),comb(L,l))
                   for i in range(l+1))
    bound=r**k/(2*(1-r))
    for i in range(1,20):
        p=F(i,20)
        q=center*p/(1-p)
        probs=[p-2*p*(1-p)*sum((2*p-1)**(l-1)*r**l*prod(l,j)
                               for l in range(1,k)) for j in range(k)]
        assert all(0<=y<=1 for y in probs)
        for W,Z in zip(w,z):
            u=(1+Z/r)/2
            got=sum(y*comb(L,j)*u**j*(1-u)**(L-j) for j,y in enumerate(probs))
            assert abs(got-q/(q+W))<=bound
    print(k,'classical labels. Uniform upper error',format(float(bound),'.6g'))
for k in (2,3,4,5,8):
    approx(k)
