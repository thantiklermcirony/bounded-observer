"""Independent energy sorting and finite-sample parity tests. Uses exact arithmetic."""
from fractions import Fraction as F
from math import comb
from collections import Counter

def sort_energy(n,q,c,k):
    # Independent enumeration in the simultaneous wall and sign basis.
    single=Counter()
    for string in range(2**n):
        j=((string^(string>>1))&((1<<(n-1))-1)).bit_count()
        # Top input bit labels the sign of the cat, lower coordinates give its walls
        # bijectively once that top bit is fixed.
        p=q**j*(1+(-1)**(string>>(n-1))*c)/(2*(1+q)**(n-1))
        single[(j,p)]+=1
    weights=Counter({(0,F(1)):1})
    for _ in range(k):
        combined=Counter()
        for (i,p),a in weights.items():
            for (j,b),d in single.items():combined[(i+j,p*b)]+=a*d
        weights=combined
    states=Counter()
    masses=Counter()
    initial=0
    for (j,p),m in weights.items():
        states[j]+=m
        masses[p]+=m
        initial+=j*p*m
    assert sum(p*m for p,m in masses.items())==1
    assert sum(states.values())==2**(n*k)
    ladder=iter(sorted(states.items()))
    j,remain=next(ladder)
    final=0
    for p,m in sorted(masses.items(),reverse=True):
        while m:
            if not remain:j,remain=next(ladder)
            used=min(m,remain)
            final+=j*p*used
            remain-=used
            m-=used
    return initial-final

def work(n,q,c,k):
    u=k*(n-1)
    gap=(q*(1+c)**k-(1-c)**k)/2**k
    K=sum(q**j*min(comb(u,j),comb(u,j+1)) for j in range(u))/(1+q)**u
    return gap/(1+q),gap*K

def tail(n,a,p):
    b=p.numerator
    d=p.denominator
    return F(sum(comb(n,i)*b**i*(d-b)**(n-i) for i in range(a,n+1)),d**n)

def test():
    tests=hits=0
    for n in range(2,7):
        for q in [F(1,5),F(1,3),F(1,9),F(1,4)]:
            for c in [F(0),F(1,5),F(1,3),F(1,2),F(3,5),F(1,7)]:
                for k in range(1,6):
                    observed=sort_energy(n,q,c,k)
                    factor=(1+c)/(1-c)
                    assert (observed==0)==(q*factor**k<=1)
                    if k>=2 and q*factor**(k-1)<=1 and q*factor**k>1:
                        cycle,exact=work(n,q,c,k)
                        assert 0<cycle<=observed==exact
                        hits+=1
                    tests+=1
    print('Independent exact energy sorts',tests,'first activations at k>=2',hits)
    q,c,k=F(1,5),F(1,3),3
    print('q=1/5, coherence=1/3, three copies')
    print('copy depth test:',[q*2**i for i in range(1,4)])
    for n in [2,3,4,8,16,32]:
        a,b=work(n,q,c,k)
        assert a==F(1,54)
        print('n=%2d: one selected wall pays %.9f, optimal %.9f'%(n,a,b))
    pay=q/(1+q)*((1+c)/2)**k
    cost=1/(1+q)*((1-c)/2)**k
    print('pay',pay,'cost',cost,'conditional pay',pay/(pay+cost))
    # Independent groups of three identical copies. Pre-specified cap and threshold.
    n,g,cut=6400,420,235
    size=tail(g,cut,F(1,2))
    full=tail(n,g,pay+cost)
    power=full*tail(g,cut,pay/(pay+cost))
    print('cap=%d triples, require %d pay outcomes in first %d informative groups'%(n,cut,g))
    print('size <= %.10f, completion %.10f, power %.10f'%(size,full,power))
    assert size<F(1,100) and power>F(99,100)
    print('Thermal c=0: same cycle costs',-work(2,q,F(0),3)[0])
if __name__=='__main__':test()
