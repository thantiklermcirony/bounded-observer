"""Detailed finite verification for Fold.md. All media remain mathematical models."""
from collections import Counter
import math
import numpy as np


def physical(copy,p,q,L):
    if q<=L:P,Q=p,q
    elif q<=2*L:P,Q=p,2*L-q
    else:
        u,v=L-p,q-2*L
        P,Q=L-max(u,v),min(u,v)
    P*=copy
    assert (P+Q)%2==0
    return ((P+Q)//2%L,(P-Q)//2%L)


def check(L):
    bonds=Counter()
    contacts=set()
    for c in (1,-1):
        def gate(i,j):
            p=i if (i+j)%2 else i-1
            return (physical(c,p,j-1,L),physical(c,2*i-1-p,j,L))
        for i in range(1,L+1):
            for j in range(1,5*L+1):
                a,b=gate(i,j)
                assert sum(min((x-y)%L,(y-x)%L) for x,y in zip(a,b))==1
                bonds[tuple(sorted((a,b)))]+=1
                if 2<=j<=L:
                    if j>2:assert gate(i,j-1)[1]==a
                    else:assert a==physical(c,i if i%2 else i-1,1,L)
                    if c==(1 if (i+j)%2 else -1):
                        assert b not in contacts
                        contacts.add(b)
                if L<j<2*L:assert gate(i,2*L+1-j)==(b,a)
                if i==L and 2*L<j<=3*L:
                    assert set(gate(3*L-j+1,1))=={a,b}
    assert len(contacts)==L*(L-1) and max(bonds.values())<=12
    return len(contacts),max(bonds.values())


def schedule(L,c,seed):
    # Add one random legal cell at a time and inspect copy/erase invariants.
    rng=np.random.default_rng(seed)
    front=[0]*L
    vertical=[1]+[0]*L
    row=np.zeros((L,L+1),int)
    order=[]
    for _ in range(5*L*L):
        valid=[i for i in range(L) if front[i]< (front[i-1] if i else 5*L)]
        i=int(rng.choice(valid))+1
        front[i-1]+=1
        order.append((i,front[i-1]))
    for t,(i,j) in enumerate(order+order[::-1]):
        rev=t>=len(order)
        if rev:front[i-1]-=1
        elif t==0:front=[1]+[0]*(L-1)
        else:front[i-1]+=1
        if j==1:
            assert vertical[i-1]==1
            vertical[i]^=1
        elif j<2*L:
            q=j if j<=L else 2*L+1-j
            control=vertical[i if i%2 else i-1] if q==2 else row[i-1,q-1]
            assert control==1
            row[i-1,q]^=1
        elif i==L and 2*L<j<=3*L:
            q=3*L-j+1
            assert vertical[q-1]==1
            vertical[q]^=1
        for x in range(1,L+1):
            for y in range(2,L+1):
                if c==(1 if (x+y)%2 else -1):
                    assert row[x-1,y]==int(y<=front[x-1]<=2*L-y)
        if front[-1]>=3*L:assert sum(vertical)==1 and row.sum()==0
    assert sum(front)==0 and sum(vertical)==1 and row.sum()==0

def bounds(L):
    pi=math.pi
    a=512*513
    frac=(1-2/L)*(1-1/L)/(3*pi)
    assert frac>.104 and .001/frac<.00962 and 2.5/frac<25
    assert 12*3*pi/2*2500+a<1e6
    assert .001-.00962*.04/pi>.00087
    r=.95*.00087*512*math.sqrt(.98/3)
    assert r>.24
    # Use logs for the tiny tail.
    lp=.5*math.log(2*L)+(6*L-1)*math.log(2)+(2*L+1)*math.log(.02)
    assert lp<math.log(1e-7)
    err=.00962*(math.sqrt(231/L)+512*math.sqrt(3)/L+math.sqrt(13*a/3)/(50*L**.75))
    assert err<.047 and .24*math.sqrt(1-1e-14)-err>.19
    assert 1e-7+.00962/L/math.sqrt(2)<.00003
    return frac,err


print("L, distinct contacts, maximum edge multiplicity")
for size in (4,6,10,32,128,256):print(size,*check(size))
for size in (4,6,8):
    for c in (-1,1):
        for seed in range(16):schedule(size,c,seed)
print("96 random linear extensions followed by their reverse, all copy checks passed")
for size in (256,512,1024,4096):
    frac,err=bounds(size)
    print(f"L={size} dose fraction >= {frac:.8f}, trajectory error <= {err:.8f}")
miss=(1-.19**2)**160
false_alarm=160*.00003**2
assert max(miss,false_alarm)<.003
print(f"160 ideal trials. Fast error <= {miss:.9f}, slow error <= {false_alarm:.9f}")
