"""Full 3D test of metric + scalar constraint brackets via complex variations."""
import numpy as np
from numpy import sin as s, cos as c, einsum as E, pi
def diff(f,i):
    return (np.roll(f,-1,i)-np.roll(f,1,i))/(2*dx)
def grad(f):
    return np.stack([diff(f,i) for i in range(3)],axis=3)
def geom(h):
    # d_i h_jk and Gamma^i_jk
    g=np.linalg.inv(h)
    vol=np.sqrt(np.linalg.det(h))
    d=grad(h)
    C=.5*E('...il,...jkl->...ijk',g,d+d.swapaxes(-3,-2)-np.moveaxis(d,3,5))
    t=E('...kik->...i',C)
    ric=sum(diff(C[...,i,:,:],i) for i in range(3))-grad(t)
    ric+=E('...l,...lij->...ij',t,C)-E('...kjl,...lik->...ij',C,C)
    return g,vol,E('...ij,...ij->...',g,ric)
def scalargrad(phi):
    # Scalar slot zero is the clock. Three rods have unit winding.
    w=grad(phi)
    w[...,1:]+=np.eye(3)
    return w
def V(h,phi):
    g,v,R=geom(h)
    w=scalargrad(phi)
    return v*(-R-8+.5*E('...ia,...ja,...ij->...',w,w,g))
def make(n):
    x,y,z=np.indices((n,n,n))*dx
    S=x.shape
    h=np.empty(S+(3,3))
    h[...,0,0]=1+.18*s(x)+.06*c(y-z)
    h[...,1,1]=1+.16*c(y)+.08*s(x-z)
    h[...,2,2]=1+.15*s(z)+.03*c(x+y)
    h[...,0,1]=h[...,1,0]=.09*c(x+y+z)
    h[...,0,2]=h[...,2,0]=.07*s(x-z)
    h[...,1,2]=h[...,2,1]=.08*c(y+z)
    X=np.empty_like(h)
    X[...,0,0]=.16*s(x)+.04*c(z+y)
    X[...,1,1]=.14*c(y)+.06*s(x+z)
    X[...,2,2]=.11*s(z)+.07*c(x+y)
    X[...,0,1]=X[...,1,0]=.12*c(y-x)
    X[...,0,2]=X[...,2,0]=.08*s(x+z)
    X[...,1,2]=X[...,2,1]=.09*c(y-z)
    N=1+.18*s(y)+.07*c(x-z)
    M=1+.4*s(x)+.27*c(y)+.2*s(z)+.07*c(x+z)
    return x,y,z,h,X,N,M
def pair(h,X,phi,p,N,M,alpha):
    # X contravariant, p per proper volume. The three winding rods are implicit.
    g,vol,R=geom(h)
    tr=E('...ij,...ij->...',h,X)
    pi=vol[...,None,None]*X
    A=2*h@X@h+(-1+2*alpha)*tr[...,None,None]*h
    def var(n):
        j=1e-24j
        return V(h+j*n[...,None,None]*A,phi+j*n[...,None]*p).imag/j.imag
    bracket=np.mean(N*var(M)-M*var(N))
    w=N[...,None]*grad(M)-M[...,None]*grad(N)
    v=E('...ij,...j->...i',g,w)
    lie=E('...k,...kij->...ij',v,grad(h))
    dv=grad(v)@h
    lie+=dv+dv.swapaxes(-1,-2)
    D=np.mean(E('...ij,...ij->...',pi,lie)+vol*E('...k,...ka,...a->...',v,scalargrad(phi),p))
    defect=4*alpha*np.mean(vol*E('...i,...i->...',grad(tr),v))
    return bracket,D,defect

print("mean per coordinate volume, gamma=1, c0=-8, 4 canonical scalar references")
tables=[[],[],[]]
for n in (8,12,16,24,32):
    dx=2*pi/n
    x,y,z,h,X,N,M=make(n)
    g,vol,R=geom(h)
    phi=np.stack([.17*s(x-z)+.14*c(y),.12*s(x+y),.1*c(y-z),.04*c(z)],axis=-1)
    p=np.stack([1+.2*c(x),.17*s(x-y),.33*c(y+z),.16*s(z+x)],axis=-1)
    tables[0].append((n,)+pair(h,X,phi,p,N,M,0))
    phi*=0
    momentum=vol[...,None,None]*X
    div=sum(diff((h@momentum)[...,i],i) for i in range(3))
    p[...,1:]=(2*div-E('...jk,...ijk->...i',momentum,grad(h)))/vol[...,None]
    Y=h@X
    trace=E('...ii->...',Y)
    for m,alpha in enumerate((0,.1),1):
        other=E('...ij,...ji->...',Y,Y)+(-.5+alpha)*trace**2+V(h,phi)/vol+.5*(p[...,1:]**2).sum(-1)
        assert other.max() < -1
        p[...,0]=np.sqrt(-2*other)
        assert np.max(abs(.5*p[...,0]**2+other))<1e-13
        out=pair(h,X,phi,p,N,M,alpha)
        assert abs(out[1])<1e-13
        tables[m].append((n,)+out)
for title,t in zip(('tilted clock off surface','solved loads','solved loads and changed trace'),tables):
    print(title)
    print(" n    bracket       generator        extra        unexplained")
    residuals=[]
    for n,b,d,e in t:
        residuals.append(abs(b-d-e))
        print("%2d   % .8f    % .8f    % .8f    %.8f"%(n,b,d,e,residuals[-1]))
    assert residuals[-1]<residuals[-3]*.30
assert tables[2][-1][3]>.01
print("centred scalar at the smooth and alternating frequencies")
print(" n   k    energy gap   bracket       target       difference")
for n in (16,64,256,1024):
    dx=2*pi/n
    x=dx*np.arange(n)
    N,M=c(x),s(x)
    for k in (1,n//2-1):
        p=c(k*x)
        w=diff(s(k*x),0)
        energy=.5*np.mean(p*p+w*w)
        b=np.mean(w*(N*diff(M*p,0)-M*diff(N*p,0)))
        d=np.mean(p*w*(N*diff(M,0)-M*diff(N,0)))
        print("%4d %3d    %.6f   % .6f    % .6f    % .6f"%(n,k,energy,b,d,b-d))
        assert abs(b-d*c(k*dx))<1e-11 and energy<=.501
assert abs(b-d+1)<1.e-4
