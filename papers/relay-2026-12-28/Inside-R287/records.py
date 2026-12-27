"""Word algebra. u=+1, d=-1. A record lists first discoveries."""
from itertools import product
from collections import Counter

def pairs(s):
    yield 'k','h'
    yield 'hu','uh'
    yield 'hd','dh'
    for a,b in [('u','d'),('d','u')]:
        for j in range(1,s+1):
            yield a*j+b*j+a,a*j+b*(j-1)+'hh'

def key(w):
    lo=hi=y=0
    out=''
    for x in w:
        y+=int(x=='u')-int(x=='d')
        if y<lo:lo=y;out+='d'
        if y>hi:hi=y;out+='u'
    return out,y-lo

def normal(record,end,n):
    pos=0
    out=''
    for i,x in enumerate(record):
        out+=x*(i-pos+1 if x=='u' else pos+1)
        pos=i+1 if x=='u' else 0
    out+=('d' if pos>end else 'u')*abs(pos-end)
    return out+'h'*(n-len(out))

def shrink(w,s):
    n,t=len(w),0
    traps=('u'*(s+1),'d'*(s+1))
    while not any(z in w for z in traps):
        for a,b in pairs(s):
            if a in w:
                w=w.replace(a,b,1)
                t+=1
                break
        else:
            assert w==normal(*key(w),n) and t<=2*(n+1)**2
            return w,t
    assert t<=2*(n+1)**2
    return None,t

def counts(s,n):
    states={('',0):1}
    for _ in range(n):
        nxt=Counter()
        for (r,j),v in states.items():
            nxt[r,j]+=2*v
            if j<len(r):nxt[r,j+1]+=v
            elif len(r)<s:nxt[r+'u',j+1]+=v
            if j:nxt[r,j-1]+=v
            elif len(r)<s:nxt[r+'d',0]+=v
        states=nxt
    return states

def graph(s,n):
    parent={}
    def find(a):
        parent.setdefault(a,a)
        while parent[a]!=a:
            parent[a]=parent[parent[a]]
            a=parent[a]
        return a
    def union(a,b):parent[find(a)]=find(b)
    errors=0
    words=[''.join(w) for w in product('hkud',repeat=n)]
    for w in words:
        for a,b in pairs(s):
            for t in range(n+1-len(a)):
                if w.startswith(a,t):union(w,w[:t]+b+w[t+len(a):])
        if 'u'*(s+1) in w or 'd'*(s+1) in w:union(w,'!')
    classes={}
    legal=Counter()
    cost=0
    for w in words:
        k=key(w)
        end,t=shrink(w,s)
        cost=max(cost,t)
        if len(k[0])>s:
            assert find(w)==find('!') and end is None
            errors+=1
        else:
            assert end==normal(*k,n) and find(w)!=find('!')
            assert classes.setdefault(k,find(w))==find(w)
            legal[k]+=1
    assert len(set(classes.values()))==len(classes) and legal==counts(s,n)
    return len(words),len(classes),errors,cost

def cycle(s):
    ring='u'*s+'d'*s
    def pr(w):
        return sum((ring*3).startswith(w,i) for i in range(2*s))/(2*s)
    for a,b in pairs(s-1):
        assert pr(a)==pr(b)==0
    assert pr('u'*s+'d'*s+'u')==1/(2*s)
    assert pr('u'*(s+1))==pr('d'*(s+1))==0

if __name__=='__main__':
    total=0
    print('S n words live-components trapped largest reduction')
    for s in range(1,5):
        cycle(s)
        for n in (3,5,6,7,8):
            row=graph(s,n)
            total+=row[0]
            print(s,n,*row)
    print('Word checks',total)
    for s in range(1,8):
        n=(s*(s+1))//2+s
        rank=sum((r+1)*2**r for r in range(s+1))
        assert len(counts(s,n))==rank==s*2**(s+1)+1
    print('Saturated ranks verified through S=7')
