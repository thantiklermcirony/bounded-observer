"""A closed, reversible 1D coined walk in the vacuum + one-particle sector.

All trials start with the mode C^T R at site zero. The receiver accesses
both directional modes in its specified region only at tick N. The rest
of the lattice is retained in the dynamics, with no intermediate monitor.
Asymptotic reference: Sunada and Tate, arXiv:1108.1878, Cor. 1.2 and
Thm. 1.3. The exact update, tilted rare-event calculation and end-channel
tests use NumPy. No measured data and no external files are needed.
"""
import csv
import math
import numpy as np


C, S = 3/5, 4/5
TARGET = 0.9
FAST, WIDE = 4/5, 2/5
COUNTS = [10*2**j for j in range(11)]
KAPPA = math.asinh(math.sqrt((FAST**2-C**2)/(C**2*(1-FAST**2))))
BETA = math.asinh(C*math.sinh(KAPPA))
RATE = 2*(FAST*KAPPA-BETA)
AI0 = 3**(-2/3)/math.gamma(2/3)
AIRY = 2*(1+C)*AI0**2*(2/(C*S*S))**(2/3)
ROOT = math.sqrt(C*C-WIDE*WIDE)
WIDE_LIMIT = (math.atan2(ROOT,WIDE*S)+math.atan2(ROOT,S))/math.pi


def step(right,left,reweight=(1.,1.)):
    # At tick n index j represents position 2j-n. Rotation first,
    # then shifts by +1 for the top mode and -1 for the bottom mode.
    r = np.empty(len(right)+1)
    l = np.empty(len(left)+1)
    r[0] = l[-1] = 0.
    r[1:] = reweight[0]*(C*right-S*left)
    l[:-1] = reweight[1]*(S*right+C*left)
    return r,l


def reverse(right,left):
    # Enlarge the support on every inverse tick. This keeps numerical
    # leakage in the error estimate instead of stripping boundary terms.
    n = len(right)-1
    for _ in range(n):
        r,l = np.empty(len(right)+1),np.empty(len(left)+1)
        r[:-1],l[1:] = right,left
        r[-1] = l[0] = 0.
        right,left = C*r+S*l, -S*r+C*l
    right[n] -= C
    left[n] += S
    return math.sqrt((right**2+left**2).sum())


def channel(p):
    # Isometry into receiver x complement. Only the receiver projection
    # of the propagated mode can be occupied. Trace over its complement.
    iso = np.array([[1.,0.],[0.,math.sqrt(1-p)],[0.,math.sqrt(p)],[0.,0.]])
    def output(input_state):
        m = (iso@input_state).reshape(2,2)
        return m@m.T
    def success(phi,psi):
        diff = output(phi)-output(psi)
        return .5+np.abs(np.linalg.eigvalsh(diff)).sum()/4
    occ = success([1,0],[0,1])
    phase = success(np.array([1.,1.])/math.sqrt(2),np.array([1.,-1.])/math.sqrt(2))
    assert abs(occ-(1+p)/2)<1e-14
    assert abs(phase-(1+math.sqrt(p))/2)<1e-14
    return occ, phase


def copies(p):
    # Independent occupation trials with equal priors and an ideal
    # detector. Declare a signal on the first positive count.
    ln = math.log1p(-p)
    m = math.ceil(math.log(2*(1-TARGET))/ln)
    assert 1-.5*math.exp(m*ln)>=TARGET>1-.5*math.exp((m-1)*ln)
    return m


def run():
    right,left = np.array([C]),np.array([-S])
    tr,tl = right.copy(),left.copy()
    weights = (math.exp(KAPPA-BETA),math.exp(-KAPPA-BETA))
    data = []
    for n in range(1,COUNTS[-1]+1):
        right,left = step(right,left)
        # Exactly reweight the amplitudes by exp(kappa*x-n*beta).
        # This keeps the outer tail measurable past floating underflow.
        tr,tl = step(tr,tl,weights)
        if n not in COUNTS:
            continue
        x = 2*np.arange(n+1)-n
        prob = right**2+left**2
        assert abs(prob.sum()-1)<1e-11
        err = reverse(right,left)
        assert err<1e-11
        log_edge = 2*(n-1)*math.log(C)
        if log_edge > -660.:
            assert abs(math.log(prob[-1])-log_edge)<1e-10
        # The ray x=FAST*n lies outside the velocity support. n is
        # always a multiple of ten, so all tested cuts have even parity.
        far = x>=4*n//5
        tilted = tr**2+tl**2
        fast_ln = math.log(tilted[far]@np.exp(-2*KAPPA*(x[far]-4*n//5)))-RATE*n
        # Complex Fourier shift and triangular matrix-power bound.
        upper_ln = 2*math.log1p(n*math.exp(KAPPA-BETA))-n*RATE
        assert fast_ln<=upper_ln+1e-10
        if fast_ln > -660.:
            assert abs(fast_ln-math.log(prob[far].sum()))<1e-10
        # A bounded end receiver captures one site. The extensive end
        # receiver covers x >= 2*n/5. Neither measures along the way.
        front = float(prob[4*n//5])   # x=3*n/5
        wide = float(prob[x>=2*n//5].sum())
        occ,phase = channel(front)
        channel(wide)
        m = copies(front)
        data.append([n,err,log_edge/math.log(10),fast_ln/math.log(10),
                     min(0.,upper_ln/math.log(10)), -fast_ln/n,RATE,
                     front,front*n**(2/3),AIRY,occ,phase,m,prob.max(),
                     wide,WIDE_LIMIT,copies(wide)])
        print("N %5d  front %.9g  N^(2/3)*p %.7f  copies %4d  wide %.7f  log10(fast) %.5f"%
              (n,front,front*n**(2/3),m,wide,fast_ln/math.log(10)))
    final = data[-1]
    assert abs(final[5]-RATE)<.002
    assert abs(final[8]-AIRY)<.04
    assert abs(final[14]-WIDE_LIMIT)<.002
    with open("walk.csv","w",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ticks","inverse_error","log10_edge","log10_outer_tail",
                         "log10_outer_upper","outer_exponent","exponent_bound",
                         "single_site_p","scaled_site_p","airy_limit","occupation_success",
                         "coherent_success","site_trials_90","best_site_p","wide_p",
                         "wide_limit","wide_trials_90"])
        writer.writerows(data)
    print("PASS  11 walk lengths, exact inverse checks and 22 receiver-channel tests.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
