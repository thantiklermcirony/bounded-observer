"""Independent exact tests of real paired readings, copy invariance and a bad menu."""
from failure import I,real,P0,TA,TB,X,adj,add,mul,tr,product,mass,update,FLIP
from fractions import Fraction as F
from itertools import product as tuples
def total(A,B):return tuple(add(x,y) for x,y in zip(A,B))
def neg(A):return tuple((-x,-y) for x,y in A)
def kron(A,B):
    return tuple(mul(A[2*i+j],B[2*k+l]) for i,k,j,l in tuples(range(2),repeat=4))
def size(A):return sum(x*x+y*y for x,y in A)
def G(A,B):
    (x,y),(r,s)=tr(A),tr(B)
    return F(x*r+y*s,4)
def mirror(A):return tuple((x,-y) for x,y in A)
def doubled(A):
    D=kron(A,I)
    return tuple(sum(D[j][i] for j in (0,5,10,15))/F(4) for i in (0,1))
K=real(1,1,0,0)
assert product(K,K)==K and mass(update(K,I))==1
assert product(adj(K),K)!=I and tr(update(K,X[0]))==(2,0)
assert tr(update(K,X[1]))==(0,0)
assert tr(update(K,update(adj(K),I)))==(4,0)
print('idempotent passes all repeated words from I/2, masses on plus and minus = 2 and 0')
ops=(TA,TB,FLIP,P0,*X)
group=[I,*ops,*[product(a,b) for a,b in tuples(ops,repeat=2)]]
for A,B in tuples(group,repeat=2):
    U,V=kron(A,I),kron(I,B)
    p=F(size(total(U,V)),16)
    q=F(size(total(U,neg(V))),16)
    assert p-q==G(A,B)==G(mirror(A),mirror(B))
    assert p+q<=1 and 0<=p<=1 and 0<=q<=1
    assert doubled(A)==tuple(F(x,2) for x in tr(A))
    assert F(size(U),4)==F(size(A),2)
print('paired tests',len(group)**2,'including mirror, copy and intensity checks')
print('G(T,I) clocks A,B',G(TA,I),G(TB,I))
print('G(T,T) clocks A,B',G(TA,TA),G(TB,TB))
assert tr(TA)!=tr(mirror(TA))
assert G(TA,TA)==F(1,2) and G(TB,TB)==0
assert G(TA,TA)!=G(TA,mirror(TA))
print('common conjugation invisible, changing the sign of only one path is visible')
