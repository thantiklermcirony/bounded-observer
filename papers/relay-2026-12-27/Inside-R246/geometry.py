"""Support ratios, directional sampling, and affine changes of coordinates."""
import numpy as np
from math import sqrt,pi,sin,cos,tan
rng=np.random.default_rng(246)
def inspect(X,w,V):
    s=X.shape[1]
    m=w@X
    S=((X-m).T*w)@(X-m)
    y=X@V.T
    lo=y.min(axis=0)
    hi=y.max(axis=0)
    r=(hi-lo)/2
    z=(y-(hi+lo)/2)/r
    A=w@z
    B=w@((s*z*z-1)/(s-1))
    f=np.sqrt(s*np.sum(V*(V@S),axis=1))
    ratio=(hi-V@m)/f
    assert np.allclose(ratio,(1-A)/np.sqrt(1+(s-1)*B-s*A*A),atol=2e-10,rtol=2e-10)
    a=max(abs(A))
    b=max(abs(B))
    h=1-(s-1)*b-s*a*a
    if h>0:
        assert ratio.min()>=(1-a)/sqrt(1+(s-1)*b)-1e-9
        assert ratio.max()<=(1+a)/sqrt(h)+1e-9
    return A,B,ratio,h>0

def dirs(s,n):
    v=rng.normal(size=(n,s))
    return v/np.linalg.norm(v,axis=1)[:,None]

count=ok=0
for s in (2,3):
    for i in range(100):
        n=rng.integers(6,80)
        X=dirs(s,n)*rng.uniform(.65,1.3,size=(n,1))
        w=rng.uniform(0,1,n)
        w/=w.sum()
        V=dirs(s,100)
        M=np.eye(s)+rng.normal(size=(s,s))*.25
        x=inspect(X,w,V)
        y=inspect(X@M.T+rng.normal(size=s),w,V@np.linalg.inv(M))
        for j in range(3):assert np.allclose(x[j],y[j],atol=1e-10,rtol=1e-10)
        count+=len(V)
        ok+=int(x[3])
print(count,"direction checks on 200 random bodies with affine changes.")
print(ok,"bodies gave informative common two-sided bounds. The others illustrate large errors.")

print("Polygon. Sides, angular miss in support, second reading along side normals, net outer bound.")
for m in range(4,42,2):
    a=2*pi*np.arange(m)/m
    X=np.array([np.cos(a),np.sin(a)]).T
    w=np.ones(m)/m
    U=np.array([np.cos(a+pi/m),np.sin(a+pi/m)]).T
    a0,b0,g0,_=inspect(X,w,X)
    a1,b1,g1,_=inspect(X,w,U)
    assert np.max(np.abs([a0,b0,a1]))<1e-12
    assert np.max(abs(b1-tan(pi/m)**2))<1e-11
    assert np.max(abs(g1-cos(pi/m)))<1e-12
    delta=2*sin(pi/(2*m))
    radius=1/(1-delta**2/2)
    assert 1-delta*radius<=min(g1)+1e-12
    if m in (4,6,8,12,20,40):print("%2d %.7f %.7f %.7f"%(m,1-min(g1),b1[0],radius))
print("Regular polygon alias verified for all 19 even sizes.")
for s in (2,3):
    a=b=.01
    L=(1-a)/sqrt(1+(s-1)*b)
    U=(1+a)/sqrt(1-(s-1)*b-s*a*a)
    print("1 percent moment bounds in",s,"dimensions. Inner %.8f, outer %.8f"%(L,U))
