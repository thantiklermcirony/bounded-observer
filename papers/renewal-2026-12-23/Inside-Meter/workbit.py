"""Readout with a returned workspace and a general entropy upper bound."""
from allocation import *
from math import log2

def bit(a):
    count=Counter()
    hit=0
    for (energy,h,x,y),blocks in groups(a).items():
        w=sum(i for i,_,_ in blocks)
        if h!=8:
            hit+=w*F(h,8)
            continue
        totals=sorted([i*j for i,_,_ in blocks for j in [2,1]])
        source=sorted(totals*2,reverse=True)
        limit=F(sum(source[:len(totals)]),sum(source))
        special=a==7 and energy in (31,37)
        if special:
            # Keep the extra two-state system fixed. Replicate both row plans.
            _,rows=plan(2)
            dest=[[8*i*j for i in row] for row in rows for j in [2,1]]
            assert limit==F(5,7)
        else:
            # For each original row of weight t, mix the work bit with the pointer
            dest=[]
            for t,_,_ in blocks:
                dest.extend([[2*t,t,t]+[0]*5,[2*t]+[0]*7])
            assert limit==F(2,3)
        assert sorted(map(sum,dest))==[2*t for t in totals]
        assert sorted(sum(dest,[]))==sorted(source+[0]*(6*len(totals)))
        assert sum(row[0] for row in dest)==limit*sum(source)
        hit+=w*limit
        count[limit]+=w
    return hit/4096

def rel(p,q):
    return sum(i*log2(i/j) for i,j in [(p,q),(1-p,1-q)] if i>0)
def phi(h,r):
    C=log2(8/r)
    if h*r<=8:return 1.
    if r==8:return 1./h
    l,u=1./h,1.
    for _ in range(66):
        m=(l+u)/2
        if rel(m,1./h)>C:u=m
        else:l=m
    assert abs(rel(l,1./h)-C)<1e-10
    return l

def asym(a,r):
    return sum(h*w*phi(h,r)/(8*4096) for h,w in table(a).items())
if __name__=='__main__':
    assert bit(7)==F(27,64) and bit(9)==F(55,128)
    print('Rates    pure     rank 2     rank 2 with 2:1 bit')
    for a in [7,9]:
        print(a,6,4,'   ',sharp(a,1),'  ',sharp(a,2),'  ',bit(a))
    print('Suprema with arbitrarily large returned workspace')
    print('R     A             B')
    for r in range(1,9):
        print('%d     %.9f   %.9f'%(r,asym(7,r),asym(9,r)))
        for a in [7,9]:assert asym(a,r)+1e-12>=float(sharp(a,r))
    # At the central energy H=8 with a single tuple, the top workspace
    # eigenvalue is at least 1/K. Apply the binary relative entropy test.
    for p in (.75,.85,.855,.8557,.85579):
        cost=rel(.5,p)/(2-rel(p,.125))
        print('Central block, success %.6f, dimension at least %.5f'%(p,cost))