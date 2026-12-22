"""Analytic five-node return table, independent inverse, and transition."""
import numpy as np
from math import log1p,cosh,sqrt
from fractions import Fraction as F

def sign(w):
    u=(1+5*w)/(6*w*w)
    return (1+2*u)**3*(1+3*u)**2-(1+u)**6

def comparison(w):
    L=np.zeros((5,5))
    L[:2,2:]=L[2:,:2]=-w
    L[np.diag_indices(5)]=-L.sum(axis=1)
    R=np.linalg.inv(np.eye(5)+L)
    m=np.sqrt(np.diag(R))
    D=-np.log(R/(m[:,None]*m[None,:]))
    u=(1+5*w)/(6*w*w)
    x,y=log1p(2*u),log1p(3*u)
    z=.5*(x+y-log1p(u))
    assert np.allclose([x,y,z],[D[0,1],D[2,3],D[1,2]],atol=1e-10,rtol=0)
    assert x>z and 2*y>3*z
    d=sqrt(x*x/4+y*y/3)/z
    H=np.eye(5)-.2
    V=np.linalg.eigvalsh(-H@D@H)
    assert (sign(w)>=0)==(V.min()>-1e-10)
    for k in [.05,.2,.75,1,2]:
        assert (1+cosh(k*x))*(1+2*cosh(k*y))>6*cosh(k*z)**2
    return x,y,z,(d-1)/(d+1),V.min()
if __name__=='__main__':
    a,b=F(1,100),F(1,10)
    for _ in range(65):
        m=(a+b)/2
        if sign(m)<0:a=m
        else:b=m
    print('Transition in weight %.13f'%float((a+b)/2))
    print('w x y z exact flat relative error percent minimum eig')
    for w in [.001,.01,.05,.05596,.05597,.06,.1,.5,1.,5.]:
        x,y,z,eps,v=comparison(w)
        print('%.5f %.8f %.8f %.8f %.7f %.9f'%(w,x,y,z,100*eps,v+0.))
