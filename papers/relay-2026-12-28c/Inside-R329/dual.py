"""R329. Half-time witness, no bandwidth premise."""
from math import sqrt, comb, pi, exp
import numpy as np
from stable import fourier
a=fourier(3)
b=8+4*(a[1]+4*a[2])
m=4/3-2*(a[1]+4*a[2])-32*a[2]+4*b
assert b+3*m>0
h0=2/3
c=1/(3*b)
h1,h2=7/18+c*a[1],-1/18+c*a[2]
f1,f2=8/9-5*c*a[1],4/9-5*c*a[2]
excess=.001
def interval(errors,v):
    s,t,u=map(sqrt,errors)
    d1,d2=min(1.,t+u),min(1.,s+u)
    H=h0-c*v-abs(h1)*d1-abs(h2)*d2
    F=-1/3+5*c*v+abs(f1)*d1+abs(f2)*d2
    lo=max(0.,-F-u)**2
    hi=1-2*max(0.,H-(s+t)/2)**2/(1+d1)
    return lo,hi
def needed(q,v,upper=1.):
    r=sqrt((1-q)/2)
    k1,k2=abs(h1-r/2),abs(h2)
    M2=(sqrt(upper)/2+k2)**2+(sqrt(upper)/2+k1)**2+(k1+k2)**2
    return max(0.,h0-c*v-r)**2/M2
def tail(n,k,q):
    return sum(comb(n,i)*q**i*(1-q)**(n-i) for i in range(k,n+1))
if __name__=='__main__':
    print("Energy coefficients",*(f"{x:.8f}" for x in (c,h1,h2,f1,f2)))
    for e in (0.,1e-8,1e-6,1e-5,1e-4,1e-3):
        print("001 variance excess .001",e,*(f"{x:.6f}" for x in interval([e]*3,excess)))
    rng=np.random.default_rng(32903)
    total=0
    for d in (3,4,6,15):
        for _ in range(250):
            z=np.r_[2*pi*(np.arange(3)-1)/3,rng.uniform(-10,10,d-3)]
            z+=rng.normal(size=d)*10**rng.uniform(-8,.3)
            X=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            w,U=np.linalg.eigh(X+X.conj().T)
            Q=(U*np.exp(1j*w*10**rng.uniform(-8,0)))@U.conj().T
            launch=Q@np.r_[np.ones(3)/sqrt(3),np.zeros(d-3)]
            U0=np.eye(d,dtype=complex)
            U0[:3,:3]=np.exp(-1j*np.outer(2*pi*(np.arange(3)-1)/3,np.arange(3)))/sqrt(3)
            Y=Q@U0
            on=np.r_[0.,0.,1.,rng.random(d-3)]
            def pr(s,sym):
                v=abs(Y.conj().T@(np.exp(-1j*s*z)*launch))**2
                return v@(on if sym else 1-on)
            e=[pr(0,1),pr(1,1),pr(2,0)]
            v=abs(launch)**2@(z-abs(launch)**2@z)**2-a[0]
            q=pr(.5,1)
            l,h=interval(e,v)
            assert l-1e-9<=q<=h+1e-9
            assert sum(e)+1e-9>=needed(q,v,q)
            total+=1
    print(total,"perturbed generators and effects passed, including the joint error test.")
    print("Perfect integer labels with variance <=3:",*(f"{x:.6f}" for x in interval([0.]*3,3-a[0])))
