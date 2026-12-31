"""R516 signed center, affine conditioning, noisy devices and loop tests."""
from fractions import Fraction as Q
from math import prod
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")
U=[[Q(x,d) for x in row] for d,row in zip([1,1,1,13,5,5],
   [(1,0,0),(0,1,0),(0,0,1),(-12,3,4),(-3,-4,0),(3,0,-4)])]
W=[[Q(1),*r] for r in U]
a=[x+Q(y,585) for x,y in zip([Q(2,3),-Q(1,6),-Q(2,9),Q(13,18),0,0],
                                [234,-229,-136,351,-185,-35])]
def lin(a,rows):
    return [sum(x*y for x,y in zip(a,c)) for c in zip(*rows)]
assert lin(a,W)==[1,0,0,0]
assert all((v>0 if i in (0,3) else v<0) for i,v in enumerate(a))
C=4+4*sum(map(abs,a))**2+8*(a[0]+a[3])
print("Signed center",*[str(x) for x in a])
print("Distance and missing-mass budget over delta:",C)
r=[1,Q(-6,5),Q(-8,15),Q(26,15)]
assert lin(r,W[:4])==W[4]
print("Fifth source in first four:",*[str(x) for x in r])
def det(A):
    if not A:return Q(1)
    return sum((-1)**i*x*det([row[:i]+row[i+1:] for row in A[1:]]) for i,x in enumerate(A[0]))
def mi(A):
    return [det([row[:i] for row in A[:i]]) for i in range(1,len(A)+1)]
def gram(A):
    return [lin(r,A) for r in zip(*A)]
def minus(A,v):
    return [[x-(v[i] if i==j else 0) for j,x in enumerate(row)] for i,row in enumerate(A)]
M=[[2*prod(r[i] for i in range(4) if i not in (j,k)) if j!=k else 0
    for k in range(4)] for j in range(4)]
assert det(M) and det(gram(W)) and det(W[:4])
print("Unscaled cubic system determinant",det(M))
m=mi(minus(gram(W),[Q(400,91)]+[Q(200,177)]*3))
n=mi(minus(gram(U),[Q(11999,10000)]*3))
assert min(m+n)>0 and Q(91,400)+Q(177,200)==Q(89,80)
print("Affine inverse comparison, positive leading minors:",*m)
print("Direction lower bound, positive leading minors:",*n)

V=np.array(U,dtype=float)
def branch(x,y,s):
    t,xr=x[0],x[1:]
    u,yr=y[0],y[1:]
    return ((t*y+u*x)+s*np.r_[t*u+xr@yr,t*yr+u*xr])/4
def law(V):
    p=np.column_stack([np.ones(6),V])
    L=[]
    for sig in product((-1,1),repeat=5):
        a,b,c=[branch(p[i],p[j],s) for i,j,s in zip((0,1,2),(3,2,5),sig)]
        L.append(branch(branch(a,b,sig[3]),c,sig[4])[0])
    assert min(L)>-1e-13 and np.isclose(sum(L),1)
    return np.array(L)
def table(V):
    return (1+V@V.T)/2
def changed(h):
    u=V.copy()
    u[:,[1,2]]+=h*V[:,[2,1]]
    return u/np.linalg.norm(u,axis=1,keepdims=True)
p=law(V)
print("Balanced drift example. h, max pooled mean error, pooled TV, RMS conditional TV")
err=[]
for h in (0.08,0.04,0.02,0.01,0.005):
    v,w=changed(h),changed(-h)
    x,y=law(v),law(w)
    d=np.max(abs((table(v)+table(w))/2-table(V)))
    tv=sum(abs((x+y)/2-p))/2
    rms=np.hypot(sum(abs(x-p)),sum(abs(y-p)))/np.sqrt(8)
    print(" ".join("%.8g"%e for e in (h,d,tv,rms)))
    err.append([d,tv,rms])
assert np.allclose(np.divide(err[-2],err[-1]),[4,4,2],rtol=.01)
A=np.diag([1,-1,-1])
B=np.diag([-1,1,-1])
I=np.eye(3)
assert np.array_equal(A@B,B@A)
def gap(L):
    return np.linalg.eigvalsh(sum((I-x).T@(I-x) for x in L))[0]
assert gap([A])==0 and gap([A,B])==4 and gap([A,I])==0
print("Commuting half turns. One loop gap 0. Both loops gap 4.")
rng=np.random.default_rng(516)
for _ in range(300):
    X,Y=rng.standard_normal((2,3,10))
    u,s,vt=np.linalg.svd(X@Y.T)
    Y=u@vt@Y
    sigma=np.linalg.svd(X,compute_uv=False)[-1]
    D=np.sum((X.T@X-Y.T@Y)**2)
    e2=np.sum((X-Y)**2)
    assert e2<=min(np.sqrt(6*D),(1+np.sqrt(2))*D/(2*sigma**2))+1e-9
print("300 orthogonal alignment checks passed.")
