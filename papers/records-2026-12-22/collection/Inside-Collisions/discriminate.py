"""Discriminate.md. Standard Python 3. Exact probabilities, no random sampling."""
from fractions import Fraction as F
from itertools import product
from math import comb


half = F(1,2)
iid = (F(2401,2500),F(49,2500),F(49,2500),F(1,2500))
skew = (F(89,100),F(5,100),F(2,100),F(4,100))
bits = list(product((0,1), repeat=2))


def update(rule, target, bath, coin):
    odd = target[0]^target[1]
    tag = bath[0]^bath[1]
    if rule == 'A':
        if tag:
            return target
        if odd:
            return target[::-1] if coin else target
        return bath
    assert rule == 'B'
    return target if odd != tag else bath


def clicked(rule, dist, orientation, parity, n):
    # Labelled target pair. Read one bit after n hidden updates.
    start = (orientation,orientation^parity)
    law = {start:F(1)}
    for _ in range(n):
        new = dict.fromkeys(bits,F(0))
        for t,p in law.items():
            for b,y in zip(bits,dist):
                for c in (0,1):
                    new[update(rule,t,b,c)] += p*y*half
        assert sum(new.values()) == 1
        law = new
    return sum(p for t,p in law.items() if t[0]!=orientation)


def kernel(rule,dist,n,parity):
    return sum(clicked(rule,dist,u,parity,n) for u in (0,1))*half


def four(rule, distributions, edges, site=1, fixed=False):
    # Unknown edge or miss. All four input words have even total parity.
    portions = [F(0),F(0)]
    for tag,u in product((0,1),repeat=2):
        word = tuple(u^(tag*(i%2)) for i in range(4))
        if fixed:
            word = word[:2] + (1-word[0],1-word[1])
            assert sum(word)==2 and site==0
        assert sum(word)%2==0
        for i,wt in enumerate(edges):
            for b,y in zip(bits,distributions[i]):
                for c in (0,1):
                    pair = update(rule,word[i:i+2],b,c)
                    result = word[:i]+pair+word[i+2:]
                    assert sum(result)%2==0
                    if word[site]!=result[site]:
                        portions[tag] += wt*y/8
    return portions


def cdf(n,p,h):
    return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(h+1))


def errors(n,h,pa,pb):
    return cdf(n,pa,h), 1-cdf(n,pb,h)


def design(pa,pb,limit=F(1,20)):
    # First deterministic count threshold with both errors <= limit.
    for n in range(1,301):
        a, b = F(0), F(1)
        for h in range(n):
            a += comb(n,h)*pa**h*(1-pa)**(n-h)
            if a>limit:
                break
            b -= comb(n,h)*pb**h*(1-pb)**(n-h)
            if b<=limit:
                return n,h,a,b
    raise ValueError("no design in range")


def race(p):
    # A at 2 odd changes, B at 7 even ones, exact absorption and duration.
    states = {(0,0):F(1)}
    answer = [F(0),F(0)]
    avg = F(0)
    for step in range(1,9):
        new = {}
        for (i,j),w in states.items():
            for I,J,mass in [(i+1,j,w*p),(i,j+1,w*(1-p))]:
                if I==2 or J==7:
                    answer[int(I==2)] += mass
                    avg += mass*step
                else:
                    new[I,J] = new.get((I,J),0)+mass
        states = new
    assert not states and sum(answer)==1
    return answer[1],avg


def show(name,pa,pb):
    n,h,a,b = design(pa,pb)
    assert (a,b)==errors(n,h,pa,pb)
    print(f"{name:19s} {float(pa):9.6f} {float(pb):9.6f} {n:4d} {h:4d} {float(a):9.6f} {float(b):9.6f}")


def main():
    r = iid[1]+iid[2]
    s = 1-r
    assert r==F(49,1250)
    print("One pair. Conditional on L contacts. Even change, odd change, odd fraction.")
    print("bath    L rule      even       odd   odd fraction")
    for name,dist in (("3 vs 4",iid),("skew",skew)):
        odd = dist[1]+dist[2]
        for n in (1,2,4,8,40):
            for rule in ("A","B"):
                e,o = [kernel(rule,dist,n,g) for g in (0,1)]
                assert e==(1-odd**n)/2
                assert o==(e if rule=='A' else (1-(1-odd)**n)/2)
                assert o/(o+e)==(half if rule=='A' else (1-(1-odd)**n)/(2-odd**n-(1-odd)**n))
                print(f"{name:7s}{n:2d}   {rule}  {float(e):10.7f}{float(o):10.7f}    {float(o/(o+e)):10.7f}")
    print("\nUnseen edge on four sites, read site 2. Miss probability 0.1.")
    edge = (F(3,10),F(1,10),F(5,10))
    distributions = (iid,skew,iid)
    for rule in ('A','B'):
        e,o = four(rule,distributions,edge)
        q = o/(e+o)
        eff = (edge[0]*r+edge[1]*(skew[1]+skew[2]))/(edge[0]+edge[1])
        assert q==(half if rule=='A' else eff)
        print(rule, 'click',float(e+o),'odd fraction',float(q))
    print("Four sites with two ones, observe only left endpoint.")
    for rule in ('A','B'):
        e,o = four(rule,distributions,edge,site=0,fixed=True)
        q = o/(e+o)
        assert q==(half if rule=='A' else r)
        print(rule, 'click',float(e+o),'odd fraction',float(q))
    print("\nDecision A if odd changes > h in N changes. Errors at endpoints.")
    print("condition                 A min     B max    N    h   A error   B error")
    for n in (1,2,4,8):
        show("L <= "+str(n),half,(1-s**n)/(2-s**n-r**n))
    show("r <= .10",half,F(1,10))
    show("unequal contact",F(9,19),F(11,10)*r/(s+F(11,10)*r))
    f,c = F(1,100),F(4,5)
    z = 2*f/((1-2*f)*c)
    show("read error",half,(r+z)/(1+2*z))
    show("3 even bits",F(1,4),r)
    print("\nThree active sites in even sector. Change at middle, input 101 share.")
    words = [(0,0,0),(0,1,1),(1,0,1),(1,1,0)]
    for rule in ("A","B"):
        for i in (0,1):
            masses = [F(0)]*4
            for index,w in enumerate(words):
                for b,y in zip(bits,iid):
                    for c in (0,1):
                        output = update(rule,w[i:i+2],b,c)
                        if w[1]!=output[1-i]:
                            masses[index]+=y/8
            assert masses[2]/sum(masses)==(F(1,4) if rule=='A' else r/2)
        print(rule,float(masses[2]/sum(masses)))
    print("\nRace to 2 odd or 7 even changes, without missed contacts.")
    for rule,p,rate in (("A",half,s/2),("B",r,F(1,4))):
        a,avg = race(p)
        assert a==1-cdf(8,p,1)
        print(rule, f"P(report A) {float(a):.9f}  mean changes {float(avg):.5f}  mean attempts {float(avg/rate):.5f}")
    print("64 attempts, worst noncompletion upper bound",round(float(cdf(64,F(1,4),7)),9))
    # Optimal randomized N=7 test at A error exactly .05.
    w = (F(1,20)-F(1,128))/F(7,128)
    err = 1-s**7-w*7*r*s**6
    assert err>F(1,20)
    print("N=7 best B error when A error <=.05",round(float(err),9))
    # Counts of the first visible change by bath parity, odd target.
    for rule in ('A','B'):
        for tag in (0,1):
            dist = [p/(r if tag else s) if (b[0]^b[1])==tag else F(0) for b,p in zip(bits,iid)]
            prob = kernel(rule,dist,1,1)
            assert prob==(half if (rule=='A')==(tag==0) else 0)
    print("PASS tagged events, uneven baths, partial readout, race and exact risks.")


if __name__=='__main__':
    main()
