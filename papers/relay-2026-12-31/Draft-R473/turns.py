"""Two-window tests. Count every zero-winding word by four disjoint runs."""
from math import comb, sin, pi
from itertools import combinations
import numpy as np


def score(m, s):
    return sin(pi*s/m)**2


def classes(m):
    # A word splits as [one][m-1][one][m-1]. Only negative-step counts
    # affect the test. A direct count of all balanced words checks coverage.
    covered = cells = 0
    best = 2
    multiplicity = 0
    for a in (0,1):
        for b in range(m):
            for c in (0,1):
                rem = m-a-b-c
                if rem<0 or rem>=m:
                    continue
                mask = (0<a+b<m, 0<b+c<m)
                assert any(mask)
                p = (score(m, a+b)+score(m, b+c))/2
                n = comb(m-1,b)*comb(m-1,rem)
                covered += n
                cells += 1
                if p < best-1.e-13:
                    best, multiplicity = p, n
                elif abs(p-best)<1.e-13:
                    multiplicity += n
    assert covered == comb(2*m,m)
    assert abs(best-score(m,1)/2)<1.e-13
    return covered, cells, best, multiplicity


def paths(row, m):
    # Independently calculate the bright probability with a common unknown phase.
    clock = np.exp(.37j + 1j*pi/m*np.cumsum([0]+row))
    return sum(abs(clock[j]+clock[j+m])**2 for j in (0,1))/8


def insertion(n):
    # Append a stationary site to a cyclic pair, duplicate the zeroth phase,
    # rotate the two output rows, and finally redistribute the spacings.
    z = np.exp(2j*pi*np.arange(n)/n)
    old = np.roll(np.eye(n),1,axis=0)
    x = np.eye(n+1,dtype=complex)
    x[:n,:n] = old
    diag = np.diag(np.append(z, 1))
    v = np.zeros(n+1)
    v[0],v[-1] = 1/np.sqrt(2), -1/np.sqrt(2)
    proj = np.outer(v,v)
    cap = 2*sin(pi/n)
    comm = lambda a,b: np.linalg.norm(a@b-b@a,ord=2)
    for s in np.linspace(0,1,11):
        rot = np.eye(n+1)+(np.exp(1j*pi*s)-1)*proj
        assert comm(rot,diag)<1e-12
        assert abs(comm(rot@x,diag)-cap)<1e-12
    assert np.max(abs(rot@x-np.roll(np.eye(n+1),1,axis=0)))<1e-12
    for s in np.linspace(0,1,11):
        u = np.diag(np.exp(2j*pi*((1-s)/n+s/(n+1))*np.arange(n+1)))
        assert comm(rot@x,u)<cap+1e-12


def examples():
    # 128^2 z sites, 128 edge increments starting at z=40.
    # Full spatial dimension is never allocated.
    d,w,L = 40,128,128
    n = L*L
    up = np.zeros(n)
    up[d:d+w] = 2*pi/w
    back = up.copy()
    back[d+w//2:d+w] *= -1
    assert np.array_equal(np.cos(up),np.cos(back))
    for inc,k in ((up,1),(back,0)):
        assert abs(inc.sum()-2*pi*k)<1e-12
        vals = np.exp(1j*np.cumsum(np.roll(inc,1)))
        assert np.max(abs(np.roll(vals,-1)-vals*np.exp(1j*inc)))<1e-12
        for s in np.linspace(0,1,41):
            a = (1-s)*inc+s*2*pi*k/n
            assert abs(a.sum()-2*pi*k)<1e-12
            assert np.max(np.abs(a))<=2*pi/w+1e-12
    print("winding vs return. Angular increments equal in magnitude on",n,"edges")
    print("lower bound on gap squared %.9f"%(1-10*(sin(pi/L)+sin(pi/w))))
    for q in (105,106,108,111,112,115,116):
        t = max(q-d-w//2,0)
        m = t*t//4
        known,blind = [sin(min(pi/2,j*2*pi*m/w)) for j in (2,1)]
        print("two fixed alternatives  q=%3d   calibrated %.8f   unknown %.8f"%(q,known,blind))


if __name__=="__main__":
    n = 0
    for m in range(2,10):
        floor = classes(m)[2]
        assert max(paths([s]*(2*m),m) for s in (1,-1)) < 1.e-13
        for subset in combinations(range(2*m),m):
            row = [1]*(2*m)
            for j in subset:
                row[j] = -1
            assert paths(row,m)>floor-1e-12
            n += 1
    print("individually tested balanced words",n)
    for m in range(2,257):
        r = classes(m)
        if m==64:
            print("w=128 balanced words",r[0],"classes",r[1])
            print("worst bright probability %.12f, attained on %d words"%(r[2],r[3]))
            print("guaranteed one-shot accuracy %.12f"%(1/(2-r[2])))
    print("complete class counts for half widths 2 through 256")
    for n in (4,5,16,64,65,128):
        insertion(n)
    print("site insertion paths checked on six sizes")
    examples()
