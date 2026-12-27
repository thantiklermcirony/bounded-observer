"""The rational return family and a device protocol using just binary outputs.

a=cos^2(chi)=m/(m+1). Use n=m+1 carriers. Herald the uniform superposition
of words of weight one from canonical Q readers using the blank-signal
construction in Criterion.md. Pinning all n signals to zero and checking
pointer weight one has probability n*a^2*(1-a)^(2*n-2). For large n this is
small. The second calculation below prepares a uniform index instead.

For a perfect reader of P every output word has weight one. For a perfect
reader of Q the amplitude of any word of weight one vanishes. The proof
uses only binary answers. The device may keep arbitrary private memory
and change its implementation between slots, provided it always transfers
the same P or Q sharply for all reachable input-memory states. With Kraus
maps refined to isometries V, this means F V=V(P_j tensor I_memory)
at every step and the analogous relation for no. Thus multiplying output
projectors is equivalent to multiplying the corresponding input projectors.
A rotation followed by basis readout belongs to that class. An exact
protocol for all such devices would in particular work against the two
canonical rotations, proving the necessary direction under the stated
finite alphabet. Fresh carriers fed the prepared state require no
coherent controls after the first contact.

A less absolute specification uses the invasive comparison of R289 at
each contact, on this very source. Purify and coherently copy all output
bits. Compare with an ideal experiment in which each input answer is copied
into the corresponding record just before its contact instead. Move the
copies from last to first. Later input copies commute with the changed
contact and earlier output copies are on detached systems. At t the two
copy isometries have squared difference 2*p_t since each of the two record
branches has squared difference p_t. This can also be seen by comparing
their yes components F V and V P_j, whose mismatched blocks are orthogonal.
The real inner product is 1-p_t. The ideal record state has no wrong
outputs. Thus the error angle is at most sum acos(1-p_t), itself at most
n acos(1-pbar) by concavity for 0<=p<=1. Cap angles at pi/2 before
squaring their sines. In particular imperfect probes at fixed settings
can retain an ordinary finite guarantee.

At a slightly different true overlap b, using the SAME normalized source,
the ideal Q probability of weight one is
    b^(n-2) * (n*b-(n-1))^2.
Add the arcsine of its square root to the accumulated error angle.
No finite noisy estimate can certify exact arithmetic membership.
"""
import numpy as np
from math import sqrt,acos,sin,pi,gcd
from fractions import Fraction as F

def leakage(n,a):
    return a**(n-2)*(n*a-(n-1))**2

def bound(n,a,p):
    return sin(min(pi/2, np.arcsin(sqrt(leakage(n,a)))+n*acos(1-p)))**2

def prep(n,a):
    return n*a*a*(1-a)**(2*n-2)

def fast(n,A=32):
    # x=pi/4 for n=2 and 0<x<pi/4 otherwise.
    # Produce L plus bits by spending L+1 independently heralded minus bits.
    # Retain indices below n without reading the index, then permute to one-hot.
    L=(n-1).bit_length()
    x=acos(sqrt((n-1)/n))
    m=round(pi/(4*x))
    p=sin(2*m*x)**2/2
    assert p>=.25-1e-12
    success=(1-(1-p)**A)**(L+1)*n/(2**L)
    assert success>=.5*(1-(3/4)**A)**(L+1)-1e-12
    return success,2*m*A*(L+1)

def run():
    total=0
    for n in range(2,13):
        for a in [F(n-1,n), F(1,2), F(7,13),F(9,10),F(n-1,n)-F(1,1000)]:
            c,s=sqrt(a),sqrt(1-a)
            v=np.zeros([2]*n)
            for i in range(n):
                v[tuple(int(i==j) for j in range(n))]=1/sqrt(n)
            for i in range(n):
                w=np.moveaxis(v,i,0)
                v=np.moveaxis(np.tensordot(np.array([[c,s],[-s,c]]),w,axes=(1,0)),0,i)
            mass=sum(x*x for j,x in enumerate(v.ravel()) if j.bit_count()==1)
            assert abs(mass-float(leakage(n,a)))<2e-13 and abs(np.linalg.norm(v)-1)<2e-13
            assert (leakage(n,a)==0)==(a==F(n-1,n))
            total+=1
    print(total,"full tensor simulations matched the rational leakage formula.")
    print(" n      overlap   prepare once   miss if +0.001    miss bound p=0.00001")
    for n in [2,3,4,5,8,12]:
        a=(n-1)/n
        print(f"{n:2d}   {a:.8f}   {prep(n,a):.3e}     {leakage(n,a+.001):.3e}        {bound(n,a,.00001):.3e}")
    print("Uniform-index alternative, at most 32 attempts per sign")
    print(" n      success      cap on P and Q XOR calls")
    for n in [2,3,4,5,8,12,65536]:
        success,cost=fast(n)
        print(f"{n:6d}  {success:.8f}    {cost:7d}")
    count=ok=0
    for q in range(2,201):
        for u in range(1,q):
            if gcd(u,q)!=1:continue
            count+=1
            criterion=F(u,q-u).denominator==1
            assert criterion==(q-u==1)
            ok+=criterion
    print(count,"reduced fractions through denominator 200,",ok,"pass the exact criterion.")

if __name__=='__main__':run()
