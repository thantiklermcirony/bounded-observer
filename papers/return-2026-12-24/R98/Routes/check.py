"""R98 directed changed channels. Standard library, exact rational tests."""
from fractions import Fraction as Q
from math import isqrt, sin, sqrt
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")

rng = Random(98264268)
N, J = 12, 11
sites = frozenset(range(24))
arms = tuple((i,j) for i in range(24) for j in range(J))
# At the complex A address, V contains all vacancies. At G, I becomes vacant.
V = frozenset(range(16,24))
I1 = frozenset(range(6)) | {12,13}
I2 = sites-V-I1
assert len(I1)==len(I2)==8 and len(arms)==264
metric = {'R': (Q(1),Q(1)), 'C': (Q(2,9),Q(2,3))}


def factor(branch,i,vac):
    return 2 if branch=='R' else 6 if i in vac else 3


def coeff(branch,k,ell):
    A,B = metric[branch]
    return 288-2*k*k/A, 864-2*ell*(ell+2)/B


def launch(branch,T,X,w,k,ell,vac):
    assert len(vac & set(range(12))) == 4-k
    assert len(vac & set(range(12,24))) == 4+k
    paths = {e:factor(branch,e[0],vac)*w[e] for e in arms}
    c,d = coeff(branch,k,ell)
    U = c*T+d*X
    return paths,U+sum(paths.values())


def read(det,p):
    u,v,w,z = det
    return (u*(1-p)+v*p)/(w*(1-p)+z*p)


def exact_root(x):
    y = Q(isqrt(x.numerator),isqrt(x.denominator))
    assert y*y==x and y>0
    return y


def calibrate(y0,y1,y,yc):
    def ratio(z):
        return (z-y0)/(y1-z)
    lam = exact_root(ratio(y)*ratio(yc))
    H = (y0,lam*y1,Q(1),lam)

    def inv(z):
        return (z-y0)/(z-y0+lam*(y1-z))
    return H,inv


def replay(branch,T,X,w,det,full):
    Astate = launch(branch,T,X,w,4,0,V)
    ABstate = launch(branch,T,X,w,4,2,V)
    Gstates = {I:launch(branch,T,X,w,-2,0,I) for I in (I1,I2)}
    queries = 0

    def ask(state,mask):
        nonlocal queries
        queries += 1
        weights,total = state
        return read(det,sum((weights[e] for e in mask),Q(0))/total)

    def rows(part):
        return [e for e in arms if e[0] in part]

    # Only the following conditional queries are used in the reconstruction.
    y0,y1 = ask(Astate,[]),ask(Astate,arms)
    if full:
        singles = {e:ask(Astate,[e]) for e in arms[:-1]}
        H,inv = calibrate(y0,y1,singles[arms[0]],ask(Astate,arms[1:]))
        shares = {e:inv(y) for e,y in singles.items()}
        shares[arms[-1]] = 1-sum(shares.values())
        v = sum(shares[e] for e in rows(V))
        i1 = sum(shares[e] for e in rows(I1))
    else:
        v_obs = ask(Astate,rows(V))
        H,inv = calibrate(y0,y1,v_obs,ask(Astate,rows(sites-V)))
        v = inv(v_obs)
        i1 = inv(ask(Astate,rows(I1)))
    i2 = 1-v-i1
    i,I = (i1,I1) if i1<=i2 else (i2,I2)
    z = inv(ask(Gstates[I],rows(I)))/i
    tAB = inv(ask(ABstate,arms))
    assert queries == (268 if full else 7)
    assert z<1 or z>Q(8,7)
    found = 'R' if z<1 else 'C'
    chi,r = (1,Q(1)) if found=='R' else (2,1-v/2+i)
    D = chi/z
    CA,CG = coeff(found,4,0)[0],coeff(found,2,0)[0]
    x = metric[found][1]*(1-1/tAB)/16
    assert CG-r*CA >= 24
    t = (D-r-(1-r)*864*x)/(CG-r*CA)
    q = 1-CA*t-864*x
    assert 0<q<1 and t>0 and x>0
    mean = q*(Q(1,2) if found=='R' else (1-v)/3+v/6)/264

    # Held-out checks use the underlying parameters only after inversion.
    scale = Astate[1]
    assert found==branch and (t,x)==(T/scale,X/scale)
    assert mean == Q(sum(w.values()),264)/scale
    assert D==Gstates[I][1]/scale
    for p in (Q(0),Q(1,4),Q(1,2),Q(1)):
        assert read(H,p/q)==read(det,p)
    if full:
        assert all(q*shares[e]/factor(found,e[0],V)==Q(w[e])/scale for e in arms)
    Bstate = launch(branch,T,X,w,-2,2,I)
    for state,y in [(Gstates[I],r/D),(Bstate,r/(D-16*x/metric[found][1]))]:
        assert read(H,y)==read(det,sum(state[0].values())/state[1])
    return I==I1


def shifted(mask,swap,step,slot):
    return [((i//N^swap)*N+(i%N+step)%N,(j+slot)%J) for i,j in mask]


def averaging(branch,T,X,w):
    # Real branch still uses the complex address pattern as a label mask.
    mask = [e for e in arms if e[0]<12 and e[1]<5]
    U = sum(u*v for u,v in zip(coeff(branch,4,0),(T,X)))
    total_odds,mask_odds,naive = Q(0),Q(0),Q(0)
    for swap in (0,1):
        for step in range(N):
            vac = frozenset(i for i,j in shifted([(i,0) for i in V],swap,step,0))
            paths,xi = launch(branch,T,X,w,4*(-1 if swap else 1),0,vac)
            q = sum(paths.values())/xi
            total_odds += q/(1-q)/24
            naive += q/24
            for slot in range(J):
                p = sum(paths[e] for e in shifted(mask,swap,step,slot))/xi
                mask_odds += p/(1-q)/264
    flat = {e:Q(sum(w.values()),264) for e in arms}
    ref,S = launch(branch,T,X,flat,4,0,V)
    assert S == U*(1+total_odds)
    assert total_odds/(1+total_odds)==sum(ref.values())/S
    assert mask_odds/(1+total_odds)==sum(ref[e] for e in mask)/S
    assert naive<=sum(ref.values())/S
    return naive,sum(ref.values())/S


def cross(x):
    g,a,b,h = x
    return (g-a)*(b-h)/((g-b)*(a-h))


def flatness_test():
    base = frozenset({10,11}) | frozenset(range(18,24))
    others = [frozenset((j+12)%24 for j in base)]
    for bank in (set(range(12)),set(range(12,24))):
        empty,active = sorted(bank&base),sorted(bank-base)
        # A spanning tree in the active-vacancy bipartite graph.
        links = [(empty[0],i) for i in active]+[(i,active[0]) for i in empty[1:]]
        for i,j in links:
            others.append((base-{i})|{j})
    assert len(others)==23
    mat = [[Q(int(i in row)-int(i in base)) for i in range(24)] for row in others]
    assert all(sum(row)==0 for row in mat)
    rank = 0
    for col in range(24):
        pivot = next((i for i in range(rank,len(mat)) if mat[i][col]),None)
        if pivot is None:
            continue
        mat[rank],mat[pivot] = mat[pivot],mat[rank]
        ref = [a/mat[rank][col] for a in mat[rank]]
        for i in range(rank+1,len(mat)):
            mat[i] = [a-mat[i][col]*b for a,b in zip(mat[i],ref)]
        rank += 1
    assert rank==23
    print("24-address all-change complex flatness test: exact contrast rank",rank)

def controls():
    # Real row-preserving exchange of two partner weights between two sites.
    flat = {e:Q(1) for e in arms}
    hidden = flat.copy()
    for i in (0,1):
        for j in (0,1):
            hidden[i,j] += Q((-1)**(i+j),2)
    for i in sites:
        assert sum(hidden[i,j] for j in range(J))==J
    for j in range(J):
        assert sum(hidden[i,j] for i in range(12))==12
    assert hidden[0,0]!=flat[0,0]
    print("Row-preserving counterexample: first route weight",hidden[0,0],
          "vs 1, all row sums and real common slot masks unchanged")

    skew = {e:Q(2 if e[0]<12 else 1) for e in arms}
    low = frozenset({10,11}) | frozenset(range(18,24))
    states = [launch('C',1,1,skew,k,l,V if k==4 else low)
              for k,l in [(2,0),(4,0),(2,2),(4,2)]]
    xi = [t for _,t in states]
    q = [sum(p.values())/t for p,t in states]
    assert xi==[2634,2460,2610,2436]
    assert cross(q)!=cross(xi)
    print("Complex bank-skew strengths",*[int(t) for t in xi])
    print("Tag CR",cross(q),"strength CR",cross(xi))
    naive,effective = averaging('C',1,1,skew)
    assert naive<effective
    print("A mean conditional",naive,"effective",effective)
    r,s = states[1],launch('C',1,1,skew,-4,0,frozenset(range(8)))
    # Equal mixture of A and its reversed orientation, hbar=Delta=1.
    def timed(t):
        def yield_at(state):
            omega2 = 1+4*.02**2*float(state[1])
            return (1-1/omega2)*sin(sqrt(omega2)*t/2)**2
        y,z = yield_at(r),yield_at(s)
        return (y*float(sum(r[0].values())/r[1])+z*float(sum(s[0].values())/s[1]))/(y+z)
    print(f"Mixture conditional at t=1 and t=3: {timed(1):.8f}, {timed(3):.8f}")
    assert abs(timed(1)-timed(3))>1e-4


assert 1+Q(33,64) < Q(7,4)
assert Q(33,31) < Q(15,14) < Q(8,7)*Q(31,33)
for e in arms:
    assert len({shifted([e],s,r,t)[0] for s in (0,1)
                for r in range(N) for t in range(J)})==264
print("Relative error tolerance and all 264 logical route orbits checked")
seen = set()
for b in ('R','C'):
    for n in range(36):
        t,x = Q(rng.randint(1,20),9),Q(rng.randint(1,25),10)
        w = {e:Q(rng.randint(1,150),rng.randint(1,50)) for e in arms}
        if n==0:
            w = {e:Q(1) for e in arms}
        if n==1:
            w = {e:Q(1000000 if e[0] in I1 else 1) for e in arms}
        det = [Q(u,20) for u in ([1,14,11,17] if n%2 else [13,1,19,7])]
        i = replay(b,t,x,w,det,False)
        assert replay(b,t,x,w,det,True)==i
        seen.add((b,i))
        if n<4:
            averaging(b,t,x,w)
assert len(seen)==4
print("72 seven-setting and 72 full 268-setting inversions, both orientations of detector")
print("Both I choices and both branches tested, 8 complete averaging tests")
flatness_test()
controls()
print("All checks passed.")
