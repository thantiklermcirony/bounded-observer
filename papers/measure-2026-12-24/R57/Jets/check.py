"""Three-dimensional point comparisons, change of constraint and timelike tests."""
from fractions import Fraction as Q
from itertools import product
from math import cos, sin, sqrt, pi, fsum
from random import Random
if not __debug__: raise RuntimeError("Enable assertions")
I=range(3)
pairs=[(i,j) for i in I for j in I if i<=j]
dirs=[tuple(int(i==k or j==k) for k in I) for i,j in pairs]
def mat(f):return tuple(tuple(Q(f(i,j)) for j in I) for i in I)
def basis(a,b):return mat(lambda i,j:(a==i and b==j) or (a==j and b==i))
def tr(a):return sum(a[i][i] for i in I)
def mm(a,b):return mat(lambda i,j:sum(a[i][k]*b[k][j] for k in I))
def add(a,b):return mat(lambda i,j:a[i][j]+b[i][j])
def scale(t,a):return mat(lambda i,j:t*a[i][j])
def cross(a,b):
    ab,ba=mm(a,b),mm(b,a)
    return mat(lambda i,j:(ab[i][j]+ba[i][j]-tr(a)*b[i][j]-tr(b)*a[i][j]+
                           (i==j)*(tr(a)*tr(b)-tr(ab)))/2)
def flux(a,d,ax,dx):return add(cross(d,ax),scale(-1,cross(a,dx)))
def mv(a,n):return tuple(sum(row[j]*n[j] for j in I) for row in a)
def dot(n,y):return sum(a*b for a,b in zip(n,y))
def read(m):
    obs={pair:dot(n,mv(m,n)) for pair,n in zip(pairs,dirs)}
    return mat(lambda i,j:obs[i,i] if i==j else
        (obs[min(i,j),max(i,j)]-obs[i,i]-obs[j,j])/2)
eye=mat(lambda i,j:i==j)
rng=Random(57)
def random_matrix():
    a=mat(lambda i,j:Q(rng.randint(-50,50),37))
    return add(a,mat(lambda i,j:a[j][i]))
N=0
for pair in pairs:
    u=basis(*pair)
    for n in dirs:
        # Use k=k0/sqrt(norm2), dq=dq0*sqrt(norm2), hence |k|=1.
        un=mv(u,n)
        k0=un if any(un) else (Q(1),Q(0),Q(0))
        dq0=tuple(2*Q(i) if any(un) else Q(0) for i in n)
        assert dot(k0,k0)>0
        for i,j in product(I,repeat=2):
            assert dq0[i]*k0[j]==2*n[i]*un[j]
            # Second jet of the trace correction subtracted from X.
            rem=sum(n[i]*n[l]*u[l][j]-(dq0[i]*k0[l]+dq0[l]*k0[i])*eye[l][j]/2 for l in I)
            assert 2*rem==-k0[i]*dq0[j]
        assert dot(dq0,k0)==2*dot(n,un)
        N+=1
print(N,'rank-one preparations and trace corrections passed.')
assert read(mat(lambda i,j:1 if i!=j else 0))!=mat(lambda i,j:0)
for _ in range(30):
    a,d=random_matrix(),random_matrix()
    assert cross(a,d)==cross(d,a)
    for pair in pairs:
        ax,dx=random_matrix(),random_matrix()
        g=flux(a,d,ax,dx)
        assert read(g)==g
        s,r=Q(3,7),Q(-9,11)
        gt=flux(scale(s,a),scale(s,d),add(scale(s,ax),scale(r,a)),add(scale(s,dx),scale(r,d)))
        assert gt==scale(s*s,g)
        # Gamma=1/2 and arbitrary curvature translation.  D=A*sigma+I
        sigma=Q(-2,5)
        u=basis(*pair)
        ax=add(scale(4,u),scale(-2*tr(u),eye))
        dx=scale(sigma,ax)
        d0=add(scale(sigma,a),eye)
        assert flux(a,d0,ax,dx)==scale(-2,u)
        assert flux(a,d0,dx,scale(sigma,dx))==scale(-2*sigma,u)
print('180 matrix reconstructions and variable-rescaling tests passed.')
# 3x3 spatial Einstein symbol from the differentiated Ricci tensor.
for n,pair in product(dirs,pairs):
    k=basis(*pair)
    kn=mv(k,n)
    r=mat(lambda i,j:(n[i]*kn[j]+kn[i]*n[j]-dot(n,n)*k[i][j]-n[i]*n[j]*tr(k))/2)
    w=add(r,scale(-tr(r)/2,eye))
    assert mv(w,n)==(0,0,0)
    z=random_matrix()
    assert tr(mm(z,w))==dot(n,mv(cross(z,k),n))
print('36 curvature symbols and transverse contractions passed.')
# Flat periodic preparations, gamma=1/2 near p=-1; energy=-2Q(X).
err=0.
for i,pair in product(I,pairs):
    u=dirs[pairs.index(pair)]
    grad=[]
    for j in range(256):
        s=2*pi*j/256
        x=[-1+.05*cos(s)*a for a in u]
        density=sum(x)**2-2*sum(t*t for t in x)
        dp=-.05*sin(s)*u[i]
        assert density>2*abs(dp)
        q=sqrt(density+sqrt(density*density-4*dp*dp))
        k=2*dp/q
        assert q>abs(k)
        err=max(err,abs((q*q+k*k)/2-density),abs(q*k-2*dp))
        grad.append(k)
    assert abs(fsum(grad))<1e-13
assert err<1e-13
print('4608 samples of the periodic moving-clock construction passed at tolerance 1e-13.')
for x,y in [(1,9),(2,50)]:
    b=(1+2*x)**2
    assert x*b==y and Q(y,b)==x
print('Both uncalibrated nonlinear rate examples recover the calibrated rate.')
