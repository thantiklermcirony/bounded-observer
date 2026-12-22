from math import isqrt,comb,factorial,prod
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement,combinations
def rev(x):return tuple(x[-1]-k for k in x[::-1])
def trial(x):
 L=len(x)
 M=factorial(L)//prod(factorial(i) for i in Counter(x).values())
 T2=Q(M*(L*sum(k*k for k in x)-sum(x)**2),L*(L-1))
 assert T2.denominator==1
 return T2.numerator
def candidates(L):
 for r in range(1,1+isqrt(11*(L//2)-1)):
    for k in combinations_with_replacement(range(r+1),L-2):
        x=(0,)+k+(r,)
        if x>=rev(x):continue
        t=trial(x)
        if t<11*(L//2):yield x,t

def restrict(x):
    # one representative per signed orbit of the smaller torus.
    cnt=Counter()
    for v in set(x):
        tail=list(x)
        tail.remove(v)
        z=tuple(i-tail[0] for i in tail)
        if z<rev(z):cnt[z]+=1
        if z>rev(z):cnt[rev(z)]-=1
    return {i:k for i,k in cnt.items() if k}

def key(x):return ''.join(map(str,x))
def explore(L):
    cand=list(candidates(L))
    budget=11*(L//2)-1
    print('L',L,'strict cost ceiling',budget+1)
    for x,t in cand:
        r=restrict(x)
        print(key(x),t,' '.join(f'{key(k)}:{v:+}' for k,v in sorted(r.items())))
    def rec(idx,left,eq,row):
        if idx==len(cand):
            if any(eq.values()):return
            if next((v for v in row if v),0)<1:return
            yield budget-left,row
            return
        x,t=cand[idx]
        for i in range(-(left//t),left//t+1):
            new=eq.copy()
            for q,v in restrict(x).items():new[q]+=i*v
            yield from rec(idx+1,left-abs(i)*t,new,row+[i])
    solutions=sorted(rec(0,budget,Counter(),[]))
    for cost,row in solutions:
        print('solution',cost,'max',max(map(abs,row)),
              ' '.join(f'{key(x)}:{v:+}' for (x,t),v in zip(cand,row) if v))
    large=[(cost,row) for cost,row in solutions if max(map(abs,row))>=3]
    if L==4:assert len(large)==0
    if L==5:
        assert len(large)==3
        assert all(cost==4*g and row==[g,-g]+[0]*(len(cand)-2)
                   for (cost,row),g in zip(large,[3,4,5]))
def main():
    explore(4)
    explore(5)
    print('L candidate_orbits costliest_types_individually_allowed')
    for L in range(6,11):
        cand=list(candidates(L))
        special=[]
        for x,t in cand:
            if x[-1]<2 or not x[-2]:continue
            assert any(k[-1]>1 and k[-2]>0 for k in restrict(x))
            special.append((key(x),t))
        for a,b in combinations(special,2):assert a[1]+b[1]>=11*(L//2)
        print(L,len(cand),special)
    print('L total_cost_per_binary_family max_g_from_two_blocks')
    for L in range(5,16,2):
        cost=sum(comb(L-2,j-1) for j in range(2,L,2))
        assert cost==2**(L-3)
        print(L,cost,(11*(L//2)-1)//cost)
if __name__=='__main__':main()
