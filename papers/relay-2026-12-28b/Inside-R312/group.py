"""R312. Regrouping and exact memory of the three-length rule. Standard library only."""
from fractions import Fraction as F
from itertools import permutations
from math import exp, log
from random import Random

assert __debug__

def pair(a,b,r,s,v):
    d = log(a/b)
    w = 1/(1+exp(-r*d-v*d**3))
    length = (a*b)**0.5 if s==0 else ((a**s+b**s)/2)**(1/s)
    return w,length*exp(v*d**4/100)

def group(seq,lengths,r,s,v=0):
    a,b,c,d = seq
    x,u = pair(lengths[a],lengths[b],r,s,v)
    y,h = pair(lengths[c],lengths[d],r,s,v)
    z,L = pair(u,h,r,s,v)
    return {a:z*x,b:z*(1-x),c:(1-z)*y,d:(1-z)*(1-y)}, L

def read(output,clocks):
    w,length = output
    return sum(w[i]*clocks[i] for i in range(4))/length

def defect(r,s,x,v=0):
    ll = [1+x,1-x,1,1]
    a,_ = group((0,1,2,3),ll,r,s,v)
    b,_ = group((0,2,1,3),ll,r,s,v)
    return log((a[0]*b[2])/(a[2]*b[0]))/x**2,4*((a[0]-a[2])-(b[0]-b[2]))/x**2

def hidden(j,n,x):
    gap = 1/(1-x)**3+1/(1+x)**3-2
    return 1+gap*j/n

def joined(j,n,x):
    return 1+1/(1+hidden(j,n,x))

def replay():
    rng=Random(312)
    print('r s | normalized mixed beta | log contrast / x^2 | lapse test | limit')
    for r,s in [(-1,-1),(0,-2),(-3,1),(1,-3),(0,1),(-2,0)]:
        d,m = defect(r,s,1e-4)
        print(f'{r:2} {s:2}     {-r-1:3}                  {d:9.5f}      {m:9.5f}  {r*(s-r)/2:9.5f}')
        assert abs(d-r*(s-r)/2)<2e-6 and abs(m-r*(s-r)/2)<.001
    trials = 0
    for r,s in [(-3,1),(-1,-1),(0,-2),(1,-3),(-2,0),(2,2),(0,0)]:
        for v in [0,0.25]:
            for _ in range(12):
                p=[rng.uniform(-1,1) for _ in range(4)]
                q=[rng.uniform(-1,1) for _ in range(4)]
                avg=lambda values:sum(values)/4
                pq=avg([u*w for u,w in zip(p,q)])
                qq=avg([w*w for w in q])
                expected=pq+qq-(r+1)*(pq-avg(p)*avg(q))-(s+1)/2*(qq-avg(q)**2)
                h=.0002
                for seq in permutations(range(4)):
                    def energy(u):
                        return read(group(seq,[1-u*z for z in q],r,s,v),[1+u*z for z in p])
                    calc=((energy(h)+energy(-h))/2-1)/h**2
                    assert abs(calc-expected)<2e-6
                    if not v and (r==s or r==0):
                        direct=energy(0.2)
                        L=[1-0.2*z for z in q]
                        N=[1+0.2*z for z in p]
                        L_eff=exp(avg([log(z) for z in L])) if s==0 else avg([z**s for z in L])**(1/s)
                        expected_w=avg([u*z**r for u,z in zip(N,L)])/avg([z**r for z in L])/L_eff
                        assert abs(direct-expected_w)<1e-12
                    trials+=1
    print(trials,'central second variations passed, including non-power functions and all permutations.')
    X=F(1,4)
    total=0
    for n in range(1,65):
        groups={}
        for plus in range(n+1):
            for minus in range(n-plus+1):
                zero=n-minus-plus
                j=min(plus,minus)
                d=plus-minus
                mean=1+X*d/n
                wt=(plus/(1+X)**3 + minus/(1-X)**3 + zero)/n
                assert j<=n//2
                assert j+max(0,d)==plus and j+max(0,-d)==minus
                assert (mean,j) not in groups
                groups[mean,j]=wt
                if not d:
                    assert wt==hidden(j,n,X)
                total+=1
        rr={joined(j,n,X) for j in range(n//2+1)}
        assert len(rr)==n//2+1
    print(total,'exact count triples. n=1..64 attain the bound.')
    print('n=16, x=1/4. All visible clocks and lengths equal one before merging.')
    for j in (0,1,4,8):
        print('pairs',j,'hidden weight',str(hidden(j,16,X)),'after merge',str(joined(j,16,X)),f'{float(joined(j,16,X)):.8f}')

if __name__=='__main__':
    replay()
