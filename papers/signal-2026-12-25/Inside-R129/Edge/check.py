"""Exact top-line inverse, matched false solution, positive certificate.
The operator is only constructed after the observations are supplied.
"""
from fractions import Fraction as F
from math import prod

# Pairs of (relative strength, observed highest energy). Absolute gain unknown.
samples=list(zip([F(75,1424),F(65,696),F(297,2320),F(7,44),F(1885,10032),F(105,488)],
                 [F(i,8) for i in range(1,7)]))

def solve(rows):
    n=len(rows)
    rows=[list(map(F,row)) for row in rows]
    for i in range(n):
        k=next(k for k in range(i,n) if rows[k][i])
        rows[i],rows[k]=rows[k],rows[i]
        rows[i]=[v/rows[i][i] for v in rows[i]]
        for j in range(n):
            if i!=j:
                rows[j]=[a-rows[j][i]*b for a,b in zip(rows[j],rows[i])]
    return [l[-1] for l in rows]

def recover(data,n):
    # top E0=0. Q(x)=x^n+sum_{1..n-1} q_j x^j. t P(x)=Q(x).
    if len(data)<2*n-1:raise ValueError('too few')
    rows=[[t*x**j for j in range(n)]+[-x**j for j in range(1,n)]+[x**n]
          for t,x in data[:2*n-1]]
    answer=solve(rows)
    p=answer[:n]
    q=[F(0)]+answer[n:]+[F(1)]
    return p,q

def at(p,x):return sum(u*x**i for i,u in enumerate(p))
def value(m,x):return sum(a/(x-e) for e,a in m.items())
def coeffs(q,poles):
    # coefficients of q(E)/prod(x-E) = sum c_j/(x_j-E)
    return [q(x)/prod(y-x for y in poles if y!=x) for x in poles]

def jacobi(m):
    # Orthogonalize 1, E, E^2, ... with monic recurrence.
    w=sum(m.values())
    prev={e:F(0) for e in m}
    cur={e:F(1) for e in m}
    beta2=F(0)
    result=[]
    for i in range(len(m)):
        norm=sum(m[e]*cur[e]**2 for e in m)
        a=sum(m[e]*e*cur[e]**2 for e in m)/norm
        prev,cur=cur,{e:(e-a)*cur[e]-beta2*prev[e] for e in m}
        beta2=sum(m[e]*cur[e]**2 for e in m)/norm
        result.append((a,beta2))
    assert result[-1][1]==0
    return result

def test():
    p,q=recover(samples,3)
    print('P low to high',*p,'Q low to high',*q)
    assert all(t*at(p,x)==at(q,x) for t,x in samples)
    # Find all three distinct roots by integer search for this particular input.
    roots=[F(e) for e in range(-30,1) if at(q,e)==0]
    assert len(roots)==3 and max(roots)==0
    deriv=[i*q[i] for i in range(1,len(q))]
    m={e:at(p,e)/at(deriv,e) for e in roots}
    assert min(m.values())>0
    g=sum(m.values())
    print('Recovered gain',g)
    for e in reversed(roots):print('energy',e,'weight',m[e]/g)
    for t,x in samples:
        assert 0<x<F(7,8) and value(m,x)==1/t
    print('Jacobi pairs (diagonal, next coupling squared)')
    j=jacobi(m)
    print(*['(%s,%s)'%row for row in j])
    assert j==[(-1,1),(-2,1),(-1,0)]
    for t,x in samples:
        assert (x+1-g*t)*((x+2)*(x+1)-1)-(x+1)==0

    X=[x for t,x in samples]
    def numerator(E):return -E*(E+1)**2*(E+3)**2
    c=coeffs(numerator,X)
    # After clearing the denominator a degree-5 identity needs six points.
    for x in X:
        assert numerator(x)==sum(a*prod(xi-x for xi in X if xi!=xj) for a,xj in zip(c,X))
    assert sum(a/t for a,(t,x) in zip(c,samples))==0
    print('Certificate coefficients',*c)
    # 5 shifts admit another positive six-atom measure. Same initial top.
    nodes=[F(0),F(-1,2),F(-1),F(-2),F(-3),F(-4)]
    h={e:prod(x-e for x in X[:-1])/prod(e-d for d in nodes if d!=e) for e in nodes}
    l=min(m[e]/h[e] for e in roots)/2
    alt={e:m.get(e,0)-l*h[e] for e in nodes}
    assert min(alt.values())>0
    assert all(value(alt,x)==1/t for t,x in samples[:-1])
    t,x=samples[-1]
    assert value(alt,x)!=1/t
    assert all(b>0 for a,b in jacobi(alt)[:-1])
    low,high=F(1,1000),F(100)
    for _ in range(100):
        mid=(low+high)/2
        if value(alt,mid)>1/t:low=mid
        else:high=mid
    assert value(alt,low)>=1/t>=value(alt,high)
    print('Six-site rival matches first five shifts. Last line in',
          int(low*10**10)/10**10,-int((-high)*10**10//1)/10**10)
    print('Rival masses',*[str(alt[e]) for e in nodes])
    # If the top bound is removed, a rival with a higher pole matches
    # all six. The observed branch still comes from zero in an empty gap.
    nodes=[F(2),*nodes]
    h={e:prod(x-e for x in X)/prod(e-d for d in nodes if d!=e) for e in nodes}
    l=min(-m[e]/h[e] for e in roots)/2
    gap={e:m.get(e,0)+l*h[e] for e in nodes}
    assert min(gap.values())>0 and all(e<=0 or e>=2 for e in gap)
    assert all(value(gap,x)==1/t for t,x in samples)
    x7=F(7,8)
    t7=1/value(m,x7)
    assert value(gap,x7)!=1/t7
    upper=F(1)
    assert value(gap,upper)<1/t7
    low,high=F(1,2),upper
    for _ in range(100):
        mid=(low+high)/2
        if value(gap,mid)>1/t7:low=mid
        else:high=mid
    assert value(gap,low)>=1/t7>=value(gap,high)
    print('With a higher pole, six readings match. Seventh strength',t7,'rival line in',
          int(low*10**10)/10**10,-int((-high)*10**10//1)/10**10)
    print('Seven-site masses',*[str(gap[e]) for e in nodes])
    points=X+[x7]
    c7=coeffs(numerator,points)
    assert sum(a/t for a,(t,x) in zip(c7,samples+[(t7,x7)]))==0
    assert sum(a*value(gap,x) for a,x in zip(c7,points))>0
    # Stability for the response at x1, not bare spectral mass.
    delta=F(1,4)
    bound=delta/(delta+X[1])
    for e,j in [(F(-1),2),(F(-3),4)]:
        bound*=delta**2/((X[j]-e+delta)*(X[j+1]-e+delta))
    coeff=sum(abs(a)/(x*t) for a,(t,x) in zip(c,samples))
    print('Outside-window certificate constant',bound,'line-error factor',float(coeff))
    for eps in [F(1,10**12),F(1,10**15),F(1,10**18)]:
        frac=eps*coeff*samples[0][0]/(bound*(1-eps/X[0]))
        print('line error',float(eps),'upper fraction in response outside windows',format(float(min(1,frac)),'.7g'))
    # Any finite tolerance can hide a very large, distant mass.
    eps=F(1,10**9)
    mass=10**6
    R=mass*max(1/(1/t-value(m,x+eps)) for t,x in samples)+1
    extra={**m,-R:F(mass)}
    assert all(value(extra,x)>1/t>value(extra,x+eps) for t,x in samples)
    print('Distant normalized weight',float(mass/sum(extra.values())),'every line moves below',float(eps))
    print('PASS')
if __name__=='__main__':test()
