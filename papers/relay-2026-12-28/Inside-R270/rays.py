"""R270. Held-out predictions, negative controls and a hidden-mixture inversion."""
from math import sqrt, isclose, tanh, cosh, sinh, log
from fractions import Fraction as Q
from random import Random
rng=Random(270)
def close(a,b):
    assert isclose(a,b,rel_tol=2e-8,abs_tol=2e-8),(a,b)
def data(T,X,i,j):
    u,v=tanh(i),tanh(j)
    return ((X-v*T)/(u-v)/cosh(i),(X-u*T)/(u-v)/cosh(j),2*(u-v)/((1+u)*(1-v)))
def solve(p,q,r,s):
    z=q+r
    assert z>p+s and min(p,q,r,s)>0
    C=(z*z-p*p-s*s)/(2*p*s)
    A=(p+s*C)/z
    B=(s+p*C)/z
    t=p*A-q
    x=p*sqrt(A*A-1)
    S=(r*p*p+q*s*s)/z-q*r
    close(S,t*t-x*x)
    close(r-s*B,t)
    close(x,s*sqrt(B*B-1))
    return t,x,S,A,B,C
def hit(c):
    return 1-(1/(c+sqrt(c*c-1)))**2
def mixture_mass(P,S):
    ans=0.
    for a,b,m in P:
        assert S<(a-b)**2
        c=(a*a+b*b-S)/(2*a*b)
        ans+=m*(1+c/sqrt(c*c-1))/2
    return ans
def invert(P):
    lo=-1.
    while mixture_mass(P,lo)>1:lo*=2
    hi=min((a-b)**2 for a,b,_ in P)
    for _ in range(75):
        mid=(lo+hi)/2
        if mid in (lo,hi):break
        if mixture_mass(P,mid)>1:hi=mid
        else:lo=mid
    return (lo+hi)/2

def main():
    kinds=[0,0,0]
    for row in range(3000):
        # In the middle-ray rest frame, choose arbitrary ordered gaps.
        i=rng.uniform(.14,.75)
        k=-rng.uniform(.14,.75)
        l=k-rng.uniform(.12,.44)
        X=rng.uniform(.25,3)
        T=X*[rng.choice([-1,1])*rng.uniform(1.01,1.12),
             rng.choice([-1,1]),rng.uniform(-.95,.95)][row%3]
        # Ensure all rays can meet after both launches.
        if max(T*tanh(w) for w in (i,k,l))>=X:continue
        kinds[row%3]+=1
        # The generator uses an unrelated frame.
        boost=rng.uniform(-.55,.55)
        td=T*cosh(boost)+X*sinh(boost)
        xd=X*cosh(boost)+T*sinh(boost)
        P=[]
        for m,n,h in [(i,0,.1),(0,k,.2),(i,k,.3),(0,l,.4)]:
            a,b,K=data(td,xd,m+boost,n+boost)
            P.append((a,b,K*h))
        (p,q,K1),(r,s,K2),(e,f,K3),(g,j,_)=P
        t,x,S,A,B,C=solve(p,q,r,s)
        close(t,T);close(x,X);close(S,T*T-X*X)
        close(e,p*r/(q+r));close(f,q*s/(q+r))
        close(j*j,(g-t)**2-x*x)
        for v,w in [(A,K1/.1),(B,K2/.2),(C,K3/.3)]:close(hit(v),w)
        close((1-hit(A))*(1-hit(B)),1-hit(C))
        close(invert(P),S)
        if row%3==0:assert mixture_mass(P,0)<1
        if row%3==2:assert mixture_mass(P,0)>1
        if row%3==1:close(mixture_mass(P,0),1)
    print('Held-out geometry, yields, boosts, mixture roots. Time, null, space',*kinds)
    assert min(kinds)>930
    F=lambda v:(1-v*v)*(1+Q(25,36)*v*v)
    assert F(Q(3,5))==F(Q(-3,5))==Q(4,5)
    j=Q(10,3)*F(Q(-9,10))
    assert j==Q(95,96) and j*j!=Q(19,9)
    assert 4+8>5+3*j
    print('Rival fourth reading',j,'vs',f'{sqrt(19)/3:.7f}')
    for S in [-1,.5]:
        c=(5-S)/4
        e=mixture_mass([(2,1,.3)],S)
        assert 0<e<1
        close(e*hit(c),.3)
        print(f'Indistinguishable atom a=2 b=1 M=.3. S={S:+.2f} exposure={e:.8f}')
    P=[(*data(.5,2,i,k)[:2],data(.5,2,i,k)[2]/3) for i,k in [(log(2),0),(0,-log(2)),(log(2),-log(2))]]
    for frac in (1,.9,.6):
        print(f'Assume full exposure at actual fraction {frac:.1f}. Inferred S={invert([(a,b,m*frac) for a,b,m in P]):+.8f}')
    for frac in (1,.75,.4):
        one=sum(frac*m for a,b,m in P)
        both=[(a,b,frac*m*hit((a*a+b*b+3.75)/(2*a*b))) for a,b,m in P]
        s=invert([(a,b,m/one) for a,b,m in both])
        close(s,-3.75)
        print(f'Paired trial. Shared fraction {frac:.2f} S={s:+.8f}')
    for S in [-1,.5]:
        K=hit((5-S)/4)
        close(invert([(2,1,K)]),S)
        print(f'Paired ambiguity check S={S:+.2f} probability both={.3*K:.8f}')
    # Three recovered edges of a source triangle and a deliberately corrupted one.
    edges=[data(t,x,log(2),0) for t,x in ((.1,1),(.4,1),(.5,2))]
    xy=[(a*1.25-b,a*.75) for a,b,_ in edges]
    for k in [0,1]:close(xy[0][k]+xy[1][k],xy[2][k])
    assert abs(xy[0][0]+xy[1][0]-(xy[2][0]+.01))>.0099
    print('Cycle equality passed. Corrupted return rejected.')
if __name__=='__main__':main()
