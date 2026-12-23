"""One-vertex hybrid bound for a finite, externally scheduled graph."""
from flint import arb as A, ctx
ctx.prec=192
from itertools import product
from math import sin,pi
def local(h,P,degree,kappa):
    k=h*P
    E=h*(P*P+1).sqrt()
    v=k/E
    M,N,T=[x*h**4/E for x in (72,30,25)]
    e=degree*kappa
    b1=2*M/v+2*e
    b2=2*N/v+2*e
    b3=2*T/v+4*e
    d1=3*A.pi()+b1
    d2=d1*d1+b2
    d3=d1**3+3*d1*b2+b3
    z0=v*d1+M
    z1=v*d2+M*d1+N
    z2=v*d3+M*d2+2*N*d1+T
    return (9/(E*v)*(d2+2*v*z1+z2/E+2*M*z0))**2
dims=(32,16,16)
sites=list(product(*(range(d) for d in dims)))
N=len(sites)
assert N==8192
def schedule():
    layers=[]
    for i,n in enumerate(dims):
        for j in range(n-1):
            edges=[]
            for x in sites:
                if any(x[k]!=0 for k in range(i+1,3)) or x[i]!=j:continue
                y=list(x)
                y[i]+=1
                edges.append((x,tuple(y)))
            assert len({v for edge in edges for v in edge})==2*len(edges)
            layers.append(edges)
    return layers
layers=schedule()
assert len(layers)==61
for j in (0,1,2):
    root=sites[0]
    labels=dict.fromkeys(sites,0)
    labels[root]=j
    for layer in layers:
        for x,y in layer:labels[y]=(labels[y]+labels[x])%3
    assert all(l==j for l in labels.values())
    for layer in reversed(layers):
        for x,y in layer:labels[y]=(labels[y]-labels[x])%3
    assert sum(labels.values())==j and labels[root]==j
print('8192 sites. All three equal-label paths verified in 61 disjoint layers in each direction.')
for i in (24,26,28,30):
    loss=local(A(1)/8,A(2)**i,6,A(1)/8)
    print('P=2^%d: incomplete probability ceiling per site'%i,loss.str(10),'whole graph',(loss*N).str(10))
    if i==28:assert loss*N<A('.0001')
# Outside a finite aperture, the exact gauge cancellation can fail.
# Simulate a 4-site angular ring with a masked kinetic contact and a uniform clock.
# After a compact force of constant rate, decompose the mismatch into the nonzero modes.
import numpy as np
from scipy.integrate import solve_ivp
L=np.array([[2.,-1,0,-1],[-1,2,-1,0],[0,-1,2,-1],[-1,0,-1,2]])
h=.125
for mask in (np.ones(4),np.array([1.,1.,0.,0.])):
    # chi' = p - Z b(s)*mask, p'=-L chi. b=sin(pi*t) on 0..1.
    def rhs(t,y):return np.r_[y[4:]-sin(pi*t)*mask,-L@y[:4]]
    sol=solve_ivp(rhs,[0,1],np.zeros(8),rtol=1e-11,atol=1e-13,method='DOP853')
    x,p=np.split(sol.y[:,-1],2)
    energy=(x@L@x+p@p)/2
    print('Mask',list(map(int,mask)),'outgoing nonuniform energy %.8f'%abs(energy))
    if mask[2]: assert abs(energy)<1e-12
    else: assert energy>.01
print('Finite graph and driven ring are distinct tests. No Einstein evolution on the graph.')
