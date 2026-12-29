"""Two passive readouts and the minimum number of independent starts."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def report(x,r):
    return 1 if (x-r)%4<2 else -1


def edge(r,a,b):
    return (1-2*r)*a*b


def vote(rows):
    r=rows[0][0]
    assert len(rows)%2==0 and all(i==(r^int(k%2)) for k,(i,v) in enumerate(rows))
    return sum(edge(i,a,b) for (i,a),(_,b) in zip(rows,rows[1:]))


def exact(m):
    # Current reporting error and total. Each new edge shares one error.
    assert m%2==0
    dist={(1,0):9,(-1,0):1}
    for step in range(m-1):
        new=defaultdict(int)
        for (e,k),p in dist.items():
            for b,w in [(1,9),(-1,1)]:
                for d,v in [(1,9),(-1,1)]:
                    new[b,k+e*b*d]+=p*w*v
        dist=new
    assert sum(dist.values())==10**(2*m-1)
    return F(sum(p for (e,k),p in dist.items() if k>0),sum(dist.values()))


def direct(m):
    # Independently propagate actual hidden site and last reading.
    dist=defaultdict(int)
    for x,r,v in product(range(4),range(2),(-1,1)):
        dist[x,r,v,0]+=9 if v==report(x,r) else 1
    for j in range(m-1):
        new=defaultdict(int)
        for (x,r,a,k),w in dist.items():
            for d,b in product((1,-1),repeat=2):
                y=(x+d)%4
                prob=(9 if d==1 else 1)*(9 if b==report(y,1-r) else 1)
                new[y,1-r,b,k+edge(r,a,b)]+=w*prob
        dist=new
    assert sum(dist.values())==8*10**(2*m-1)
    return F(sum(w for (*_,k),w in dist.items() if k>0),sum(dist.values()))


def pair_word(word,controls):
    # Stationary noisy ring. Read sign from site after each counted mark.
    a=[9 if word[0]==report(x,controls[0]) else 1 for x in range(4)]
    for b,r in zip(word[1:],controls[1:]):
        a=[(9*a[(x-1)%4]+a[(x+1)%4])*(9 if b==report(x,r) else 1)
           for x in range(4)]
    return sum(a)


def check():
    for x,r,d,e,b in product(range(4),range(2),(1,-1),(1,-1),(1,-1)):
        assert edge(r,report(x,r)*e,report(x+d,1-r)*b)==d*e*b
    for m in (2,4,6,8,10):
        for word in product((-1,1),repeat=m):
            for r in range(2):
                rows=[(r^(i%2),v) for i,v in enumerate(word)]
                assert vote(rows)!=0 and vote(rows)==-vote(rows[::-1])
                assert pair_word(word,[r]*m)==pair_word(word[::-1],[r]*m)
    print("All 2728 masked words through even length ten passed reversal checks.")
    for m in range(2,27,2):
        q=exact(m)
        assert q==direct(m)
        if m in (2,24,26):
            print("marks",m,"one-block positive %.12f, five-block miss %.12f"%
                  (float(q),float(1-q**5)))
        if m<26:
            assert q**5<F(19,20)
    print("26-mark exact vote probability",q)
    assert exact(2)==F(189,250) and q>F(9913,10000) and q**5>F(19,20)
    assert F(19,20)/16>F(1,20) and F(1,32)<F(1,20)
    print("Five independent symmetric blocks: false positive 1/32.")
    print("Four independent blocks: false positive >=19/320 at power >=19/20.")
    eps=F(1,10000)
    keep=(1/(1+eps))**25
    er=F(19,20)*(keep/2)**4
    assert er>F(1,20)
    print("Irreducible counterdevice, four blocks of 26: lower floor %.10f"%float(er))
    assert (F(1,2)+F(1,25))**5<F(1,20)
    print("Conditional vote bias at most 0.04: null cap %.9f"%(.54**5))
    print("All comparisons rational. Decimal displays only.")


if __name__=="__main__":
    assert __debug__
    check()
