"""Integer Taylor certificate for the contact measurement in R556. Standard library."""
from fractions import Fraction as Q
from math import factorial, ceil, log
from collections import defaultdict


def chance(L, j, N):
    """t=10, a=2, m=j/80. Propagate 8*t*H in directed counts with no size cap."""
    scale = 8
    D = scale**N*factorial(N)
    factor = D
    v = {(1,L-1):1}
    components = [defaultdict(int),defaultdict(int)]
    for k in range(N+1):
        w = defaultdict(int)
        sign = -1 if k%4>=2 else 1
        for (x,y),z in v.items():
            if x==1:
                components[k%2][y] += sign*factor*z
            for i,l in ((x,y),(y,x)):
                if i>1:
                    r,s = i-1,l+1
                    w[(r,s) if r<=s else (s,r)] += 160*z
                if i<=2:
                    r = 3-i
                    w[(r,l) if r<=l else (l,r)] += j*z
        v = w
        if k<N:
            factor, rem = divmod(factor,scale*(k+1))
            assert rem==0
    assert factor==1
    return Q(sum((2 if y==1 else 1)*z*z for c in components for y,z in c.items()),D*D)


def main():
    N = 164
    eps = Q(51**(N+1),factorial(N+1))
    err = (2+eps)*eps
    assert err<Q(1,10**12)
    print("Taylor degree",N,"probability error below 1e-12, uncapped")
    print("m   adjacent at size 35   adjacent at size 36")
    # |p''| <= 800, spacing 1/80.
    pad = err+Q(800,8*80**2)
    small,large = [],[]
    for j in range(36,45):
        p,q = chance(35,j,N),chance(36,j,N)
        small.append(p)
        large.append(q)
        print(f"{j/80:.4f}  {float(p):.10f}  {float(q):.10f}")
    assert max(small)+pad < Q(1,5) and min(large)-pad > Q(3,10)
    print("Upper for 35 and lower for 36, rounded",float(max(small)+pad),float(min(large)-pad))
    print("Threshold 0.25. Sufficient independent trials",ceil(log(20)/(2*.05**2)))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
