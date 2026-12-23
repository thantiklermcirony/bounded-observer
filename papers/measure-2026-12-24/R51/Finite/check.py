"""Exact checks of a small finite absorption problem. Python 3, no packages.

This runs tiny rational LPs by vertex enumeration. For long data series use
the same constraints with a scalable LP solver. No floating point tests.
"""
from fractions import Fraction as F
from itertools import combinations

if not __debug__:
    raise RuntimeError("Enable assertions.")


class Form(tuple):
    """Affine function with its constant in the last coordinate."""
    def __new__(cls, seq):
        return tuple.__new__(cls, map(F, seq))

    def __add__(self, other):
        if isinstance(other, Form):
            return Form(x+y for x,y in zip(self,other))
        return Form((*self[:-1],self[-1]+other))

    __radd__=__add__

    def __neg__(self):
        return Form(-x for x in self)

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return other+(-self)

    def __mul__(self, scale):
        return Form(scale*x for x in self)

    __rmul__=__mul__

    def __truediv__(self, scale):
        return self*(F(1)/scale)

    def __call__(self, x):
        return self[-1]+sum(a*b for a,b in zip(self[:-1],x))


def single_vertex(rows):
    """Solve the active equalities, discarding singular systems."""
    a=[list(row) for row in rows]
    n=len(a)
    for j in range(n):
        k=next((i for i in range(j,n) if a[i][j]),None)
        if k is None: return None
        a[j],a[k]=a[k],a[j]
        p=a[j][j]
        a[j]=[v/p for v in a[j]]
        for i in range(n):
            if i!=j and a[i][j]:
                m=a[i][j]
                a[i]=[u-m*v for u,v in zip(a[i],a[j])]
    return tuple(-row[-1] for row in a)


def vertices(n,ineq):
    # All constraints read form >= 0.
    if any(not any(y[:-1]) and y[-1]<0 for y in ineq):
        return set()
    rows=list(dict.fromkeys(y for y in ineq if any(y[:-1])))
    out=set()
    for active in combinations(rows,n):
        x=single_vertex(active)
        if x is not None and all(a(x)>=0 for a in rows):
            out.add(x)
    return out


def trim(V,rules):
    """Enforce g=0 => h=0 on a bounded face where g,h are nonnegative.
    Removing vertices is valid only because h=0 is a supporting face.
    The mean of the surviving vertices witnesses all non-forced strict gaps.
    """
    while V:
        keep=V
        for g,h in rules:
            if not any(g(x)>0 for x in V):
                keep={x for x in keep if h(x)==0}
        if keep==V:
            break
        V=keep
    return V


def center(V):
    return tuple(sum(z)/len(V) for z in zip(*V))


def problem(data,query):
    """data = {scale: (lower,upper)}. Scale 1 may be unknown.
    Each 'reading' is b^4*(h^2-(1+b^-3)^2)."""
    times=sorted(set(map(F,data))|{F(1),F(query)})
    assert min(times)==1
    k=times.index(query)
    limits=[]
    for t in times:
        lo,hi=map(F,data.get(t,(0,t)))
        limits.append((max(F(0),lo),min(t,hi)))
    if any(l>h for l,h in limits): return None
    n=2+sum(l!=h for l,h in limits)
    zero=Form([0]*(n+1))
    var=iter(Form([int(i==j) for j in range(n)]+[0]) for i in range(n))
    r=[]; cons=[]
    for l,h in limits:
        y=next(var) if l!=h else zero+l
        r.append(y)
        cons.extend([y-l,h-y])
    u,v=next(var),next(var)
    # d[0]=0, d[1] first secant, d[-1] terminal budget slope.
    d=[zero]+[(r[i]-r[i-1])/(t-times[i-1]) for i,t in enumerate(times) if i]
    d.append(r[-1]/times[-1])
    cons.extend(d[i+1]-d[i] for i in range(len(d)-1))
    A,B=d[k],d[k+1]
    cons.extend([u-A,v-u,B-v])
    rules=[]
    if k:
        rules.append((A-d[k-1],u-A))
    else:
        cons.append(-u)
    if k+1<len(times):
        rules.append((d[k+2]-B,B-v))
    V=trim(vertices(n,cons),rules)
    if not V: return None
    t=times[k]
    outputs={"U-":u, "U+":v,"M-":r[0]-r[k]+u*t,"M+":r[0]-r[k]+v*t,
             "L-":r[k]-u*t,"L+":r[k]-v*t,"atom":(v-u)*t,"R":r[k]}

    def witness(pt):
        # Reconstruct a physical measure and check every value and one-sided output.
        slopes=[x(pt) for x in d]
        atoms={}
        def change(x,delta):
            assert delta>=0
            if delta: atoms[x]=atoms.get(x,F(0))+x*delta
        # Start with the ordinary straight segments except the two around k.
        for i,y in enumerate(times):
            if abs(i-k)>1:
                change(y,slopes[i+1]-slopes[i])
        if k:
            L,a=slopes[k-1:k+1]
            y=times[k-1]
            if a>L:
                z=t-(t-y)*(a-L)/(u(pt)-L)
                assert y<=z<t
                change(z,u(pt)-L)
            else: assert u(pt)==a
        else: assert u(pt)==0
        change(t,v(pt)-u(pt))
        if k+1<len(times):
            b,C=slopes[k+1:k+3]
            y=times[k+1]
            if b<C:
                z=t+(y-t)*(C-b)/(C-v(pt))
                assert t<z<=y
                change(z,C-v(pt))
            else: assert v(pt)==b
        lam=r[0](pt)
        assert all(z>=1 for z in atoms) and sum(atoms.values())<=lam
        for i,y in enumerate(times):
            assert lam+sum((y/z-1)*m for z,m in atoms.items() if z<=y)==r[i](pt)
        for side in ('-','+'):
            take=lambda z: z<t or (z==t and side=='+')
            assert sum(m/z for z,m in atoms.items() if take(z))==outputs['U'+side](pt)
            assert sum(m for z,m in atoms.items() if take(z))==outputs['M'+side](pt)

    witness(center(V))
    def bounds(name):
        objective=outputs[name]
        endpoints=[]
        for fn in (min,max):
            y=fn(map(objective,V))
            face=trim({x for x in V if objective(x)==y},rules)
            endpoints.append((y,bool(face)))
            if face: witness(center(face))
            else:
                x=next(x for x in V if objective(x)==y)
                for scale in (10,1000):
                    z=tuple(a+(b-a)/scale for a,b in zip(x,center(V)))
                    witness(z)
        (l,lc),(h,hc)=endpoints
        return ('[' if lc else '(')+str(l)+', '+str(h)+(']' if hc else ')')
    return {name:bounds(name) for name in outputs}

def present(title,data,t):
    result=problem(data,t)
    print(title,"at b =",t)
    if result:
        for key in ('R','U-','U+','M-','M+','L-','L+','atom'):
            print("  %-5s %s"%(key,result[key]))
    else: print("  infeasible")
    return result


def closed_forms(a,c,ra,rc,L,C,t,lam):
    """Unmeasured t inside an observed gap. Assumes a feasible fixed dataset."""
    dt,ds=t-a,c-t
    assert dt>0 and ds>0
    u0=max(L,(rc-ra-C*ds)/dt)
    v1=min(C,(rc-ra-L*dt)/ds)
    r=ra+u0*dt
    assert r==rc-v1*ds
    return (u0,v1,lam-r+t*u0,lam-r+t*v1)


def smooth_test(times,r,k):
    """Exact data only. Return the smooth U range at node k, or None."""
    times,r=list(map(F,times)),list(map(F,r))
    n=len(r)-1
    assert times[0]==1 and n>=1
    d=[F(0)]+[(r[i+1]-r[i])/(times[i+1]-times[i]) for i in range(n)]
    d.append(r[-1]/times[-1])
    w=[d[i+1]-d[i] for i in range(n+1)]
    assert min(w)>=0 and r[0]<=1
    graph=all(w[i]==0 or (i and w[i-1]>0) or w[i+1]>0 for i in range(n))
    # right[i] is the contribution of the open gap i to node i+1.
    zero=Form([0]*(n+1))
    right=[Form([int(i==j) for j in range(n)]+[0]) for i in range(n)]
    left=[w[i]-(right[i-1] if i else zero) for i in range(n)]
    slack=w[-1]-right[-1]
    pairs=list(zip(left,right))
    rules=pairs+[(y,x) for x,y in pairs]
    V=trim(vertices(n,[*left,*right,slack]),rules)
    assert bool(V)==graph
    if not V: return None
    U=d[k]+(right[k-1] if k else zero)

    def replay(pt):
        # Each (center,mass) represents a symmetric bump of dM/y.
        bumps=[]
        for i,(x,y) in enumerate(pairs):
            u,v=x(pt),y(pt)
            if u==v==0: continue
            z=(times[i]*u+times[i+1]*v)/(u+v)
            assert times[i]<z<times[i+1]
            bumps.append((z,u+v))
        assert sum(z*m for z,m in bumps)+times[-1]*slack(pt)==r[0]
        assert sum(m for z,m in bumps if z<times[k])==U(pt)
        for t,h in zip(times,r):
            assert r[0]+sum((t-z)*m for z,m in bumps if z<t)==h

    replay(center(V))
    res=[]
    for fn in (min,max):
        val=fn(map(U,V))
        face=trim({x for x in V if U(x)==val},rules)
        if face: replay(center(face))
        res.append((val,bool(face)))
    (l,lc),(h,hc)=res
    return ('[' if lc else '(')+str(l)+', '+str(h)+(']' if hc else ')')


def compare():
    # Rational grids with the first gap saturated, last gap saturated,
    # isolated extreme values, and both open-end cases.
    lam=F(1)
    trials=0
    for a0,a1,a2 in ((0,0,0),(0,1,2),(1,2,3),(1,1,3),(1,2,2),(1,2,4)):
        l,m,c=(F(k,10) for k in (a0,a1,a2))
        r=(lam,lam+l,lam+l+m,lam+l+m+c)
        assert r[3]>=4*c
        data={j+1:(z,z) for j,z in enumerate(r)}
        for x in (F(9,4),F(5,2),F(11,4)):
            y=problem(data,x)
            u,v,p,q=closed_forms(F(2),F(3),r[1],r[2],l,c,x,lam)
            assert y is not None
            for key,a,b in (('U',u,v),('M',p,q)):
                core=str(a)+', '+str(b)
                assert y[key+'-']=='['+core+(']' if u==v or u>l else ')')
                assert y[key+'+']==('[' if u==v or v<c else '(')+core+']'
            trials+=1
    print("Explicit interior formulas and endpoint inclusion agree with",trials,"rational LPs.")


if __name__=='__main__':
    unit={1:(1,1)}
    exact={**unit,2:(F(5,4),)*2,3:(F(7,4),)*2}
    case=present("Three exact readings",exact,2)
    assert case['U-']==case['U+']=='[1/4, 1/2]'
    assert case['M-']==case['M+']==case['L-']==case['L+']=='[1/4, 3/4]'
    case=present("Between readings",{**unit,3:(F(3,2),)*2},2)
    assert case['U-']=='[0, 1/2)' and case['U+']=='(0, 1/2]'
    assert case['M-']=='[0, 1)' and case['M+']=='(0, 1]'
    intervals={1:('.9','1'),2:('1.2','1.3'),3:('1.7','1.8')}
    case=present("Intervals with uncertain initial budget",intervals,2)
    assert case['U-']==case['U+']=='[1/5, 3/5]'
    assert case['M-']==case['M+']=='[1/5, 1]'
    assert case['L-']==case['L+']=='[0, 4/5]'
    case=present("Query after last reading",exact,4)
    assert case['U-']==case['U+']=='[1/2, 7/12]'
    assert case['M-']==case['M+']=='[3/4, 1]'
    case=present("Initial scale, no prior budget",{2:(F(3,2),)*2},1)
    assert case['U-']=='[0, 0]' and case['R']=='[3/4, 1]'
    case=present("Budget failure",{**unit,2:(1,1),3:(2,2)},2)
    assert case is None
    case=problem({1:(0,0)},1)
    assert case['U+']==case['M+']=='[0, 0]'
    compare()
    print("All reported included endpoints replayed against positive atomic measures.")
    smooth=smooth_test([1,2,3],[1,'1.25','1.75'],1)
    assert smooth=='(1/4, 1/2]'
    print("Three exact readings, smooth U at scale 2:",smooth)
    forced={1:(1,1),2:(1,1),3:('1.5','1.5'),4:(2,2)}
    assert problem(forced,2)['atom']=='[1, 1]'
    assert smooth_test([1,2,3,4],[1,1,'1.5',2],1) is None
    print("R=(1,1,3/2,2) at b=(1,2,3,4) forces a unit atom at 2. Smooth fit impossible.")
