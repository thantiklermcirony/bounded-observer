"""Upper limit on benefit under a specified decision and agreement assumption."""
from fractions import Fraction as F
from math import sqrt, log
from itertools import product
from argparse import ArgumentParser
def bounds(control, wear, k=0, target=5):
    # k and target are integer percentage points. Rates in output are fractions.
    if len(control)!=3 or len(wear)!=5: raise ValueError("Expected 3 and 5 counts")
    if any(type(v) is not int or not 0<=v<=10**7 for v in (*control,*wear)):
        raise ValueError("Use whole counts from 0 to 10000000")
    if not (sum(wear) and sum(control)):raise ValueError("Two nonempty rosters required")
    if any(type(v) is not int or not 0<=v<=100 for v in (k,target)):
        raise ValueError("Use whole percentage points from 0 to 100")
    n,m=sum(control),sum(wear)
    g,h,_=(F(j,n) for j in control)
    a,b,c,d,_=(F(j,m) for j in wear)
    k,t=F(k,100),F(target,100)
    lo=max(0,a-k)+h-1
    hi=min(1,1-b+k)-g
    raw=1-b-g+k
    eps=sqrt(.5*(1/n+1/m)*log(20))
    upper=min(1.,float(raw)+eps)
    return dict(low=lo,high=hi,raw=raw,margin=eps,upper=upper,
                exclude=upper+1e-12<float(t))
def show(c,w,k,t):
    r=bounds(c,w,k,t)
    print('No device',c,'wear',w,'sensitivity',k,'target',t,'points')
    print('Plug-in range %.3f to %.3f points'%(100*r['low'],100*r['high']))
    print('Upper limit with one-sided 95%% allowance %.3f points. %s'%(
       100*r['upper'],'Target excluded under assumptions.' if r['exclude'] else 'Inconclusive.'))
def test():
    checks=0
    for n in range(1,9):
        for a,b,c in product(range(n+1),repeat=3):
            d=n-a-b-c
            if d<0:continue
            for k in range(0,101,25):
                # Find all attainable active successes on a grid of 4*n units.
                cells=[4*x for x in (a,b,c,d)]
                budget=(4*n*k)//100
                lower=max(0,cells[0]-budget)
                higher=min(4*n,4*n-cells[1]+budget)
                reachable={cells[0]-lost+won+x for lost in range(cells[0]+1)
                    for won in range(cells[1]+1) if lost+won<=budget
                    for x in range(1+cells[2]+cells[3])}
                assert reachable==set(range(lower,higher+1))
                z=bounds((2,1,0),(a,b,c,d,0),k)
                assert (z['low'],z['high'])==(F(lower,4*n)-F(2,3),F(higher,4*n)-F(2,3))
                checks+=1
    print('Sharp agreement and sensitivity intervals checked on',checks,'small tables')
    for n in range(1,8):
        for x,y in product(range(n+1),repeat=2):
            if x+y>n:continue
            empty=n-x-y
            for k in (0,25,100):
                inc=bounds((y,x,empty),(x,y,0,0,empty),k)
                options=[bounds((y+u,x+empty-u,0),(x+v,y+empty-v,0,0,0),k)
                         for u,v in product(range(empty+1),repeat=2)]
                assert inc['low']==min(r['low'] for r in options)
                assert inc['high']==max(r['high'] for r in options)
    print('Missing-cell completions checked')
    for c,w in [((0,0,0),(1,1,1,1,1)),((1,1,1),(0,0,0,0,0)),
                ((1,0,-1),(1,1,1,1,1)),((1,2,0),(0,1,1,1,1.2))]:
        try:bounds(c,w)
        except ValueError:continue
        raise AssertionError
    for j,k,w in [(1,0,(45,25,25,5,0)),(4,0,(45,25,25,5,0)),
                  (4,0,(65,5,5,25,0)),(4,3,(45,25,25,5,0)),(4,0,(45,17,25,5,8))]:
        show((80*j,20*j,0),tuple(j*x for x in w),k,5)
    print('PASS')
if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('--control',nargs=3,type=int,metavar=('YES','NO','UNKNOWN'))
    p.add_argument('--wear',nargs=5,type=int,metavar=('AGREE_Y','AGREE_N','DIFF_Y','DIFF_N','UNKNOWN'))
    p.add_argument('--k',type=int,default=0)
    p.add_argument('--target',type=int,default=5)
    a=p.parse_args()
    if a.control is None and a.wear is None:test()
    elif a.control is None or a.wear is None:p.error('Both rosters required')
    else:
        try:show(tuple(a.control),tuple(a.wear),a.k,a.target)
        except ValueError as e:p.error(str(e))
