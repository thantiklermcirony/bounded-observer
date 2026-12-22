"""Rational checks and an exact sign bracket for the zonal example in PhaseFlux.md."""
from fractions import Fraction as F

y, m, w = 10600, 10**11, F("1e-7")
length = (F("147.76460497")/F("2997.92458"))**2
thermal = F(".259551220183")
assert thermal**3 < F(4,11)**4 < (thermal+F("1e-12"))**3
# For the numerical instance use the stated rational thermal factor.
Mp = F(".02237")*length*y**3
Mc = F(".00033987793462")*y**3-Mp
Rp = F("2.4729027417213614e-5")*length*y**4
Rn = Rp*F(7,8)*thermal*F("3.044")
Wp,Wn = Mp+4*Rp/3,4*Rn/3
D0 = Mp+Mc+Rp+Rn
x2 = 3*Mc/m**2
tiny = F("1e-12")
assert 1/(1-x2) < (1+tiny)**2
assert F(1,2)+4*tiny < F(".501")
assert F("8.49")**2 > 9*8


def dimensions(n):
    return (n+1)*(n+2)*(2*n+3)//6


def verify(n,eps,budget):
    # k_up is an upper bound on the physical limiting frequency.
    k_up = 53000 if n==15810 else 318000
    assert n*(n+2)*w*y**2 < k_up**2
    assert dimensions(2*n)<8*dimensions(n)
    U = eps+F("8.49")*F(".501")*k_up/m
    jc = F("2.001")*Mc*U
    jp = Wp*eps
    jn = jp+jc
    K = F("1.001")*(Mc*U**2+(jp**2/Wp+jn**2/Wn)/2)/D0
    assert K<budget
    # The actual conformal bracket is +/- budget/4. Check the wider interval.
    r=F("1e-8")
    assert budget/4<r
    lo,hi=1-r,1+r
    assert (1+tiny)**2/lo**4<F("1.001")
    assert hi**8/lo**4<F("1.001")
    vmax=F(".0003")
    assert hi**8/lo**2*max(jp/Wp,jn/Wn)<vmax
    # Bounds on -dE_rest/dpsi, and a lower bound for -dE_total/dpsi.
    lower=6*Mp/hi**7+8*(Rp+Rn)/hi**9
    upper=6*Mp/lo**7+8*(Rp+Rn)/lo**9
    assert lower>4*D0 and upper<8*D0
    assert (1-vmax**2)*lower>4*D0
    # |D-E| < 4 budget D0. Positive derivative of psi^5 (D-E).
    assert 4*lo>5*4*budget
    print(f"{n:6} {float(eps):.1e} {float(U):.8e} {float(K):.8e} "
          f"{float(budget/4):.3e} {float(3*budget):.3e}")


def cosine_bracket(X):
    # 2/pi int_0^pi [X cos(s) + sin(2X cos(s))/2] cos(s) ds
    # Exact rational terms. Enclose the omitted alternating tail by the next term.
    t=X
    value=X+t
    for r in range(1,101):
        t*=-X*X/(r*(r+1))
        value+=t
    nxt=abs(t*X*X/(101*102))
    assert X*X<101*102 and nxt<F("1e-50")
    # |W-W0| <= 2*tiny, hence the error of the first cosine coefficient <= 2*tiny*X.
    return value-nxt, value+nxt+2*tiny*X


def zonal():
    n=15810
    eps=F("1e-5")
    target2=(m*eps/(n*y))**2/w
    left=F("18.941818533")
    right=F("18.941818535")
    c1=cosine_bracket(left)[1]
    c2=cosine_bracket(right)[0]
    assert 0<c1<c2 and c1**2<target2<c2**2
    # Odd multiples of pi/2 with magnitude less than X.
    assert F(11,2)*F(22,7)<left<right<F(13,2)*F("3.14")
    assert 3*n-2>n
    assert right**2<F("1.004")**2*target2
    assert F("1.004")**2*eps**2/(1-x2)<F("1.009e-10")
    assert F("1.004")*eps < F("8.49")*F(".501")*53000/m+eps
    print("Single resolved sine example, n=15810, peak target speed 1e-5.")
    print(f"Required first cosine coefficient = {float(target2)**.5:.12f}")
    print(f"Exact phase parameter X in ({float(left):.9f}, {float(right):.9f}).")
    print("12 internal flux zeros per lobe. Phase gradient energy / Mc < 1.009e-10 on round metric.")


if __name__=="__main__":
    print("N      speed    grad_bound     energy_budget   |psi-1|   |E/D0-1|")
    verify(15810,F("1e-5"),F("2.2e-10"))
    verify(94867,F("1e-4"),F("2.1e-8"))
    zonal()
