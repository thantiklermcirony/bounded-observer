"""Two laws with the same support limit and local measurements. Fit uses simulated targets only."""
from pathlib import Path
import sys
from math import comb,factorial,pi
import numpy as np
from scipy.signal import fftconvolve
from scipy.optimize import least_squares
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Forest'))
from domain import base,poly,indices,b
from wide import means
from waves import interp

L=pi/(.01*factorial(11))*sum((-1)**k*comb(12,k)*(6-k)**11 for k in range(6))
a0=base(3)
h=.00275
c=.083+8*h
D=.205
def groups():
    out=[]
    for k in indices:
        j=np.arange(k-14000,k+14001)
        x=abs(np.log(b(j)/b(k)))
        out.extend([j[abs(j-k)<=140],j[(abs(j-k)>140)&(x<=.05)],j[(x>.05)&(x<=.1)]])
    return out
def sinc(z):return np.sinc(z/pi)
def basis(j):
    # Truncated only here for numerical exploration of the selected high degrees.
    shift=20000
    a=np.arange(min(j)-shift,max(j)+shift+1)
    d=np.arange(-shift,shift+1)
    w=c/pi*sinc(c*d)*sinc(h*d)**8
    v=fftconvolve(base(a)/a,w,mode='valid')[j-min(j)]
    return v*j/base(j)
def pulse(j):
    from proof import coefficients,nodes
    t,x=coefficients(nodes()[0])
    t=np.array(list(map(float,t)))
    x=np.array(list(map(float,x)))
    return sinc(h*j)**8*(np.sin(j[:,None]*t)@x)*j*a0/base(j)
def alter(j):
    V=base(j)/(j*j*poly(j))
    kk=np.arange(min(j),max(j)+1)
    ticks=np.arange(-len(kk)+1,len(kk))
    w=sinc(ticks*.01)**12/L
    mats=[]
    for i,g in enumerate(groups()):
        v=np.zeros(len(kk))
        v[g-min(j)]=base(g)/(g*g*poly(g))
        amp=fftconvolve(v,w,mode='same')[j-min(j)]/V
        arg=D*(j-indices[i//3])
        mats.append([amp*np.cos(arg),amp*np.cos(2*arg)])
    return np.array(mats).transpose(1,2,0)

def weights(q):
    return np.r_[-2*q,.5*q*q]/np.tile(1+.5*q*q,2)
def solve():
    j=np.sort(np.concatenate(groups()))
    assert len(j)==len(np.unique(j))
    X=alter(j)
    A=X.transpose(1,0,2).reshape(len(j),-1)
    T=interp(b(j))
    target=2*np.log(abs(T[:,1]/T[:,0]))
    v=basis(j)+pulse(j)
    M=means(j)
    def err(q):return M@(np.log(v+A@weights(q))-target)
    def jac(q):
        e=1+.5*q*q
        g=(X[0]*(-2+q*q)+X[1]*q)/(e*e)
        return (M/(v+A@weights(q)))@g
    fit=least_squares(err,np.tile([.14,.62,.62],3),jac=jac,bounds=(0.,.82),ftol=1e-12,xtol=1e-12,gtol=1e-12)
    assert fit.success
    q=np.round(fit.x,10)
    other=v+A@weights(q)
    return j,q,v,other,M,target
def main():
    j,q,v,other,M,target=solve()
    for row in q.reshape(3,3):print(' '.join('%.10f'%x for x in row))
    print('L %.9f min multiplier %.8f max multiplier %.8f'%(L,min(other),max(other)))
    print('centre width target first second arithmetic_second')
    z=M@np.log(other)
    for i,row in enumerate(zip(np.exp(M@target),np.exp(M@np.log(v)),np.exp(z),M@other)):
        print(indices[i//3],(i%3)*.05,*('%.9f'%k for k in row))
    print('sample discrepancy below 2e-8 in log means')
    assert max(abs(z-M@target))<2e-8
if __name__=='__main__':main()
