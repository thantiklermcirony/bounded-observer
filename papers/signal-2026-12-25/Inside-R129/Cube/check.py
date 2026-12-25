"""R129. Rational certificates for three pairs of relative phases.
Standard-library Python. The positive real exponent theorem is in Cube.lean.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt

def gap(p, x, y):
    if not x < y < p:
        raise ValueError('Expected ordered phase pair below separator')
    return 1/(p-y) - 1/(p-x)

def margins(rows, q):
    """Exactly three pairs ((lower, upper), (lower, upper)) of phase boxes.
    Values must be fractions or integers. Positive results in both entries
    exclude every log-slope model. A failed separation is inconclusive.
    """
    if len(rows) != 3 or any(len(row)!=2 for row in rows):
        raise ValueError('Three pairs required')
    q=F(q)
    for (l,h),(k,z) in rows:
        if not l <= h < k <= z < q:
            raise ValueError('Unordered boxes or separator inside data')
    for ((_,h),(_,z)),((l,_),(k,_)) in zip(rows,rows[1:]):
        if h >= l or z >= k:
            raise ValueError('Uncertified background ordering')
    def low(i):
        return gap(q,rows[i][0][1],rows[i][1][0])
    upper=gap(q,rows[1][0][0],rows[1][1][1])
    return low(0)-upper,low(2)-upper

def root_box(t,err):
    # Enclose 1 - 1/sqrt(t) to absolute 10^-12 before adding uncertainty.
    t=F(t)
    m=10**12
    n=isqrt(m*m*t.denominator//t.numerator)
    assert n*n*t<=m*m<(n+1)**2*t
    return (1-F(n+1,m)-err,1-F(n,m)+err)

def certify(a,b,c,err,q):
    rows=[(root_box(x,err),root_box(x+a,err)) for x in [1,1+b,1+b+c]]
    q=F(q)
    low,high=margins(rows,q)
    assert min(low,high)>0
    print('loads',a,b,c,'error',err,'separator',q,
          'gaps >',int(10**6*low),int(10**6*high),'millionths')
    # The monotonic bounds hit the worst corners exactly, including when
    # the phase intervals have been widened independently at duplicate nodes.
    endpoints=[(gap(q,i,j)-gap(q,k,l),gap(q,s,t)-gap(q,k,l))
               for i,j,k,l,s,t in product(*(B for R in rows for B in R))]
    assert [min(d) for d in zip(*endpoints)]==[low,high]

def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for loads,err,q in [
        ((1,1,1),'0.001','0.774'),
        ((4,5,6),'0.0024','0.860'),
        ((1,2,4),'0.002','0.805'),
        ((F(1,2),)*3,'0.0004','0.740'),
        ((F(9,20),)*3,'0.00035','0.735')]:
        certify(*loads,F(err),F(q))
    # A 2-switch countermodel. sqrt at 1,25,49 vs log at 1,15/2,14.
    p=F(12,13)
    r=F(13,2)
    for n in range(3):
        t=1+24*n
        v=p*(1-1/(1+n*r))
        assert v<1 and (1-v)**2*t==1
    print('Two switches coincide at 0, 4/5, 4/5, 6/7')
    # An untracked load at each state lets the log slope copy every reading
    # at the wrong pole scale. For normalized pole 1 it requires the apparent
    # increment sqrt(x+a)-sqrt(x), which strictly decreases across backgrounds.
    for a,b,c in product(range(1,10),repeat=3):
        inc=[]
        for x in (1,1+b,1+b+c):
            vals=[]
            for t in (x,x+a):
                lo,hi=root_box(t,0)
                X,Y=1/(1-lo),1/(1-hi)
                assert X>0 and X*X<=t<=Y*Y
                vals.append((X,Y))
            (l,h),(k,z)=vals
            inc.append((k-h,z-l))
        assert inc[0][0]>inc[1][1] and inc[1][0]>inc[2][1] and inc[2][0]>0
    print('729 varying-increment countermodels')
    # A valid log model cannot pass the exclusion certificate.
    count=0
    for a,b,c in product(range(1,7),repeat=3):
        v=lambda t: 1-1/F(t)
        rows=[((v(x),)*2,(v(x+a),)*2) for x in (1,1+b,1+b+c)]
        for k in (F(1,2),F(1),F(2)):
            q=v(1+a+b+c)+k*(1-v(1+a+b+c))
            assert min(margins(rows,q))<=0
            count+=1
    print(count,'log model controls retained')
    print('PASS')

if __name__=='__main__':
    main()
