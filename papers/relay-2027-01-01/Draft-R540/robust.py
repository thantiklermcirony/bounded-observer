"""Optimal tolerance for subsampling. Pure rational certificates."""
from evidence import C, F, N, p, H, X, binomial, transform, integers, log, ceil

def solve(rows, rhs):
    """Gauss-Jordan over the rationals. The small systems are square."""
    n=len(rows)
    a=[list(map(F,r+[v])) for r,v in zip(rows,rhs)]
    assert len(a)==n and all(len(r)==n+1 for r in a)
    for i in range(n):
        h=next(k for k in range(i,n) if a[k][i])
        a[i],a[h]=a[h],a[i]
        a[i]=[v/a[i][i] for v in a[i]]
        for k in range(n):
            if i!=k:
                a[k]=[u-a[k][i]*v for u,v in zip(a[k],a[i])]
    return [r[-1] for r in a]

def certificate(k,fixed=False):
    y=binomial(k)
    if k==9 and not fixed:
        g=[F(u,210) for u in [210,0,105,30,105,12,138,0,112,210]]
        a,b,c=F(4,13),F(0),F(9,13)
    elif k==13 and not fixed:
        g=[F(1)]+[F(0)]*13
        a,b,c=F(0),F(0),F(1)
    elif k==8 and fixed:
        g=[F(u,504) for u in [504,299,370,211,328,0,504,0,208]]
        a,b,c=F(94,117),F(-44,819),F(23,117)
    elif k==8:
        g=[F(u,315) for u in [161,70,135,70,161,0,315,0,273]]
        a,b,c=F(1,3),F(0),F(8,45)
    else: raise ValueError((k,fixed))
    assert min(g)==0 and max(g)==1 and c>0
    row=[sum(H(k,j,t)*u for j,u in enumerate(g)) for t in X]
    residual=[v-(a+b*t+c*(t==0)) for t,v in enumerate(row)]
    assert min(residual)==0
    nodes=[t for t in X if residual[t]==0]
    assert nodes=={8:[0,1,2,3,4,6,7,12], 9:[0,1,2,3,4,6,7,10],13:list(X)}[k]
    ref=sum(u*v for u,v in zip(g,y))
    threshold=a+b*N*p+c/20
    radius=threshold-ref
    assert radius>0
    # Achieving distribution. Constrain mass, erasure rate, optional mean
    # and equality of the observed count probabilities wherever 0<g<1.
    rows=[[1]*len(nodes),[int(t==0) for t in nodes]]
    rhs=[1,F(1,20)]
    if fixed:
        rows.append(nodes)
        rhs.append(N*p)
    for j,u in enumerate(g):
        if 0<u<1:
            rows.append([H(k,j,t) for t in nodes])
            rhs.append(y[j])
    if k==13:
        for j in range(2,N+1):
            rows.append([int(j==t) for t in nodes])
            rhs.append(y[j])
    coeffs=solve(rows,rhs)
    w=[F(0)]*(N+1)
    for t,v in zip(nodes,coeffs): w[t]=v
    assert sum(w)==1 and min(w)>=0 and w[0]==F(1,20)
    if fixed: assert sum(t*w[t] for t in X)==N*p
    z=transform(k,w)
    assert sum(abs(i-j) for i,j in zip(z,y))/2==radius
    assert sum(u*v for u,v in zip(g,z))==threshold
    print(k, 'Mean fixed' if fixed else 'Mean unrestricted')
    print('  score, denominator',integers(g))
    print('  upper boundary source weights, denominator',integers(w))
    print('  outcome differences, denominator',integers([i-j for i,j in zip(z,y)]))
    print('  independent mean score',ref,'cutoff',threshold)
    print('  sharp TV radius',radius, f'{float(radius):.15f}')
    if not fixed:
        print('  sufficient blocks for 95% one-sided Hoeffding margin smaller than radius',
              int(log(20)/(2*float(radius)**2))+1)
        print('  sufficient blocks if independent reference mean holds conditionally,'
              ' split 5% error equally, half-gap margin',
              int(2*log(40)/float(radius)**2)+1)
    return radius

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable Python assertions.")
    assert certificate(8)<certificate(8,True)<certificate(9)<certificate(13)
    print('All four robustness radii attained. No floating point optimization in the certificates.')
