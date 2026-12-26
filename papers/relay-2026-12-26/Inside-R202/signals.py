"""Finite threshold contrasts. Inputs transcribed from the cited tables in Signals.md."""
from fractions import Fraction as Q
from math import sqrt, hypot, expm1, prod, isclose

# arXiv:1302.0053 Table 1. Energy MeV, sigma and quoted error in 0.01 nb.
# The nearest two rows per side in each scan with adequate coverage.
scans = {
    1: [(1800,133,9), (1850,134,10), (1900,113,7), (1925,112,7)],
    3: [(1840,142,6), (1872,146,7), (1900,99,5), (1920,120,8)],
}
T = Q(187654,100)  # nominal threshold used by CMD-3 arXiv:1808.00145 Table 1

def dot(u,v):
    return sum(a*b for a,b in zip(u,v,strict=True))

def extrap(a,b):
    return ((b-T)/(b-a), (T-a)/(b-a))

def contrast(rows):
    x, y100, e100 = zip(*rows)
    a,b,c,d = x
    assert a<b<T<c<d
    y = [Q(i,100) for i in y100]
    err = [Q(i,100) for i in e100]
    w = extrap(a,b)+tuple(-v for v in extrap(c,d))
    assert sum(w)==dot(w,x)==0
    assert sum(w[:2])==1 and sum(w[2:])==-1
    D = dot(w,y)
    diag = sqrt(sum((u*v)**2 for u,v in zip(w,err)))
    box = dot(list(map(abs,w)),err)
    drift = Q(6,100)*dot(list(map(abs,w)),y)
    L = dot(w[:2],[sqrt(T-i) for i in x[:2]])
    R = -dot(w[2:],[sqrt(i-T) for i in x[2:]])
    # Two-point linear extrapolation of sqrt(distance) to zero.
    for coeff, (i,j) in [(L,x[:2]), (R,x[2:])]:
        h,k=sqrt(abs(T-i)),sqrt(abs(T-j))
        assert isclose(coeff,h*k/(h+k))
    A = ((T-a)*(T-b)+(c-T)*(d-T))/2
    assert min(L,R,A)>0
    print("left-minus-right weights",*(f"{float(v):.6f}" for v in w))
    print("D, diagonal scale, box, extra 6 percent box (nb)",
          *(f"{float(v):.6f}" for v in (D,diag,box,drift)))
    print("L R sqrt(MeV), A MeV^2",*(f"{float(v):.6f}" for v in (L,R,A)))
    print("norm bound with box only and zero curvature (nb / sqrt(MeV))",
          f"{max(0,float(abs(D)-box))/hypot(L,R):.6f}")
    print("signed margin after first box divided by A (nb / MeV^2)",
          f"{float(abs(D)-box)/float(A):.8f}")
    print("norm bound with both boxes, zero curvature (nb / sqrt(MeV))",
          f"{max(0,float(abs(D)-box-drift))/hypot(L,R):.6f}")
    # Analytic positive interpolant on all real energies. Lagrange basis squared.
    def analytic(u):
        return sum(v*prod((u-j)/(i-j) for j in x if j!=i)**2 for i,v in zip(x,y))
    assert [analytic(Q(i)) for i in x]==y
    return D,box,drift

for run,rows in scans.items():
    print("CMD-3 2013 scan",run)
    D,box,drift = contrast(rows)
    if run==3:
        assert D>box+drift

# arXiv:1808.00145 Table 1, fitted Eq. (3) plateau changes in 0.01 nb.
def plateaus(label, B):
    net = sum(B)
    ratio = Q(abs(net),sum(map(abs,B)))
    print("2019 CMD-3",label,"sum (nb), unsigned sum (nb), absolute residual fraction",
          f"{net/100:.2f} {sum(map(abs,B))/100:.2f} {float(ratio):.6f}")
    return net

assert plateaus("fixed threshold", [91,-41,-45])==5
assert plateaus("free thresholds", [91,-42,-44])==5
unc = [2,3,12]
print("fixed scale (nb) diagonal, sum of marginal errors",
      f"{hypot(*unc)/100:.6f} {sum(unc)/100:.6f}")

# Same table, fixed rows, for a model illustration only. Zero width is a step limit.
def step(t, width):
    if t<=0:
        return 0.
    return -expm1(-t/width) if width>0 else 1.
for t in (0.10,1.,2.,10.):
    total = sum(b*step(t,w) for b,w in [(.91,.76),(-.41,0.),(-.45,2.36)])
    print(f"central Born curves at +{t:.2f} MeV, change (nb) {total:.6f}")

# arXiv:1402.5225 p. 1. Different channel set, windows and source samples.
assert Q(-15,10)+Q(16,10)==Q(1,10)
print("2014 reported selected-sum change 0.10 +/- 0.30 nb")
