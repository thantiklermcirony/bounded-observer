"""Controlled tests for Audit.md. The constants are illustrative model choices."""
from pressure import Model
from math import sqrt, sin, log
import numpy as np
rng=np.random.default_rng(584021)
D,r,m,h=3,.5,2,1
P=Model(r,D,m)
e,pstar,ustar,y,a=P.efficient(h)
K=P.K
t=pstar/K
target=t*t*4/7

def bound(loss,xi):
    assert 0<xi<e-P.start
    rem=max(P.best(e+v*xi)[0]-h-v*xi*pstar for v in (-1,1))
    z=28*loss+(loss+rem)/(K*xi)
    return 232*t*t*loss+(7*z+3.45*loss)/t

def confidence(M,n,alpha=.01,prefix=True):
    return M/n+e*sqrt(log((n*(n+1) if prefix else 1)/alpha)/(2*n))
def required(M,l,prefix):
    lo,hi=1,2
    while confidence(M,hi,prefix=prefix)>l:hi*=2
    while hi-lo>1:
        x=(lo+hi)//2
        if confidence(M,x,prefix=prefix)<=l:hi=x
        else:lo=x
    assert confidence(M,lo,prefix=prefix)>l
    return hi

def tilted(d,y0,a0):
    model=Model(r,d,m)
    p,C=model.table(y0,a0)
    z=4*a0*(1-a0)*sin(y0/2)**2
    s2=z**2*(1-r**max(0,d-2))/(1-r**d)
    s3=z**3*(1-r**max(0,d-3))/(1-r**d)
    return p,C,s2,s3

def trials():
    print('Critical e=%.10f, p=%.10f, target=%.10f'%(e,pstar,target))
    print('Loss, price step, predicted two-success error, fixed-n and anytime n (M=1000, 99%)')
    for loss,xi in [(1e-4,.1),(1e-5,.03),(1e-6,.01)]:
        print('%.0e %.3f %.9f'%(loss,xi,bound(loss,xi)),
              required(1000,loss,False),required(1000,loss,True))
    count=meaningful=0
    for d in range(2,14):
        for z in np.geomspace(1.e-5,.1,12):
            for j in range(40):
                yy=y+rng.uniform(-z,z)
                aa=a+rng.uniform(-z,z)
                p,C,s2,s3=tilted(d,yy,aa)
                loss=h+C-e*p+4*s3
                assert loss>=0 and s3<=3.45*loss
                for xi in (.01,.1,.2):
                    assert abs(s2-target)<=bound(loss,xi)
                count+=1
                meaningful+=bound(loss,.1)<.1
    print('Tilted trials',count,'including bounds below 0.1',meaningful)
    # Perturb by a small fraction of a longer ladder. Each flag sees the same
    # contact odds and conditional count intervals, even under pooled control.
    n=0
    for d in range(4,12):
        for alpha in np.geomspace(1.e-9,.1,30):
            p,C,s2,s3=tilted(d,y,a)
            loss=alpha*(h+C-e*p+4*s3)
            assert 0<alpha*s3<=3.45*loss
            assert alpha*abs(s2-target)<=bound(loss,.03)
            n+=1
    print('Rare longer components with positive triple rates',n)
    # A deterministic enumeration of paths. At every node choose between
    # two feasible designs using the current reserve. There are three events.
    designs=[tilted(j,y,a) for j in (3,6)]
    M=42.
    tree=[(M,1.)]
    totloss=paid=spill=balance=0.
    for i in range(10):
        new=[]
        for R,weight in tree:
            p,C,_,s3=designs[int(R>36.)]
            c=h+C
            if R<c+4:
                balance+=R*weight
                continue
            paid+=weight
            totloss+=weight*(c-e*p+4*s3)
            for event,pr in [(0,1-p),(e,p-s3),(e-4,s3)]:
                if pr==0:continue
                rp=R-c+event
                assert rp>=0
                spill+=max(0,rp-M)*weight*pr
                new.append((min(M,rp),weight*pr))
        tree=new
    balance+=sum(R*w for R,w in tree)
    assert abs(totloss+balance+spill-M)<1.e-9
    print('10-round policy expected payments %.6f, loss %.6f, balance %.6f, spill %.6f'%
          (paid,totloss,balance,spill))
    print('Budget identity and escrow check passed')
if __name__=='__main__':trials()
