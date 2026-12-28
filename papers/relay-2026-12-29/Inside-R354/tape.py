"""Exact passive permutation costs. Python 3.11+, standard library only."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, lcm

if not __debug__:
    raise RuntimeError("Assertions required.")


def size(x, y, t):
    """Least support for t+1 labels with a uniform initial microstate."""
    p = y / (x+y)
    b = lcm(x.denominator, y.denominator)
    if not t:
        return p.denominator
    return lcm(p.denominator, (p*x / b**(t-1)).denominator)


def path(x, y, t):
    d = {"0": y/(x+y), "1": x/(x+y)}
    for _ in range(t):
        d = {s+c: prob*a for s, prob in d.items()
             for c, a in zip("01", (1-x, x) if s[-1]=="0" else (y, 1-y)) if a}
    return Counter(d)


def circulation(counts):
    left, right = Counter(), Counter()
    for w, n in counts.items():
        assert n >= 0 and int(n)==n
        left[w[:-1]] += n
        right[w[1:]] += n
    assert left == right


def cycle(counts):
    """Construct one Euler cycle and check its actual circular label frequencies."""
    circulation(counts)
    adj = defaultdict(list)
    for w, n in counts.items():
        if n:
            adj[w[:-1]].extend([w[1:]] * n)
    stack, out = [next(iter(adj))], []
    while stack:
        seq = adj[stack[-1]]
        if seq:
            stack.append(seq.pop())
        else:
            out.append(stack.pop())
    assert len(out)==1+sum(counts.values()) and out[-1]==out[0]
    ring = "".join(v[0] for v in reversed(out[1:]))
    k = len(out[-1])+1
    wrap = ring * (2 + k//len(ring))
    assert Counter(wrap[i:i+k] for i in range(len(ring))) == counts


def extra(counts, truth):
    """Optimize the four entries for each middle word at horizon t+1."""
    m = sum(counts.values())
    refined = Counter()
    gap = F(0)
    for v in {w[1:] for w in counts}:
        r = counts["0"+v]
        s = counts[v+"0"]
        n = r + counts["1"+v]
        a = F(r*s, n)
        assert a == m*truth["0"+v+"0"]
        k = round(a)
        assert max(0, r+s-n) <= k <= min(r,s)
        if n < 80:
            assert abs(k-a) == min(abs(i-a) for i in range(max(0,r+s-n), min(r,s)+1))
        gap += 2*abs(k-a)/m
        for i, z in enumerate((k,r-k,s-k,n-r-s+k)):
            if z:
                refined[str(i//2)+v+str(i%2)] = z
    circulation(refined)
    assert sum(refined.values())==m
    assert sum(abs(m*truth[w]-refined[w]) for w in truth.keys()|refined.keys()) == 2*m*gap
    return gap, refined


def general():
    values = sorted({F(a,b) for b in range(1,7) for a in range(1,b+1)})
    checks = tours = solutions = 0
    for x,y in product(values,repeat=2):
        for t in range(7):
            law = path(x,y,t)
            m = size(x,y,t)
            assert m==lcm(*(p.denominator for p in law.values()))
            assert sum(law.values())==1
            counts = Counter({w:int(m*p) for w,p in law.items()})
            circulation(counts)
            checks += 1
            if t and m<=4000:
                cycle(counts)
                tours += 1
            if t:
                gap, _ = extra(counts,path(x,y,t+1))
                assert (gap==0)==(m==size(x,y,t+1))
                solutions += 1
    print(f"{checks} exact minima, {tours} constructed circular readouts, {solutions} extension tables.")


def special():
    x, y = F(16,25), F(1)
    print("Transitions | exact size | bits | best next-step TV")
    for t in (1,2,3,23,61,2400):
        m = size(x,y,t)
        assert m == 41*25**(t-1) == size(y,x,t)
        z = pow(9,t+1,25)
        gap = F(2*min(z,25-z),25*m)
        endpoint = y*x/(x+y)*(1-(-x)**t)/(1+x)
        assert lcm(41, endpoint.denominator)==m
        if t<4:
            law = path(x,y,t)
            counts = Counter({w:int(m*p) for w,p in law.items()})
            cycle(counts)
            g, refined = extra(counts, path(x,y,t+1))
            assert g==gap
            cycle(refined)
        if t<=23:
            print(t,m,(m-1).bit_length(),f"{float(gap):.10g}")
        else:
            print(t,f"41*25^{t-1}",(m-1).bit_length(),f"{2*min(z,25-z)}/(41*25^{t})")


def grouped(t=23):
    # A word class indexed by total ones j and endpoint ones b.
    assert t==23
    exact = 41*25**22
    nums, mult = {}, {}
    for j in range(13):
        for b in range(3):
            if j<b or t-2*j+b<0:
                continue
            w = (j,b)
            p = F(25,41)*F(16,25)**j*F(9,25)**(t-2*j+b)
            assert (p*exact).denominator==1
            nums[w] = int(p*exact)
            mult[w] = comb(2,b)*comb(t-j,j-b)
    assert sum(mult[w]*nums[w] for w in nums)==exact
    assert sum(mult.values())==121393
    print(f"Exact support {sum(mult.values())} words in {len(nums)} classes.")
    # Check every possible slope minimum for 0 < M <= 2^23, including noninteger M.
    subset = [(nums[w],mult[w]) for w in nums if w[0]<=8]
    def ratio(a,b):
        # Candidate position M = a*exact/b. No floating-point rounding.
        return F(sum(n*min((a*v)%b,(-a*v)%b) for v,n in subset),2*a*exact)
    bound = ratio(2**23,exact)
    tests=0
    for v,n in subset:
        for k in range(1,2**23*v//exact+1):
            bound=min(bound,ratio(k,v))
            tests+=1
    assert tests==203 and bound > F(123,100000)
    print(f"23 bits: {tests} integer crossings plus upper endpoint, lower certificate {bound} = {float(bound):.12f}.")
    # A constructive balanced extension. N is an auxiliary scale, not the period.
    scale = 16143400
    c = {w:round(F(scale*nums[w],exact)) for w in nums}
    for j in range(1,12):
        c[j,0]=c[j,1]+c[j+1,2]
    total = sum(c[w]*mult[w] for w in c)
    tv = F(sum(mult[w]*abs(c[w]*exact-nums[w]*total) for w in c),2*total*exact)
    assert total==16143634 and tv < F(6,10000)
    assert (total-1).bit_length()==24
    # Verify every legal word and balance on all overlap vertices.
    law = path(F(16,25),F(1),t)
    def group(w):
        return w.count("1"), int(w[0])+int(w[-1])
    assert Counter(map(group,law))==mult
    counts = Counter()
    for w,p in law.items():
        g=group(w)
        j,b=g
        assert p*exact==nums[g] and (c[g]>0)==(j>5 or (j==5 and b<2))
        counts[w]=c[g]
        if c[g]>0:
            # Repeated application leads to one of the two alternating words.
            dest=w[1:]+("0" if w[-1]=="1" else "1")
            assert c[group(dest)]>0
    circulation(counts)
    assert sum(counts.values())==total
    print(f"24 bits: {total} positions, TV {tv} = {float(tv):.12f}.")
    print("All legal words checked for balance, multiplicity and access to the alternating cycle.")



    # Test with the initial label prescribed, uniform within each sector.
    for a,cap,cut in [(0,5300000,8),(1,2**23-5300000,9)]:
        row = []
        for key in nums:
            j,e = key
            if e-a in (0,1):
                row.append((nums[key],comb(t-j,j-e),c[key],j))
        den = sum(n*v for v,n,z,j in row)
        size_a = sum(n*z for v,n,z,j in row)
        assert den==exact*(25 if a==0 else 16)//41
        assert size_a==sum(n for s,n in counts.items() if int(s[0])==a)
        cond_tv = F(sum(n*abs(v*size_a-z*den) for v,n,z,j in row),2*den*size_a)
        assert cond_tv < F(65,100000)

        subset = [(v,n) for v,n,z,j in row if j<=cut]
        def cond_bound(k,b):
            return F(sum(n*min((k*v)%b,(-k*v)%b) for v,n in subset),2*k*den)
        lb = cond_bound(cap,den)
        num = 0
        for v,n in subset:
            for k in range(1,cap*v//den+1):
                lb=min(lb,cond_bound(k,v))
                num+=1
        assert lb>F(115,100000)
        print(f"Start {a}: up to {cap} positions, {num} crossings + endpoint, TV at least {float(lb):.12f}.")
        print(f"Start {a}: achieved with {size_a} positions, TV {float(cond_tv):.12f}.")

if __name__=="__main__":
    general()
    special()
    grouped()
