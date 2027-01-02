"""Exact dimensions from Pauli words for three control examples."""
from itertools import product
PA='IXYZ'
def merge(a,b):
    return ''.join(PA[PA.index(x)^PA.index(y)] for x,y in zip(a,b))
def anti(a,b):
    return sum(x!='I' and y!='I' and x!=y for x,y in zip(a,b))%2
def examples(terms,m):
    # Terms with nontrivial port part have distinct Pauli characters on the port.
    # The drift commutator and conjugation by the port Pauli group isolate them.
    # Each transverse one-site hidden field acts on just one copy in these examples.
    bare='II'*m
    start={''.join(x+'I' for x in s) for s in product(PA,repeat=m)}-{bare}
    for i in range(m):
        for t in terms:
            if t[0]!='I': start.add('II'*i+t+'II'*(m-i-1))
    fields=['II'*i+t+'II'*(m-i-1) for i in range(m) for t in terms if t[0]=='I']
    # In the transverse case, start with each one-copy Z interaction.
    # One commutator with the remaining sum of fields yields that copy's X term.
    for t in fields:
        for x in list(start):
            if anti(t,x) and sum(anti(y,x) for y in fields)==1:start.add(merge(t,x))
    def close(words,lie):
        pending=list(words)
        while pending:
            a=pending.pop()
            for b in tuple(words):
                if lie and not anti(a,b):continue
                e=merge(a,b)
                if e not in words:
                    words.add(e)
                    pending.append(e)
        return words
    alg=close(start|{bare},False)
    dyn=close(start.copy(),True)
    # These sets must be invariant under every term of the actual drift.
    for i in range(m):
        for t in terms:
            h='II'*i+t+'II'*(m-i-1)
            for span in (alg,dyn):
                for x in span:assert not anti(h,x) or merge(h,x) in span
    center={x for x in alg if not any(anti(x,y) for y in alg)}
    assert dyn<=alg-center
    return len(alg),len(center),len(dyn)
if __name__=='__main__':
    for terms,expected in [
        (['ZZ'],[(8,2,6),(64,4,60)]),
        (['ZZ','IY'],[(16,1,10),(256,1,255)]),
        (['XX','YY','ZZ'],[(16,1,15),(256,1,255)])]:
        values=[examples(terms,k) for k in (1,2)]
        assert values==expected,(terms,values)
        print('+'.join(terms),'history, center, generated Lie dimensions for one then two copies:',values)
