from fractions import Fraction as F
from itertools import permutations
from math import prod,comb
from haar import sqrt_upper,tail


def cycles(p,k):
    seen=[False]*len(p)
    r=0
    for j in range(len(p)):
        if not seen[j]:
            r+=1
            while not seen[j]:
                seen[j]=True
                j=(p[j]+k)%len(p)
    return r


def moment(a,b,d,k):
    # Normalized trace of the kth power of ad times the partial transpose.
    if k==0:return F(1)
    s=sum(b**cycles(p,0)*a**cycles(p,1)*d**cycles(p,-1) for p in permutations(range(k)))
    return F((a*d)**(k-1)*s,prod(a*b*d+j for j in range(k)))

def trim(p):
    while p and not p[-1]:
        p.pop()
    return p


def negative_rem(a,b):
    a=a.copy()
    while len(a)>=len(b):
        x=a[-1]/b[-1]
        k=len(a)-len(b)
        for j,v in enumerate(b):
            a[k+j]-=x*v
        trim(a)
    return [-v for v in a]


def sign_changes(L):
    return sum(a*b<0 for a,b in zip(L,L[1:]))


def positive(p):
    seq=[p,[j*c for j,c in enumerate(p)][1:]]
    while len(seq[-1])>1:
        seq.append(negative_rem(seq[-2],seq[-1]))
    assert len(seq[-1])==1 and p[0]>0
    left=[a[-1]*(-1)**(len(a)-1) for a in seq]
    right=[a[-1] for a in seq]
    assert sign_changes(left)==sign_changes(right)


def cap12(mu):
    # Spherical isoperimetry at n=12. See Finite.md.
    from haar import row
    a=8190
    u=F('.04195')
    t=a*u
    x=t*u/2
    # Upper enclosure for exp(-x)
    grid=10**30
    v=1/(1+x/65536)
    k=(v.numerator*grid+v.denominator-1)//v.denominator
    for _ in range(16):
        k=(k*k+grid-1)//grid
    density=37*F(k,grid)
    mean=F('.9')-F('.6')*u-F('.8')*u*u-F(1,a)-density/(t*t)
    assert mean>mu
    p=density/t
    total=comb(11,6)*p+comb(11,7)*row(12)[3]
    print("n=12 cap lower on mean if too many successes %.10f"%mean)
    print("one six %.10f, failure any six or seven %.10f"%(p,total))
    assert total<F('.036924') and mu<F('.87325110') and mean>F('.8732998')


def main():
    q=list(map(F,[".41387",".24956781","23.6039572","-13.0416749","-85.05535516",
                  "105.8701425","105.74915564","-229.72972134","97.95839155"]))
    for s in [-1,1]:
        p=q.copy()
        p[1]+=6*s
        positive(p)
    print("Sturm tests passed on all real numbers for q(x) +/- 6x.")
    for n in [10,12,14,16]:
        a=2**(n//2)
        b=a//2
        L=2**n
        mu=sum(c*moment(a,b,2,j)/6**j for j,c in enumerate(q))/2
        y=mu+F(1,2*L-2)
        p=tail(n,y,False)
        z=min(F(1),comb(n-1,n//2)*p)
        print(n,"mean upper %.8f, single %.5g, any %.5g"%(float(mu),float(p),float(z)))
        if n==12:
            cap12(mu)
        if n==14:
            assert z<F(1,10**6)


if __name__=="__main__":
    main()
