"""Exact primal and dual certificates for R533-Prior.md. Python standard library.
The information quantities are exact weighted log sums, decimals only for display.
One input is chosen uniformly. Orders for input and full output are 3,13,7,8
and 3,7,8,13 respectively. '-' declines before the probe.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import log2

p = [[9,6,6,0],[0,3,3,9],[6,9,1,3],[6,1,9,3]]
full = [(8,'111 000 111 111'),(14,'110 001 110 001'),(14,'101 010 010 101')]
partial = [(3582570,'101 000 - 101'),(10866286,'- 000 - 101'),
           (6382539,'111 000 111 111'),(5289893,'111 000 - -'),
           (61615148,'110 001 110 001'),(12263564,'111 - 111 101')]
def swap(w):
    return w if w=='-' else w[0]+w[2]+w[1]
partial=partial+[(wt,' '.join(swap(row.split()[i]) for i in [0,1,3,2])) for wt,row in partial]
def factors(i,w,r):
    if r==1:
        if w=='-':return F(0)
        a,b,c=map(int,w)
        return [a*F(6,49)*F(7,4)**(b+c),
                (1-a)*F(3,8)*F(4,7)**(b+c),
                b*F(3,14)*F(5,3)**a*F(7,20)**c,
                c*F(3,14)*F(5,3)**a*F(7,20)**b][i]
    A,B,C,D,E,G,H,J,K,L=[F(n,10**8) for n in
        [16893046,136191782,28712213,84788529,24344663,116262585,70581191,23006940,20385591,19977113]]
    if w=='-':return [J,K,L,L][i]
    a,b,c=map(int,w)
    return [a*A*B**(b+c),(1-a)*C*D**(b+c),b*E*G**a*H**c,c*E*G**a*H**b][i]

def ln_interval(x):
    # ln(x) = 2*atanh((x-1)/(x+1)), with a geometric tail bound.
    z=(x-1)/(x+1)
    assert abs(z)<F(1,2)
    s=2*sum(z**i/i for i in range(1,65,2))
    e=2*abs(z)**65/(65*(1-z*z))
    return s-e,s+e

def bounds(terms):
    lo=hi=F(0)
    for w,x in terms:
        assert w>0 and isinstance(x,F)
        a,b=ln_interval(x)
        lo+=w*a
        hi+=w*b
    a,b=ln_interval(F(2))
    assert lo>0
    return lo/b,hi/a

def certify(r,table):
    words=[''.join(w) for w in product('01',repeat=3)]
    def posterior(choices):
        return [max(factors(i,w,r) for w in choices|{'-'}) for i in range(4)]
    cap=max(sum(posterior({u,v})) for u,v in combinations_with_replacement(words,2))
    tight=0
    for u,v in combinations_with_replacement(words,2):
        total=sum(posterior({u,v}))/cap
        assert total<=1
        tight+=int(total==1)
    print('Rate',r,'pairs checked 36, tight after normalization',tight,'cap',cap)
    codes=[row.split() for _,row in table]
    masses=[[wt*factors(i,w,r) for i,w in enumerate(row)] for (wt,_),row in zip(table,codes)]
    # Normalize within each row and word to give the desired rational joint probabilities.
    desired=[{'111':3,'110':3,'101':3},{'000':3,'010':3,'001':3},
             {'111':1,'110':5,'010':3},{'111':1,'101':5,'001':3}]
    for i in range(4):
        for word,num in list(desired[i].items())+[('-',0)]:
            scale=(1-r)/4 if word=='-' else num*r/36
            idx=[j for j,row in enumerate(codes) if row[i]==word]
            total=sum(masses[j][i] for j in idx)
            if not scale:
                assert not total
                continue
            assert total>0
            for j in idx:
                masses[j][i]*=scale/total
    kept=[0]*4
    hits=[[0]*4 for _ in range(4)]
    assert all(sum(t[i] for t in masses)==F(1,4) for i in range(4))
    primal=[];dual=[]
    for weights,row in zip(masses,codes):
        assert len(set(row)-{'-'})<=2
        total=sum(weights)
        for i,(joint,w) in enumerate(zip(weights,row)):
            primal.append((joint,4*joint/total))
            dual.append((joint,4*factors(i,w,r)/cap))
            if w=='-':continue
            kept[i]+=joint
            for j,digit in enumerate([*map(int,w),1-int(w[0])]):
                hits[i][j]+=digit*joint
    assert kept==[r/4]*4
    assert all(hits[i][j]==r*p[i][j]/36 for i in range(4) for j in range(4))
    lo=bounds(dual)[0];hi=bounds(primal)[1]
    assert lo<=hi and hi-lo<F(1,10**6)
    if r==1:
        assert cap==1 and primal==dual
        assert [sum(t) for t in masses]==[F(2,9),F(7,18),F(7,18)]
    n=10**10
    print('  All 16 cells matched. Rational bounds for minimum bits:')
    assert (lo*n).denominator>1
    print(f'  {lo*n//1}/{n} < minimum < {hi*n//1+1}/{n}')
    return float(hi)

def d(x,y):
    return x*log2(x/y)+(1-x)*log2((1-x)/(1-y))
for r,rows in [(F(9,10),partial),(F(1),full)]:
    cost=certify(r,rows)
    b=F(1,2)-5*r/18
    u=r/3
    v=8*r/9
    assert (u+1-v)/2==b
    # With two probes use diagonal {11,00} for the first two rows,
    # or {10,01} for the last two, with on-list probabilities u and v.
    for i,h in enumerate([u,u,v,v]):
        on=['11','00','10','01'][i]
        offresponses=[('10',F(1,2)),('01',F(1,2))] if i<2 else [('11',F(1))]
        for j in [0,1]:
            yes=h*int(on[j])+(r-h)*sum(weight*int(w[j]) for w,weight in offresponses)
            assert yes/r==F(p[i][j+1],9)
    two=(d(u,b)+d(v,1-b))/2
    score=d(11*r/18,F(1,2))
    print(f'  Two probes {two:.13f} bits, score alone {score:.13f} bits')
    if r==1:
        assert abs(cost-two-F(4,9)*d(F(5,8),F(1,2)))<1e-12
