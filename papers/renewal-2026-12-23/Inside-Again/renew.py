"""Exact certificates for the tradeoff between success and remaining correlations.
The LP includes a randomised output with all n labels. Internal label h and d mod h
are never supplied to the user. Floating point is used to suggest primal and dual
points. Rational arithmetic then verifies feasibility and equality of objectives.
"""
from fractions import Fraction as Q
from levels import labels,regular,sparse,compact,counts
from scipy.optimize import linprog
def solve(hist,n,eps):
    groups=sorted(hist)
    m=len(groups)
    w=[Q(hist[h],n*n) for h in groups]
    # Variables q_{i,r} for r < h_i and absolute residuals t_{i,z} for z < n.
    ix=lambda i,z:sum(groups[:i])+z%groups[i]
    iy=lambda i,z:sum(groups)+i*n+z
    count=sum(groups)+m*n
    def row():return [Q(0)]*count
    E=[];A=[];b=[];c=row()
    for i in range(m):
        v=row()
        for z in range(n):v[ix(i,z)]+=1
        E.append(v)
        c[ix(i,0)]-=w[i]
        for z in range(n):
            for sign in (-1,1):
                u=row();u[iy(i,z)]=-1;u[ix(i,z)]+=sign
                for j in range(m):u[ix(j,z)]-=sign*w[j]
                A.append(u);b.append(Q(0))
    v=row()
    for i in range(m):
        for z in range(n):v[iy(i,z)]=w[i]/2
    A.append(v);b.append(eps)
    d=[Q(1)]*m
    z=linprog(c,A,b,E,d,method='highs')
    assert z.success
    def rational(v):return [Q(float(y)).limit_denominator(10**6) for y in v]
    X=rational(z.x)
    y=rational(z.ineqlin.marginals)
    t=rational(z.eqlin.marginals)
    dot=lambda u,v:sum(x*r for x,r in zip(u,v))
    assert min(X)>=0 and max(y)<=0
    assert all(dot(a,X)<=b0 for a,b0 in zip(A,b))
    assert all(dot(e,X)==1 for e in E)
    assert all(dot(a,y)+dot(e,t)<=ci for a,e,ci in zip(zip(*A),zip(*E),c))
    assert dot(c,X)==dot(y,b)+dot(t,d)
    return -dot(c,X),-y[-1]
def frontier(hist):
    # Each verified dual solution is an upper affine bound at every budget.
    # Intersections verified by feasible primal solutions certify the full curve.
    lines={}
    for e in [Q(1,64),Q(1,8),Q(3,16),Q(1,4),Q(3,8)]:
        v,s=solve(hist,8,e)
        lines[s]=v-s*e
    while True:
        slopes=sorted(lines,reverse=True)
        assert lines[slopes[0]]==Q(1,8) and slopes[-1]==0
        x=Q(0)
        knots=[(x,Q(1,8))]
        for a,b in zip(slopes,slopes[1:]):
            t=(lines[b]-lines[a])/(a-b)
            assert t>=x
            v,s=solve(hist,8,t)
            if v!=lines[a]+a*t:
                assert s not in lines
                lines[s]=v-s*t
                break
            knots.append((t,v))
            x=t
        else:return knots
def run():
    for p in (regular,sparse,compact):
        hist,_,P=counts(labels(p))
        w={k:Q(v,64) for k,v in hist.items()}
        # At the ceiling every conditional distribution is uniform in its congruence class.
        # The overall law can put more than 1/h at zero, so use the full L1 distance.
        prob=[sum(v*k/8 for k,v in w.items() if j%k==0) for j in range(8)]
        full=sum(v*sum(abs((Q(k,8) if j%k==0 else 0)-prob[j]) for j in range(8))/2
                 for k,v in w.items())
        print('positive lines',p,'full cost',full,'probability',P)
        assert solve(hist,8,full)[0]==P
        for eps in [Q(0),Q(1,64),Q(1,16),Q(1,8),Q(3,16),Q(1,4),Q(3,8)]:
            val,slope=solve(hist,8,eps)
            assert val<=min(P,Q(1,8)+eps*32/hist[1])
            if p==regular:assert val==min(P,Q(1,8)+eps*Q(4,7))
            print('%6s %10s'%(eps,val))
        knots=frontier(hist)
        assert knots[-1]==(full,P)
        print('vertices',' '.join('(%s,%s)'%(e,v) for e,v in knots))
    print('All primal and dual certificates matched exactly.')
if __name__=='__main__':run()
