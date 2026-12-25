"""Classify reaction rosters directly from the incidence rows. Exact arithmetic."""
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement
from collections import Counter

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def profiles(labels,rows):
    # Assign one unknown additive scalar to every label. Compute a basis
    # of solutions using only the announced reactions.
    n=len(labels)
    m=[[Q(d==s)-sum(Q(u==s) for u in sons) for s in labels] for d,*sons in rows]
    p=[]
    for j in range(n):
        r=next((k for k in range(len(p),len(m)) if m[k][j]),None)
        if r is None: continue
        m[len(p)],m[r]=m[r],m[len(p)]
        x=m[len(p)][j]
        v=m[len(p)]=[w/x for w in m[len(p)]]
        for k,row in enumerate(m):
            if k!=len(p) and row[j]:
                m[k]=[a-row[j]*b for a,b in zip(row,v)]
        p.append(j)
    f=[j for j in range(n) if j not in p]
    out={s:tuple(-m[p.index(i)][j] if i in p else Q(i==j) for j in f)
         for i,s in enumerate(labels)}
    for parent,*sons in rows:
        assert all(a==sum(out[t][j] for t in sons) for j,a in enumerate(out[parent]))
    return out,len(f)

def positive(vs):
    # Fourier-Motzkin for the strict, homogeneous system dot(v,t)>0.
    vs=set(vs)
    while vs:
        if any(not any(v) for v in vs):return False
        hi=[v for v in vs if v[-1]>0]
        lo=[v for v in vs if v[-1]<0]
        vs={v[:-1] for v in vs if not v[-1]} | {
            tuple(a/u[-1]-b/v[-1] for a,b in zip(u[:-1],v[:-1]))
            for u in hi for v in lo}
    return True

def classify(allow_same):
    alphabet='xyzwAC'
    pairs=(combinations_with_replacement if allow_same else combinations)(alphabet,2)
    counts=Counter()
    distinct=Counter()
    for triple in combinations(pairs,3):
        rows=[('A','x','y'),('C','z','w')]+[('B',*pair) for pair in triple]
        p,d=profiles(alphabet+'B',rows)
        full=len(set(sum(triple,())))==6
        if not positive(p.values()):label='no positive energy'
        elif len(set(p.values()))<7:label='forced duplicate'
        else:
            label='survives'
            if full:
                assert d==2
                u,v=sorted(next(s for s in pair if s!=k) for k in 'AC' for pair in triple if k in pair)
                if u not in 'xy':u,v=v,u
                assert u in 'xy' and v in 'zw'
                u2,=set('xy')-{u}
                v2,=set('zw')-{v}
                assert p[v2]==tuple(2*z for z in p[u]) and p[u2]==tuple(2*z for z in p[v])
                print('B pairings',' '.join(''.join(pair) for pair in triple),'force',v2+'=2'+u,u2+'=2'+v)
        counts[label]+=1
        if full:distinct[label]+=1
    print('Total',sum(counts.values()),dict(sorted(counts.items())))
    print('All six used',dict(sorted(distinct.items())))
    return counts

if __name__=='__main__':
    print('Two different daughters required')
    a=classify(False)
    print('Permit identical daughters in a pair')
    b=classify(True)
    assert sum(a.values())==455 and a['survives']==4
