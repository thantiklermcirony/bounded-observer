"""Chapter 28. Exact sensitivity checks of the trial in Matter.md.

All input rows are transcribed from the cited tables, in thousandths.
Uncertainty boxes add the absolute reported components. These are not
confidence regions. The theory discrepancy in each window is additional.
"""
from fractions import Fraction as F
from math import sqrt

# Combined PrimEx, in 0.001 eV. Reference rounded to 7.75 eV.
WIDTH = 7802, 52, 105
REFERENCE = 7750
# Table II of arXiv:2112.11728. All points with 2.2 < E/GeV < 3.0.
BES = (
    ("2.2324", 2286, 8, 37),
    ("2.4000", 2260, 8, 42),
    ("2.8000", 2233, 8, 55),
)
# Table 13 of arXiv:1610.02827. Same cut in energy.
KEDR = (
    ("2.2392", 2208, 69, 53),
    ("2.3395", 2194, 64, 48),
    ("2.4441", 2175, 67, 48),
    ("2.5426", 2222, 70, 47),
    ("2.6448", 2220, 69, 49),
    ("2.7446", 2269, 65, 50),
    ("2.8497", 2223, 65, 47),
    ("2.9489", 2234, 64, 51),
)
# Table VII of arXiv:0706.2813. All seven estimates.
CLEO = (
    ("10.538", 3591, 3, 67, 49),
    ("10.330", 3491, 6, 58, 55),
    ("9.996", 3497, 4, 64, 43),
    ("9.432", 3510, 5, 66, 37),
    ("8.380", 3576, 24, 58, 25),
    ("7.380", 3550, 19, 58, 20),
    ("6.964", 3597, 33, 57, 20),
)
# Table II arXiv:1812.08787. Values and errors in 10^-5 lattice units.
# Charged pion, fermionic singlet, gluonic singlet.
ETMC = (
    ("cA2.09.48", 6211, 6, 36100, 1400, 36900, 1000),
    ("cA2.30.48", 11199, 6, 37600, 1100, 35600, 1700),
    ("cA2.30.24", 11461, 37, 42500, 2200, 38600, 4500),
    ("cA2.60.32", 15783, 12, 39600, 1000, 37900, 1400),
    ("cA2.60.24", 15908, 28, 39900, 1200, 34500, 4800),
)

def boxes(rows, factor=1):
    # For each row the interval of possible model values must reach
    # its lower edge from above and its upper edge from below.
    return (max(F(x-factor*sum(e),1000) for _,x,*e in rows),
            min(F(x+factor*sum(e),1000) for _,x,*e in rows))

def gamma(factor=1):
    x,*e=WIDTH
    return F(x-factor*sum(e),REFERENCE),F(x+factor*sum(e),REFERENCE)

def r4(n,a):
    return n+F(a)**2/n

def r3(n,a):
    return 3*r4(n,a)/4-F(a)/2

def fits(n,a,d,factor=1):
    a,d=F(a),F(d)
    g,h=gamma(factor)
    if not (a*a*(1-d)**2<=h and g<=a*a*(1+d)**2):return False
    for rows,z in ((BES+KEDR,r3(n,a)),(CLEO,r4(n,a))):
        for _,x,*e in rows:
            if (z*(1+d)<F(x-factor*sum(e),1000)
                    or z*(1-d)>F(x+factor*sum(e),1000)):return False
    return True

def bisect(predicate,left,right):
    assert not predicate(left) and predicate(right)
    for _ in range(60):
        mid=(left+right)/2
        if predicate(mid):right=mid
        else:left=mid
    return left,right

def thresholds():
    # Exact inequalities sufficient to exclude all but N=3,4 with A>0.
    g0,g1=gamma()
    l3,u3=boxes(BES+KEDR)
    l4,u4=boxes(CLEO)
    assert (l3,u3,l4,u4)==tuple(F(i,1000) for i in (2241,2290,3487,3608))
    limit=F(15,100)
    small,large=F(4,5),F(6,5)
    assert g0>(small*(1+limit))**2 and g1<(large*(1-limit))**2
    assert (1-limit)*5>u4
    for n in (1,2):assert (1+limit)*r4(n,large)<l4
    for n in (3,4):assert (1-limit)*r3(n,-small)>u3
    # sqrt(g0)+sqrt(g1)>2 implies the endpoint farthest from 1 is
    # the upper one even before expansion by 1/(1+-d).
    assert g0>F(993,1000)**2 and g1>F(1013,1000)**2
    # N=3. Compare (1+d)*(2+(sqrt(g1)/(1-d)-1)^2/4) >= l3.
    def reaches(d):
        q=(1+d)*(9*(1-d)**2+g1)-4*l3*(1-d)**2
        return q>=0 and q*q>=4*(1+d)**2*g1*(1-d)**2
    d3lo,d3hi=bisect(reaches,F(0),limit)
    assert F('.1174308721')<d3lo<d3hi<F('.1174308722')
    # All other conditions hold at the boundary, via conservative bounds.
    a,b=F('1.148'),F('1.149')
    assert a*a*(1-d3lo)**2<g1<b*b*(1-d3hi)**2
    assert r3(3,b)*(1-d3lo)<u3 and r4(3,b)*(1-d3lo)<u4
    assert (1+d3lo)*r4(3,a)>l4
    # N=4. The optimum equates the two fractional reductions.
    a,b=bisect(lambda x: r3(4,x)*u4<=r4(4,x)*u3,small,large)
    d4lo,d4hi=1-u4/r4(4,a),1-u4/r4(4,b)
    assert F('.1488287866')<d4lo<d4hi<F('.1488287867')
    assert (a*(1+d4lo))**2>g0 and (b*(1-d4lo))**2<g1
    assert r3(4,b)*(1+d4lo)>l3 and r4(4,a)*(1+d4lo)>l4
    # Concrete near-boundary witnesses. No least squares or rounding fit.
    assert fits(3,'1.14823','.117431')
    assert fits(4,'.977477','.148829')
    assert fits(3,1,'.1205') and not fits(3,1,'.1204999')
    print('Three-flavour row constraints %.3f, %.3f. Four-flavour %.3f, %.3f.'%
          (l3,u3,l4,u4))
    print('Minimum mismatch N=3 %.10f, N=4 %.10f. N=3,A=1 needs 0.1205.'%(d3lo,d4lo))
    print('First N=4 witness at A=%.8f.'%a)
    # Stress test: if each quoted measurement box is doubled, N=4
    # can also be admitted at a smaller model discrepancy.
    assert fits(4,'1.0','.13',2)
    print('Double-width boxes allow N=4,A=1 at 0.13.')

def main():
    for n in range(1,81):
        for j in range(-10,11):
            a=F(j,7)
            u=(1+a/n)/2
            d=u-1
            assert a==n*(u*u-d*d)
            assert r4(n,a)==2*n*(u*u+d*d)
            assert r3(n,a)==n*(u*u+2*d*d)
            assert a==3*r4(n,a)/2-2*r3(n,a)
            assert n*n-r4(n,a)*n+a*a==0
    print('1680 exact charge comparisons passed.')
    for name,p,dp,s,ds,g,dg in ETMC:
        assert (s-ds)>p+dp and (g-dg)>p+dp
        print('%s singlet / charged pion %.3f and %.3f'%(name,s/p,g/p))
    print('Normalized PrimEx amplitude %.6f. Box %.6f to %.6f.'%
          (sqrt(WIDTH[0]/REFERENCE),*map(sqrt,gamma())))
    thresholds()
    # Different strange and charm charge magnitudes hide N=2.
    assert 2*(F(9,16)+F(1,16)+F(3,8))==2
    assert 2*(F(9,16)+F(1,16)+F(3,8)+F(2,3))==F(10,3)
    print('Dropping charge repetition restores an exact two-copy ambiguity.')

if __name__=='__main__':main()
