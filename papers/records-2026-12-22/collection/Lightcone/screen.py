"""Uniform-emission screen in the pure marker solution. Offline calculation."""
from pathlib import Path
import os
# Limit threading for the many small vector operations in the ODE.
if __name__ == '__main__':
    os.environ['OPENBLAS_NUM_THREADS'] = '1'
    os.environ['MKL_NUM_THREADS'] = '1'
from math import sqrt
import numpy as np
from scipy.special import eval_gegenbauer, roots_legendre, hyp2f1
from scipy.integrate import solve_ivp

A, C, W = .00080594, .00034124, 1e-7
YI, YS, TBAR = 10600, 1060, 2.72548e6
N = np.arange(2, 4001)
J = np.arange(2, 11)
ELL = N*(N+2)


def chi(t):
    def time(x):
        return 2*sqrt(W/C)*x*hyp2f1(1/6, .5, 7/6, -(A/C)*x**6)
    return time(1.)-time(t)


def gegen(k, lam, x):
    """Consecutive degrees. Gegenbauer polynomials of negative degree give zero."""
    vals = np.zeros((int(k.max())+3, x.size))
    vals[2, :] = 1
    for m in range(1, len(vals)-2):
        vals[m+2] = (2*(m+lam-1)*x*vals[m+1]-(m+2*lam-2)*vals[m])/m
    test = np.arange(0, len(vals)-2, 197)
    ref = eval_gegenbauer(test[:, None], float(lam), x)
    assert np.max(abs(ref-vals[test+2])/np.max(abs(ref), axis=1)[:, None]) < 1e-8
    return vals[k.ravel()+2]


def radial(n, j, x, alternate=False):
    """F'' + n(n+2) F/3, spatial derivatives along a unit great circle."""
    s, c = np.sin(x), np.cos(x)
    ell = n*(n+2)
    scale = np.ones_like(n, dtype=float)
    for h in range(1, j+1):
        scale *= 2*h/np.sqrt((n+1-h)*(n+1+h))
    k = n-j
    b = gegen(k, j+1., c)
    db = 2*(j+1)*gegen(k-1, j+2., c)
    if alternate:
        # Replace the second derivative using the radial eigenvalue equation.
        return scale*s**(j-2)*((j*(j+1)-2*j*c*c-2*ell*s*s/3)*b + 2*c*s*s*db)
    d2b = 4*(j+1)*(j+2)*gegen(k-2, j+3., c)
    return scale*s**(j-2)*((j*(j-1)*c*c+(ell/3-j)*s*s)*b
                           - (2*j+1)*c*s*s*db + s**4*d2b)


def transfer(ys=YS, order=168, rtol=3e-12, alternate=False):
    """Rows correspond to j=2 to 10. Columns correspond to n=N."""
    ts = 1/sqrt(ys)
    nodes, weights = roots_legendre(order)
    tsamp = ts+(1-ts)*(nodes+1)/2
    x = chi(tsamp)
    freq = 2*np.sqrt(W*ELL)

    def rhs(t, state):
        r, u = state.reshape(2, -1)
        k = freq/sqrt(C+A*t**6)
        return np.concatenate((k*u, -4*u/t-k*r))

    start = np.r_[np.ones(len(N)), np.zeros(len(N))]
    sol = solve_ivp(rhs, (1/sqrt(YI), 1.), start, t_eval=tsamp, method='DOP853',
                    atol=rtol*.001, rtol=rtol)
    assert sol.success
    r, u = np.split(sol.y, 2)
    dr = freq[:, None]*u/np.sqrt(C+A*tsamp**6)
    result = np.zeros((len(J), len(N)))
    for row, j in enumerate(J):
        ok = N>=j
        kernel = radial(N[ok, None], j, x, alternate)
        result[row, ok] = 3/ELL[ok]*((dr[ok]*kernel) @ weights)*(1-ts)/2
    return result


def checks():
    # Direct angular addition at degree two gives K_22=sqrt(8/5)*(2-4 sin^2(x)/3).
    x = np.linspace(.00001, 3.14, 97)
    # Include 3 and 4 so the derivative recurrence has a nonnegative degree.
    assert np.max(abs(radial(np.array([[2], [3], [4]]), 2, x)[0] -
                      sqrt(8/5)*(2-4*np.sin(x)**2/3))) < 2e-13
    # Integral of nonnegative squared projections is bounded by the
    # directional trace-free Hessian variance, with or without j=0,1.
    var = np.zeros((len(N), len(x)))
    for j in J:
        sel = N>=j
        var[sel] += (2*j+1)*(radial(N[sel,None], j, x)/(N[sel,None]+1))**2
    assert np.max(var/(4.*ELL[:,None]*(ELL[:,None]-3)/45)) < 1+1e-7


def caps():
    j = J[:,None].astype(float)
    f = 6*TBAR*np.sqrt(2*j*(j+1)/(45*(2*j+1)))
    # Small unknown change from the dust expansion proxy to the true background.
    beta = 1.6e-5
    assert 1/sqrt(1-3e-5)-1 < beta and 2*sqrt(W/C)<.035
    de = f*.035*beta*(1+.035*np.sqrt(ELL))/np.sqrt(ELL-3)
    # Tail estimate. Left sums for integral from zero to one in 1/y.
    assert np.mean(1/(1+(A/C)*(np.arange(8)/8)**3)) < .8
    tail = f[:,0]**2*.8*W/(4*C*(1-3e-5)*((N[-1]+1)*(N[-1]+3)-3))
    return de, tail


def main():
    checks()
    data = np.loadtxt(Path(__file__).with_name('screen_planck.txt'))
    assert np.array_equal(data[:,0], J)
    obs = data[:,1]
    raw = transfer()
    alt = transfer(order=230, rtol=5.e-13, alternate=True)
    assert np.max(abs(raw-alt)) < 2e-8
    # Signed microkelvin response per unit initial marker log-volume rms.
    j = J[:,None].astype(float)
    factor = -TBAR*np.sqrt(2*j*(j+1))/((N+1)*(ELL-3))
    q = raw*factor
    q[raw == 0] = 0
    assert np.max(abs(q-alt*factor)) < 1.e-5
    de, tail = caps()
    sq = q**2
    nominal = sq.max(axis=1)
    cap = ((abs(q)+de)**2).max(axis=1)
    assert np.all(tail < nominal)
    print('Pure standing markers. Uniform geodesic screen at y=1060. Temperature in microkelvin.')
    print(f'Radial distance {chi(1/sqrt(YS)):.9f} radians in the unit 3-sphere.')
    print('n=2..4000, two integration and derivative checks, max transfer difference < 2e-8.')
    print('n       q_2         q_3         q_4         q_5         q_10')
    for n in [2, 3, 10, 30, 50, 88, 147, 148, 256, 368]:
        print('%3d '%n+' '.join(f'{v:11.5f}' for v in q[[0,1,2,3,-1],n-2]))
    print('Max D3/D2 for arbitrary mixtures on 2..n (smooth proxy)')
    for n in [10,30,50,100]:
        print(f'{n:3d}  {max(sq[1,:n-1]/sq[0,:n-1]):.7f}')
    print('Independent single-row targets. Response is D_j per initial log-volume variance.')
    print(' j    target     max n     max proxy    tail cap    padded max    rms needed   rms at lower input')
    for i, degree in enumerate(J):
        print('%2d  %9.3f  %6d  %12.3f  %10.3f  %12.3f   %10.5f    %10.5f' %
              (degree, obs[i], N[np.argmax(sq[i])], nominal[i], tail[i], cap[i],
               sqrt(obs[i]/cap[i]),sqrt((obs[i]-data[i,2])/cap[i])))
    print(f'If log-volume rms=0.1, D10 < {np.ceil(10*cap[-1])/1000:.3f} (numerical, background padded).')

    # An attainable primal and a matching dual for the first two rows.
    for targets in (obs[:2],obs[:2]+np.array([data[0,3],-data[1,2]])):
        idx = np.argmax(sq[1]/sq[0] > targets[1]/targets[0])
        assert idx>0
        pair = np.array([idx-1,idx])
        mat = sq[:2,pair]
        weights = np.linalg.solve(mat,targets)
        dual = np.linalg.solve(mat.T,np.ones(2))
        assert (weights>0).all() and abs(weights.sum()-dual@targets)<1e-10
        assert max(dual@sq[:2]) < 1+1.e-10
        assert np.maximum(dual,0)@tail[:2] < 1
        worst = np.where(dual[:,None]<0, np.maximum(abs(q[:2])-de[:2],0),
                         abs(q[:2])+de[:2])**2
        excess = max(dual@worst)
        print('Targets %.3f %.3f, mixture n=%d,%d variances %.8f %.8f' %
              (*targets,*N[pair],*weights))
        print('Dual %.11g %.11g, smooth minimum rms %.6f, padded lower estimate %.6f' %
              (*dual,sqrt(weights.sum()),sqrt((dual@targets)/excess)))
        print('D4 D5 D10 at the smooth minimum: '+
              ' '.join(f'{d:.3f}' for d in sq[[2,3,-1]][:,pair]@weights))


if __name__ == '__main__':
    main()
