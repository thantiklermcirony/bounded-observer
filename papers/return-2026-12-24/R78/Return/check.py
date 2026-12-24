"""Deterministic tests of a three-site, one-excitation readout. No data files."""
from fractions import Fraction as F
from math import atan2, cos, exp, log, pi, sin, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def exact():
    # Here the accepted effect has diagonal 1/2 and lower off-diagonal (u+iv)/2.
    # The two launch coherences are real 1/3 and imaginary i/4.
    n = 0
    for k in range(1, 10):
        t = F(k, 5)
        c, d = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        assert c*c + d*d == 1
        for r in range(1, 8):
            w = F(r, 8)
            for u, v in [(F(3,5),F(1,5)),(F(0),F(1,2)),(F(-2,7),F(-3,7))]:
                rate, pair = {}, {}
                for j in (1, 0, -1):
                    f, g = (1 if j==1 else w), (1 if j==-1 else w)
                    h = F(3+j, 5)
                    a, b = h*f*f/2, h*g*g/2
                    rate[j] = a/b
                    geom = h*f*g/2
                    assert a*b == geom**2
                    x, y = (c if j else F(1)), j*d
                    mixed = (a+b)/2
                    obs = (mixed+h*f*g*(u*x+v*y)/3, mixed+h*f*g*(-v*x+u*y)/4)
                    pair[j] = tuple((o-mixed)/(2*geom) for o in obs)
                assert rate[1]/rate[-1] == 1/w**4 and rate[1]*rate[-1]==rate[0]**2
                for i in range(2):
                    assert pair[1][i]+pair[-1][i] == 2*c*pair[0][i]
                assert pair[0][0]*pair[1][1]-pair[0][1]*pair[1][0] == (u*u+v*v)*d/12
                n += 1
    print("Exact rational records, including a blind first launch:", n)


def physical(s, gain, effect, launches, efficiencies, local=0):
    # In the single excitation sector, basis = left, right, parked site.
    table = {}
    for j, i in [(1,0),(-1,1),(0,2)]:
        occ = np.eye(3)[i]
        z = 2*occ-1
        f = np.diag(np.exp((1-1j*gain)*s*z/2-s/2))
        g = np.diag((1-occ)*sqrt(1-exp(-2*s)))
        unitary = np.block([[f,-g],[g,f.conj().T]])
        assert np.allclose(unitary.conj().T@unitary, np.eye(6), rtol=0, atol=2e-15)
        # Local extra rotation follows the address only after successful filtering.
        k = np.diag(np.exp(1j*local*s*z/2)) @ unitary[:3,:3]
        k = k[:2,:2]
        e = efficiencies[j]*k.conj().T@effect@k
        a, b = e.diagonal().real
        def read(state):
            value = np.trace(e@state)
            assert abs(value.imag)<1e-14 and -1e-14<=value.real<=1+1e-14
            return value.real
        table[j] = np.array([a,b]+[val for state in launches for val in
                                 [read(state), read(np.diag(state.diagonal()))]])
    return table


def infer(table):
    odds, records = {}, {}
    for j, row in table.items():
        a,b,t1,d1,t2,d2 = row
        odds[j] = a/b
        records[j] = np.array([t1-d1,t2-d2])/(2*sqrt(a*b))
    assert abs(log(odds[1]*odds[-1]/odds[0]**2)) < 2e-13
    s = log(odds[1]/odds[-1])/4
    v = records[0]
    co = ((records[1]+records[-1])@v)/(2*(v@v))
    assert np.max(np.abs(records[1]+records[-1]-2*co*v)) < 1e-13
    area = v[0]*records[1][1]-v[1]*records[1][0]
    phase = atan2(np.sign(area)*sqrt(max(0,1-co**2)),co)
    return s,phase/s,co,area


def reconstruct(table):
    # Generic case. Test compatibility without knowing the launch or detector.
    s,gain,_,_ = infer(table)
    assert s>0 and abs(sin(s*gain))>1e-8
    d, eff, diag = {}, {}, {}
    for j,row in table.items():
        a,b = row[:2]
        diag[j] = np.array([a if j==1 else a*exp(2*s), b if j==-1 else b*exp(2*s)])
        d[j]=(row[2::2]-row[3::2])/(2*sqrt(a*b))
    i = max(diag, key=lambda k:sum(diag[k]))
    a,b = diag[i]
    assert 0<a<1 and 0<b<1
    for j in table:
        eff[j] = sum(diag[j])/(a+b)
        assert max(abs(diag[j]-eff[j]*diag[i]))<1e-12
    bound = min(1,sqrt((1-a)*(1-b)/(a*b)))
    off = bound*sqrt(a*b)
    effect = np.array([[a,off],[off,b]])
    j = max(table,key=lambda k:abs(table[k][0]-table[k][1]))
    l,r = table[j][:2]
    p = (table[j][3::2]-r)/(l-r)
    z = (d[0]+1j*(d[1]-d[-1])/(2*sin(s*gain)))/bound
    if any(abs(z)**2 > p*(1-p)+1e-10):
        return False
    assert (z[0].conjugate()*z[1]).imag>0
    witness = physical(s,gain,effect,[state(x,t) for x,t in zip(p,z)],eff)
    return all(max(abs(witness[j]-table[j]))<1e-10 for j in table)


def state(p, z):
    return np.array([[p,z],[np.conj(z),1-p]])


def random_tests():
    rng = np.random.default_rng(781)
    for _ in range(512):
        s = rng.uniform(0.1,1.6)
        gain = rng.choice([-1,1])*rng.uniform(0.03,pi-0.03)/s
        a,b = rng.uniform(0.2,0.65,size=2)
        z = rng.uniform(0.05,0.8)*sqrt(min(a*b,(1-a)*(1-b)))*np.exp(1j*rng.uniform(-pi,pi))
        effect = np.array([[a,np.conj(z)],[z,b]])
        assert all(0<t<1 for t in np.linalg.eigvalsh(effect))
        p,q = rng.uniform(0.22,0.78,size=2)
        beta = rng.uniform(-pi,pi)
        phases = beta, beta+rng.uniform(0.25,pi-0.25)
        launches = [state(x,rng.uniform(0.3,0.94)*sqrt(x*(1-x))*np.exp(1j*t))
                    for x,t in zip((p,q),phases)]
        eff = dict(zip((0,1,-1),rng.uniform(0.15,1,size=3)))
        table = physical(s,gain,effect,launches,eff)
        measured,fit,_,_ = infer(table)
        assert abs(s-measured)<1e-13 and abs(gain-fit)<1e-9
        assert reconstruct(table)
        shift = rng.uniform(-3,3)
        rival = physical(s,gain+shift,effect,launches,eff,shift)
        mirror = physical(s,-gain,effect.conj(),[r.conj() for r in launches],eff)
        for result in (rival,mirror):
            for j in (0,1,-1):
                assert max(abs(table[j]-result[j])) < 1e-14
    print("Finite flag dilations, unknown detectors and mixed launch pairs: 512 settings")
    print("Local rotations and reversed handedness reproduced all 512 records each.")
    print("Alternative physical witnesses reconstructed for all 512 generic records.")


def example():
    s = log(2)
    launches = [state(0.5,0.5),state(0.5,0.5j)]
    eff = {j:1 for j in (-1,0,1)}
    print("log(2) setting.  gain    common drift    local drift    inferred     cosine       area")
    for g,h,t in [(1,0,0),(2,1,0),(2,0,1),(-1,1,0),(0,0,0)]:
        rot = np.diag(np.exp(1j*h*s*np.array([1,-1])/2))
        e = rot.conj().T@state(0.5,0.5)@rot
        measured,fit,co,ar = infer(physical(s,g,e,launches,eff,t))
        assert abs(measured-s)<1e-14 and abs(fit-(g-t))<1e-7
        print(f"{g:21d}{h:16d}{t:15d}{fit:13.7f}{co:13.7f}{ar:13.7f}")
    assert abs(cos(s)-cos(2*s))>0.58
    # Every normalized contrast has absolute error at most 0.01.
    assert 2*0.01/(0.5*cos(s)-0.01) < 0.054
    assert 2*0.01/(0.5-0.01)<0.041
    print("Cosine split exceeds 0.58. Conditional error radii below 0.041 and 0.054.")
    # Preserve every recurrence and every individual frequency in [0,1],
    # but demand a detector beyond the physical upper bound.
    bad = physical(s,1,state(0.5,0.5),launches,eff)
    for row in bad.values():
        row[:]*=1.3
        assert 0<=min(row)<=max(row)<=1
    assert abs(infer(bad)[1]-1)<1e-12
    assert not reconstruct(bad)
    print("Rejected an impossible record passing scale, phase and frequency tests.")


if __name__ == "__main__":
    exact()
    random_tests()
    example()
