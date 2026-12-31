"""Exact arithmetic certificates for finite probability menus, plus matrix stress tests."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random
import numpy as np

def add(*pairs):
    out=defaultdict(Q)
    for c,v in pairs:
        for name,x in v.items():
            out[name]+=c*x
    return {name:x for name,x in out.items() if x}

def var(x):
    return {x:Q(1)}

def row(*args):
    assert len(args) in (2,3)
    return var(tuple(args))

def check(proof,target):
    eq={}
    for names,k in proof.items():
        eq=add((1,eq),*((k,var(name)) for name in names))
    assert eq==target,(eq,target)
    return sum(map(abs,proof.values()))

def rational(t):
    assert 0<=t<=1
    # At step i, x is the fractional part of i*t.
    # Certificate has left side i*p(t) - p(x) and RHS floor(i*t).
    zero=add((1,row(Q(0),Q(0),Q(1))),(-1,row(Q(0),Q(1))))
    if t==0: return zero
    if t==1: return add((1,row(Q(0),Q(1))),(-1,zero))
    def gate(x,y):
        if x+y<1:
            z=x+y
            return z,add((1,row(x,y,1-z)),(-1,row(z,1-z)))
        z=x+y-1
        return z,add((1,row(x,1-x)),(1,row(y,1-y)),(-1,row(1-x,1-y,z)))
    x=t
    proof={}
    for bit in bin(t.denominator)[3:]:
        x,b=gate(x,x)
        proof=add((2,proof),(1,b))
        if bit=="1":
            x,b=gate(x,t)
            proof=add((1,proof),(1,b))
    assert x==0
    return add((1/Q(t.denominator),proof),(1/Q(t.denominator),zero))

def rational_test(t):
    p=rational(t)
    assert all(sum(r)==1 and min(r)>=0 for r in p)
    assert check(p,var(t))<=3 and sum(p.values())==t
    assert len(p)<=2+6*(t.denominator.bit_length()-1)
    return p

def ordered(spectrum):
    t=sum(spectrum)/len(spectrum)
    positive=[x for x in spectrum if x>t]
    negative=[x for x in spectrum if x<t]
    vals=[x for x in spectrum if x==t]
    partial=[Q(0)]*len(vals)
    now=0
    while positive or negative:
        x=(negative if now>0 or not positive else positive).pop()
        now+=x-t
        vals.append(x)
        partial.append(now)
    assert now==0
    h=[s-min(partial) for s in partial]
    assert max(h)<=max(vals)-min(vals)
    assert all(x+h[i-1]==t+h[i] for i,x in enumerate(vals))
    return vals,h,t

def short(spectrum):
    # All leaf effects diagonal in this eigenbasis. Y maps i+1 to i.
    v,h,t=ordered(spectrum)
    s=rational_test(t)
    proof=add((1,s),(1,row("B","C")),(-1,row("b","b","C")),
              (-1,row(t,"J")),(1,row("a","a","J")),
              (2,row("b","Y","D")),(-2,row("a","Z","D")))
    for i,x in enumerate(v):
        effects={"B":x,"C":1-x,"b":x/2,"J":1-t,"a":t/2,"Y":h[i-1]/2,
                 "Z":h[i]/2,"D":1-(t+h[i])/2}
        assert min(effects.values())>=0
        assert all(sum(effects.get(name,name) for name in r)==1 for r in proof)
    assert sum(proof.values())==t
    assert check(proof,{"B":Q(1),"Y":Q(2),"Z":Q(-2)})<=11
    return len(proof)

def adj(u):
    return u.conj().T

def effect(x):
    return adj(x)@x

def root(e):
    d,v=np.linalg.eigh((e+adj(e))/2)
    assert min(d)>-1e-9
    return (v*np.sqrt(np.maximum(d,0)))@adj(v)

def close(x,y):
    assert np.max(np.abs(x-y))<1e-8

def make_unitary(rng,n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

def views(n):
    x=np.roll(np.eye(n),1,axis=0)
    z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
    return [np.linalg.matrix_power(x,i)@np.linalg.matrix_power(z,j)
            for i in range(n) for j in range(n)]

def tree(B,t,rng):
    n=len(B);I=np.eye(n);g=views(n);r=len(g)
    L=1<<(r-1).bit_length()
    S=float(t)**.5*I
    sample=[(f"v{j}",B@u) for j,u in enumerate(g)]
    close(sum(effect(v) for _,v in sample)/r,effect(S))
    # Check a nontracial control and a matrix-level normalization separately.
    psi=make_unitary(rng,n)[:,0]
    chances=[np.linalg.norm(v@psi)**2 for _,v in sample]
    close(sum(chances)/r,float(t))
    level=[(name,v,{}) for name,v in sample]+[(t,S,{})]*(L-r)
    ctr=0
    while len(level)>1:
        nxt=[]
        for j in range(0,len(level),2):
            a,A,proof1=level[j]; b,D,proof2=level[j+1]
            c=t if len(level)==2 else f"mid{ctr}"
            C=S if c==t else root((effect(A)+effect(D))/2)
            x,y,w,u,v=[f"{label}{ctr}" for label in "xywuv"]
            ctr+=1
            X=A/np.sqrt(2);Y=D/np.sqrt(2)
            U=root(I-effect(A));V=root(I-effect(D));W=root(I-effect(C))
            for cols in [(A,U),(X,X,U),(D,V),(Y,Y,V),(X,Y,W),(C,W)]:
                close(sum(map(effect,cols)),I)
            # Certificate p(C)-(p(A)+p(D))/2.
            proof=add((1,row(c,w)),(-1,row(x,y,w)),(Q(1,2),row(x,x,u)),
                      (Q(-1,2),row(a,u)),(Q(1,2),row(y,y,v)),(Q(-1,2),row(b,v)),
                      (Q(1,2),proof1),(Q(1,2),proof2))
            nxt.append((c,C,proof))
        level=nxt
    joint=add((1,rational_test(t)),(-Q(L,r),level[0][2]))
    target={name:Q(1,r) for name,_ in sample}
    assert sum(joint.values())==t
    assert check(joint,target)<=3+4*(L.bit_length()-1)*Q(L,r)
    return max(chances)-min(chances),len(joint)


def main():
    if not __debug__: raise RuntimeError("Enable assertions.")
    rng=Random(525)
    tab={Q(m,q) for q in range(1,65) for m in range(q+1)}
    tab.update([Q(1,2**100),Q(123456789,10**12+39)])
    for t in sorted(tab):rational_test(t)
    print("Distinct rational certificates",len(tab),"largest denominator bits",max(t.denominator.bit_length() for t in tab))
    print("One-third rows and coefficients")
    for names,c in rational_test(Q(1,3)).items():
        print(" + ".join(map(str,names)),":",c)
    count=0
    for n in [2,3,4,8,16,31,64]:
        for _ in range(24):
            short([Q(rng.randrange(113),112) for _ in range(n)])
            count+=1
    print("Exact auxiliary comparisons",count)
    ng=np.random.default_rng(525)
    count=0
    for n in [2,3,4,5,7,8]:
        for j in range(3):
            diag=[Q(rng.randrange(15),14) for i in range(n)]
            B=make_unitary(ng,n)@np.diag(np.sqrt([float(s) for s in diag]))@make_unitary(ng,n)
            t=sum(diag)/n
            spread,size=tree(B,t,ng)
            if j==0:print("levels",n,"lists",size,"initial spread",round(spread,5),"average",str(t))
            count+=1
    print("Full trees",count)
    # Violates the one-third prediction while obeying binary lists and reversal.
    f=lambda t:t*t/(t*t+(1-t)*(1-t))
    assert all(f(t)+f(1-t)==1 for t in tab)
    assert f(Q(1,3))==Q(1,5)
    print("Two-branch rival at 1/3:",f(Q(1,3)))
    # An oblique idempotent mimics the repeated record at every length.
    V=np.array([[1,1],[0,0]])
    assert np.array_equal(V@V,V) and np.trace(effect(V))==2
    assert np.trace(effect(V)@effect(V))==4
    print("Oblique repeat weight 2, reversed test 4, expected 2.")

if __name__=="__main__":
    main()
