"""Exact finite verifications for Latch.md. Python 3.11, no device data."""
from fractions import Fraction as F
from random import Random
from math import exp


def solve(rows, rhs):
    """Rational Gauss-Jordan elimination."""
    a = [[F(x) for x in row]+[F(y)] for row,y in zip(rows,rhs)]
    n = len(a)
    for i in range(n):
        k = next(k for k in range(i,n) if a[k][i])
        a[i],a[k] = a[k],a[i]
        x = a[i][i]
        a[i] = [y/x for y in a[i]]
        for j in range(n):
            if j!=i and a[j][i]:
                a[j] = [y-a[j][i]*z for y,z in zip(a[j],a[i])]
    return [row[-1] for row in a]


def edges(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def edge(c,i,j,value):
    assert i!=j and value>0
    c[i][j]=c[j][i]=F(value)


def stopped(c, cost, boundary):
    """Integrated cost rate cost_i / w_i up to first boundary plus terminal value."""
    I = [i for i in range(len(c)) if i not in boundary]
    a = [[sum(c[i]) if i==j else -c[i][j] for j in I] for i in I]
    b = [cost[i]+sum(c[i][j]*x for j,x in boundary.items()) for i in I]
    x = dict(zip(I,solve(a,b)))
    x.update(boundary)
    return [x[i] for i in range(len(c))]


def check(layer,w,c,r=F(1)):
    L=layer[-1]
    D={i:0 for i,j in enumerate(layer) if j==L}
    p=sum(w[i] for i in D)/sum(w)
    for i in range(len(w)):
        assert all(abs(layer[i]-layer[j])<=1 for j,x in enumerate(c[i]) if x)
        assert sum(y for j,y in enumerate(c[i]) if layer[j]==layer[i]+1)<=w[i]*r
    # First-step equations, independent of the occupation argument.
    T=stopped(c,w,D)[0]
    restore=stopped(c,w,{0:0})
    C=stopped(c,w,{i:restore[i] for i in D})[0]
    h=stopped(c,[int(i==0) for i in range(len(w))],D)
    assert C==sum(w)*h[0] and T==sum(y*z for y,z in zip(w,h))
    assert r*(1-p)*C>=L**2 and (r*T>L or L==1)
    for rho in (F(1,5),F(1,2),F(2,3),F(9,10),F(19,20)):
        lam=rho**L/(1-rho**L)
        assert r*(T+lam*(1-p)*C)>=L/(1-rho)
    return T,C,p


def line(L,p,rho):
    w=[rho**(-i) for i in range(L)]
    w.append(sum(w)*p/(1-p))
    c=edges(L+1)
    for i in range(L): edge(c,i,i+1,w[i])
    T,C,pi=check(list(range(L+1)),w,c)
    S=lambda x:sum(x**i for i in range(L))
    assert pi==p and T==sum((L-i)*rho**i for i in range(L))
    assert C==S(rho)*S(1/rho)/(1-p)
    gamma=w[L-1]/w[L]
    assert gamma==(1-p)/(p*S(rho))
    if rho==1:
        assert C==L*L/(1-p)
    else:
        assert T+rho**L/(1-rho**L)*(1-p)*C==L/(1-rho)
    # Clean-cycle probability via killed first-step equations, r normalized to 1.
    # Compare with the product expression using two tridiagonal determinants.
    def leg(path,k):
        J=path[:-1]
        z=path[-1]
        a=[[sum(c[i])+k*w[i] if i==j else -c[i][j] for j in J] for i in J]
        y=solve(a,[c[i][z] for i in J])[0]
        prev=F(0)
        det=F(1)
        num=F(1)
        for i,j in zip(J,path[1:]):
            det,prev=(sum(c[i])+k*w[i])*det-num*num*prev,det
            num=c[i][j]
        prod=F(1)
        for i,j in zip(J,path[1:]): prod*=c[i][j]
        assert y==prod/det
        return y
    path=list(range(L+1))
    for x in (F(1,100),F(1,5),F(2)):
        k=x/C
        s=leg(path,k)*leg(path[::-1],k)
        assert s<=1/(1+x)
        assert exp(-float(x))<=float(s)+1e-14
    return T,C,1/gamma


def graph(rng,L):
    layer=[0]+[j for j in range(1,L+1) for _ in range(rng.randint(1,3))]
    n=len(layer)
    c=edges(n)
    for j,y in enumerate(layer[1:],1):
        prev=[i for i in range(j) if layer[i]==y-1]
        edge(c,rng.choice(prev),j,rng.randint(1,4))
        for i in range(j):
            if y-layer[i]<=1 and rng.randrange(3)==0:
                edge(c,i,j,rng.randint(1,4))
    # Include dead ends and internal loops. Every node connects back to 0.
    w=[F(max(1,sum(x for k,x in enumerate(c[i]) if layer[k]==j+1))+rng.randint(0,2))
       for i,j in enumerate(layer)]
    check(layer,w,c)


def receipt(rng,n,uniform):
    """State 0 is launch, state 1 is b, then n buffer states."""
    I=list(range(2,n+2))
    w=[F(rng.randint(1,5)) for _ in range(n+2)]
    c=edges(n+2)
    edge(c,0,1,rng.randint(1,4))
    for i in I:
        edge(c,1,i,w[i] if uniform else rng.randint(1,5))
        if i>2: edge(c,i-1,i,rng.randint(1,4))
    k=F(rng.randint(1,3))
    d=F(rng.randint(0,2))
    upstream=[F(rng.randint(0,4),3),F(rng.randint(0,4),3)]
    W=sum(w[i] for i in I)
    J=sum(c[1][i] for i in I)
    def race(states,death,win):
        mat=[[sum(c[i])+w[i]*(death[i]+win[i]) if i==j else -c[i][j] for j in states]
             for i in states]
        return solve(mat,[w[i]*win[i] for i in states])
    # Full process until destruction or first receipt.
    whole=race(list(range(n+2)),upstream+[d]*n,[0,0]+[k]*n)[0]
    # First reach from upstream.
    reach=solve([[c[0][1]+w[0]*upstream[0],-c[0][1]],
                 [-c[1][0],sum(c[1])+w[1]*upstream[1]]],[0,J])
    # Exit transform from the entrance distribution and expected dwell.
    kill=[[sum(c[i]) if i==j else -c[i][j] for j in I] for i in I]
    tail=solve(kill,w[2:])
    for m,i in enumerate(I): kill[m][m]+=w[i]*(k+d)
    back=solve(kill,c[1][2:])
    avg=lambda x:sum(c[1][i]*v for i,v in zip(I,x))/J
    assert avg(tail)==W/J
    chi=avg(back)
    assert chi>=J/(J+W*(k+d))
    g0,gb=reach
    assert whole==g0*k/(k+d)*(1-chi)/(1-gb*chi)
    cap=g0*k*W/((k+d)*W+J*(1-gb))
    assert whole<=cap
    if uniform or gb==1: assert whole==cap
    return whole<cap


def transient_counterexample():
    # One slow, heavily weighted side branch gives a transient overshoot.
    # 0 -> F1, F2 at rates 1 and 1/1000, then F1 -> 0,R both at rate 1.
    # R -> F1 at rate 1/8. The indicated path ends in R at time 2.
    lower=(1-exp(-1.001))/1.001*(1-exp(-2))/2*exp(-2/8)
    pi=8/(1+1+1000+8)
    assert lower>.2>pi
    return lower,pi


if __name__=="__main__":
    rng=Random(524)
    total=0
    for L in (1,2,3,5,8,12):
        for p in (F(1,2),F(9,10),F(19,20)):
            for rho in (F(1),F(1,2),F(2,3),F(19,20)):
                line(L,p,rho)
                total+=1
    print(total,"exact lines with frontier equality, three clean-cycle checks each")
    jobs=0
    for L in range(2,7):
        for _ in range(20):
            graph(rng,L)
            jobs+=1
    print(jobs,"hidden networks, five supporting inequalities each")
    strict=0
    for n in range(1,6):
        for _ in range(20):
            for homogeneous in [True,False]:
                strict+=receipt(rng,n,homogeneous)
    print("200 reader races,",strict,"strict receipt losses relative to the bound")
    print("L=12, p=0.95, r=1")
    print("rho   write      cycle          mean display duration")
    for rho in [F(1),F(19,20),F(4,5),F(2,3),F(1,2)]:
        T,C,m=line(12,F(19,20),rho)
        print(f"{str(rho):<5} {float(T):9.3f} {float(C):14.3f} {float(m):13.3f}")
    lo,pi=transient_counterexample()
    print(f"Side branch at time 2 gives at least {lo:.6f}, stationary {pi:.6f}")
    print("Synthetic controller checks only.")
