"""R293. Lower family for estimating an unmeasured probability."""
import numpy as np
from fractions import Fraction as F
from rank import unitary

def examples(m,k,delta):
    r,s,t=m//2,m-k,2*k-m
    assert m==2*r and r<k<m and 0<delta<=.5
    a,b=(1-delta)/t,delta/s
    g=delta**.5/(40*m)
    c=np.eye(m,k)
    c[t:]=0
    c=c.ravel()
    H=np.diag(np.tile([1]*t+[0]*s,m))
    for j,sign in enumerate((1,-1)):
        x=np.zeros((m,k))
        for l in range(s):x[t+j*s+l,t+l]=1
        x=x.ravel()
        v=np.sqrt(a)*c+np.sqrt(b)*x
        G=(np.outer(c,c)/r-H)/a+(np.outer(c,x)+np.outer(x,c))/(r*np.sqrt(a*b))
        E=np.eye(m*k)/2+sign*g*G
        assert np.linalg.norm(g*G,2)<.25
        assert abs(v@E@v-(.5+sign*g*t))<1.e-12
        yield v.reshape(m,k),E

def paired(P,devices):
    laws=[]
    for v,E in devices:
        values=[]
        for R in (P,np.eye(len(P))-P):
            w=(R@v).ravel()
            z=np.vdot(w,E@w).real
            values.extend([z,np.vdot(w,w).real-z])
        laws.append(np.array(values))
    return laws

def certify():
    rng=np.random.default_rng(293)
    count=0
    for m in (4,6,8,10,12):
        r=m//2
        for k in range(r+1,m):
            t,s=2*k-m,m-k
            for delta in (.2,.01,.0002):
                a,b=(1-delta)/t,delta/s
                devices=list(examples(m,k,delta))
                for i in range(12):
                    if i<2:
                        basis=np.roll(np.eye(m),r*i,axis=1)[:,:r]
                    else:basis=unitary(m,rng)[:,:r]
                    P=basis@basis.conj().T
                    p,q=paired(P,devices)
                    x=P.diagonal()[t:t+s].real.sum()
                    y=P.diagonal()[t+s:].real.sum()
                    assert np.max(abs((p-q)-b*(x-y)*np.array([1,1,-1,-1])/2))<1.e-12
                    if t>=r:
                        ok=q>1.e-15
                        assert max(abs(p[~ok]),default=0)<1.e-12
                        chi=sum(((p-q)[ok])**2/q[ok])
                        assert chi<=2*b*b*t/a+1.e-11
                    count+=1
    print(count,'joint record checks passed, including the equality case 4k=3m.')
    print("n     weak mass      hidden gap     uniform full-record KL bound")
    for j in (0,2,4,6,8,10):
        n=4**j
        delta=F(1,16*2**j)
        g=F(1,4*2**(j//2)*160)
        assert (g*160)**2==delta and n*16*delta**2==F(1,16)
        print('%7d   %.9f    %.9f    1/16'%(n,float(delta),float(4*g)))

if __name__=='__main__':certify()
