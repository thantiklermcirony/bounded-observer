"""Exact packing, small exhaustions, finite and asymptotic checks. No simulation."""
from fractions import Fraction as F
from itertools import product,groupby
from collections import Counter,defaultdict
from math import comb,log,prod
from bisect import bisect_right

def ladder(H):
    def flip(b,e,j):
        if b==e==1 and j<H:return 0,0,j+1
        if b==e==0 and j>0:return 1,1,j-1
        return b,e,j
    states=list(product(range(2),range(2),range(H+1)))
    for s in states:
        t=flip(*s)
        assert flip(*t)==s and sum(t[1:])==sum(s[1:])
    return len(states)

def bank(L):
    # sorted output words with equal weight kept together, best first
    levels=[0];total=[0]
    for j in range(L,-1,-1):
        levels.append(levels[-1]+comb(L,j))
        total.append(total[-1]+j*comb(L,j))
    def score(q,K):
        # sum of the numbers of ones on slots 0 through q-1, K copies of each word
        j=bisect_right(levels,q//K)-1
        return K*total[j]+(q-K*levels[j])*(L-j)
    return score

def exhaustive(L,kind):
    seq=list(product(range(2),repeat=L))
    buckets=defaultdict(list)
    if kind=='iid':
        # Negative dependence and asymmetric margins
        P=[[F(1,20),F(8,20)],[F(9,20),F(2,20)]]
        for x,y in product(seq,repeat=2):
            t=tuple(sorted(Counter(zip(x,y)).items()))
            buckets[x,sum(y)].append((prod(P[a][b] for a,b in zip(x,y)),t,y))
    else:
        P=[[F(9,10),F(1,10)],[F(1,5),F(4,5)]]
        for y,end in product(seq,range(2)):
            x=(0,)+y+(end,)
            t=tuple(sorted(Counter(zip(x,x[1:])).items()))
            buckets[end,sum(y)].append((prod(P[a][b] for a,b in zip(x,x[1:])),t,y))
    T=1<<L
    outword=sorted(range(T),key=lambda x:-x.bit_count())
    found=set()
    S=bank(L)
    v=w=p=mass=F(0)
    for cell in buckets.values():
        K=len(cell)
        freq=Counter(t for _,t,_ in cell)
        mass+=sum(q for q,t,y in cell)
        if K not in found:
            images=set()
            for r,u in product(range(K),range(T)):
                z,j=divmod(T*r+u,K)
                images.add((outword[z],j))
                assert divmod(K*z+j,T)==(r,u)
            assert len(images)==T*K
            found.add(K)
        def calculate(ordered):
            a=F(0)
            for r,(q,t,y) in enumerate(ordered):
                g=S((r+1)*T,K)-S(r*T,K)
                assert g==sum(outword[(r*T+u)//K].bit_count() for u in range(T))
                a+=q*g
            return a/(L*T)
        v+=calculate(sorted(cell,key=lambda e:(freq[e[1]],e[1],e[2])))
        w+=calculate(sorted(cell,key=lambda e:-e[0]))
        p+=calculate([(F(1,K*len(buckets)),t,y) for q,t,y in cell])
    assert p==F(1,2) and mass==1 and w>=v and w>=p
    print(kind,L,'universal %.8f, matched %.8f, uniform %.8f'%(v,w,p))

def runs(n,k):
    return int(n==0) if k==0 else (comb(n-1,k-1) if n>=k else 0)
def symmetric(L,anti=False):
    # From fixed zero. L interior letters, then a protected endpoint.
    T=1<<L
    S=bank(L)
    value=[0,0]
    for z,end in product(range(L+1),range(2)):
        K=comb(L,z)
        N0=z+1+(end==0)
        N1=L+2-N0
        group=[]
        for k in range(end,L+2,2):
            j=runs(N0,1+k//2)*runs(N1,(k+1)//2)
            if j:group.append((k,j,9**(k if anti else L+1-k)))
        assert sum(row[1] for row in group)==K
        for mode,key in enumerate([lambda row:-row[2],lambda row:row[1]]):
            old=q=0
            for k,j,u in sorted(group,key=key):
                q+=j*T
                value[mode]+=u*(S(q,K)-S(old,K))
                old=q
    a,b=(F(v,L*T*10**(L+1)) for v in value)
    assert b<=a
    assert a<=F(9,10) if L>1 else a==F(1,2)
    print('switch probability',.9 if anti else .1,'interior',L,'matched %.9f universal %.9f'%(a,b))
if __name__=='__main__':
    print('energy-preserving involution, states checked',sum(ladder(H) for H in range(1,201)))
    for typ in ('iid','path'):
        for L in range(1,7):exhaustive(L,typ)
    for a in (False,True):
        for L in (1,2,4,8,16,32,64,128,256):symmetric(L,a)
