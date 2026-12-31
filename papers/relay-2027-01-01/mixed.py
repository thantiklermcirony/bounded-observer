"""Exact arithmetic counterexample. Shared coordinates, no common Jordan law."""
from fractions import Fraction as F
from itertools import product,combinations,permutations
if not __debug__:
    raise RuntimeError('Enable assertions.')
E=[(0,1),(1,2),(0,2)]
W=(0,0,0)
def support(a):
    return {i for i,x in enumerate(a) if x}
B=[a for a in product(range(4),repeat=3) if len(support(a))<=2]
assert len(B)==37
# X,Y,Z are 1,2,3. Use phase exponent for powers of i.
def pauli(x,y):
    if not x or not y:return max(x,y),0
    if x==y:return 0,0
    return 6-x-y,1 if y==x%3+1 else 3

def basis(a,b,e,s):
    i,j=e
    if not (support(a)|support(b))<={i,j}:return None
    terms=[pauli(x,y) for x,y in zip(a,b)]
    c=tuple(t[0] for t in terms)
    exp=sum(t[1] for t in terms)%4
    if exp%2:return None
    return c,(-1)**(exp//2)*s**sum(x[j]==2 for x in [a,b,c])

def table(signs):
    rules={}
    for a,b in product(B,repeat=2):
        vals={basis(a,b,e,s) for e,s in zip(E,signs) if (support(a)|support(b))<=set(e)}
        assert len(vals)<=1
        if vals and None not in vals:rules[a,b]=vals.pop()
    for (a,b),(c,z) in rules.items():
        assert abs(z)==1
        for i,j,k in permutations((a,b,c)):assert rules[i,j]==(k,z)
    for a in B:assert rules[a,a]==(W,1) and rules[W,a]==(a,1)
    return rules

def mix(*args):
    v={}
    for d,k in args:
        for i,x in d.items():v[i]=v.get(i,0)+k*x
    return {i:x for i,x in v.items() if x}

def mul(x,y):
    return mix(*[({c:k},v*u) for i,v in x.items() for j,u in y.items()
                 if (i,j) in rules for c,k in [rules[i,j]]])

def defect(x,y):
    z=mul(x,x)
    return mix((mul(z,mul(x,y)),1),(mul(x,mul(z,y)),-1))

half=F(1,2)
A=(1,1,0);C=(0,3,3)
x={W:1,A:half,C:half}
b=F(1,64)
def face(z):return z.get(W,0)-z.get(A,0)-z.get(C,0)

for signs in product([1,-1],repeat=3):
    rules=table(signs)
    assert face(x)==0 and face(mul(x,x))==-half
    if signs==(1,1,-1):
        print('37 coordinates. Nonzero ordered basis products:',len(rules))
        print('Face value on the input and on its signed square:',face(x),b*face(mul(x,x)))
    delta=defect({W:1,(0,0,1):half,(0,1,1):half},{W:1,(1,0,1):1})
    assert delta=={(1,1,0):F(1,4)}
    def triple(x,y,z):
        p=mul(x,y)
        return b*b*sum(v*z.get(key,0) for key,v in p.items())
    w={W:1}
    r={W:1,(1,1,0):1}
    s={W:1,(0,1,1):1}
    t={W:1,(1,0,1):1}
    assert triple(r,s,t)==triple(w,w,w)==b*b
    # On each edge a correlation product is sensitive to the transpose.
    for (i,j),sign in zip(E,signs):
        def corr(k):return tuple(k if a in (i,j) else 0 for a in range(3))
        assert rules[corr(1),corr(2)]==(corr(3),-sign)
print('All eight orientation assignments checked.')
print('Jordan defect in unscaled coordinates:',delta)
# Ordinary all-positive common model. X products commute, so evaluate
# the three-input trace on 8 simultaneous X eigenstates.
total=0
for a,c,d in product([-1,1],repeat=3):
    total+=(1+a*c)*(1+c*d)*(1+a*d)
assert total==16
print('Neutral mean product in both models:',b*b)
print('Three positive X-correlations, restricted:',triple(r,s,t),'common:',b*b*F(total,8))
# In the common three-site model, any two words fitting together on
# one edge agree with the limited rule. Here compare all 37^2 pairs.
rules=table((1,1,1))
for a,c in product(B,repeat=2):
    terms=[pauli(x,y) for x,y in zip(a,c)]
    target=tuple(z[0] for z in terms)
    exp=sum(z[1] for z in terms)%4
    if len(support(a)|support(c))<=2:
        expected=None if exp%2 else (target,(-1)**(exp//2))
        assert rules.get((a,c))==expected
    assert (a==c)==(target==W and exp==0)
print('All 1369 pairings and all within-edge signed products match in the positive case.')
# Bound the full coordinate l1 by 1+sqrt(15*3) < 8 on embedded pair states.
assert 15*3<7**2 and 64*b==1


# Compare the full n-site model and the deletion of weight n.
# Check the support rule for n=3,4 and the X-sector construction for n=3 through 8.
for n in range(3,9):
    # Short pilot enumeration of full products through n=4.
    if n<=4:
        for a,c in product(product(range(4),repeat=n),repeat=2):
            v=[pauli(i,j) for i,j in zip(a,c)]
            if sum(q for _,q in v)%2:continue
            assert all(sum(t!=0 for t in [i,j,z[0]])!=1 for i,j,z in zip(a,c,v))
    masks=[(3<<i if i+1<n else 1<<i) for i in range(0,n,2)]
    m=(n+1)//2
    assert len(masks)==m and sum(masks)==2**n-1
    def outputs(masks,cut):
        v={0:1}
        for a in masks:
            h={}
            for x,q in v.items():
                for z in (x,x^a):
                    if z.bit_count()<=cut:h[z]=h.get(z,0)+q
            v=h
        return v
    visible=outputs(masks,n-1)
    whole=outputs(masks,n)
    assert sum(x*x for x in visible.values())==2**m-1
    assert sum(x*x for x in whole.values())==2**m
    assert set(whole)-set(visible)=={2**n-1}
    print('n =',n,'first separating leaf count',2*m,'unscaled full/restricted',2**m,2**m-1)

print('Exact arithmetic. No physical device tested.')
