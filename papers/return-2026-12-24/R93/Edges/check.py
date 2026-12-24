"""Endpoint coefficient diagnostic with independent direct integrals."""
import numpy as np
x,w=np.polynomial.legendre.leggauss(48)
t=(x+1)/2
def h(M,q,e,xi,j):
    u=M*(1-q*q)/2
    E=u*e
    lo=u-E
    width=2*E*lo/(M-2*E)
    F=lo+t*width
    s=2*M*t*width
    v=2*(M-2*E)*(1-t)*width
    assert np.max(abs(v+s-4*E*F))<1e-11
    A=(1+xi*((E-F)/M)**2)**2
    return width/2*(w@(s**j*v**(2-j)*A))
count=0
for q in (.2,.4,.65,.89):
    for xi in (-1,0,20):
        for M in (.3,1,17):
            for j in (0,1,2):
                eps=1e-8
                R=h(M,q,eps,xi,j)/h(M,q,1-eps,xi,j)
                assert abs(R**(1/(2*j+2))-q)<2e-6
                count+=1
print('PASS',count,'endpoint ratios, including non-mirror spectra and rescalings')
M=1.;q=.4;xi=20.
for j in (2,1,0):
    print('s exponent',j,'true mass fraction',q,'asymptotic ratio %.9g'%q**(2*j+2))
    for e in (.05,.005,.0005,.0000001):
        R=h(M,q,e,xi,j)/h(M,q,1-e,xi,j)
        print('  e %.7f, ratio %.9g, sixth root %.7f'%(e,R,R**(1/6)))
# Nested allowed regions for two different mass pairs.
u=.42
for Mp in (.86,.9,.95):
    for E in np.linspace(0,u,301):
        assert (u-E)/(1-2*E/Mp) >= (u-E)/(1-2*E)
print('PASS 903 nested interval comparisons. Same energy pairs, different angles allowed.')
