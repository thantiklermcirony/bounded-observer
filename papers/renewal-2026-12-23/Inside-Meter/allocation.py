"""Energy-preserving joint clock readout. All arithmetic here is integer/rational."""
from collections import Counter,defaultdict
from itertools import product
from fractions import Fraction as F

def spectra(a):
    return sorted(a*i+6*j+4*k for i,j,k in product((0,1),repeat=3))

def single(a):
    sums=defaultdict(list)
    for i,j in product(spectra(a),repeat=2):
        sums[i+j].append(j)
    for t,S in sums.items():
        r=len(S)
        def opposite(d):
            c=Counter(y%(2*d) for y in S)
            return sum((c[j]-c[j+d])**2 for j in range(d))
        yield t,r,opposite(4)==0,F(opposite(2),r*r),F(opposite(1),r*r)

def groups(a):
    g=defaultdict(list)
    for (s,u,z,x,y),(t,v,k,p,q) in product(single(a),repeat=2):
        h=1 if not (z or k) else 2 if x*p else 4 if y*q else 8
        g[(s+t,h,x*p,y*q)].append((u*v,s,t))
    return g

def table(a):
    g=groups(a)
    hist=Counter()
    for (t,h,_,_),rows in g.items():
        hist[h]+=sum(w for w,_,_ in rows)
        if h>1 and len(set(w for w,_,_ in rows))>1:
            assert a==7 and t in [31,37] and h==8
            assert sorted(w for w,_,_ in rows)==[8]*4+[16]*2+[24]*2
    return hist

weights=[3,3,2,2,1,1,1,1]
# Maximize the sum of the largest token in each row. Each list determines a permutation.
def plan(R):
    by={}
    for t in [1,2,3]:
        by[t]=[u for u in product(range(9),repeat=3)
               if sum(u)<=8 and sum((i+1)*z for i,z in enumerate(u))==R*t]
    end=(4*R,2*R,2*R)
    best={(0,0,0):(0,[])}
    for t in weights:
        d={}
        for last,(cost,order) in best.items():
            for row in by[t]:
                nxt=tuple(i+j for i,j in zip(last,row))
                if any(i>j for i,j in zip(nxt,end)):continue
                slots=sorted([k for k,n in enumerate(row,1) for _ in range(n)],reverse=True)
                score=cost+slots[0]
                if score>d.get(nxt,(-1,[]))[0]:
                    d[nxt]=(score,order+[slots+[0]*(8-len(slots))])
        best=d
    score,rows=best[end]
    assert [sum(r) for r in rows]==[t*R for t in weights]
    assert sorted(sum(rows,[]))==sorted([t if j<R else 0 for t in weights for j in range(8)])
    # Linear bounds on the common answer averaged over hidden offsets.
    upper=min(14*R,16+2*R,24,48-4*R,14 if R==8 else 100)
    assert score==upper
    return score,rows

def base(a,R):
    return sum(F(w,4096*8)*min(F(8,R),h) for h,w in table(a).items())

def sharp(a,R):
    correction=F(7,128)*F(plan(R)[0]-14,14*R) if a==7 else 0
    return base(a,R)+correction

if __name__=='__main__':
    for a in [7,9]:
        print('Rates',a,6,4,'levels',spectra(a),'h masses out of 4096',sorted(table(a).items()))
        for (t,h,x,y),bucket in groups(a).items():
            if h==8 and len(set(w for w,_,_ in bucket))>1:
                print('Energy',t,'(weight, first, second)',sorted(bucket))
    print('R  A baseline   A sharp   B sharp    A-B')
    for R in range(1,9):
        print(R,base(7,R),sharp(7,R),sharp(9,R),sharp(7,R)-sharp(9,R))
    for R in range(1,9):
        s,rows=plan(R)
        print('R',R,'F',s,'output rows, first slot correct')
        print(' '.join(''.join(map(str,r)) for r in rows))
