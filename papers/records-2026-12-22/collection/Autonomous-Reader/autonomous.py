"""Independent replay for Quantum.md. Run python -B autonomous.py. NumPy and SciPy."""
from math import pi, sqrt, hypot
import numpy as np
from scipy.fft import fft, ifft, fftfreq
from scipy.integrate import quad

if not __debug__:
    raise RuntimeError("Run without -O, the checks use assertions.")

T, peak = 14., pi/8
zones = [(1., 4.), (5., 8.)]
A, D = 1/3-5/(2*pi**2), pi**2/3
L1 = peak*hypot(1, pi/4)
L2 = peak*hypot(1+pi**2/8, pi/2)


def bounds(M, n):
    a2 = min(1., 52/M)
    speed2 = D/(a2*M**2)
    K0 = M/2+D/(2*M*a2)
    I = A*a2*T + speed2*T**3/3
    sigma = sqrt(A*a2+speed2*T*T)
    d, h = L1*sqrt(T*I), L2*I/2
    tv = min(1., n*h+(n*d)**2)
    on = min(1., (sigma+n*d)**2)
    miss = n*min(1., (n*d)**2)
    return dict(K0=K0, tv=tv, mean=4*sqrt(n)*tv, raw=(8*n+4)*tv,
                miss=miss, on=on, loss=miss+n*peak*on, d=d, h=h)


def ceiling(k):
    if k >= 1:
        return 1.
    return (k+2*peak**2+2*peak*sqrt(k*(1-k)+peak**2))/(1+4*peak**2)


def lower(M):
    a2 = min(1.,52/M)
    spread2 = D/a2+pi**4/(18*M*M*a2*a2)
    cost = sqrt(spread2+.25)+sqrt(spread2+.25+peak**2/2)
    return 1/(2*sqrt(2)*cost**2)


def reference(t):
    # Reference one-particle propagator and the two conjugated position derivatives.
    R = np.eye(3)
    B = np.zeros((3,3),complex)
    C = B.copy()
    for j,(z,l) in enumerate(zones,1):
        x = min(1.,max(0.,(t-z)/l))
        angle = peak*l*(x/2-np.sin(2*pi*x)/(4*pi))
        v,u = R[0].copy(),R[j].copy()
        R[0] = np.cos(angle)*v-np.sin(angle)*u
        R[j] = np.sin(angle)*v+np.cos(angle)*u
        if z<t<z+l:
            f = peak*np.sin(pi*x)**2
            g = peak*pi/l*np.sin(2*pi*x)
            h = 2*peak*(pi/l)**2*np.cos(2*pi*x)
            B[j,0] = f+1j*g
            C[j,0] = 2*g+1j*(h-f)
    return R,R.T@(B+B.conj().T)@R,R.T@(C+C.conj().T)@R


def leading(n,with_commutator=True):
    # Coefficient of the projected propagator at order 1/M.
    y,w = np.polynomial.legendre.leggauss(n)
    def interval(z,l):
        return zip(z+(1+y)*l/2,w*l/2)
    F = np.zeros((3,3),complex)
    for z,l in zones:
        for t,u in interval(z,l):
            _,B,C = reference(t)
            F += (-.5j*u)*(52*A+t*t*D/52)*C
            for p,d in zones:
                if p<t:
                    for s,v in interval(p,min(d,t-p)):
                        corr = 52*A+s*t*D/52
                        if with_commutator:
                            corr += .5j*(s-t)
                        F -= u*v*corr*(B@reference(s)[1])
    return -(reference(T)[0]@F)[1:,0]


def check():
    y = np.linspace(0., 1., 501)
    for (_, width), angle in zip(zones, (pi/4, pi/2)):
        u = pi*y
        f = peak*np.sin(u)**2
        df = peak*pi/width*np.sin(2*u)
        ddf = 2*peak*(pi/width)**2*np.cos(2*u)
        assert np.max(abs(df-1j*f)) <= L1
        assert np.max(abs(ddf-2j*df-f)) <= L2
        assert abs((f[1:]+f[:-1]).sum()*width/(2*(len(y)-1))-angle) < 1.e-13
    mass = lambda x: (4/3)*np.cos(pi*x/2)**4
    assert abs(quad(mass,-1,1)[0]-1) < 1.e-13
    assert abs(quad(lambda x: x*x*mass(x),-1,1)[0]-A) < 1.e-13
    assert abs(quad(lambda x: pi*pi/3*np.sin(pi*x)**2,-1,1)[0]-D) < 1.e-13
    assert abs(quad(lambda x: pi**4/3*np.cos(pi*x)**2,-1,1)[0]-pi**4/3) < 1.e-13
    for k in y:
        z = ceiling(k)
        assert abs(z-k-2*peak*sqrt(max(0.,z*(1-z)))) < 2.e-10
    print("Compact packet A %.10f, D %.10f, gate derivative caps %.9f %.9f" %
          (A,D,L1,L2))
    unit = bounds(100., 2)
    print("For M >= 52, d sqrt(M) %.9f, h M %.9f"%(unit['d']*10,unit['h']*100))
    print("Certified bounds, signal levels 0 to 2")
    print("    M            K0         TV        bias       raw 2nd     lost count   Z<=13     work error")
    for M in (10000, 100000, 1000000, 10000000):
        r = bounds(M,2)
        print("%8d %14.6f "%(M,r['K0'])+" ".join("%11.5g"%r[k] for k in
              ('tv','mean','raw','miss','on','loss')))
    print("Probe fraction ceiling at K0/<N> = 0, 0.01, 0.1, 0.5, 1")
    print(" ".join("%.8f"%ceiling(k) for k in (0,.01,.1,.5,1)))
    cutoff = .5-peak
    print("Real coherent input threshold <N>/K0 %.8f"% (1/cutoff))
    assert abs(ceiling(cutoff)-.5)<1.e-14
    print("Large M limit of M times the two-calibration lower bound %.9f"%(52/(8*sqrt(2)*D)))
    for n in (8,16,32):
        result = leading(n)
        print("Leading deficit coefficients, order %d   %.10f %.10f"%(n,*result.real))
        if n==32:
            np.testing.assert_allclose(result,previous,rtol=1.e-8,atol=1.e-8)
        previous = result
    print("M times second mean on the first calibration state %.9f, commutator omitted %.9f"%
          (-result[1].imag,-leading(24,False)[1].imag))
    return result


# Rows are occupations of the signal and two probes. All sectors through two
# excitations are invariant. No projected commutator approximates an oscillator.
states = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(1,1,0),
          (1,0,1),(0,2,0),(0,1,1),(0,0,2)]
occ = np.array(states)
amps = np.exp(1j*pi*np.arange(3)/4)/sqrt(3)


def annihilate(psi, j):
    out = np.zeros_like(psi)
    for i, a in enumerate(occ):
        if a[j]:
            b = a.copy()
            b[j] -= 1
            out[states.index(tuple(b))] = sqrt(a[j])*psi[i]
    return out


def inner(x,y):
    return np.sum(x.conj()*y)


def gate(psi, j, c, v):
    # Two-mode rotation [[c, -v*], [v,c]] and its symmetric square.
    q = np.conj(v)
    one, mid, end = ((2,5,7),(3,6,9))[j]
    for i,l in ((1,one), (6-j,8)):
        x,y = psi[i],psi[l]
        psi[i],psi[l] = c*x-q*y, v*x+c*y
    x,y,z = psi[4],psi[mid],psi[end]
    psi[4],psi[mid],psi[end] = (
        c*c*x-sqrt(2)*c*q*y+q*q*z,
        sqrt(2)*c*v*x+(c*c-q*v)*y-sqrt(2)*c*q*z,
        v*v*x+sqrt(2)*c*v*y+c*c*z)


def report(psi):
    a,b,c = [annihilate(psi,j) for j in range(3)]
    nb,nc = inner(b,b).real,inner(c,c).real
    # Keep the vacuum term even at the highest populated level.
    rawx = 1+2*nb+2*inner(psi,annihilate(b,1)).real
    rawy = 1+2*nc-2*inner(psi,annihilate(c,2)).real
    xy = 2*(inner(psi,annihilate(b,2))+inner(b,c)).imag
    return np.array([2*inner(psi,b).real,2*inner(psi,c).imag,rawx,rawy,xy,nb+nc]), (a,b,c)


ideal = np.array([(1+sqrt(2))/3]*2+[2.,2.,sqrt(2)/3,1.])


def verify_rotation():
    v = np.zeros((10,1),complex)
    v[[0,1,4],0] = amps
    gate(v,0,1/sqrt(2),1/sqrt(2)+0j)
    gate(v,1,0.,1.+0j)
    np.testing.assert_allclose(report(v)[0],ideal,atol=2e-15)


def run(M, steps, halfbox, points):
    # Galilean frame xi = sqrt(M) (Z-t), rotate out the free oscillators.
    # Clock momenta here are offsets in units sqrt(M).
    dx = 2*halfbox/points
    dt = T/steps
    xi = (np.arange(points)-points//2)*dx
    y = xi/sqrt(M)
    p = 2*pi*fftfreq(points,dx)
    width = min(sqrt(M),sqrt(52))
    packet = np.where(abs(xi)<width,np.cos(pi*xi/(2*width))**2,0.)
    packet /= np.linalg.norm(packet)
    v = np.zeros((10,points),complex)
    v[[0,1,4]] = amps[:,None]*packet
    free_half = np.exp(-.25j*dt*p*p)
    free = free_half**2
    phase = np.exp(-1j*y)

    def kinetic(u):
        # Remove the common carrier energy M/2 before summing.
        pop = np.sum(abs(fft(u))**2,axis=0)/points
        return pop@(sqrt(M)*p+p*p/2)

    initial = kinetic(v)
    v = ifft(fft(v)*free_half)
    for i in range(steps):
        pos = (i+.5)*dt+y
        for j,(z0,length) in enumerate(zones):
            sl = slice(*np.searchsorted(pos,[z0,z0+length]))
            theta = dt*peak*np.sin(pi*(pos[sl]-z0)/length)**2
            gate(v[:,sl],j,np.cos(theta),np.sin(theta)*phase[sl])
        v = ifft(fft(v)*(free_half if i==steps-1 else free))
    assert abs(inner(v,v)-1)<2e-11
    out, (a,b,c) = report(v)
    # Sectors evolve independently. Recover the one-quantum matrix elements.
    response = (v[[2,3]]@v[0].conj())/(amps[1]*amps[0].conj())
    deficits = 1/sqrt(2)-response.real
    assert max(deficits) >= lower(M)-2e-7
    assert max(abs(deficits)) <= bounds(M,1)['mean']
    pos = T+y
    w = 0.
    for (z0,length),u in zip(zones,(b,c)):
        f = peak*np.sin(pi*np.clip((pos-z0)/length,0.,1.))**2
        w += 2*inner(u,1j*phase*f*a).real
    drop = initial-kinetic(v)
    balance = drop-out[-1]-w
    late = np.sum(abs(v[:,pos<=13])**2)
    edge = np.sum(abs(v[:,abs(xi)>.85*halfbox])**2)
    r = bounds(M,2)
    assert late <= r['on']+1.e-8
    assert np.max(abs(out[:2]-ideal[:2])) <= r['mean']
    assert np.max(abs(out[2:5]-ideal[2:5])) <= r['raw']
    assert abs(out[5]-1) <= r['miss']
    assert abs(drop-1) <= r['loss']
    print("%6d %4d %4d "%(M,steps,points)+" ".join("% .8f"%i for i in out)+
          " % .8f % .3e % .3e % .2e % .2e"%(drop,w,balance,late,edge))
    return np.r_[out, drop, w, balance, late, response[1].imag, deficits]


if __name__=="__main__":
    coefficients = check()
    verify_rotation()
    print("Numerical test, incoming amplitudes proportional to (1, exp(i*pi/4), i)")
    print("Ideal x, y, xx, yy, xy, count", " ".join("%.9f"%a for a in ideal))
    print("     M steps grid    x           y          xx          yy          xy          count       K drop        W(T)       balance    Z<=13     edge")
    for M in (2,64,1024,16384):
        coarse = run(M,560,128,1024)
        fine = run(M,1120,192,2048)
        change = np.max(abs(coarse[:8]-fine[:8]))
        print("maximum change, moments and energies %.3g"%change)
        print("calibration deficits %.9f %.9f   floor on maximum %.9f   M times worst %.6f"%
              (*fine[-2:],lower(M),M*max(fine[-2:])))
        print("M times second mean on first calibration state %.9f"%(M*fine[-3]))
        assert change<.002 and abs(fine[8])<.002
    assert np.max(abs(M*fine[-2:]-coefficients.real))<.002
    assert abs(M*fine[-3]+coefficients[1].imag)<.002
    print("Checks passed.")
