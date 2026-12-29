"""Steps.md. Exact arithmetic for alias moments and finite precision bounds."""
from fractions import Fraction as Q
from math import factorial, prod, ceil, log, pi, sqrt, cos
import numpy as np
from root import star, assemble, flow, close, squares, frame, rates


def interpolation(nodes,k,eps):
    n = len(nodes)
    weights = [prod(-v/(z-v) for v in nodes if v!=z) for z in nodes]
    for j in range(n):
        assert sum(w*z**j for w,z in zip(weights,nodes)) == int(j==0)
    ell = k+n
    D = 2**ell if k==2 else Q(4*4**ell+8**ell+2*6**ell+2*2**ell,2)
    noise = (eps if k==2 else 5*eps/2)*sum(abs(w/z**k) for w,z in zip(weights,nodes))
    bias = D*prod(abs(z) for z in nodes)/factorial(ell)
    return bias,noise


def clocks():
    v = pi/4
    assert Q(11+3*15**2,14)==49
    assert Q(11+3*15**4,14)==10849
    for d in (2,3,4):
        F,T=frame(d)
        m=len(F)
        R=np.diag([sqrt(11/14),sqrt(3/14)])
        rhohalf=np.kron(np.eye(m+1)[:,:1],R)
        K=np.zeros((2*(m+1),2*(m+1)))
        laws=[]
        for i,strength in enumerate(([7.,7.],[-1.,15.])):
            V=np.array([np.kron(a,np.diag(strength)*v) for a in star(m)])
            mu,delta=squares(K,V,T,rhohalf)
            close(mu,49*v**2)
            close(delta,i*(1+1/m)*8448*v**4)
            laws.append(assemble(F,K,V))
        close(flow(laws[0],1),flow(laws[1],1))
        for j in range(1,6):
            close(rates(F,laws[0],rhohalf,j),rates(F,laws[1],rhohalf,j))
        early = [rates(F,h,rhohalf,.25)[0] for h in laws]
        close(early,[cos(7*pi/16)**2,cos(pi/16)**2])
        print(f"d={d} full one-tick operators agree, quarter-tick agreements {early[0]:.9f}, {early[1]:.9f}")


if __name__=="__main__":
    clocks()
    for n,h,both in [(9,Q(12,100),False),(20,Q(23,100),True)]:
        nodes = [h*j for j in range(1,n+1)]
        if both:
            nodes += [-z for z in nodes]
        for k in (2,4):
            b,e=interpolation(nodes,k,Q(1,10**6))
            print(f"{len(nodes)} nodes, coefficient {k}: truncation {float(b):.10f}, input {float(e):.10f}, sum {float(b+e):.10f}")
    print("Hoeffding sufficient launches per mean for 120 rates:",ceil(log(2*120/.05)/(2e-12)))
    print("Synthetic precision calculation. No data collection.")
