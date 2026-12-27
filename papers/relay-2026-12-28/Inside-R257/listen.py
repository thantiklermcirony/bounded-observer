"""Laplace energy filter on the port and finite-time indistinguishability."""
import numpy as np
from math import exp, factorial
from graph import star, residue

def stats(H,eta,T):
    E,V=np.linalg.eigh(H)
    w=abs(V[0])**2
    exact=w@(eta*eta/(eta*eta+E*E))
    x=eta+1j*E
    short=w@(eta*(1-np.exp(-x*T))/x).real
    assert abs(short-exact)<=exp(-eta*T)+1.e-11
    return exact,short

def run():
    t=np.zeros(3); eta=.1; delta=1/3
    cutoff=eta**2/(eta**2+delta**2)
    print(f'Effective cutoff {cutoff:.9f}. Pole residue {residue():.9f}.')
    for L in [10,20,30,40,60]:
        err=exp(-eta*L)
        p,x=stats(star(t,True),eta,L)
        z,y=stats(star(t,False),eta,L)
        assert p>=residue()-1.e-9 and z<=cutoff
        lower=max(0,(x-err-cutoff)/(1-cutoff))
        assert lower<=residue()+1.e-10
        print(f'T={L:2d} signals {x:.8f} {y:.8f}, truncation {err:.8f}, certified low weight {lower:.8f}')
    print('At fixed duration 1, norm budget 13. Conservative Taylor bound.')
    for m in (8,12,16,20):
        b=2*13**(4*m+1)/factorial(4*m+1)
        print(f'  extra edges {2*m:2d}, discrepancy at most {min(b,2):.4e}')
    print('At time 40 a threshold of 0.25 distinguishes the undelayed models with 0.05 additional error.')
    assert cutoff+exp(-4)+.05<.25<residue()-exp(-4)-.05
if __name__=='__main__':run()
