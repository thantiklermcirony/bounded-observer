"""R346 true and false clocks. Unnormalized sequential projections on 16 states."""
from fractions import Fraction as F
from math import pi, sqrt, ceil, log, sin, cos
import numpy as np
import passive as sq
from blind import PLUS, MINUS, probability, check

if not __debug__:raise RuntimeError("Assertions required.")
rng=np.random.default_rng(346021)
sq.RNG=rng

def test_start(h, k, gap, H=2/3):
    _,v=sq.spectrum(h,2)
    masses=[(H+gap)/2,1-H,(H-gap)/2]
    assert masses[0]>=masses[1]>=masses[2]>=0
    return (v*np.repeat(np.array(masses)/2,2))@v.T

def table(h,rho,omega,law,counts=3,local=False):
    # Each trial has an unobserved setting. Its conditional draws are iid.
    def read(state):return np.diag(np.diag(state)) if local else state
    x=read(PLUS@rho@PLUS)
    A=probability(PLUS,rho)
    assert A>1e-10
    ans=np.zeros(counts+3)
    for weight,choices in law:
        pulses=[(p,sq.propagate(h,theta/(2*omega))) for p,theta in choices]
        def advance(r):
            return sum(p*(u@r@u.conj().T) for p,u in pulses)
        def cross(r,p):
            return read(p@advance(r)@p)
        rs=[]
        r=x/A
        for _ in range(counts):
            r=advance(r)
            rs.append(probability(MINUS,r))
        y=cross(x/A,MINUS)
        z=cross(y,PLUS)
        rs.extend([probability(PLUS,z),probability(PLUS,advance(advance(y))),
                   probability(MINUS,advance(z))])
        ans+=weight*np.array(rs)
    return ans

def recover(rates):
    r,s,t=rates[:3]
    d11,d12,d=rates[-3:]
    i=2*d11-d12
    j=3*r-3*s+t
    return 8*d/(3*i+sqrt(9*i*i-8*d*j))

def example(k,law):
    delta=4*k/sqrt(1-k*k)
    w=sqrt(4+delta**2/4)
    h=sq.hamiltonian(delta)
    rho=test_start(h,k,.2/k)
    check(probability(PLUS,rho),13/30)
    coarse=table(h,rho,w,law,32)
    fine=table(h,rho,w,law,32,True)
    fine[-3:]*=2
    check(fine,coarse)
    return coarse

one=example(.8,[(1.,[(1.,pi/2)])])
two=example(.4,[(1.,[(4/7,2*pi),(3/7,pi/2)])])
fixed=example(.4,[(4/7,[(1.,2*pi)]),(3/7,[(1.,pi/2)])])
check(one[:2],two[:2])
check(two[2],.18*(3-18/49))
check(one[:-3],fixed[:-3])
check([one[-3],fixed[-3]],[81/2500,189/2500])
check([recover(q) for q in (one,two,fixed)],[.36,.84,.84])
print('Condition on an initial opposite pair. Full-matrix histories.')
for label,rates in [('I',one),('II, independent',two),('II, frozen',fixed)]:
    print(label,'r1..r4, D11, D12, D111, recovered K')
    print(' '.join('%.8f'%r for r in [*rates[:4],*rates[-3:],recover(rates)]))
print('I and frozen II agree on the first 32 endpoint rates.')
print('The all-count identity and midpoint separation also have exact proofs.')
for delta in (-5.,-4/7,0.,.33,1.,4.):
    h=sq.hamiltonian(delta)
    omega=sqrt(4+delta**2/4)
    for case in range(40):
        rho=sq.random_mixture(h,True)
        rho=sq.P[2]@rho@sq.P[2]
        rho/=np.trace(rho)
        law=[]
        for weight in rng.dirichlet(np.ones(1+case%5)):
            law.append((weight,list(zip(rng.dirichlet(np.ones(1+case%3)),
                                         rng.uniform(.7,5.6,1+case%3)))))
        observations=table(h,rho,omega,law)
        check(recover(observations),4/omega**2)
        fine=table(h,rho,omega,law,local=True)
        fine[-3:]*=2
        check(fine,observations)
        check(recover(fine),4/omega**2)
        assert observations[-3]>=observations[0]**2-1e-11
        assert observations[-1]>=observations[0]**3-1e-11
print('Resolved measurements agree after multiplying the three path frequencies by two.')
print('240 independently simulated mixtures, 1..5 hidden settings, recovered K.')
# A clock with alternating phases +pi/2 and -pi/2, random first sign.
# It has the same single-delay law at each step and does not depend on the readouts.
# Opposite -> adjacent probability K/2 always. Two consecutive steps cancel.
alt=np.array([.18,0.,.18,.18**2,0.,.18**3])
print('Alternating signs of phase. True K 0.36. Unchecked formula returns %.8f.'%recover(alt))
check(recover(alt),.18)
alias=example(sqrt(1-.18),[(1.,[(1.,pi)])])
check(np.r_[alias[:3],alias[-3:]],alt)
print('A different deterministic clock matches even those six observations.')
q=F(9,50)
assert q*q==F(81,2500) and F(3,7)*F(21,50)**2==F(189,2500)
for bias in (0.,.005):
    half=(189-81)/5000-bias
    n=ceil(log(20)/(2*half**2))
    print('Midpoint decision at 0.054 with absolute bias %.3f needs %d initial plus trials.'%(bias,n))

# Starting from a resolved LT pair and evolving for two steps, both
# clocks accumulate exactly 2*pi. In the signed-square indexing L is MSB.
for k in (.8,sqrt(.82)):
    omega=2/sqrt(1-k*k)
    h=sq.hamiltonian(2*k*omega)
    u=sq.propagate(h,pi/omega)
    prob=abs(u[3,12])**2
    check(prob,cos(pi*k/2)**2)
    print('Two waits, resolved LT to RB, k %.8f: %.8f'%(k,prob))
    # Test all ordered parity histories on up to seven steps. Include dark states.
    rho=test_start(h,k,.2/k)
    def audit_history(state, depth, angle, pattern):
        if not depth:return [np.trace(state).real]
        u=sq.propagate(h,angle[pattern%len(angle)]/(2*omega))
        evolved=u@state@u.conj().T
        return sum((audit_history(proj@evolved@proj,depth-1,angle,pattern+1)
                    for proj in (PLUS,MINUS)),[])
    probs=[]
    for angles in ([(pi/2,3*pi/2),(3*pi/2,pi/2)] if k==.8 else [(pi,)]):
        probs.append(sum((audit_history(proj@rho@proj,7,angles,0) for proj in (PLUS,MINUS)),[]))
    if k==.8:
        check(probs[0],probs[1])
        reference=probs[0]
    else:check(reference,probs[0])
print('All 256 length-eight parity histories agree for both clocks and both starting phases.')

for bias in (0.,.0025):
    half=(189-81)/10000-bias
    print('Resolved midpoint, absolute bias %.4f, positive trials %d'%(bias,ceil(log(20)/(2*half**2))))
