"""R346. Recover coupling and temperature from a single ideal table."""
from math import sqrt, log, cosh, atanh, tanh
import numpy as np
import passive as sq
from blind import simulate

if not __debug__: raise RuntimeError("Assertions required.")

def invert(A,B,r):
    H=A+B
    M=1-H
    u=(A-B)/H
    assert abs(u)<1 and 0<M<B
    target=log(2*M/H)
    def f(x):return -u*x/tanh(x)-log(cosh(x))-target
    low=atanh(abs(u))
    high=1+low
    while f(high)>0:high*=2
    for _ in range(70):
        x=(low+high)/2
        if f(x)>0:low=x
        else:high=x
    x=(low+high)/2
    k=u/tanh(x)
    assert -1<k<1 and 0<r<=1-k*k+1e-11
    return 4*k/sqrt(1-k*k), x*sqrt(1-k*k)/2

n=0
for delta in (-4., -1., -4/7, -.1, 0., .1, 4/7, 1., 4.):
    h=sq.hamiltonian(delta)
    for beta in (.05,.2,.5,1.,2.):
        state=sq.gibbs(h,beta,2)
        for times,weights in (([.42],[1.]),([.17,.26,1.13],[.4,.27,.33])):
            A,f,g,local,full=simulate(state,h,np.array(times),weights)
            r=f[0]/A
            B=g[0]/r
            for other in (B,A-2*(local-full)/r):
                inferred=invert(A,other,r)
                assert max(abs(delta-inferred[0]),abs(beta-inferred[1]))<1e-7
                n+=1
            if delta==4/7 and beta==1 and len(times)==3:
                print("Normalized thermal example with a three-atom delay law.")
                print("A %.9f B %.9f M %.9f r %.9f"%(A,B,1-A-B,r))
                print("Recovered Delta %.9f and beta*J %.9f"%inferred)
print(n,"thermal inversions passed via parity and via local occupation readings.")
print("Synthetic exact-expectation tests. Absolute tolerance 1e-7.")
