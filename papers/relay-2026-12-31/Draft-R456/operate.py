"""R456 finite energy routing. Fixed controls, reversibility and gate support.
Python 3.11, standard library. The predicate for a tag is evaluated as a
truth table. Its Boolean synthesis and controller cost are not simulated.
"""
from itertools import product
from collections import Counter
from fractions import Fraction as F


def bits(k,n):
    return tuple((k>>i)&1 for i in range(n))


def unary(k,n):
    assert 0<=k<=n
    return (1,)*k+(0,)*(n-k)


def targets():
    weights=[3**y.bit_count() for y in range(16)]
    n=[w//16 for w in weights]
    for y in sorted(range(16),key=lambda y:n[y]*16-weights[y])[:16-sum(n)]:
        n[y]+=1
    pairs=[(y,z) for y in range(16) for z in range(n[y])]
    assert len(pairs)==16 and max(n)==5
    shell=[a for a in product(range(4), repeat=4) if a.count(3)==1]
    assert len(shell)==108
    images={}
    out=Counter()
    for x,(y,z) in enumerate(pairs):
        # Four ordinary bits, four pair cells, sixteen signed reserve bits.
        old=bits(x,4)+(3,)*4+unary(8,16)
        new=bits(y,4)+shell[z]+unary(11+x.bit_count()-y.bit_count(),16)
        assert old not in images and new not in images
        images[old]=new
        images[new]=old
        out[y]+=1
    assert all(out[y]==n[y] for y in range(16))
    tv=sum(abs(F(n[y],16)-F(weights[y],256)) for y in range(16))/2
    assert tv==F(41,256)
    return images


def charge(i,v):
    return int(v==3) if 4<=i<8 else v


def energy(word):
    return sum(charge(i,v) for i,v in enumerate(word))


def route(word, table):
    initial=word
    label=word
    dest=table.get(label,label)
    assert energy(dest)==energy(label)
    # Three contiguous segments meet a neutral control at the work boundary.
    # Segment A: 4 pair cells. B: 20 unit bits. C: 48 temporary unit bits.
    # B and C are interleaved with padding of unit bits.
    pairs=list(word[4:8])
    unit=list(word[:4]+word[8:])+[0]*28
    aux=list(unary(24,48))
    before=energy(word)+sum(aux)
    moves=0
    for i in range(24):
        kind=4<=i<8
        lane=pairs if kind else unit
        idx=i-4 if kind or i>=8 else i
        # Bring the addressed cell to the head by identical-cell swaps.
        for j in range(idx,0,-1):
            lane[j-1],lane[j]=lane[j],lane[j-1]
            moves+=1
        diff=sum(charge(j,dest[j])-charge(j,label[j]) for j in range(i))
        boundary=24-diff
        assert aux==list(unary(boundary,48))
        assert lane[0]==label[i]
        # Same gate list for every input. Active based on a neutral copy.
        for k in range(48):
            # Bring bank coordinate k to the central boundary.
            for j in range(k,0,-1):
                aux[j-1],aux[j]=aux[j],aux[j-1]
            moves+=k
            for a in range(4 if kind else 2):
                for b in range(4 if kind else 2):
                    if a==b:
                        continue
                    delta=charge(i,b)-charge(i,a)
                    needed=boundary-1 if delta>0 else (boundary if delta<0 else 0)
                    if (a,b,k)!=(label[i],dest[i],needed):
                        continue
                    prev=charge(i,lane[0])+aux[0]
                    if delta==0:
                        if lane[0] in (a,b):
                            lane[0]=b if lane[0]==a else a
                    else:
                        v=int(delta>0)
                        if (lane[0],aux[0])==(a,v):
                            lane[0],aux[0]=b,1-v
                        elif (lane[0],aux[0])==(b,1-v):
                            lane[0],aux[0]=a,v
                    assert prev==charge(i,lane[0])+aux[0]
            for j in range(k):
                aux[j],aux[j+1]=aux[j+1],aux[j]
            moves+=k
        for j in range(idx):
            lane[j],lane[j+1]=lane[j+1],lane[j]
            moves+=1
        assert sum(unit)+pairs.count(3)+sum(aux)==before
    assert aux==list(unary(24,48)) and sum(unit[20:])==0
    final=tuple(unit[:4]+pairs+unit[4:20])
    assert final==dest and table.get(final,final)==initial
    return final,moves


if __name__=="__main__":
    table=targets()
    extra=[(0,)*24,(1,)*24,(0,)*4+(2,)*4+(1,)*16]
    samples=list(table)+extra
    counts=set()
    for word in samples:
        result,count=route(word,table)
        assert route(result,table)[0]==word
        counts.add(count)
    assert len(counts)==1
    print("Four incoming bits. 4 pair cells, 16 reserve bits, 48 temporary bits.")
    print("16 forward, 16 reverse and 3 untouched words. Every inverse checked.")
    print("Identical-lane swaps per pass", counts.pop())
    print("Temporary charge, idle padding and total energy restored or conserved.")
    print("Joint TV of rounded four-letter law 41/256. No timing or controller claim.")
