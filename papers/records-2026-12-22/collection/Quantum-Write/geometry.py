"""Positive Einstein sigma model. Curvature, constraint and independent jet checks."""
from fractions import Fraction as F
from itertools import combinations
from math import cos, sin, tanh, pi, sqrt, log
import numpy as np

K=10**12
M=10**6
SHIFT=log(100000)
basis=np.eye(4)
pairs=list(combinations(range(4),2))
def ljet(x):
    if x<=0 or x>=2:return 0.,0.,0.
    s,c=sin(x*pi/2),cos(x*pi/2)
    return s**4/5,2*pi*s**3*c/5,pi*pi*(3*s*s*c*c-s**4)/5

def testfields(x,q,w):
    # Writer or reader plateau. Coordinates are normalized and the initial shear
    # is removed by a constant linear change. Derivative slots are last.
    l,r,v=ljet(x)
    if x>SHIFT:
        assert .001<x-SHIFT<.012
        amp=100
    else:amp=0
    H=(1+tanh(q))/2
    Hp=2*H*(1-H)
    Hpp=2*(1-2*H)*Hp
    a=1+amp/K*H*sin(w)
    da=amp/M*np.array([0.,0.,Hp*sin(w),H*cos(w)])
    d2a=np.zeros((4,4))
    d2a[2:4,2:4]=amp*np.array([[Hpp*sin(w),Hp*cos(w)],[Hp*cos(w),-H*sin(w)]])
    G=np.diag([a*a,1.,1.,1.])
    dG=np.zeros((4,4,4)); ddG=np.zeros((4,4,4,4))
    dG[0,0]=2*a*da
    ddG[0,0]=2*(np.outer(da,da)+a*d2a)
    dG[1,2,0]=dG[2,1,0]=r
    ddG[1,2,0,0]=ddG[2,1,0,0]=v
    ddG[1,1,0,0]=2*r*r
    return G,dG,ddG

def derivatives(G,dG,ddG):
    D=np.linalg.inv(G)
    def lower(d):
        return .5*(d+d.transpose(0,2,1)-d.transpose(2,0,1))
    mat=np.einsum('ab,bij->aij',D,lower(dG))
    dm=np.zeros((4,4,4,4))
    for k in range(4):
        dm[:,:,:,k]=np.einsum('ab,bij->aij',D,
            lower(ddG[:,:,:,k])-np.einsum('ab,bij->aij',dG[:,:,k],mat))
    return mat,dm

def curvature(G,mat,dm):
    A=np.zeros((6,6))
    frame=np.diag(1/np.sqrt(np.diag(G)))
    for r,(i,j) in enumerate(pairs):
        R=dm[:,j,:,i]-dm[:,i,:,j]+mat[:,i,:]@mat[:,j,:]-mat[:,j,:]@mat[:,i,:]
        for s,(k,l) in enumerate(pairs):
            A[r,s]=(G@R)[k,l]*frame[i,i]*frame[j,j]*frame[k,k]*frame[l,l]
    assert np.linalg.norm(A-A.T)<1.e-10
    return A

def cauchy(G,dG,ddG,mat,dm):
    # Taylor coefficient of pullback from the scalar Cauchy equation, using
    # coordinate acceleration and its spatial derivative. No curvature input.
    lam=1/sqrt(3)
    u=basis[0]/sqrt(G[0,0])
    du=-.5*np.outer(u,dG[0,0,1:4]/G[0,0])
    E=basis[:,1:]
    assert abs(np.trace(E.T@G@E)+u@G@u-12*lam**2)<1e-12
    assert np.linalg.norm(u@G@E)<1e-12
    P=E@E.T-np.outer(u,u)
    acc=-3*lam*u+np.einsum('aij,ij->a',mat,P)
    da=-3*lam*du+np.einsum('aijk,ij->ak',dm[:,:,:,1:],P)-2*np.einsum('aij,i,jk->ak',mat,u,du)
    A=np.einsum('ijk,k->ij',dG,u)
    B=np.einsum('ijk,k->ij',dG,acc)+np.einsum('ijkl,k,l->ij',ddG,u,u)
    h1=E.T@A@E+du.T@G@E+E.T@G@du
    C=da.T@G@E+2*du.T@A@E
    h2=E.T@B@E+2*du.T@G@du+C+C.T
    return h1,h2

def verify(x,q=0.,w=0.):
    G,dG,ddG=testfields(x,q,w)
    mat,dm=derivatives(G,dG,ddG)
    A=curvature(G,mat,dm)
    U,V=cauchy(G,dG,ddG,mat,dm)
    S=np.zeros((3,3))
    pred=np.zeros_like(A)
    if x>SHIFT:
        H=(1+tanh(q))/2
        r=(1-tanh(q)**2)/2
        v=-2*r*tanh(q)
        F=100/(1+1.e-10*H*sin(w))
        pred[1:3,1:3]=-F*np.array([[v*sin(w),r*cos(w)],[r*cos(w),-H*sin(w)]])
    else:
        l,r,v=ljet(x)
        S[0,1]=S[1,0]=r
        pred[0,0]=-3*r*r/4
        pred[1,1]=pred[3,3]=r*r/4
        pred[0,1]=pred[1,0]=-v/2
    assert np.linalg.norm(pred-A)<2e-10
    assert np.linalg.norm(U-S)<2e-10
    assert np.linalg.norm(V+sqrt(3)*S-.5*S@S+2*A[:3,:3])<2e-10
    return A,U,V

def rigorous():
    # 7 < exp(2) < 8 and 100/(1+10^-10) < 100.
    a=y=F(1)
    for j in range(1,12):
        a*=F(2,j);y+=a
    assert 7<y<y+a*F(2,12)/(1-F(2,13))<8
    assert 100*F(7,8)/(1+F(1,10**10))>F(8749,100)
    assert 100*F(1,8)<13
    # On the actual read plateau of Lift, H(-2.8)=1/(1+exp(5.6)).
    # exp(5.6) < 271 from Taylor's theorem with a geometric tail.
    a=y=F(1)
    for j in range(1,25):
        a*=F(28,5*j);y+=a
    assert y+a*F(28,5*25)/(1-F(28,5*26))<271
    assert F(6,1)/F(314159,100000)+F(12,10**6)+F(275,316)+F(22,10**5)<F(28,10)
    base=100*(1-F(1,K//100))*F(999,1000)*F(97,10**7)**2
    for h,cap,lower,wlow in [(F(7,8),F(11,10**9),F(82,10**10),F(48,10**4)),
                              (F(1,272),F(11,8*10**9),F(34,10**12),F(16,10**6))]:
        assert base*h>lower
        Wmin=lower*1090**2/2-cap*1201**3/(6*99999)
        assert Wmin>wlow
        val=200*h*F(999,1000)*Wmin/(1+F(1,K//100))
        if h==F(7,8): assert val>F(84,100)
        else: assert val*F(13,8)>F(18,10**6)
    print('Original symmetric histories at t=101200. Target scalar above 0.84 or below -0.000018.')
    print('Separate rank-four test. W-sectional curvature above 87.49 or below 12.50.')

def main():
    rigorous()
    xc=SHIFT+.007
    A,_,V=verify(2/3)
    print('Write at 2/3. Scalar %.9f, spatial pullback second trace %.9f'%(2*np.trace(A),np.trace(V)))
    assert abs(2*np.trace(A)+27*pi*pi/3200)<1e-12
    assert np.linalg.matrix_rank(A,tol=1e-8)==3
    A,_,V=verify(1.)
    assert abs(V[0,1]+pi*pi/5)<1e-11
    print('Write at 1. Mixed second derivative %.9f'%V[0,1])
    A,_,V=verify(xc)
    assert abs(V[1,2]-100.)<1e-10
    print('Read at q=W=0. Mixed second derivative %.9f'%V[1,2])
    for q in [-1.,1.]:
        A,_,V=verify(xc,q,pi/2)
        print('Read at q=%+g W=pi/2. Scalar %.8f, W-sectional %.8f, spatial pullback second trace %.8f'%
              (q,2*np.trace(A),-.5*V[2,2],np.trace(V)))
    for x in np.linspace(.01,1.99,129):verify(x)
    for q in np.linspace(-3,3,21):
        for w in np.linspace(-pi,pi,17):verify(xc,q,w)
    print('129 write and 357 read comparisons passed. Curvature and independent Cauchy jets.')
if __name__=='__main__':main()
