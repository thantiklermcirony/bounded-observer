"""R391. Exact binomial error bounds for a three-schedule sign witness."""
from fractions import Fraction as F
from math import comb
from itertools import product


def lower(n, k, p):
    a, b = p.numerator, p.denominator
    return F(sum(comb(n, i) * a**i * (b-a)**(n-i) for i in range(k+1)), b**n)


def main():
    # The commuting-device inequality for each common eigenspace.
    for x,z,y in product((-1,1),repeat=3):
        assert x*y+z*y-x*z <= 1
    # p_ideal = 1/2 + sqrt(2)/6
    p = F(7357,10000)
    assert 0 < 6*(p-F(1,2)) and (6*(p-F(1,2)))**2 < 2
    n=1200
    k=840
    a=1-lower(n,k,F(2,3))
    b=lower(n,k,p)
    print("N=1200. Flag if at least 841 positive signed products.")
    print("Exact null worst-case binomial tail, decimal display %.10f" % a)
    print("Ideal alternative miss probability upper bound, decimal display %.10f" % b)
    assert max(a,b)<F(1,100)


if __name__ == '__main__':
    main()
