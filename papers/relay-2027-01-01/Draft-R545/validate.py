"""Prepared path checks and planned tail risks. No observed data."""
import numpy as np
from math import comb,sqrt,asin,sin,pi
from paths import sample, real_gram
from interval import interval

def neg(x,y):
    return np.linalg.norm(x-y)**2/4
def triple(q):
    return q*(3-4*q)**2 if q<.25 else 1.
def check(a,b,m,j):
    q=(neg(a[:,m],a[:,0])+neg(a[:,j],b[:,j])+neg(b[:,m],b[:,0]))/3
    p=neg(a[:,m+j],b[:,m+j])
    assert p<=triple(q)+2e-10
    return q,p
def row(branch,coef):
    norm=sum(abs(coef))
    if norm==0:return 0.,0.
    x=np.sqrt(abs(coef)/norm)
    lifted=branch*(np.sign(coef)*x)[None,:]
    assert abs(np.linalg.norm(lifted)-1)<1e-8
    amp=lifted@x
    assert np.linalg.norm(amp-branch@coef/norm)<1e-12
    return norm,np.linalg.norm(amp)**2
def validate(a,b,c,d,sign):
    m=len(c)
    paths=[a[:,:m+1],np.column_stack((a[:,1:m+1],b[:,1:m+1])),b[:,:m+1]]
    coefs=[np.r_[-c,1.],np.r_[c,-sign*d],np.r_[-d,1.]]
    e=[row(y,v) for y,v in zip(paths,coefs)]
    l=sum(x for x,q in e)
    pooled=sum(x*q for x,q in e)/l
    value=neg(a[:,-1],sign*b[:,-1])
    assert value<=sum(x*sqrt(q) for x,q in e)**2/4+1e-9
    assert value<=l*l*pooled/4+1e-9

def tail(first,last,p):
    return sum(comb(200,k)*p**k*(1-p)**(200-k) for k in range(first,last+1))
def main():
    rng=np.random.default_rng(5454)
    for m in range(1,11):
        for n in [2,3,7,15]:
            a,b=sample(n,2*m,rng)
            for j in range(1,m+1):check(a,b,m,j)
            if m<=3:
                (lo,hi),result=interval(real_gram(a[:,:m+1],b[:,:m+1]))
                for sign,ret in zip([-1,1],result):
                    validate(a[:,:m+2],b[:,:m+2],ret[4],ret[5],sign)
    print("220 two-path bounds and 24 fitted coefficient tests passed")
    for j in [1,3,10,17]:
        for angle in np.linspace(0,pi/6,51):
            theta=angle*np.arange(3*j+1)/j
            x=np.array([np.cos(theta),np.sin(theta)])
            q,p=check(x*np.array([[1],[-1]]),x,2*j,j)
            assert abs(p-triple(q))<1e-12 and abs(q-sin(angle)**2)<1e-12
    print("204 equality examples for three-path-length inequality")
    q0=sin(asin(.5)/3)**2
    b=.002
    a=tail(0,1,q0-b)
    c=tail(66,200,.25+b)
    assert max(a,c)<.05
    print("Validation null floor %.9f, with allowance %.9f"%(q0,q0-b))
    print("200 trials, at most one negative, risk %.9f"%a)
    print("200 held-out trials, at least 66 negative, risk %.9f"%c)
    print("Upper false flag bound %.9f"%max(a,c))
    print("At q=0 with full upward allowance, pass %.9f"%tail(0,1,b))
if __name__=="__main__": main()
