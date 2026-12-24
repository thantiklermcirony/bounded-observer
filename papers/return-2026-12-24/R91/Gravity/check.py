"""R91. Clock contrasts, source maps and conservation. Standard Python 3.10+."""
from cmath import exp
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import cos, gcd, lcm, pi, prod, sin, sqrt


def close(a,b):
    assert abs(a-b)<2e-12,(a,b)


def contrast(delta,settings,weights):
    """Return contrast and two-state error before any postselection."""
    assert abs(sum(weights)-1)<1e-12 and min(weights)>0
    angles = [sum(x*y for x,y in zip(delta,r)) for r in settings]
    C = sum(p*exp(1j*a) for p,a in zip(weights,angles))
    loss = 4*sum(weights[r]*weights[s]*sin((angles[r]-angles[s])/2)**2
                 for r in range(len(weights)) for s in range(r))
    close(loss,1-abs(C)**2)
    # The two output density matrices have opposite off-diagonal entries.
    # An equatorial projection at the argument of C attains both errors.
    phase = C.conjugate()/abs(C) if abs(C)>1e-12 else 1.
    err = (1-abs(C))/2
    for sign in (-1,1):
        yes = sum(p*abs(1+sign*phase*exp(1j*a))**2/4
                  for p,a in zip(weights,angles))
        close(yes,1-err if sign==1 else err)
    return abs(C),err


def rank(rows):
    """Exact rank by integer row operations with gcd normalization."""
    pivots = {}
    for row in rows:
        factor = lcm(*(x.denominator for x in row))
        row = [int(x*factor) for x in row]
        while any(row):
            k = next(i for i,x in enumerate(row) if x)
            p = pivots.get(k)
            if p is None:
                pivots[k] = row
                break
            row = [p[k]*x-row[k]*y for x,y in zip(row,p)]
            g = gcd(*row)
            if g>1:
                row = [x//g for x in row]
    return len(pivots)


idx = range(4)
coords = list(combinations_with_replacement(idx,2))
def stress(v):
    return [v[i]*v[j] for i,j in coords]


def conservation(v):
    # Unknowns are L[upper output coordinate, upper input coordinate].
    # A row states k_mu L(v v^T)^(mu,nu) = 0.
    t = stress(v)
    for j in (1,2,3):
        k = [-v[j]]+[int(i==j) for i in (1,2,3)]
        assert sum(a*b for a,b in zip(k,v))==0
        for nu in idx:
            row = [0]*100
            for mu in idx:
                a = coords.index(tuple(sorted((mu,nu))))
                row[10*a:10*a+10] = [k[mu]*x for x in t]
            assert sum(row[11*i] for i in range(10))==0  # scalar identity solution
            yield row


def profiles():
    null = [(1,*(sign*int(j==r) for j in range(3)))
            for sign in (1,-1) for r in range(3)]
    x,y = F(3,5),F(4,5)
    null.extend([(1,x,y,0),(1,x,0,y),(1,0,x,y)])
    trace = lambda v:v[0]**2-sum(x*x for x in v[1:])
    assert all(trace(v)==0 for v in null)
    rest = (1,0,0,0)
    last = (1,-F(1,2),-F(1,2),-F(1,2))
    assert trace(rest)==1 and trace(last)==F(1,4)
    vectors = null+[rest,last]
    columns = list(map(stress,vectors))
    assert [rank(columns[:j]) for j in (9,10,11)]==[9,10,10]
    alpha = [-F(5,8),-F(3,4),-F(7,8),F(1,2),F(23,48),F(11,24),
             F(25,48),F(25,48),F(25,48),F(1,4)]
    assert all(alpha)
    for j in range(10):
        assert sum(c*t[j] for c,t in zip(alpha,columns))==columns[-1][j]
    # Invert the ten-column profile matrix exactly for the error budget.
    arr = [[F(t[j]) for t in columns[:10]]+[F(i==j) for i in range(10)] for j in range(10)]
    for i in range(10):
        p = next(k for k in range(i,10) if arr[k][i])
        arr[p],arr[i] = arr[i],arr[p]
        arr[i] = [x/arr[i][i] for x in arr[i]]
        for k in range(10):
            if k!=i:
                arr[k] = [x-arr[k][i]*y for x,y in zip(arr[k],arr[i])]
    inv = [row[10:] for row in arr]
    assert max(sum(map(abs,row)) for row in inv)==4
    assert max(sum(map(abs,row)) for row in zip(*inv))==5
    assert 8*(1+sum(map(abs,alpha)))/min(map(abs,alpha))==208
    print("PASS exact inverse norms 4 and 5, finite conservation coefficient 208")
    constraints = [row for v in vectors for row in conservation(v)]
    counts = [rank(constraints[:12*j]) for j in (9,10,11)]
    assert counts==[81,90,99]
    print("PASS nine null profiles span 9, rest extends to 10, final profile has all coefficients nonzero")
    print("PASS exact ranks of conservation constraints on 100 unknowns:",counts)
    # Two species with opposite trace terms pass the null and mean-source tests.
    for v in vectors:
        t = stress(v)
        eta = [int(i==j)*(1 if i==0 else -1) for i,j in coords]
        a,b = [[x+sgn*trace(v)*z for x,z in zip(t,eta)] for sgn in (1,-1)]
        assert [(x+y)/2 for x,y in zip(a,b)]==t
        assert (a==b)==(trace(v)==0)
    print("PASS species-dependent trace counterexample for null checks and balanced conservation")


def clocks():
    probes = [[0.],[1.]]
    for a,b in [(0,0),(pi,pi),(0,pi),(0,2*pi)]:
        c,e = contrast([a-b],probes,[.5,.5])
        close(c,abs(cos((a-b)/2)))
    close(contrast([pi],probes,[.5,.5])[1],.5)
    close(contrast([2*pi],probes,[.5,.5])[1],0.)
    assert contrast([2*pi],probes+[[sqrt(2)]],[1/3]*3)[1]>.1
    print("PASS perfect within-species clocks coexist with cross-species error 1/2")
    print("PASS 2 pi alias with two settings, broken by a third irrational setting")
    for dim in (1,3,10):
        choices = [[0.]*dim]+[[int(i==j) for i in range(dim)] for j in range(dim)]
        weights = [.5]+[.5/dim]*dim
        for n in range(1,102):
            delta = [pi*sin(n*(i+1)) for i in range(dim)]
            _,err = contrast(delta,choices,weights)
            assert sum(x*x for x in delta) <= 4*pi**2*dim*err*(1-err)+1.e-10
    print("PASS 303 bounded phase challenges, attained receiver errors and inversion bounds")


def expanding():
    d = F(2,147)
    e = F(2,161)
    c = prod(F(2*(64+j),2*(64+j)+1) for j in range(10,17))
    K,H = d*(1-c),d*(d/e*c*c-1)/2
    assert 0<c<1 and K>0 and H>0
    for f in [F(1,16),F(1,8),F(1,4)]:
        cost = d*(f-f*f/2)
        assert d*(1-f)**2/2+cost==d/2
        for clock,carrier in [(1,1),(1,2),(2,1)]:
            diff = (carrier-clock)*cost
            initial = clock*d*((1-f)**2-1)/2+carrier*cost
            later = clock*((e-c*d*f)**2-e*e)/(2*e)+carrier*cost
            assert initial==diff and later==diff+clock*(K*f+H*f*f)
            assert later>initial
    late = K/4+H/16
    # One dimensionless illustration with stipulated calibrated phase gain.
    _,err = contrast([1000*float(late)],[[0.],[1.]],[.5,.5])
    print(f"PASS R73 expanding front, f=1/4 equal couplings, launch 0, later {float(late):.12f}")
    print(f"Illustrative gain 1000, optimal late balanced sign error {err:.12f}")


if __name__=="__main__":
    clocks()
    profiles()
    expanding()
