"""Integer bounds on passive reference rings. Standard library only."""
from math import factorial, ceil, log
from fractions import Fraction as Q

GRID = 64
B = GRID//2
K = 192
S = 10**72
DEN = B**(2*K+1)*factorial(K)*factorial(K+1)


def amplitudes(i):
    """Approximate J_k(4t) at t=i/64 for k=0,...,38. Units 1/S."""
    a, b = DEN, DEN*i//B
    x = y = 0
    for n in range(1,K+1):
        x += a
        y += b
        a, rem = divmod(-a*i*i,B*B*n*n)
        assert rem==0
        b, rem = divmod(-b*i*i,B*B*n*(n+1))
        assert rem==0
    v = [x*S//DEN,y*S//DEN]
    for k in range(1,38):
        v.append(k*B*v[-1]//i-v[-2])
    return v


def certify():
    # For t<=2 Taylor words shorter than 38 have no mass at |x|>=38.
    assert Q(8**38,factorial(38))**2 < Q(1,10**18)
    # Through t=25. Folded clock starts with equal gaps at size 840.
    assert 4*Q(128**411,factorial(411)) < Q(1,10**30)
    seed_error = Q(50**(2*K),factorial(K)**2)+Q(1,S)
    # k/(2t)<=37/4. Induct on the larger of two consecutive errors.
    err = seed_error
    for _ in range(37):
        err = 11*err+Q(1,S)
    assert err < Q(1,10**20)
    tol = Q(1,10**16)
    assert 3*err*75 < tol and 3*err*8 < tol
    left, right, slope = [], [], []
    for i in range(2*GRID,25*GRID+1):
        v = amplitudes(i)
        q = Q(S*S-v[0]**2-2*sum(x*x for x in v[1:38]),S*S)
        if i <= 10*GRID-GRID//8:
            left.append(q)
        if i >= 10*GRID+GRID//8:
            right.append(q)
        if abs(i-10*GRID)<=GRID//8:
            slope.append(Q(8*v[37]*v[38],S*S))
        if i==10*GRID:
            center=q
    c = Q(9,46)
    assert abs(center-c)+tol < Q(19,10**6)
    assert max(left)+tol+Q(64,8*GRID**2) < c-Q(3,100)
    assert min(right)-tol-Q(64,8*GRID**2) > c+Q(3,100)
    assert min(slope)-tol-Q(512,8*GRID**2) > Q(1,4)
    print("1473 grid values with integer enclosures, spacing 1/64")
    print("Infinite line at 10, grid left max, right min, central derivative min")
    print(*(f"{float(x):.10f}" for x in (center,max(left),min(right),min(slope))))
    print("After interpolation, far margin >0.03 on line, central slope >1/4")
    N = 1200**2
    assert N*Q(2,100)**2 > 200
    # Uniform record error. Tail probabilities include the finite-line cost.
    small = Q(1,2**200)
    tv = Q(N,10**30)
    assert tv < Q(1,10**22)
    root = Q(1,10**11)
    area = Q(8,1200)+25*(small+root)
    weighted = Q(8,N)+625*(small+tv)
    signed = Q(4,N)+2048*(Q(1,4*(N+2))+Q(1,N*N))+58*small+25*tv
    H = Q(51,10)
    D = 2*H
    shift = H*Q(76,10**6)+D*signed/2+H*D*weighted+D*D*area**2/4+root+small
    assert shift < Q(37,10000)
    assert Q(19435,100000)+shift < Q(1,5)
    assert Q(30682,100000)-shift > Q(3,10)
    print("Reference rings per run",N,"threshold",(9*N+45)//46)
    print("Integral A, weighted W, signed S bounds",*(f"{float(x):.10f}" for x in (area,weighted,signed)))
    print("Flag error relative to time 10 below 0.0037")
    assert sum(Q(3**j,factorial(j)) for j in range(10))>20
    print("Sufficient trials at one-sided risk 0.05",ceil(log(20)/(2*.05**2)))
    # The test uses every memory without checking clock readiness.
    print("No readiness postselection")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    certify()
