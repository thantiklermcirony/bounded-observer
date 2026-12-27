"""Entropy deficit and distinguishability at unit total weight."""
from math import log,exp
import numpy as np
from scipy.optimize import brentq

def tilted(h,beta):
    a=beta*h
    z=max(a)
    w=np.exp(a-z)
    return z+log(np.mean(w)),w/w.sum()

def kl(q):
    use=q[q>0]
    return float(use@np.log(len(q)*use))

def from_s(h,s):
    assert abs(h.mean())<1e-12 and s>0
    out=[]
    for sign in [1,-1]:
        def gap(x):return tilted(h,x*sign)[0]-s
        end=1.
        while gap(end)<0:end*=2
        beta=sign*brentq(gap,0,end,xtol=1e-14)
        _,q=tilted(h,beta)
        out.append((beta,q,q@h))
    (b,q,u),(a,r,v)=out
    t=1/(1/u-1/v)
    p=t/u
    cost=(b-a)*t-s
    assert abs(p*kl(q)+(1-p)*kl(r)-cost)<2e-10
    assert abs(p*u+(1-p)*v)<2e-12
    return t,cost,p,q,r

def realize(h,point,N):
    t,cost,p,q,r=point
    d=len(h)
    m=d*N
    k=d*max(1,min(N-1,round(p*N)))
    mu=np.r_[np.repeat(d*p*q/k,k//d),np.repeat(d*(1-p)*r/(m-k),(m-k)//d)]
    cells=np.column_stack((np.repeat((p*q/k)[:,None],k,axis=1),
                           np.repeat(((1-p)*r/(m-k))[:,None],m-k,axis=1)))
    # Reorder individual eigenstates to realize the desired joint diagonal.
    order=np.argsort(cells.ravel(),kind='stable')
    actual=np.empty(d*m)
    actual[order]=np.sort(np.repeat(mu/d,d))
    actual=actual.reshape((d,m))
    assert np.allclose(actual,cells,rtol=1e-11,atol=1e-15)
    before=actual.sum(axis=0)
    after=(1+h)@actual
    err=abs(before-after).sum()/2
    assert abs(err-t)<1e-11 and abs(after.sum()-1)<2e-11
    loss=p*log(p*m/k)+(1-p)*log((1-p)*m/(m-k))
    assert abs(kl(mu)-cost-loss)<1e-10 and loss>=-1e-12
    return loss

def spike(d,b):
    z=1+exp(-2*b)+(d-2)*exp(-b)
    t=(1-exp(-2*b))/(2*z)
    return t,(2*b*t-(b+log(z/d)))/log(2)

def main():
    rng=np.random.default_rng(271)
    count=0
    for d in range(2,12):
        for _ in range(4):
            h=rng.uniform(-1,1,size=d)
            h-=h.mean()
            h/=-h.min()
            prev=0.
            for z in [.02,.1,.4,1.5]:
                point=from_s(h,z)
                assert point[0]>prev and point[0]<h.max()/(1+h.max())+1e-10
                prev=point[0]
                for N in [2,9,50]:
                    realize(h,point,N)
                    count+=1
    print(count,'basis permutations. Score, unit total and entropy identity checked.')
    h=np.array([-.8,-.4,.05,.15,1.])
    point=from_s(h,.4)
    print('Asymmetric example. Target, lower bound in bits, event probability',*(f'{x:.8f}' for x in [point[0],point[1]/log(2),point[2]]))
    for N in (2,5,10,100,1000):
        print('m',len(h)*N,'extra bits',f'{realize(h,point,N)/log(2):.10f}')
    print('Two defects of size one. d, one pure bit TV, TV at 1 bit with flexible spectrum, bits at TV=.25, saturation bits')
    for d in (4,8,16,64,256,1024,65536):
        beta=brentq(lambda b:spike(d,b)[1]-1,0,50)
        t=spike(d,beta)[0]
        b=brentq(lambda b:spike(d,b)[0]-.25,0,50)
        cost=spike(d,b)[1]
        if d<=64:
            h=np.r_[1.,-1.,np.zeros(d-2)]
            point=from_s(h,tilted(h,beta)[0])
            assert abs(point[0]-t)<2e-10
            assert abs(realize(h,point,2))<1e-12
            pt=from_s(h,tilted(h,b)[0])
            assert abs(pt[1]/log(2)-cost)<2e-10
        print(f'{d:6d} {1/d:.8f} {t:.8f} {cost:.8f} {log(d,2):.1f}')
if __name__=='__main__':main()
