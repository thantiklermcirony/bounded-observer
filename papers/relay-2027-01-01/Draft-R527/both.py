"""Who must have a record? Six-edge one-reader limit and checks."""
from math import sqrt, log2
from scipy.optimize import minimize_scalar
from scipy.stats import binom
import numpy as np
from inverse import six

def ideal(p):
    return 4+p*(3*sqrt(3)-4)
def at(p,u):
    return 4*sqrt(1-u*u)*((2-p)*u+p)
def pole(p):
    c=2-p
    return 2*c/(p+sqrt(p*p+8*c*c))
def one(p):
    return at(p,pole(p))
def direct(p):
    u=pole(p)
    r=1-2*u*u
    z=2*u*sqrt(1-u*u)
    triangle=np.array([[r,0,z],[r,0,-z],[-1,0,0]])
    delta=triangle-np.roll(triangle,1,axis=0)
    d=np.linalg.norm(delta,axis=1)
    # Informed reader matches Bell vectors on the real plane and signs on product.
    B=np.sum(delta*(delta/d[:,None]))
    A=np.sum(np.sign(delta[:,2])*delta[:,2])
    assert abs(ideal(1)-3*sqrt(3))<1e-12
    assert abs(A-2*max(d))<1e-12
    return (1-p)*A+p*B

def run():
    rng=np.random.default_rng(5276)
    gamma=2*(ideal(.5)-one(.5))
    print('Blind, one informed, both informed for a fair source')
    print(' '.join(f'{x:.10f}' for x in (six(.5),one(.5),ideal(.5))))
    print(f'One-side witness, u={pole(.5):.10f} gap constant={gamma:.10f}')
    for p in np.linspace(0,1,401):
        opt=minimize_scalar(lambda u:-at(p,u),method='bounded',bounds=(0.,1/sqrt(2)),options={'xatol':1e-13})
        assert abs(direct(p)-one(p))<2e-12
        assert abs(opt.fun+one(p))<1e-10
        assert six(p)<=one(p)+1e-10<=ideal(p)+1e-9
        assert ideal(p)-one(p)>=gamma*min(p,1-p)-1e-12
    print('401 priors, independent scalar optimization and attaining spin controls passed')
    for _ in range(30):
        z=rng.normal(size=(2000,3,3))
        z/=np.linalg.norm(z,axis=2,keepdims=True)
        d=z-np.roll(z,1,axis=1)
        B=np.linalg.norm(d,axis=2).sum(axis=1)
        A=np.abs(d[:,:,2]).sum(axis=1)
        assert max(A+B)<=4+3*sqrt(3)-gamma+1e-10
    print('60000 random directions checked for the deficit inequality')
    n=np.arange(1,50001)
    null=.5+one(.5)/12
    alt=.5+ideal(.5)/12
    print(f'Blind on at least one side: ceiling {null:.10f}, perfect flags {alt:.10f}')
    k=binom.ppf(.99,n,null).astype(int)+1
    power=binom.sf(k-1,n,alt)
    i=int(np.flatnonzero(power>=.95)[0])
    print(f'Reject from {k[i]} wins out of {n[i]} raw rounds')
    print(f'False rejection <= {binom.sf(k[i]-1,n[i],null):.9f} power {power[i]:.9f}')
    for y in (4.5,4.55,4.59,ideal(.5)):
        err=max(0,min(.5,(ideal(.5)-y)/gamma))
        bits=1+err*log2(err)+(1-err)*log2(1-err) if err else 1.
        print(f'score {y:.9f}, each reader error <= {err:.8f}, bits >= {bits:.8f}')
    print('Prospective test only.')
if __name__=='__main__':run()
