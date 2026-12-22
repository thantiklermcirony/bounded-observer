"""Exploratory analysis of two paired readout datasets. See Design.md and Delft.md."""
import sys,math,itertools
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
from bisect import bisect_left
from hashlib import sha256
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'Adaptation'))
import replay,second
assert sha256((here/'Design.md').read_bytes()).hexdigest()=='0a0c7f82c72b06767fc1b7ea50be18a3ddf57079b67d2cb9167bed72c44cc75c'

def contrast(a,b,c,d):
    n=a+b+c+d
    return F(4*(a*(a-1)*d*(d-1)+b*(b-1)*c*(c-1)-2*a*b*c*d),n*(n-1)*(n-2)*(n-3))

def cells(x,y):
    s=Counter(zip(x,y))
    return tuple(s[k] for k in itertools.product((-1,1),repeat=2))

def check():
    for n in range(4,9):
        A=list(itertools.product((-1,1),repeat=2))
        for seq in itertools.combinations_with_replacement(A,n):
            def cmp(u,v):return (u[0]-v[0])*(u[1]-v[1])//4
            total=sum(cmp(q,w)*cmp(t,y) for q,w,t,y in itertools.permutations(seq,4))
            assert contrast(*cells(*zip(*seq)))==F(total,math.perm(n,4))

def null(c):
    a,b,c,d=c
    u=a+b;v=a+c
    n=a+b+c+d
    weights=Counter()
    for k in range(max(0,u+v-n),min(u,v)+1):
        weights[n*contrast(k,u-k,v-k,n-u-v+k)]+=math.comb(u,k)*math.comb(n-u,v-k)
    assert sum(weights.values())==math.comb(n,v)
    assert sum(x*c for x,c in weights.items())==0
    return weights

def exact_p(tabs,value):
    den=math.lcm(value.denominator,*(x.denominator for t in tabs for x in t))
    def half(tables):
        weights={0:1}
        for t in tables:
            new=Counter()
            for y,n in t.items():
                d=int(y*den)
                for x,k in weights.items():new[x+d]+=n*k
            weights=new
        return weights
    left=half(tabs[::2]);right=half(tabs[1::2])
    keys=sorted(right)
    tails=[0]*(len(keys)+1)
    for i in range(len(keys)-1,-1,-1):tails[i]=tails[i+1]+right[keys[i]]
    lim=int(value*den)
    top=sum(n*tails[bisect_left(keys,lim-x)] for x,n in left.items())
    return F(top,sum(left.values())*tails[0])

def report(rows):
    data=defaultdict(list)
    for k,x,y in rows:data[k].append((x,y))
    print('key, rows, bias, shifted, local next')
    vals=[0,0,0]
    tabs=[]
    for k,seq in sorted(data.items()):
        x,y=zip(*seq)
        n=len(seq)
        c=cells(x,y)
        v=[contrast(*c),contrast(*cells(x,y[-1:]+y[:-1])),contrast(*cells(x,x[1:]+x[:1]))]
        print(k,n,*['%.8f'%t for t in v])
        for i,t in enumerate(v):vals[i]+=n*t
        tabs.append(null(c))
    prob=exact_p(tabs,vals[0])
    print('rows',len(rows))
    print('weighted bias, P(good), log odds')
    for v in vals:
        t=v/len(rows)
        print('%.10f %.10f %.10f'%(t,(1+t)/2,math.log((1+t)/(1-t))))
    print('conditional one-sided permutation tail %.10g'%prob)

if __name__=='__main__':
    check()
    if len(sys.argv)!=3:raise SystemExit('Supply paths to 2015 and 2016 ZIP files in this order.')
    for year,rows,n in [(2015,list(replay.trials(Path(sys.argv[1]))),245),
                         (2016,list(second.parse(Path(sys.argv[2]).read_bytes())),300)]:
        print('Hensen et al.',year,'4TU.ResearchData')
        assert len(rows)==n
        report(rows)
