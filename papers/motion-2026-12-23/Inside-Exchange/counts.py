"""Finite checks for R37. Standard-library Python 3.11+ with assertions enabled."""
from itertools import product
from collections import defaultdict,Counter,deque
from fractions import Fraction as F

def rows(a):
    levels={a*i+6*j+4*k:(i,j,k) for i,j,k in product(range(2),repeat=3)}
    D=defaultdict(lambda:defaultdict(Counter))
    for x,y,z,w in product(levels,repeat=4):
        c=tuple(map(sum,zip(*(levels[t] for t in (x,y,z,w)))))
        D[(x+y,z+w)][c][(y+w)%8]+=1
    return D

def classify(counters):
    def zero(k,counts):
        return all(counts[i]==counts[i+k] for i in range(k))
    def part(k):
        return all(zero(k,Counter(i%(2*k) for i in c.elements())) for c in counters)
    return 1 if not part(4) else 2 if not part(2) else 4 if not part(1) else 8


def overlap(c,k):
    v=Counter(i%(2*k) for i in c.elements())
    return F(sum((v[i]-v[i+k])**2 for i in range(k)),c.total()**2)

def check(a):
    D=rows(a)
    mass=Counter()
    groups=defaultdict(list)
    for (s,t),c in D.items():
        u=sum(c.values(),Counter())
        h=classify([u])
        assert h==classify(list(c.values()))
        mass[h]+=u.total()
        key=(s+t,h,overlap(u,2),overlap(u,1))
        groups[key].append((s,t,u.total(),c))
    assert sum(mass.values())==4096
    print('Design',a,'tuples',len(D),'all residues preserved. Masses',sorted(mass.items()))
    special=set()
    for (e,h,_,_),g in groups.items():
        if h==1 or len({w for _,_,w,_ in g})==1:continue
        assert a==7 and e in (31,37) and h==8
        special.add(e)
        counts=defaultdict(list)
        for s,t,w,c in g:
            for key,ys in c.items():
                counts[key].append((s,t,ys.total()))
                assert len(set(ys[i] for i in range(8)))==1
        assert sorted(w for _,_,w,_ in g)==[8]*4+[16]*2+[24]*2
        assert sorted(sorted(w for _,_,w in v) for v in counts.values())==[[8]*6,[16]*4]
        print('Energy',e,'dimension after projection',sum(map(len,counts.values())))
        for k in sorted(counts):
            print(' ',k,'(first,second,weight)',sorted(counts[k]))
    assert special==({31,37} if a==7 else set())
    return [sum(F(min(h*R,8)*m,4096*R*8) for h,m in mass.items()) for R in range(1,9)]

def gaps(a):
    energy=lambda v:sum(i*j for i,j in zip(v,(a,6,4)))
    few=[v for v in product(range(-2,3),repeat=3) if sum(map(abs,v))<=2 and energy(v)>0]
    assert len(set(map(energy,few)))==len(few)
    rel=[v for v in product(range(-4,5),repeat=3) if v>(0,0,0) and sum(map(abs,v))<=5 and energy(v)==0]
    assert all(sum(map(abs,v))==5 for v in rel)
    print('Gaps',a,6,4,'one-helper positive possibilities',sorted(map(energy,few)))
    print('Five-change relations',rel)
    if a==7:assert rel==[(0,2,-3),(2,-1,-2)]

def dist(x,y):return sum(abs(i-j) for i,j in zip(x,y))

def route(k,m,e):
    # Graph on occupation counts, each link represents a feasible bit move.
    rates=(7,6,4)+(3,)*m
    states=[x for x in product(range(5),range(5),range(5),*([range(2)]*m))
            if sum(i*j for i,j in zip(rates,x))==e]
    low,high=((1,2,3),(3,1,1)) if e==31 else ((1,3,3),(3,2,1))
    lengths=[]
    for extra in product(range(2),repeat=m):
        # Adjust energy to reflect an initially excited helper.
        if sum(extra):
            states=[x for x in product(range(5),range(5),range(5),*([range(2)]*m))
                    if sum(i*j for i,j in zip(rates,x))==e+3*sum(extra)]
        u,v=high+extra,low+extra
        assert u in states and v in states
        q=deque([u]); d={u:0}
        while q:
            x=q.popleft()
            for y in states:
                if y not in d and dist(x,y)<=k:
                    d[y]=d[x]+1
                    q.append(y)
        lengths.append(d.get(v))
    return lengths

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    A,B=check(7),check(9)
    assert A[1]==F(45,128) and B[1]==F(23,64)
    print('R   A restricted   B restricted   A with exchange')
    for R,(p,q) in enumerate(zip(A,B),1):
        # R36, pages 4–6, total score in scaled row units.
        slots=min(14*R,16+2*R,24,48-4*R,14 if R==8 else 100)
        improved=p+F(7,128)*(F(slots,14*R)-F(1,R))
        print(R,p,q,improved)
        if R==2:assert improved==F(93,256)
    gaps(7);gaps(9)
    for e in (31,37):
        for k,m,expect in ((2,2,None),(3,1,None),(3,2,3),(4,0,None),(4,1,2),(5,0,1)):
            v=route(k,m,e)
            print('Energy',e,'arity',k,'helpers',m,'minimum count moves',v)
            assert v==[expect]*2**m
    print('All finite checks passed.')
