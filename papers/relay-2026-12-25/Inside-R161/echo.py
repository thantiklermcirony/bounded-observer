"""Exact reconstruction on four noncommuting real symmetric controls."""
from fractions import Fraction as F
from itertools import product
from math import prod,comb

# Matrices multiplied by column vectors. Real Taylor coefficients within
# degree k carry the common factor (-i)^k/k!. X and Z are Pauli matrices.
A=[(2,1,1,-1),(1,2,2,1),(-1,1,1,3),(3,-2,-2,0)]
seed=(3,4)

def mul(h,v):
    return h[0]*v[0]+h[1]*v[1],h[2]*v[0]+h[3]*v[1]

def dot(v,w):return v[0]*w[0]+v[1]*w[1]

def ret(holds):
    # Compute derivatives with integer coefficients before final time scaling.
    a=[seed]+[(0,0)]*6
    for h in holds:
        v=a[:]
        for j in range(1,7):
            for k in range(7-j):
                v[k]=mul(h,v[k])
                i=k+j
                a[i]=tuple(a[i][t]+comb(i,j)*v[k][t] for t in (0,1))
    u=[dot(seed,z) for z in a]
    return [sum((-1)**j*comb(q,j)*u[j]*u[q-j] for j in range(q+1))
            for q in (2,4,6)]

def weights(counts,power):
    return [prod(F(i**power,i**power-j**power) for j in counts if i!=j) for i in counts]

def test(counts,power):
    w=weights(counts,power)
    print("Counts",counts,"weights",*[str(t) for t in w],"total",sum(map(abs,w)))
    assert sum(w)==1
    for k in range(1,len(w)):assert sum(v/F(m**(power*k)) for v,m in zip(w,counts))==0
    n=miss=0
    for coeff in product(range(7),repeat=4):
        if sum(coeff)!=6: continue
        holds=[tuple(x*z for z in h) for x,h in zip(coeff,A) if x]
        exact=ret([tuple(map(sum,zip(*holds)))])
        order=holds+holds[::-1] if power==2 else holds
        curves=[ret(order*m) for m in counts]
        for l,k in enumerate([2,4,6]):
            vals=[F(v[l],(power*m)**k) for m,v in zip(counts,curves)]
            miss+=int(vals[0]!=exact[l])
            assert sum(b*z for b,z in zip(w,vals))==exact[l]
        n+=1
    assert n==84 and miss>0
    print(n,"simplex points, 252 derivatives exact. Single cycle misses",miss)

def main():
    test([1,2,3,4,5,6],1)
    test([1,2,4],2)
    # Simplex interpolation invertibility via falling factorial basis
    labels=sorted([a for a in product(range(7),repeat=3) if sum(a)<=6],key=sum)
    for k,u in enumerate(labels):
        for j,v in enumerate(labels):
            b=prod(comb(x,y) for x,y in zip(u,v))
            if j>=k:assert b==int(k==j)
    print("84-node triangular basis checked.")
    def coefficient(d):
        z=mul(d,seed)
        return F(dot(z,z),25)-F(dot(z,seed)**2,625)
    for j in range(-10,11):
        assert coefficient((j,0,0,j))==0
        assert coefficient((j+1,0,0,j-1))==F(576,625)
    print("21 invisible scalar shifts, 21 nonscalar shifts.")
    print("PASS. Integer and rational calculations on invented controls.")
if __name__=="__main__":main()
