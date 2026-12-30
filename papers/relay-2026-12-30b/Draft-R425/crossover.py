"""Classical change of measure with interacting coherent motion. No experimental input."""
from math import exp, sqrt, log
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh

def cal(m,p,q,D,U):
    bits=(np.arange(2**(2*m+1))[:,None]>>np.arange(2*m+1))&1
    x=bits[:,m]
    l=bits[:,:m].sum(1)
    r=bits[:,m+1:].sum(1)
    mass=q**r*(1-q)**(m-r)
    ref=mass*q**l*(1-q)**(m-l)*x
    new=mass*p**l*(1-p)**(m-l)*x
    ratio=(p/q)**l*((1-p)/(1-q))**(m-l)
    coef=(1+(p-q)**2/(q*(1-q)))**m
    assert abs(ref@(ratio**2)-coef)<1e-10
    fin=bits[:,m+D:].sum(1)
    move=(abs(U.T)**2*(fin[None,:]>r[:,None])).sum(1)
    a,b=new@move,ref@move
    un=mass*q**l*(1-q)**(m-l)*q**x*(1-q)**(1-x)
    assert a*a<=coef*b+1e-10
    assert q*b<=un@move+1e-10
    assert un@move<=2*exp(-q*q*(D-1)**2/(2*m))+1e-10

def test():
    rng=np.random.default_rng(1003)
    m=3
    a=np.arange(2**(2*m+1))
    H=np.diag(rng.normal(size=len(a)))
    for i in range(2*m):
        j=a[((a>>i)&3)==1]
        k=j^(3<<i)
        H[j,k]=H[k,j]=rng.uniform(-1,1,size=len(j))
    l,V=eigh(H)
    n=0
    for t in (.1,1.,5.,15.):
        U=(V*np.exp(-1j*t*l))@V.T
        for D in (2,3):
            for i in range(2,7):
                for j in range(i,7):
                    cal(m,j/8,i/8,D,U)
                    n+=1
    print(n,'interacting seven-site likelihood and event comparisons')

def costs():
    lo,hi=1.e100,0.
    n=0
    for q0 in range(25,76):
        q=q0/100
        for p0 in range(q0,76):
            delta=(p0-q0)/100
            c=.14*sqrt(q*(1-q))
            for D in (2,10,100,1000,10000,1000000):
                rt=2*q*D/(c+sqrt(c*c+.04*delta*q*D))
                U=rt*rt
                assert abs((.01*delta*U+c*rt)/(q*D)-1)<1e-12
                ratio=U*(1+delta*D)/(D*D)
                lo=min(lo,ratio)
                hi=max(hi,ratio)
                n+=1
    print(n,'horizon comparisons. Sampled U / proposed scale from %.3f to %.3f'%(lo,hi))
    assert F(3,100)<F(4,100) and F(1,100)>F(41,10000)
    assert F(31,50)*F(7,10)<F(44,100)
    assert F(19,50)+F(31,50)*F(9,100)<F(44,100)
    print('Uniform limiting decision margins checked as rational inequalities')

if __name__=='__main__':
    test()
    costs()
