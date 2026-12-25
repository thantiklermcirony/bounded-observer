"""Optimize an optional offer. Exact synthetic calculations, Python 3.10+."""
from fractions import Fraction as Q
from itertools import product

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def frontier(w,c,tau=0):
    """Maximize w.p on a unit cube with |c.p| <= tau. Return policy, price, maximum."""
    w,c,tau=tuple(map(Q,w)),tuple(map(Q,c)),Q(tau)
    if not w or len(w)!=len(c) or tau<0 or sum(c):
        raise ValueError("Use same length, sum(c)=0, tau>=0.")
    def dual(lam):
        return tau*abs(lam)+sum(max(0,x-lam*y) for x,y in zip(w,c))
    cuts={Q(0)}|{x/y for x,y in zip(w,c) if y}
    lam=min(cuts,key=lambda l:(dual(l),abs(l),l))
    p=[Q(x>lam*y or (x==lam*y and y<0)) for x,y in zip(w,c)]
    low=dot(p,c)
    need=(tau if lam>0 else -tau if lam<0 else max(low,-tau))-low
    assert need>=0
    for i,(x,y) in enumerate(zip(w,c)):
        if x==lam*y and y and need:
            move=min(need,abs(y))
            p[i]+=move/y
            need-=move
    assert not need and all(0<=r<=1 for r in p)
    assert abs(dot(c,p))<=tau and dot(w,p)==dual(lam)
    return p,lam,dot(w,p)

def vertices(c,t):
    # Independent oracle. All corners and every edge cut by either plane.
    for p in product((Q(0),Q(1)),repeat=len(c)):
        s=dot(c,p)
        if abs(s)<=t:
            yield p
        for i,y in enumerate(c):
            if y and not p[i]:
                for level in (-t,t):
                    a=(level-s)/y
                    if 0<a<1:
                        yield p[:i]+(a,)+p[i+1:]

def offer(h,a,b,d1,d0):
    m=h*a+(1-h)*b
    k=h*(1-h)*(a-b)
    assert h*a-h*m==k and h*(1-a)-h*(1-m)==-k
    post=(h*a/m if m else h,h*(1-a)/(1-m) if m!=1 else h)
    assert m*abs(post[0]-h)+(1-m)*abs(post[1]-h)==2*abs(k)
    gain=h*a*d1+(1-h)*b*d0-m*(h*d1+(1-h)*d0)
    assert gain==k*(d1-d0)
    return m,post,gain

def replay():
    if not __debug__:raise RuntimeError("Run with assertions enabled")
    grid=tuple(Q(i,8) for i in range(9))
    for h,a,b in product(grid,repeat=3):
        for d1,d0 in product((-1,0,1),repeat=2):
            m,post,gain=offer(h,a,b,d1,d0)
            assert abs(gain)<=2*h*(1-h)*abs(a-b)
    print("Posterior and nominal advantage identities:",9**5,"tables")
    h,a,b=Q(1,2),Q(4,5),Q(1,5)
    m,post,g=offer(h,a,b,Q(2,5),-Q(2,5))
    assert g==Q(12,100)
    print("Offer frequency",m,"posteriors after offer and silence",*post)
    for d in (0,Q(24,100),Q(27,100)):
        base=weighted=actual=r0=r1=Q(0)
        for x,j in product([0,1],repeat=2):
            p=a if x else b
            u=Q(7 if x==j else 3,10)
            t=h*(p if j else 1-p)
            r=h*(m if j else 1-m)
            y=u-(0 if j else d)
            base+=r*u
            weighted+=r*(t/r)*u
            actual+=t*y
            if j:r1+=t*(y-u)
            else:r0+=t*(y-u)
        assert weighted-base==g and actual-weighted==r0+r1==-d/2
        print("Silent drop",d,"base",base,"nominal",weighted,"actual",actual,"D0",r0,"D1",r1)
    q1=[Q(i,10) for i in [5,4,1]]
    q0=[Q(i,10) for i in [1,2,7]]
    c=[x-y for x,y in zip(q1,q0)]
    w=[(x+y)*d/2 for x,y,d in zip(q1,q0,[Q(3,5),-Q(3,5),-Q(3,20)])]
    for i in range(101):
        t=Q(i,100)
        p,l,v=frontier(w,c,t)
        assert v==min(Q(18,100),Q(14,100)+t/10)
        assert dot(q1,p)-dot(q0,p)==min(t,Q(2,5))
        if i in (0,20,40):
            print("Cap",t,"policy",*(str(x) for x in p),"dual",l,"gain",v)
    for i in range(3):
        assert frontier([w[i],sum(w)-w[i]],[c[i],-c[i]])[-1]==0
    n=0
    for ca,cb in product(range(-2,3),repeat=2):
        c=[Q(i,5) for i in [ca,cb,-ca-cb]]
        for t in [Q(0),Q(1,10),Q(1,2),Q(1)]:
            verts=set(vertices(c,t))
            for w in product((-2,-1,0,1,2),repeat=3):
                p,l,v=frontier(w,c,t)
                assert v==max(dot(w,q) for q in verts)
                assert sum(0<x<1 for x in p)<=1
                n+=1
    print(n,"dual vs vertex comparisons. All 101 caps, 3 coarsenings checked.")
    print("PASS. Synthetic outcomes only.")

if __name__=="__main__": replay()
