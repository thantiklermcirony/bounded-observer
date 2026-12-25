"""Exact partial identification plus a one-sided design-based certificate.
Only synthetic examples run here. Standard library, no stored records.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt, log

def planes(n,t,f,q,g,r):
    """n mass, t/f cue success/failure, q/g quiet success/failure.
    All four entries require endorsement. r is the target difference."""
    if not (0<=r<=1 and min(t,f,q,g)>=0 and max(t+f,q+g)<=n):
        raise ValueError('Incompatible margins or target')
    return (t+g-n-r*(t+f+q+g-n), -f-r*q, -q-r*f, -f-r*(t+f), -q-r*(q+g))

def sharp(groups,r):
    """Worst possible sum of retained success differences minus r times overlap.
    Strictly positive iff all tables force positive overlap and beat r."""
    return sum(max(planes(*row,r)) for row in groups)

def witness(n,t,f,q,g):
    """One coupling attaining the lower envelope for every r between 0 and 1."""
    lo=max(0,t+f+q+g-n)
    hi=min(t+f,q+g)
    w=min(hi,max(lo,f,q))
    x=max(0,w-f)
    y=min(w,q)
    z=min(x,y)
    return (z,x-z,t-x, y-z,w-x-y+z,f-w+x, q-y,g-w+y,n-t-f-q-g+w)

def measures(table):
    a,b,c,d,e,h,i,j,k=table
    return (sum(table),a+b+c,d+e+h,a+d+i,b+e+j),b-d,a+b+d+e

def audit_exact():
    """All nonnegative integer 3x3 tables through total mass 8."""
    num=cases=0
    for n in range(1,9):
        worst={}
        for cuts in combinations(range(1,n+9),8):
            table=tuple(v-u-1 for u,v in zip((0,)+cuts,cuts+(n+9,)))
            row,z,w=measures(table)
            num+=1
            if row not in worst:
                worst[row]=[5*n]*6
            for j in range(6):
                worst[row][j]=min(worst[row][j],5*z-j*w)
        assert len(worst)==((n+2)*(n+1)//2)**2
        for row,scores in worst.items():
            cases+=1
            T=witness(*row)
            v,z,w=measures(T)
            assert v==row and min(T)>=0
            for j,bound in enumerate(scores):
                p=planes(*row,F(j,5))
                assert 5*max(p)==bound==5*z-j*w
                assert (bound>0)==(p[0]>0)
    print(num,'integer tables,',cases,'distinct margins,',6*cases,'sharp minima verified')

def weights(r):
    """Each line is a constant plus one potential cue and one quiet score.
    Each score vector is in S,F,C order."""
    return [(r-1,(1-r,-r,0),(-r,1-r,0)),
            (0,(0,-1,0),(-r,0,0)),
            (0,(0,-r,0),(-1,0,0)),
            (0,(-r,-1-r,0),(0,0,0)),
            (0,(0,0,0),(-1-r,-r,0))]

def one_line(line,arm,outcome):
    """Worst completion for '?' under the arm actually assigned."""
    k,a,b=line
    ma=(max(a)+min(a))*F(1,2)
    mb=(max(b)+min(b))*F(1,2)
    if arm not in ('cue','quiet') or outcome not in ('S','F','C','?'):
        raise ValueError('Unexpected code')
    s,m=(a,ma) if arm=='cue' else (b,mb)
    v=min(s) if outcome=='?' else s['SFC'.index(outcome)]
    return k+ma+mb+2*(v-m)

def lower_bound(rows,plan,n,r,alpha=.05):
    """rows list of (baseline label, arm, observed outcome), one per slot.
    plan maps each label to its locked line number 1..5. No human data supplied.
    This function cannot validate randomization, prespecification or safety."""
    if (len(rows)!=n or n<=0 or not 0<alpha<1 or not 0<=r<=1
        or any(j not in range(1,6) for j in plan.values())):
        raise ValueError('Invalid roster, level, target or line')
    lines=weights(r)
    total=sum(one_line(lines[plan[h]-1],a,y) for h,a,y in rows)
    return float(total/n)-sqrt(2*log(1/alpha)/n)

def replay():
    # Two hidden population tables, in S,F,C order on both axes.
    for cells in [(7,0,4, 2,3,0, 0,4,0), (5,6,0, 0,1,4, 4,0,0)]:
        margins,z,w=measures(cells)
        assert margins==(20,11,5,9,7) and w==12
        print('Identical margins',margins,'stable effect',F(z,w))
    strata=[(10,8,1,2,7),(10,1,1,1,1)]
    pooled=[tuple(sum(s) for s in zip(*strata))]
    r=F(1,5)
    assert sharp(pooled,r)/20==F(-13,100)
    assert sharp(strata,r)/20==F(11,100)
    assert sharp(strata,F(4,9))==0
    print('Score per slot at target 1/5, pooled',sharp(pooled,r)/20,
          'stratified',sharp(strata,r)/20)
    print('Worst stable effect with strata 4/9, attained by')
    for row in strata:
        print('  ',witness(*row))
    for d in (F(0),r,F(1)):
        for i,(k,u,v) in enumerate(weights(d)):
            for x,y in product(range(3),repeat=2):
                tuple1=(1,int(x==0),int(x==1),int(y==0),int(y==1))
                target=planes(*tuple1,d)[i]
                a=one_line((k,u,v),'cue','SFC'[x])
                b=one_line((k,u,v),'quiet','SFC'[y])
                assert a+b==2*target and abs(a-target)<=1 and abs(b-target)<=1
                assert one_line((k,u,v),'cue','?')<=a
                assert one_line((k,u,v),'quiet','?')<=b
    print('135 individual assignment checks passed')
    # Demonstrate a fair-coin draw. A fixed synthetic roster is only
    # an illustration. The printed string contains no scientific observations.
    from random import Random
    rng=Random(129)
    plan={'A':1,'B':2}
    rows=[]
    for h,row in zip('AB',strata):
        for j,count in enumerate(witness(*row)):
            x,y=divmod(j,3)
            for _ in range(500*count):
                cue=rng.getrandbits(1)
                rows.append((h,'cue' if cue else 'quiet','SFC'[x if cue else y]))
    complete=lower_bound(rows,plan,10000,r)
    masked=[(h,a,y if j%4 else '?') for j,(h,a,y) in enumerate(rows)]
    missing=lower_bound(masked,plan,10000,r)
    assert complete>0>=missing
    print('Synthetic one-sided 95%% lower score per slot %.5f'%complete)
    print('With 25 percent masked %.5f'%missing)
    for bad in [rows[:-1],rows[:-1]+[('A','cue','invalid')]]:
        try: lower_bound(bad,plan,10000,r)
        except ValueError: continue
        raise AssertionError('Invalid input accepted')
    audit_exact()
    print('PASS')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    replay()
