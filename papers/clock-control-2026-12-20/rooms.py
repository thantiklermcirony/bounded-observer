"""Room tests. Integer sums throughout. Tape cells use constant-weight two-rail codes.
Run python -B rooms.py with assertions enabled. See ROOMS.md.
"""
from itertools import product
from collections import defaultdict
import fronts as f
import corners as c
from FaceGeometry import geometry
from functools import lru_cache

I=range(4)
E=range(8)
O=c.O
widths=4,5,7,9
P=72
blank=(0,)*40
ref=f.labels(f.ZERO,base=4096)

# Faces ordered by lower normals 0,1,2,3 then upper normals 0,1,2,3.
# Incoming transfers at a corner may be reversed by changing the step sign.
def sides(w):return (w,)*4 if isinstance(w,int) else w

def room(x,w,a=O):
    w=sides(w)
    d=defaultdict(int)
    for (z,i,k),v in x.items():
        if all(a[j]<=z[j]<a[j]+w[j] for j in I if j!=i):
            if z[i]==a[i]: d[i,k]-=v
            if z[i]==a[i]+w[i]: d[i+4,k]+=v
    assert all(not sum(d[r,k] for r in E) for k in I)
    return c.clean(d)

def aim(r,k):
    return {(r,k):1,((r+1)%8,k):-1}

def pulse(w,r,k):
    w=sides(w)
    t=(r+1)%8
    i,j=r%4,t%4
    z=tuple((w[i] if r>=4 else 0) if a==i else (w[j] if t>=4 else 0) if a==j else 3 for a in I)
    if k in (i,j):
        m=next(a for a in I if a not in (i,j))
        x=c.step(m,m,c.add(z,j if k==i else i))
    else:
        x=c.step(i,k,c.add(z,j))
    if room(x,w)!=aim(r,k): x=c.scale(-1,x)
    assert room(x,w)==aim(r,k)
    for e in E:
        if e!=r and e!=t:
            assert not room(x,w,c.add(O,e%4,w[e%4] if e>=4 else -w[e%4]))
    return x

def coefficients(rows):
    weights={}
    for k in I:
        current=0
        partial=[]
        for r in E:
            current+=rows.get((r,k),0)
            partial.append(current)
        assert current==0
        for r in E:
            weights[r,k]=max(partial)-partial[r]
    weights=c.clean(weights)
    assert all(n>0 for n in weights.values()) and len(weights)<=28
    return weights

def mix(x,weights,cal):
    return c.combine(x,*(c.scale(v,cal[j]) for j,v in weights.items()))

def cycle(w):
    cal={(r,k):pulse(w,r,k) for r in E for k in I}
    for k in I:
        assert not room(c.combine(*(cal[r,k] for r in E)),w)
    checks=0
    for i,j in f.PAIR:
        for a in product((0,1), repeat=4):
            x=c.move(c.gcenter(i,j),a)
            weights=coefficients(room(x,w))
            assert not room(mix(x,weights,cal),w)
            checks+=1
    # All 28 corrections necessary within this dictionary when each
    # column's eight successive partial sums have a unique maximum.
    hard={(r,k):r+1 for r in E for k in I}
    x=mix({},hard,cal)
    weights=coefficients(room(x,w))
    assert len(weights)==28 and not room(mix(x,weights,cal),w)
    # Physical pulse with zero face input but signal after a one-tick lag.
    lag=cal[0,0]
    early=c.move(lag,(-1,0,0,0))
    assert not room(early,w) and room(lag,w)==aim(0,0)
    print('Side',w,'32 pulses, 192 neighbouring rooms empty, 4 cycles,',
          checks,'measurements cancelled. Largest correction count',len(weights))
    return list(cal.values())+[early,x]

# 2 states of 40 lanes, each lane 13 bits. Every logical bit is an occupied
# stationary pair 01 or 10. No extra symbol for identity. Invalid charge
# pairs are decoded as identity, making the permutation total.
L=13
N=2*40*L
mask=(1<<N)-1

@lru_cache(maxsize=None)
def encode(a,b):
    assert all(0<=n<2**L for n in a+b)
    word=sum(v<<(L*i) for i,v in enumerate(a+b))
    rails=word,(mask^word)
    assert rails[0]&rails[1]==0 and rails[0]|rails[1]==mask
    assert sum(n.bit_count() for n in rails)==N
    return rails

@lru_cache(maxsize=None)
def decode(rails):
    a,b=rails
    assert a^b==mask
    v=tuple((a>>(L*i))%2**L for i in range(80))
    r,t=v[:40],v[40:]
    return ((r,t),) if r!=t and f.charge(r)==f.charge(t) else ()

empty=encode(blank,blank)

def advance(mixed,tape):
    return f.gate(mixed,decode(tape[0])),tape[1:]+tape[:1]

def undo(goal,tape):
    return f.gate(goal,decode(tape[-1])),tape[-1:]+tape[:-1]

def shift(x,i,dt):
    y=c.add(x,0,dt)
    if i:y=c.add(y,i,-dt)
    return tuple(z%P for z in y)

@lru_cache(maxsize=None)
def label(u):
    t=f.tab(lambda i,k:c.s[i]*c.s[k]*u[i][k])
    a=f.labels(f.congruence(f.N,t),base=4096)
    assert min(a)>0 and max(a)<2**L
    assert f.flux(a)==f.plus(f.flux(ref),f.times(16,t))
    return a

def execute(x):
    c.check(x)
    lanes={tuple(p%P for p in z):label(f.tab(lambda i,k:x.get((z,i,k),0)))
           for z in c.positions(x)}
    assert len(lanes)==len(c.positions(x))
    events=set(lanes)|{shift(z,i,1) for z in lanes for i in I}
    addresses={z[1:] for z in events}
    tapes={p:[empty]*P for p in addresses}
    arrivals={}
    changes=0
    for z in events:
        src=[lanes.get(shift(z,i,-1),ref) for i in I]
        a=tuple(src[i][l] for l,i in enumerate(f.DIR))
        arrivals[z]=a
        b=lanes.get(z,ref)
        assert f.charge(a)==f.charge(b)
        if a!=b:
            changes+=1
            tapes[z[1:]][z[0]]=encode(a,b)
    back={}
    for p,tape in tapes.items():
        old=tuple(tape)
        current=old
        for t in range(P):
            z=(t,*p)
            target,current=advance(arrivals.get(z,ref),current)
            assert target==lanes.get(z,ref)
        assert current==old
        for t in reversed(range(P)):
            z=(t,*p)
            a,current=undo(lanes.get(z,ref),current)
            assert a==arrivals.get(z,ref)
            if z in events:back[z]=a
        assert current==old
    support={shift(z,i,-1) for z in events for i in I}
    for z in support:
        dst=[back.get(shift(z,i,1),ref) for i in I]
        assert tuple(dst[i][l] for l,i in enumerate(f.DIR))==lanes.get(z,ref)
    return changes,len(addresses)*P

def product_poly(a,b):
    u=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,t in enumerate(b):
            u[i+j]+=v*t
    return u

def remainder(p,w):
    r=p[:]
    while len(r)>=w:
        for j in range(len(r)-w,len(r)):
            r[j]-=r[-1]
        r.pop()
    return r

def inverse():
    # Each polynomial below contains the box factors for all but one width.
    # Their sum is 1. Taking three tensor factors leaves at least one common
    # box size. This yields a finite identity on arbitrary fields.
    axes={}
    coeff={}
    for w in widths:
        a=[1]
        for v in widths:
            if v!=w:
                m=next(i for i in range(1,w) if (i*v)%w==1)
                a=remainder(product_poly(a,[int(i%v==0) for i in range((m-1)*v+1)]),w)
        coeff[w]=a
        for v in widths:
            if v!=w:a=product_poly(a,[1]*v)
        axes[w]=a
    length=sum(w-1 for w in widths)
    assert [sum(p[i] if i<len(p) else 0 for p in axes.values()) for i in range(length)]==[1]+[0]*(length-1)
    op=defaultdict(int)
    for triple in product(widths,repeat=3):
        common=max(set(widths)-set(triple))
        factors=[]
        for w in triple:
            a=coeff[w]
            for v in widths:
                if v not in (w,common):a=product_poly(a,[1]*v)
            assert product_poly(a,[1]*common)==axes[w]
            factors.append([(i,x) for i,x in enumerate(a) if x])
        for items in product(*factors):
            (i,a),(j,b),(k,d)=items
            op[common,i,j,k]+=a*b*d
    op=c.clean(op)
    # Expand every measured cubic sum by eight corner differences.
    check=defaultdict(int)
    for (w,i,j,k),v in op.items():
        assert min(i,j,k)>=0 and max(i,j,k)+w<=length
        for a,b,d in product((0,1),repeat=3):
            check[i+a*w,j+b*w,k+d*w]+=v*(-1)**(a+b+d)
    assert c.clean(check)=={s:(-1)**sum(s) for s in product((0,1),repeat=3)}
    print('One-axis coefficients',coeff)
    print('Cubic inverse: footprint',length,'terms',len(op),'absolute weight',sum(map(abs,op.values())))

def hidden():
    q=36
    a,b=list(ref),list(ref)
    a[0]+=1
    a[1]-=1
    b[0]-=1
    b[1]+=1
    mark=encode(tuple(a),tuple(b))
    assert decode(mark) and mark!=empty
    old=(mark,)+(empty,)*(P-1)
    tape=old
    phi=[]
    for t in range(P):
        phi.append(sum(int(tape[j]==mark)-int(tape[j+1]==mark) for j in range(0,P,q)))
        y,tape=advance(ref,tape)
        assert y==ref
    assert tape==old and sum(phi)==0
    def h(z,i,j):
        return phi[z[0]%P] if i==j==0 and z[1:]==(0,0,0) else 0
    G=geometry(h)[2]
    events={p[1:] for p,i,k in c.kernel(0,0)}
    for pos in events:
        for i in I:
            for j in I:
                v=[G((t,*pos),i,j) for t in range(P)]
                assert sum(v)==0
                if i==0 or j==0:assert not any(v)
    vals=[G((t,0,0,0),1,1) for t in range(q+1)]
    assert vals[0]==-2 and sum(vals[:q])==0 and sum(vals)==-2
    print('Inert transposition. Point, 36-tick sum and 37-tick sum:',
          vals[0],sum(vals[:q]),sum(vals))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    tests=[]
    shapes=[w for w in product((4,5),repeat=4) if sum(w)%2==0]
    for i in I:
        assert len({tuple(w[j] for j in I if j!=i) for w in shapes})==8
    for w in [*widths,*[u for u in shapes if min(u)!=max(u)]]:
        tests.extend(cycle(w))
    info=[execute(x) for x in tests]
    print('Torus period',P,'charged tape excitations per site',P*N)
    print(len(tests),'histories,',sum(a for a,b in info),'nontrivial local swaps,',
          sum(b for a,b in info),'tape rotations and their inverses checked.')
    hidden()
    inverse()
