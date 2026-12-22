"""Quantum record inequalities and a direct finite-radius variance check."""
from fractions import Fraction as Q
from math import pi,exp,sqrt,erf
import numpy as np

def upper():
    # sum_j h^(2j) t^(2j)/(2j)! <= 1/(1-h^2 t^2/2)
    z=Q(1,50)*Q(17,4)**2
    grow=1/(1-z/2)
    assert grow<Q(5,4)
    vmax=Q(1,15)+Q(1,50)*grow/6
    assert vmax<Q(71,1000)
    vol=Q(4,3)*Q(22,7)/4**3
    c=2*4*Q(1,500)*Q(71,1000)*vol*Q(1,2)*Q(102,100)/4096
    assert c<Q(1,10**8)
    noise=((1-Q(1,5)*Q(312,100))**2+Q(311,100)**2)/(4*4096)
    assert noise>Q(24,1000)**2 and Q(41,100)**2*6>1
    diff=Q(41,100)*c/Q(24,1000)
    assert diff<Q(17,10**8)
    print('upper comparisons on original gate')
    print('incident coefficient < 71/1000, final slope <',c,'< 1e-8')
    print('free common mode variance coefficient >',noise)
    print('late sign accuracy excess at |lambda|/sqrt(hbar) <= 1 below 1.7e-7')
    # gives a necessary energy for P>=.75 using Phi(x)-.5 <= x/sqrt(2pi)
    assert Q(1,4)/Q(17,10**8)>1400000
    print('necessary ratio for 75 percent with this state and threshold > 1400000')

def ball(k):
    return 3*(np.sin(k)-k*np.cos(k))/k**3
def kernel():
    # cube of signed wave numbers, reduce to positive octant
    # use radius 1, h^2 = 1/50, comoving length 16, phi=r/a
    for a in (1,2,4,8):
        step=2*pi/(16*a)
        n=int(24/step)
        i=np.arange(n+1,dtype=float)
        v=np.where(i==0,1.,2.)
        m=2*n*n
        x=(i[:,None]**2+i**2).astype(int)
        hist=np.bincount(x.ravel(),(v[:,None]*v).ravel(),minlength=m+1)
        shell=np.zeros(3*n*n+1)
        for j in range(n+1):
            shell[j*j:j*j+m+1]+=v[j]*hist
        def check(cut):
            q=step*np.sqrt(np.arange(1,int((cut/step)**2)+1))
            w=np.sqrt(q*q-1/(50*a*a))
            return (shell[1:len(q)+1]*ball(q)**2/w).sum()/(2*(16*a)**3)
        print('a',a,'cut 6,12,24','%.9f %.9f %.9f'%(check(6),check(12),check(24)))
    lim=9/(16*pi*pi)
    print('infinite physical ball limit coefficient %.9f'%lim)
    assert abs(check(24)-lim)<.00015

def accuracy(ratio,R,count):
    shared=ratio
    return .5+.5*erf(shared/sqrt(2*(1+9/(16*pi*pi*R**2*count))))
if __name__=='__main__':
    upper()
    kernel()
    print('normalized example, mean equals shared standard deviation')
    for R in (.01,.1,.25,1.,10.):
        print('R',R,'one, 16, many','%.8f %.8f %.8f'%(accuracy(1,R,1),accuracy(1,R,16),.5+.5*erf(1/sqrt(2))))
