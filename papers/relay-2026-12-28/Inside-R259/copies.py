"""Two copies separate the four-slot benchmark from any repeatable pure input."""
import numpy as np
from fractions import Fraction
from math import ceil,log,log1p

def main():
    # The basis records the position of the single zero among four slots.
    eye=np.eye(4)
    swap=np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
    A=(np.eye(16)-swap)/2
    assert np.array_equal(A.T,A) and np.array_equal(A@A,A)
    assert np.trace(A)==6
    hit=lambda rho,sigma:np.trace(A@np.kron(rho,sigma)).real
    bench=eye/220
    exact=Fraction(6,220**2)
    assert abs(hit(bench,bench)-float(exact))<1.e-16
    rng=np.random.default_rng(259)
    for j in range(200):
        v=rng.normal(size=4)+1j*rng.normal(size=4)
        v=v/np.linalg.norm(v)
        rho=rng.random()*np.outer(v,v.conj())
        assert abs(hit(rho,rho))<1.e-14
    f=np.fft.fft(eye)/2
    copies=[np.outer(v,v.conj())*(4/220) for v in f]
    for r in copies:
        assert np.allclose(r.diagonal(),bench.diagonal())
        assert abs(hit(r,r))<1.e-15
    assert np.allclose(sum(copies)/4,bench)
    assert abs(np.mean([hit(x,y) for x in copies for y in copies])-float(exact))<1e-16
    print("Two-copy antisymmetric projector rank 6. 200 pure repeated branches passed.")
    print("Uniform mixture of four equal-word Fourier states equals target.")
    print("Repeated same pure branch hit probability 0. Independently changing Fourier inputs restore target.")
    print("Conditional target 3/8. Unconditional target",exact,"= %.10f"%float(exact))
    for pct in (50,90,95,99):
        n=ceil(log1p(-pct/100)/log1p(-float(exact)))
        # Check the last miss and first hit threshold with exact integers.
        a,b=exact.denominator-exact.numerator,exact.denominator
        assert 100*pow(a,n-1)>(100-pct)*pow(b,n-1)
        assert 100*pow(a,n)<=(100-pct)*pow(b,n)
        print("At least %d percent chance of a hit under independent target pairs, %d pairs."%(pct,n))
    assert abs(log(1-float(exact))-log1p(-float(exact)))<1e-15

def optimum():
    from math import comb
    # p=1/55, D=4. Multiply miss probability by 220^m to stay integral.
    def num(m):
        return sum(comb(m,l)*216**(m-l)*comb(l+3,3) for l in range(m+1))
    # sum_j C(m,j)*216^(m-j)*C(j+3,3) = sum_i C(3,i)*C(m,i)*217^(m-i)
    def short(m):
        return sum(comb(3,i)*comb(m,i)*217**(m-i) for i in range(min(3,m)+1))
    for m in list(range(25))+[100,300,500,750,1000]:
        assert num(m)==short(m)
    def first(pct):
        m=0
        while 100*short(m)>(100-pct)*220**m:m+=1
        assert 100*num(m)<=(100-pct)*220**m
        assert 100*num(m-1)>(100-pct)*220**(m-1)
        return m
    for pct in (50,90,95,99):
        m=first(pct)
        print("Optimal collective test %d percent, %d individual emissions. Hit before %.9f, at %.9f."%
          (pct,m,1-short(m-1)/220**(m-1),1-short(m)/220**m))
    print("Six accepted branches hit with probability",1-Fraction(comb(9,3),4**6))
    # Four-dimensional symmetric powers have the counted ranks.
    for l in range(1,5):
        mult=set()
        from itertools import product
        for v in product(range(4),repeat=l):mult.add(tuple(sorted(v)))
        assert len(mult)==comb(3+l,3)
        vals=np.random.default_rng(260+l).normal(size=(len(mult)+10,4))
        mat=np.array([np.prod(vals[:,key],axis=1) for key in sorted(mult)])
        assert np.linalg.matrix_rank(mat)==len(mult)
    print("Symmetric dimensions and sample span ranks through four accepted copies passed.")

if __name__=='__main__':
    main()
    optimum()
