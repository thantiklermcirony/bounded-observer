"""Two clocks and the cost in physical-time relative entropy. Natural logs."""
import math as m
from itertools import product
from fractions import Fraction as F
import numpy as np
from scipy.special import logsumexp,gammaln
from scipy.optimize import brentq

def table(n,A):
    i=np.arange(n+1)
    x=2*i/n-1
    b=gammaln(n+1)-gammaln(i+1)-gammaln(n-i+1)-n*m.log(2)
    b-=logsumexp(b)
    L=n*np.log(np.cosh(A*x))
    z=logsumexp(b+L)
    p=b+L-z
    assert abs(logsumexp(p))<1.e-11
    return x,b,p,z,L

def entropy(p,b):
    return np.dot(np.exp(p),p-b)

def clipped(p,b,r):
    if r==1:return p
    if r==0 or m.log(r)<=min(b-p):return b
    def weight(c): return np.maximum(p+m.log(r),b+c)
    c=brentq(lambda c:logsumexp(weight(c)),m.log1p(-r)-1,0,xtol=1.e-14)
    opt=weight(c)
    assert abs(logsumexp(opt))<1.e-11 and min(opt-(p+m.log(r)))>=0
    return opt

def robust_ceiling(p,b,tv):
    # At rate r the retained law is coordinatewise bounded by b/r.
    def deficit(t):
        gap=p-b+t
        hit=gap>0
        return np.dot(np.exp(p[hit]),-np.expm1(-gap[hit]))
    if tv==0:return min(b-p)
    if deficit(0)<=tv:return 0.
    t=brentq(lambda t: deficit(t)-tv, min(b-p),0,xtol=2.e-14)
    # Clip excess mass. Spread it back into the spare capacity.
    base=np.minimum(p,b-t)
    short=np.maximum(0,np.exp(b-t)-np.exp(base))
    law=np.exp(base)+tv*short/sum(short)
    assert abs(sum(law)-1)<1.e-11 and abs(np.abs(law-np.exp(p)).sum()/2-tv)<2.e-12
    assert np.all(law<=np.exp(b-t)+1.e-12)
    return t

def info(n,A):
    x,b,p,z,L=table(n,A)
    # Count transition, conditional output bits and count mutual information.
    f=np.tanh(A*x)
    J=A*x*f-np.log(np.cosh(A*x))
    w=np.exp(p)
    h=n*(m.log(2)-w@J)
    P=b[None,:]+n*A*np.outer(x,x)-L[:,None]
    assert abs(np.exp(P).sum(axis=1)-1).max()<1.e-11
    assert abs(w@np.exp(P)-w).max()<1.e-11
    I=(w[:,None]*np.exp(P)*(P-p[None,:])).sum()
    hc=-(w[:,None]*np.exp(P)*P).sum()
    D=entropy(p,b)
    assert abs(I+h+D-n*m.log(2))<1.e-8
    assert abs(hc+I+p@w)<1.e-9
    assert 0<I<m.log(n+1)
    print('new microscopic bits %.9f, order bits %.9f, predictive bits %.9f, new count bits %.9f'%tuple(v/m.log(2) for v in (h,D,I,hc)))
    print('100 ticks entropy given initial, all signs %.6f, counts %.6f'%(100*h/m.log(2),100*hc/m.log(2)))

def report(n,A):
    x,b,p,z,L=table(n,A)
    full=entropy(p,b)
    rates=(z-L.max(),z-A*n)
    assert abs(sum(np.exp(p))-1)<1.e-10
    print('N',n,'A',A,'D(nats) %.9f D(bits) %.9f'%(full,full/m.log(2)))
    info(n,A)
    print('flat baseline max %.9g, local comparison rate %.9g, centre/max %.9g'%tuple(m.exp(u) for u in (*rates,min(L)-max(L))))
    for tag,law in [('baseline',b),('events',p)]:
        mode=np.flatnonzero(law>max(law)-1e-9)[-1]
        print(tag,'|mode| %.6f, |x|>=0.2 %.9g, |x|>=0.3 %.9g, E|x| %.9f'%
            (abs(x[mode]),sum(np.exp(law)[abs(2*np.arange(n+1)-n)*5>=n]),
             sum(np.exp(law)[abs(2*np.arange(n+1)-n)*10>=3*n]),np.exp(law)@abs(x)))
    print('rate, minimal bits, lower bound bits, simple mixture bits')
    for r in (.01,.1,.25,.5,.9,1):
        v=clipped(p,b,r)
        mix=np.logaddexp(p+m.log(r),b+m.log1p(-r)) if r<1 else p
        h=-r*m.log(r)-(1-r)*m.log(1-r) if r<1 else 0.
        opt=entropy(v,b)
        assert r*full-h-1.e-10<=opt<=entropy(mix,b)+1.e-10<=r*full+2.e-10
        print('%.2f %.9f %.9f %.9f'%(r,opt/m.log(2),max(0,r*full-h)/m.log(2),entropy(mix,b)/m.log(2)))
    limit=brentq(lambda r:entropy(clipped(p,b,r),b)-m.log(2),1e-8,1)
    print('max event fraction for one bit of order %.9f'%limit)
    for tv in [0.,.0001,.01,.05,.10,.25,.50]:print("TV limit",tv,"flat ceiling %.9g"%m.exp(robust_ceiling(p,b,tv)))
    S=abs(2*np.arange(n+1)-n)*10>=3*n
    print('max event rate at flat baseline for TV error .01 via |x|>=.3 %.9g'%(sum(np.exp(b)[S])/(sum(np.exp(p)[S])-.01)))

def local_exact(n):
    # A = n log(2)/2. Each disagreeing comparison passes with probability 1/2.
    signs=list(product((-1,1),repeat=n))
    matrix=[]
    for u in signs:
        q=F(1,2**u.count(-1))
        v=F(1,2**u.count(1))
        tick=((q+v)/2)**n
        row=[]
        for w in signs:
            mismatch=sum(i!=j for i in u for j in w)
            joint=F(1,2**(n+mismatch))
            assert joint==tick*(q/(q+v))**w.count(1)*(v/(q+v))**w.count(-1)
            row.append(joint)
        assert sum(row)==tick
        matrix.append(row)
    assert matrix==list(map(list,zip(*matrix)))
    total=sum(map(sum,matrix))
    stationary=[sum(v)/total for v in matrix]
    assert all(stationary[i]*matrix[i][j]/sum(matrix[i])==matrix[j][i]/total
               for i in range(len(matrix)) for j in range(len(matrix)))
    return len(matrix)**2

if __name__=='__main__':
    print('exact microscopic transitions',sum(local_exact(n) for n in range(1,7)))
    for A in (1.05,1.1025): report(450,A)
    print('n, A, D per spin nats, C(.1) per spin nats, log flat rate per spin')
    for A in (.9,1.,1.05,1.1025,1.5):
        for n in (450,1800,7200,28800):
            x,b,p,z,L=table(n,A)
            print(n,A,'%.9f %.9f %.9f'%(entropy(p,b)/n,entropy(clipped(p,b,.1),b)/n,(z-max(L))/n))
        if A>1:
            x=brentq(lambda u:m.tanh(A*u)-u,1.e-8,1.)
            J=x*m.atanh(x)+.5*m.log1p(-x*x)
            print('limit',A,'%.9f %.9f %.9f'%(J,.1*J,m.log(m.cosh(A*x))-J-m.log(m.cosh(A))))
