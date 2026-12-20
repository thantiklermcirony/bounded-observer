"""Moving vacuum, thermal streaming and equal-volume swap tests.

All examples are synthetic. Units c=m=beta0=1. Tau=1, grad beta=e1/2
on the source patch; the observation is at x=0. The log density uses
fixed fugacity. The analytic bounds apply to every point of each cube.
Quadrature estimates work conditioned on occupation of their union.
No vacuum or equilibrium work is being extracted.
"""
import csv
import math
import numpy as np


EPS = 1/16
AXIS = np.array([1., 0., 0.])
GRAD = AXIS/2


def energy(r, e):
    z = np.hypot(r, 1.)
    return z+e*r**4/z**5


def radial(r, e):
    """H', H'' and the multiplier in j(p)=A p."""
    z = np.hypot(r, 1.)
    y = (r/z)**2
    P = y*(1-y)*(4-5*y)
    Q = y*(12-45*y+35*y*y)
    A = (1+e*y*y*(1-y))*(1+e*P)
    return (r/z)*(1+e*P), (1+e*Q)/z**3, A


def state(p, e):
    """Independent streaming calculation via departure beta(-v).

    Differentiate the two terms of H before putting them over a common
    denominator. The formulas in radial() are used only for comparison.
    """
    r = np.linalg.norm(p, axis=-1)
    z = np.hypot(1., r)
    H = energy(r, e)
    v = (1/z+e*(4*r**2/z**5-5*r**4/z**7))[..., None]*p
    J = H[..., None]*v
    beta = 1-v@GRAD
    assert np.min(beta) >= .5
    F = beta*H
    assert np.max(abs(J-radial(r, e)[2][..., None]*p)) < 3e-13
    return H, v, J, F


def invert(r, e):
    # Pair log odds cancel the common density normalizer and the even H.
    plus, minus = [state(sign*r*np.eye(3), e)[3] for sign in (1, -1)]
    return (minus-plus)/(2*r)


def check_radial(e):
    r = np.r_[0., np.geomspace(1e-5, 1e4, 501)]
    H = energy(r, e)
    first, second, A = radial(r, e)
    # Q(y)=y*[35*(y-9/14)^2-69/28] >= -69/28.
    assert 1-69*e/28 > 0
    assert np.min(second) > 0 and np.max(first) < 1
    assert np.min(H-r)>0 and H[0]==1 and first[0]==0 and second[0]==1
    # Cross-check the derivatives by five-point differences of H itself.
    x = np.linspace(0., 6., 81)
    h = .001
    a,b,c,d,f = [energy(x+t*h,e) for t in (-2,-1,0,1,2)]
    d1 = (a-8*b+8*d-f)/(12*h)
    d2 = (-a+16*b-30*c+16*d-f)/(12*h*h)
    v, j, _ = radial(x,e)
    err1, err2 = np.max(abs(d1-v)), np.max(abs(d2-j))
    assert err1 < 2e-10 and err2 < 1e-8
    print("epsilon",e,"max derivative errors %.3g %.3g"%(err1,err2))
    for radius in (.125,.5,1.,2.,3.,6.):
        u = invert(radius,e)
        assert np.max(abs(u-radial(radius,e)[2]*GRAD))<2e-14
    if e==0:
        assert np.max(abs(A-1))<2e-15
    else:
        assert abs(invert(1.,e)[0]-invert(3.,e)[0])>.014


def anchor(P, u, e):
    """A transverse pair of points at exactly the same moving price.

    With K(P) above rest choose R perpendicular to u with H(R)=K(P).
    F(P) less the mean of F(±R) is the single-point residual F(P)-K(P).
    """
    K = float(state(P,e)[0]-u@P)
    lo,hi = 0.,2*K
    for _ in range(60):
        r = (lo+hi)/2
        if energy(r,e)<K:
            lo=r
        else:
            hi=r
    R = np.array([0.,(lo+hi)/2,0.])
    assert u@R==0 and abs(state(R,e)[0]-K)<3e-14
    mean = (state(R,e)[3]+state(-R,e)[3])/2
    assert abs(mean-K)<3e-14
    return R[1],state(P,e)[3]-mean


def inputs(e):
    u = invert(1.,e)
    P = np.array([-3.,0.,0.])
    r,residual = anchor(P,u,e)
    assert abs(residual - 3*(invert(3,e)[0]-u[0]))<3e-14
    print("calibration",u[0],"test",invert(3.,e)[0],"anchor",r,"residual",residual)
    # Configuration labels designate the suggested source of work in
    # the deformed case. Both layouts use exactly the same control geometry.
    yield 'single', np.array([P]), np.array([[0.,4.58,0.]]), .002, u
    B = np.array([[.25,.9207,0.],[-.25,.0793,0.]])
    A = np.array([[0.,1.,0.],[0.,0.,0.]])
    assert np.array_equal(B.sum(axis=0),A.sum(axis=0))
    yield 'pair',B,A,.00005,u


def run_swap(name,P,R,h,u,e,order):
    n = len(P)
    d = 3*n
    # Uniform Gauss-Legendre integration in cubes, paired by translation.
    nodes,weights = np.polynomial.legendre.leggauss(order)
    inds = np.indices((order,)*d).reshape(d,-1).T
    offsets = h*nodes[inds].reshape(-1,n,3)
    weights = np.prod(weights[inds]/2,axis=1)
    assert abs(weights.sum()-1)<1.e-12

    def readings(p):
        H,_,J,F=state(p,e)
        return np.sum(H-p@u,axis=-1),np.sum(F,axis=-1),np.sum(J[...,0],axis=-1)
    KP,FP,JP=readings(P)
    KR,FR,JR=readings(R)
    kP,fP,jP=readings(P+offsets)
    kR,fR,jR=readings(R+offsets)
    if n==2:
        # The drift drops out exactly for all u by momentum conservation.
        assert np.max(abs((P+offsets).sum(axis=1)-(R+offsets).sum(axis=1)))<5e-16
    dK=KP-KR
    dF=FR-FP
    # |H'|<1. For A(y) in J=A(y)p, |A| <= (1+e)^2,
    # |A_y| <= 5e(1+e), r dy/dr <= 1/2, hence ||DJ|| < 1.30.
    # Therefore ||grad F|| <= 1.65. The drift part of dK is independent
    # of the displacement because each matched pair has the same shift.
    assert (1+e)**2+2.5*e*(1+e)<1.30
    floor_K=dK-2*n*math.sqrt(3)*h
    floor_F=dF-2*n*1.65*math.sqrt(3)*h
    assert min(kP-kR)>floor_K and min(fR-fP)>floor_F
    pP,pR=np.exp(-fP),np.exp(-fR)
    raw=weights@((kP-kR)*(pP-pR))
    work=raw/(weights@(pP+pR))
    lower=''
    if e:
        assert floor_K>0 and floor_F>0
        lower=floor_K*math.tanh(floor_F/2)
        assert work>lower>0
    else:
        assert np.max(abs(kP-fP))+np.max(abs(kR-fR))<2e-14
        assert work<0
    return dict(epsilon=e,layout=name,order=order,dimension=d,half_width=h,
        calibration_u=invert(1.,e)[0],predicted_u_at_3=invert(3.,e)[0],
        K_P=KP,K_R=KR,F_P=FP,F_R=FR,current_difference=JP-JR,
        price_gap=dK,log_occupation_gap=dF,min_price_bound=floor_K,
        min_log_gap_bound=floor_F,conditional_work_lower=lower,
        conditional_work=work,unnormalized_work=raw*(2*h)**d)


def run():
    rows=[]
    for e in (0.,EPS):
        check_radial(e)
        for inputs1 in inputs(e):
            a,b=[run_swap(*inputs1,e,order) for order in (3,5)]
            assert abs(a["conditional_work"]-b["conditional_work"])<5.e-15
            print(b["layout"],"K gap %.12g log gap %.12g conditional work %.12g"%
                  (b["price_gap"],b["log_occupation_gap"],b["conditional_work"]))
            rows.extend([a,b])
    with open("stream.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("PASS  2 energy laws, single and momentum-preserving pair swaps, 2 quadrature orders.")


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
