"""Independent tests of the real clock comparison, ordinary tensor and causal bound."""
import numpy as np
from itertools import product
from math import ceil,cos,sin
J=np.array([[0.,-1.],[1.,0.]])
I=np.eye(2)
S=-np.kron(J,J)
P=(np.eye(4)+S)/2
def R(a):
    return cos(a)*I+sin(a)*J
def pairs(n):
    if n<=1:
        yield ()
    else:
        for m in pairs(n-1):yield m
        for m in pairs(n-2):yield m+(n-2,)
def propagate(state,i,mat):
    n=state.ndim
    a=np.moveaxis(state,(i,i+1),(0,1))
    return np.moveaxis((mat@a.reshape(4,-1)).reshape((2,)*n),(0,1),(i,i+1))
def close(x,y):
    assert np.allclose(x,y,atol=1.e-10,rtol=1.e-10),(x,y)
def metrics(v):
    w=v
    e=0.
    for i in range(v.ndim-1):
        e+=.5*(1.-np.vdot(v,propagate(v,i,S)))
        w=propagate(w,i,P)
    return np.vdot(w,w),e

# Copy a convention to a neighbouring blank, keeping the unknown input encoded.
u=np.eye(4)
W=np.stack([u[0]-u[3],u[0]+u[3],u[1]+u[2],u[1]-u[2]],axis=1)/np.sqrt(2.)
swap=u[[0,2,1,3]]
close(W.T@W,u)
edge=W[:,[0,2]]
for gen in (np.kron(J,I),np.kron(I,J)):close(gen@edge,edge@J)
def prepare(n,d):
    width=max(1,2*d)
    v=np.zeros((2,)*n);v.flat[0]=1.
    layers=[[] for _ in range(d)]
    for first in range(0,n,width):
        last=min(n-1,first+width-1)
        if first==last:continue
        left=(first+last)//2
        layers[0].append((left,W))
        for j in range(1,d):
            if left-j>=first:layers[j].append((left-j,swap@W@swap))
            if left+j+1<=last:layers[j].append((left+j,W))
    for layer in layers:
        used=set()
        for i,M in layer:
            assert used.isdisjoint([i,i+1])
            used.update([i,i+1]); v=propagate(v,i,M)
    return v

print('sites depth blocks agreement mean_bad_edges')
for n in range(2,11):
    for d in range(ceil(n/2)+1):
        k=ceil(n/max(1,2*d))
        p,e=metrics(prepare(n,d))
        close([p,e],[2.**(1-k),(k-1)/2])
        print(n,d,k,'%.8f %.3f'%(p,e))
# Enumerate every possible matching schedule up to those sizes, tracking causal influence.
count=0
for n in range(2,9):
    for d in range(4):
        for sched in product(list(pairs(n)),repeat=d):
            reach=[1<<j for j in range(n)]
            for layer in sched:
                for j in layer:reach[j]=reach[j+1]=reach[j]|reach[j+1]
            selected=reach[::max(1,2*d)]
            assert all(x&y==0 for i,x in enumerate(selected) for y in selected[:i])
            count+=1
print('causal schedules',count)
rng=np.random.default_rng(72121)
for case in range(240):
    n=int(rng.integers(2,10));d=int(rng.integers(0,5))
    v=np.zeros((2,)*n);v.flat[0]=1.
    choices=list(pairs(n))
    for _ in range(d):
        for j in choices[rng.integers(len(choices))]:
            v=propagate(v,j,np.linalg.qr(rng.normal(size=(4,4)))[0])
    p,e=metrics(v);k=ceil(n/max(1,2*d))
    assert p<=2**(1-k)+1e-10 and e>=(k-1)/2-1e-10
print('random circuits',case+1)
# Product and aligned states have identical local statistics even with all product tests.
plain=u/4
aligned=P/2
for trial in range(100):
    A,B=rng.normal(size=(2,2,2))
    close(np.trace(np.kron(A+A.T,B+B.T)@(aligned-plain)),0)
    rho=rng.normal(size=(4,4));rho=rho@rho.T;rho/=np.trace(rho)
    a,b,t=rng.uniform(.05,2,3)
    G=a*np.kron(J,I)+b*np.kron(I,J)
    p=np.trace((u-P)@rho)
    close((a+b)**2+np.trace(rho@G@G),4*a*b*p)
    close(np.trace(rho@np.kron(R(t),R(-t))),1-2*p*sin(t)**2)
for rho in [plain,aligned]:
    print('two-site comparison %.6f'%np.trace(rho@S))
# Signed loop, all pair tests commute, product on the twist is -I.
A,B,C=np.kron(S,I),np.kron(I,S),np.kron(np.kron(J,I),J)
close(A@B@C,-np.eye(8))
close((np.eye(8)+A)@(np.eye(8)+B)@(np.eye(8)+C),np.zeros((8,8)))
print('twisted triangle joint success 0')
