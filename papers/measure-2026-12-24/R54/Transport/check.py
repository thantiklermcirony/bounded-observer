"""Exact timing, mass-budget and wire checks for R54. Standard Python 3."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

P = F(5,4)
L = F(1,5)
ELL = F(1,400)
R = F(3465,100000)
G = 10**9
Z0,Z1,Z3,Z4,Z5,Z6 = F(1,4),F(3,4),3,F(19,4),5,F(11,2)
B = {0:G,Z0:1083149179,Z1:1245570800,1:1323501000,
     Z3:1848316000,F(49,16):1862143641,Z4:2192515998,Z5:2235578527,
     Z6:2318046509}


def z_bracket(b):
    # z=(b^3-1)/3+2 log b, b >= 1
    t = (b-1)/(b+1)
    lo = (b**3-1)/3+4*sum(t**j/j for j in range(1,32,2))
    return lo,lo+4*t**33/(33*(1-t*t))


def distance(start,stop,p=P):
    # Monotone decreasing integrand for b>=1. Use inward/right and outward/left.
    n = 4096
    D = G*n
    scale = 10**15
    a,d = p.numerator,p.denominator

    def lower(b):
        # Argument is the numerator of b/D. Return floor(scale*integrand).
        num = a*b*D**3*scale
        den2 = (b**3+2*D**3)**2*((a*D)**2+(d*b)**2)
        return isqrt(num*num//den2)

    l,h = B[start]+1,B[stop]
    lo = F((h-l)*sum(lower(l*n+i*(h-l)) for i in range(1,n+1)),D*scale)
    l,h = B[start],B[stop]+1
    hi = F((h-l)*sum(1+lower(l*n+i*(h-l)) for i in range(n)),D*scale)
    assert 0<lo<hi
    print(f"{str(start):>5} -> {str(stop):<5} {str(p):>10} "
          f"  {float(lo):.10f}  {float(hi):.10f}")
    return lo,hi


def path_checks():
    for z,raw in B.items():
        assert z_bracket(F(raw,G))[1] <= z < z_bracket(F(raw+1,G))[0]
    assert F(B[Z6]+1,G)**3 < 13
    print("Travel in the specified background. Rational endpoints rounded for display.")
    print("   z start/end     |p|/m       lower         upper")
    assert distance(Z0,Z1)[0] > F(386,10000) > R
    assert distance(Z3,Z4)[0] > F(359,10000) > R
    assert distance(F(49,16),Z5)[0] > R
    # No second encounter in a given private channel before z=11/2.
    assert distance(0,Z0)[1]+R < L
    assert distance(Z0,Z6)[1] < L
    assert distance(0,Z3)[1]+R < L
    assert distance(Z3,Z6)[1] < L
    # Critical comoving momentum for the corner, common ratio both legs.
    corner2 = 3*(8*ELL)**2
    assert distance(Z3,Z5,F(1))[1]**2 < corner2
    assert distance(Z3,Z5,F(10485,10000))[1]**2 < corner2
    assert distance(Z3,Z5,F(10490,10000))[0]**2 > corner2
    assert distance(Z0,1,F(1))[0]**2 > corner2
    print("Corner threshold 1.0485 < q* < 1.0490. No repeated private contact.")


def wires():
    # Distinct symbolic initial labels, 'None' denotes an empty qubit.
    jset = [j for j in product(range(-8,9),repeat=3) if any(j)]
    assert len(jset)==4912
    assert max(sum(i*i for i in j) for j in jset)*ELL**2 < R**2
    total = 0
    for hub in ("A","B"):
        for j in jset:
            root,site,outward,ret = (hub,j),None,None,None
            root,outward = outward,root
            site,outward = outward,site
            assert (root,site,outward)==(None,(hub,j),None)
            total += 2
            if hub=="A":
                # Symbol denotes the wire AFTER its joint field interaction.
                site = ("after",j)
                site,ret = ret,site
                root,ret = ret,root
                assert (root,site,ret)==(("after",j),None,None)
                total += 2
    assert total == 29472
    print(f"{total} SWAP contacts. Every A output wire returns to its hub slot.")
    return total//2


def budget(n):
    mass,A = 10**6,10**44
    assert 1+P**2 < F(161,100)**2
    gamma = F(161,100)
    bare = n*mass*(gamma+2)
    assert bare < 54*10**9
    # Uniform stream comparator. Integrate the compact pilot bump in 3D.
    r = ELL/4
    mult = 115000000
    assert L**3/(4*F(314,100)*r**3*F(1024,45045)) < mult
    E = mult*n*mass*(6*gamma+2)
    assert E < 2*10**19
    assert E/(8*A) < F(25,10**27)
    # Retuned fluid enthalpy and sound speed, 1<=v<13.
    assert E/(3*A) < F(1,100)
    assert F(2,15) > 5*E/(36*A)
    assert F(2,3) < 1-E/(3*A)
    beta_a = E/(128*6000*10**22)
    beta_b = E*46/(128*3*10**22)
    assert beta_a<F(26,10**10) and beta_b<F(24,10**5)
    print(f"Private pilots + two rest slots per leg, E <= {float(bare):.9e}")
    print(f"Uniform stream comparator E <= {float(E):.9e}, delta h^2/h^2 <= {float(E/(8*A)):.9e}")
    print("Untuned background, bare relative-angle bounds",
          f"A <= {float(beta_a):.9e}, B <= {float(beta_b):.9e}")
    print("No bound here on scattering errors, branch-dependent motion or full backreaction.")


if __name__=="__main__":
    path_checks()
    budget(wires())
