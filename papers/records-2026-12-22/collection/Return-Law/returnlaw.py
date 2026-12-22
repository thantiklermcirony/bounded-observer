"""Finite positive matrices and two independent checks of the entire-function bound."""
from math import sin,cos,pi,sqrt,exp,log,tanh,acosh,cosh,sinh,asinh,atan
import numpy as np
def rot(a):return np.array([[cos(a),-sin(a)],[sin(a),cos(a)]])
def step(m,theta=pi/2):
    return acosh(cos(pi/m)/cos((pi+theta)/m))
def sweep(m):
    d=step(m)
    p=np.eye(2)
    angle=1.5*pi/m
    for j in range(1,m+1):
        q=rot(j*angle)
        factor=q@np.diag([exp(d),exp(-d)])@q.T
        assert np.linalg.eigvalsh(factor).min()>0.
        p=factor@p
    assert np.linalg.norm(p-rot(pi/2))<5e-11
    return exp(2*m*d)
def real_terms(ell,j):
    Omega=sqrt(pi*pi+ell*ell)
    nodes=np.sqrt((pi*j)**2-Omega**2)/ell
    w=-2*sin(Omega)/Omega*(j*pi)**2/((1+nodes**2)*ell**2*nodes**2)
    return nodes,w
def gap_test(n,seed,N=8192):
    rng=np.random.default_rng(seed)
    Y=np.eye(n)
    matrices=[]
    def add(V,e):
        nonlocal Y
        Y=(V*np.exp(e))@V.T@Y
        matrices.append((V,e))
    for j in range(5):
        A=rng.normal(size=(n,n))
        e,v=np.linalg.eigh((A+A.T)/2)
        add(v,e/max(abs(e))*.48)
    # Positive terminal adjustment makes C_*=O by removing the left polar factor.
    e,v=np.linalg.eigh(Y@Y.T)
    add(v,-.5*np.log(e))
    ell=sum(max(abs(e)) for v,e in matrices)
    assert 0<ell<pi*sqrt(3) and np.max(abs(Y.T@Y-np.eye(n)))<2e-11
    b=rng.normal(size=n)
    b/=np.linalg.norm(b)
    a=Y@b
    j=np.arange(2,N+1,dtype=float)
    nodes,w=real_terms(ell,j)
    Z=np.tile(b,(N-1,1)).astype(complex)
    for v,e in matrices:
        Z=((Z@v)*np.exp(1j*nodes[:,None]*e))@v.T
    g=Z.real@a
    total=w@(1+(-1)**j*g)
    lhs=a@b+cos(sqrt(pi*pi+ell*ell))
    assert min(w)>0 and min(1+(-1)**j*g)>-1.e-10
    assert -1.e-10<=lhs-total<=8.1*ell*ell/(pi**3*N)+1.e-10
    assert np.arccos(np.clip(a@b,-1,1))<=sqrt(pi*pi+ell*ell)-pi+1.e-10
    print('%2d %.6f %.9f %.9f'%(n,ell,lhs,total))
def approx(d2):
    r=asinh(sqrt(d2)/2)
    theta=sqrt(pi*pi+(pi+r)**2)-pi+atan(sinh(r))
    return theta,sin(min(pi/2,theta))
def curve(B):
    r=min(log(B)/2,acosh(1.5))
    ell=pi/2/tanh(r)+pi*tanh(r/2)
    return exp(2*ell)
def main():
    print('binary count, log cost, area ratio, excess percent')
    limit=exp(pi*sqrt(5))
    for m in (4,5,6,8,10,20,50,100,500):
        T=sweep(m)
        assert T>limit
        print('%3d %.9f %.6f %.6f'%(m,log(T),T,100*(T/limit-1)))
    print('n  cost  gap  sum through 8192')
    for n in [2,3,5,10,20,32]:
        gap_test(n,n+44)
    print('paired calibration tolerance and angular limit at flat budget')
    for d in [0,.002,.01,.04,.09]:
        a,c=approx(d)
        print('%.4f %.6f %.8f'%(d,a*180/pi,c))
    assert approx(.002)[1]+.00301<.977
    # The normalized open shear path restores one gain, not its reciprocal.
    s=pi
    C=rot(s/2)@np.array([[1,s],[0,1.]])
    M=np.linalg.inv(C.T@C)
    assert abs(np.linalg.norm(C[:,0])-1)<1.e-12
    assert abs(M[0,0]-1-pi*pi)<1.e-12 and abs(C[0,0])<1.e-12
    print('false return at T=%.7f with squared gains 1 and %.8f'%(exp(pi),M[0,0]))
if __name__=='__main__':main()
