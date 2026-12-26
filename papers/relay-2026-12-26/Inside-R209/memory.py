"""Reversible cyclic observations. Verify using the full generator on hidden x visible."""
from math import gcd
import numpy as np
from scipy.linalg import expm
def matrix(n):
    return np.cos(2*np.pi*np.outer(np.arange(n),np.arange(n))/n)
def rates(m):
    z=-matrix(len(m))@m/len(m)
    z[0]=0
    return z
def modes(m,B):
    n=len(m)
    k=np.arange(n)
    out=[]
    U=matrix(n)
    for j in range(1,n//2+1):
        d=gcd(n,j)
        h=n//d
        z=pow(j//d,-1,h)
        row=m[j]*(1-U[z])/(1-np.cos(2*np.pi/h))+B*(k%d!=0)
        assert min(rates(row))>-1e-10
        out.append(row)
    R=np.array(out)
    assert max(abs(R.min(0)-m))<1.e-10
    return R
def verify(m,R,gamma,t):
    n=len(m)
    h=len(R)
    N=h*n
    G=np.zeros((N,N))
    for s,row in enumerate(R):
        p=rates(row)
        assert min(p)>-1e-11
        for j in range(n):
            i=s*n+j
            for k in range(1,n):
                G[i,s*n+(j+k)%n]+=p[k]
            G[i,i]=-sum(p)
    G+=gamma*(np.ones((N,N))/N-np.eye(N))
    assert np.max(abs(G-G.T))<1e-11 and max(abs(G.sum(1)))<1.e-11
    assert min((G-np.diag(np.diag(G))).ravel())>=-1.e-12
    assert np.linalg.eigvalsh(-G)[1]>gamma/2
    A=R.copy()
    A[:,1:]+=gamma
    assert np.max(abs(A.min(0)-m))<1e-11
    chars=np.exp(2j*np.pi*np.outer(np.arange(N)%n,np.arange(n))/n)
    def values(t):
        P=expm(t*G)
        actual=(chars.conj()*(P@chars)).mean(0)
        assert np.max(abs(actual-np.exp(-t*A).mean(0)))<1e-11
        return actual.real
    c=values(t)
    diff=values(2*t)-c*c
    assert min(diff)>-1e-11
    return c,diff
m=np.array([0.,1,1.8,1,1.8,1])
gamma=.1
R=modes(m-gamma*(m>0),3.)
t=np.log(1.2)/.8
b=np.exp(-m*t)
d=-(matrix(6)@b)[3]/6
assert d>0 and abs(rates(m)[3]+.1)<1.e-12
c,delta=verify(m,R,gamma,t)
w=1/len(R)
bound=w/(1-w)*(6*d/3)**2
assert max(delta)>=bound>0
assert min((1-w)*delta-w*(b-c)**2)>-1e-11
print("Z6, nearest restart impossibility. r3 %.8f, t %.8f."%(rates(m)[3],t))
print("Three-step probability: false exponential %.8f, actual %.8f."%(-d,(matrix(6)@c)[3]/6))
print("Variance certificate %.9f, observed maximum %.9f."%(bound,max(delta)))
print("Two-time differences",*['%.7f'%x for x in delta])
assert min(matrix(6)@np.exp(-3*m)/6)>0
print('Coarse independent steps at interval 3 are possible.')
for n in range(3,41):
    k=np.arange(n)
    M=np.minimum(k,n-k).astype(float)
    modes(M,n+1)
    for x in (np.sin(k*np.pi/n),k*(n-k)):
        modes(x,n*n)
print('114 exact-list envelope comparisons from N=3 to 40 passed.')
