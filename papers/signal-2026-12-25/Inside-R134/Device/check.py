"""Same-packet mirror record. Python 3.10+, no packages or data needed."""
from fractions import Fraction as Q
from math import comb, isqrt


def sqrtq(x):
    y = Q(isqrt(x.numerator), isqrt(x.denominator))
    assert y*y == x
    return y


def write(p, s, idle, cosine):
    # Squared amplitudes after the controlled shift, indexed by pointer and site.
    packet = {-4: (1-p)/2, 0: p, 4: (1-p)/2}
    q = 1-idle
    shifts = (3*s, -s, 0)
    weight = (q/4, 3*q/4, idle)
    out = [{j+t: w*a for j,a in packet.items()} for t,w in zip(shifts,weight)]
    sites = sorted(set().union(*out))
    assert min(sites) >= -7 and max(sites) <= 7
    assert not ((set(out[0]) | set(out[1])) & set(out[2]))
    joint = {}
    cross = Q()
    for j in sites:
        a,b,c = [arm.get(j,Q()) for arm in out]
        k = sqrtq(a*b)
        cross += k
        # The two contributions at a common site have relative phase +/- theta.
        joint[j] = ((a+b)/2 + k*cosine, (a+b)/2 - k*cosine, c)
        assert min(joint[j]) >= 0
    assert set(out[0]) & set(out[1]) == {3*s, -s}
    assert cross == q*Q(3,14)
    assert [sum(arm.values()) for arm in out] == list(weight)
    marginal = tuple(map(sum, zip(*joint.values())))
    assert marginal == (q*(Q(1,2)+Q(3,14)*cosine),q*(Q(1,2)-Q(3,14)*cosine),idle)
    return joint


def tv(a,b):
    return sum(abs(x-y) for j in a for x,y in zip(a[j],b[j]))/2


def cost(f,p,s,idle):
    joint = write(p,s,idle,Q(1))
    before = p*f[0]+(1-p)*(f[-4]+f[4])/2
    return sum(f[j]*sum(r) for j,r in joint.items())-before


def diff(f,p):
    return cost(f,p,1,Q())-cost(f,p,-1,Q())


def site(f,j):
    return Q(f[j+3]-3*f[j+1]+3*f[j-1]-f[j-3],4)


def small(n,k,p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    high,low = Q(6,7),Q(1,7)
    cases = 0
    for p in (high,low):
        for idle in (Q(),Q(1,16),Q(1,8),Q(1)):
            for a in range(-5,6):
                for b in range(-5,6):
                    pos,neg = {},{}
                    for c in (a,b):
                        pos[c] = write(p,1,idle,Q(c,5))
                        neg[c] = write(p,-1,idle,Q(c,5))
                        assert all(pos[c][j] == neg[c][-j] for j in pos[c])
                    assert tv(pos[a],pos[b]) == tv(neg[a],neg[b]) == (1-idle)*Q(3*abs(a-b),70)
                    cases += 1
    print(cases, "phase pairs and settings passed. Binary X success at 0 vs pi:",Q(1,2)+Q(3,14))

    # Basis tests cover every charge table by linearity, including asymmetric ones.
    bins = {}
    failure = Q()
    for p in (high,low):
        joint = write(p,1,Q(),Q(1))
        counts = tuple(56*sum(joint[j]) for j in (3,-1,7,-5))
        assert all(t.denominator==1 and t>0 for t in counts) and sum(counts)==56
        bins[p] = list(map(int,counts))
        assert bins[p] == ([15,37,1,3] if p==high else [20,12,6,18])
        print("Central weight",p,"counts at 3,-1,7,-5:",bins[p])
        for k in bins[p]:
            failure += 2*small(448,k,Q(k,56))
    assert failure < Q(1,1000)
    print("Four-bank union bound on shortage:",f"{float(failure):.8f}")
    block = (4*Q(15,56)*Q(37,56)**3)**2
    assert (1-block)**70 < Q(1,1000)
    print("Eight-copy block probability:",block,f"= {float(block):.7f}")
    print("Seventy blocks, probability none qualifies:",f"{float((1-block)**70):.8f}")
    for i in range(-7,8):
        f = {j:int(j==i) for j in range(-7,8)}
        d = site(f,0)
        assert (6*diff(f,high)-diff(f,low))/5 == d
        for p in (high,low):
            assert diff(f,p) == p*d+(1-p)*(site(f,4)+site(f,-4))/2
            swap = sum(k*(f[j]-f[-j]) for j,k in zip((3,-1,7,-5),bins[p]))
            assert swap == 56*diff(f,p)
    print("All 15 basis tables passed deconvolution and box comparison.")

    # Integer charge ledger. Global extension is the identity off matched labels.
    B = 1200
    f = {j:16+16*j*j+j**3 for j in range(-7,8)}
    assert min(f.values())>=0 and max(f.values())<=B
    labels = [(j,k) for j in f for k in f]
    for s in (-1,1):
        moved = [((j+s+7)%15-7,)*2 if j==k else (j,k) for j,k in labels]
        assert sorted(moved)==labels
        for (j,k),(a,b) in zip(labels,moved):
            assert f[j]+B-f[k] == f[a]+B-f[b]
    for p in (high,low):
        prep = Q(256)*(1-p)
        for s,expected,idle in ((1,54,Q(1,8)),(-1,42,Q(1,16))):
            full = cost(f,p,s,Q())
            fee = cost(f,p,s,idle)
            assert full == expected and fee == (1-idle)*expected
            got = write(p,s,idle,Q(1))
            success = (1+tv(got,write(p,s,idle,Q(-1))))/2
            assert success == Q(1,2)+(1-idle)*Q(3,14)
            # Seven charged ticks, one charged archive cell, launch included.
            total_draw = prep+fee+8
            assert total_draw == (B-f[0])+8-sum((B-f[j])*sum(r) for j,r in got.items())
            print("p",p,"mirror",s,"binary fee",full,"idle",idle,"fee",fee,
                  "success",success,"draw including launch and archive",total_draw)
    assert site(f,0) == 12
    assert Q(15,16)*42 < Q(7,8)*54
    print("Four-pair box totals:",4*B+4*site(f,0),4*B-4*site(f,0))
    print("Model checks only. No physical test.")
