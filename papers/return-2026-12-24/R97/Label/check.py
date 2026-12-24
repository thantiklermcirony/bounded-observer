"""From the R96 microscopic swap to the four flipped-label weights."""
from pathlib import Path
from fractions import Fraction as F
from math import ceil, log
import runpy
import numpy as np
from scipy.linalg import expm

if not __debug__:
    raise RuntimeError("Run with checks enabled.")
model=runpy.run_path(str(Path(__file__).resolve().parents[1]/'Earlier/R96/Exchange/check.py'))
close=model['close']
N=model['N']

def local(d):
    I=np.eye(d)
    R=1j*model['realify'](1j*np.eye(2)) if d==4 else np.diag([-1.,-1.,1.])
    S=np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
    b=I.reshape(-1,1)/np.sqrt(d)
    P=(np.eye(d*d)-S)/2 if d==4 else np.eye(d*d)-b@b.T
    W=d*np.kron(I,P)@np.kron(S,I)@np.kron(I,b)
    transformed=np.kron(R,np.eye(d*d))@W@R
    odd=(W-transformed)/2
    even=(W+transformed)/2
    retained=4*I if d==4 else np.diag([5,5,2])
    D=model['parameters'](d)[0]
    close(even.conj().T@even,retained)
    close(odd.conj().T@odd,D*I-retained)
    if d==4:
        return 2*N*(N-1)*(D-4)
    active=4*N//3
    return (N-1)*((D-5)*active+(D-2)*(2*N-active))

def cr(y):
    x,a,b,c=y
    return (x-a)*(b-c)/((x-b)*(a-c))

def detected(o,x,p,u,v,w,z):
    j=p*o/x
    return (u*(p-j)+v*j)/(w*(p-j)+z*j)

def run(d):
    o=local(d)
    D,A,B=model['parameters'](d)
    xs=[2*D*N*(N-1)+8*N-2*(k*k/A+l*(l+2)/B) for k,l in model['SECTORS']]
    q=[o/x for x in xs]
    r=3*B/(2*A)
    assert (1/q[0]-1/q[1])/(1/q[0]-1/q[2])==r
    assert cr(q)==r*r
    assert o==(528 if d==4 else 1056)
    print(f'd={d}  O={o}  q={" ".join(str(k) for k in q)}  ratio={r}  cross ratio={r*r}')
    rng=np.random.default_rng(24320+d)
    for _ in range(200):
        u,v,w,z=[F(int(k),100) for k in rng.integers([0,32,21,76],[21,76,99,101])]
        if u*z==v*w: v+=F(1,1000)
        p=[F(int(k),100) for k in rng.integers(1,101,size=4)]
        assert cr([detected(o,x,t,u,v,w,z) for x,t in zip(xs,p)])==r*r
    for _ in range(100):
        g,delta,m=rng.uniform([.01,0.0,2],[.15,4,12])
        products=[]
        for i,x in enumerate(xs):
            b,c=g*np.sqrt([float(x-o),o])
            H=np.array([[0,b,c],[b,delta,0],[c,0,delta]])
            eig=np.linalg.eigvalsh(H)
            om=eig[2]-eig[0]
            close(eig[1],delta)
            if i==0: G=om
            if i in (1,2):
                rho=m/(m+(G+np.array([-om,om]))/2)
                products.append(np.prod(1/rho-1))
            t=rng.uniform(0,10)
            y=abs(expm(-1j*t*H)[:,0])**2
            close(sum(y[1:]),(1-(delta/om)**2)*np.sin(t*om/2)**2)
            close(y[2],sum(y[1:])*float(q[i]))
        close(products[0]/products[1],float(r),tol=1.e-10)
    # Blank contamination and tag-dependent propagation.
    observed=[]
    for x,t,v in zip(xs,[1,2,3,4],q):
        p=F(t,5)
        observed.append(p*v/(p+F(1,100)*(1-p)))
    assert cr(observed)!=r*r
    b,c=.02*np.sqrt([float(xs[0]-o),o])
    H=np.array([[0,b,c],[b,1,0],[c,0,1.12]])
    def bad(t):
        y=abs(expm(-1j*t*H)[:,0])**2
        return y[2]/sum(y[1:])
    assert abs(bad(.5)-bad(2))>1.e-3
    print(f'  Blank leakage CR={float(cr(observed)):.6f}  split-label G at 0.5, 2 = {bad(.5):.6f}, {bad(2):.6f}')
    return q[0]

a,b=run(4),run(3)
print('G-only ideal 1% Hoeffding sufficient occupied sample:',ceil(2*log(100)/float(a-b)**2))
print('400 exact detector tests, 800 propagations and 200 paired spectral comparisons passed.')
