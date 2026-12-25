"""An autonomous finite permutation experiment and exact shell counts."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb,log,sqrt
import numpy as np

def fib(n):
    a,b=1,1
    for _ in range(n):
        yield a
        a,b=b,a+b

def moves(n):
    yield (1,-1)+(0,)*(n-2)
    for k in range(n-2):
        yield (0,)*k+(1,1,-1)+(0,)*(n-3-k)

def check_layers(n,L):
    h=list(fib(n))
    def Q(v):return sum(a*b for a,b in zip(v,h))
    seen=set()
    levels=set()
    d=list(moves(n))
    for v in product(range(L+1),repeat=n):
        if v in seen:continue
        z=Q(v)
        assert z not in levels
        levels.add(z)
        seen.add(v)
        todo=[v]
        while todo:
            x=todo.pop()
            for r in d:
                for s in (1,-1):
                    y=tuple(a+s*b for a,b in zip(x,r))
                    if min(y)>=0 and max(y)<=L and y not in seen:
                        assert Q(y)==z
                        seen.add(y);todo.append(y)
    assert len(levels)==L*sum(h)+1
    return len(seen)

def coeff(L,h):
    a=[1]
    for k in h:
        u=[0]*(len(a)+L*k)
        for j in range(L+1):
            b=comb(L,j)
            for t,v in enumerate(a):u[t+j*k]+=v*b
        a=u
    assert sum(a)==2**(L*len(h))
    return a

def finite():
    weights=list(fib(4))
    for L in (5,45,90,180):
        E=7*L//5
        count=coeff(L,weights)[E]
        rest=coeff(L-1,weights)
        states=[sum(a*b for a,b in zip(s,weights)) for s in product([0,1],repeat=4)]
        marginal=[F(rest[E-i],count) for i in states]
        exact=[F(128,405*2**i) for i in states]
        assert sum(marginal)==sum(exact)==1
        tv=sum(abs(a-b) for a,b in zip(marginal,exact))/2
        event=count*F(128,405)**L/F(2**E)
        bound=sqrt(-log(float(event))/(2*L))
        if L%45==0:assert event>=F(1,(L+1)**4)
        assert float(tv)<bound
        print(f"L={L}. One register total variation {float(tv):.8f}, event bound {bound:.8f}.")

def generators(n):
    d=1<<n
    vals=list(product([0,1],repeat=n))
    def code(x):
        return sum(v*2**(n-1-i) for i,v in enumerate(x))
    for m in moves(n):
        gate=[]
        for v in vals:
            for s in (1,-1):
                w=tuple(a+s*b for a,b in zip(v,m))
                if min(w)>=0 and max(w)<=1:
                    gate.append(code(w)+1)
                    break
            else:gate.append(code(v)+1)
        yield tuple(gate)
    for i in range(n):
        yield tuple((-1)**v[i]*(j+1) for j,v in enumerate(vals))

def after(g,h):
    return tuple(g[x-1] if x>0 else -g[-x-1] for x in h)
def inverse(g):
    out=[0]*len(g)
    for i,x in enumerate(g):out[abs(x)-1]=(i+1)*(1 if x>0 else -1)
    return tuple(out)

def rotor(n):
    d=2**n
    e=tuple(range(1,d+1))
    letters=list(generators(n))
    group=[e]
    index={e:0}
    neighbours=[]
    for h in group:
        edges=[]
        for g in letters:
            gh=after(g,h)
            if gh not in index:index[gh]=len(group);group.append(gh)
            edges.append(index[gh])
        neighbours.append(edges)
    original=[set(a) for a in neighbours]
    stack=[0]; back=[]
    while stack:
        nxt=neighbours[stack[-1]]
        if nxt:stack.append(nxt.pop())
        else:back.append(stack.pop())
    trail=back[::-1]
    assert trail[0]==trail[-1]==0
    for u,v in zip(trail,trail[1:]):original[u].remove(v)
    length=len(trail)-1
    assert length==len(letters)*len(group) and not any(original)
    visit=np.bincount(trail[:-1])
    assert (visit==len(letters)).all()
    for j in (0,1,length//3,length-7):
        h=inverse(group[trail[j]])
        counts=np.bincount([index[after(group[k],h)] for k in trail[:-1]])
        assert (counts==len(letters)).all()
    # The twirl of each matrix unit equals the claimed shell channel.
    costs=np.array([sum(x*y for x,y in zip(bits,fib(n))) for bits in product([0,1],repeat=n)])
    z=np.asarray(group)
    pos=abs(z)-1;sgn=np.sign(z)
    for i in range(d):
        for j in range(d):
            v=np.zeros((d,d),int)
            np.add.at(v,(pos[:,i],pos[:,j]),sgn[:,i]*sgn[:,j])
            if i==j:
                use=costs==costs[i]
                assert np.array_equal(v*use.sum(),np.diag(use.astype(int))*len(group))
            else:assert not v.any()
    print(f"{n} sites. Group {len(group)}, rotor period {length}, {d*d} matrix units, four starts.")

if __name__=='__main__':
    rows=[check_layers(n,L) for n in range(2,8) for L in range(1,5)]
    print(len(rows),"size pairs and",sum(rows),"occupation vectors. Each charge layer connected.")
    finite()
    rotor(3);rotor(4)
    print("PASS. Constructed controls and exact counts only.")
