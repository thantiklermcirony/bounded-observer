"""Restricted direction of communication. Bounds are conditional on exact returns."""
from collect import D,prefix,F,Counter
from itertools import product

def comps(z,labels):
    remain=set(labels);ans=[]
    while remain:
        old=set()
        conn={next(iter(remain))}
        while conn!=old:
            old=conn.copy()
            conn|={i for i in remain for j in old if i!=j and (abs(i-j)&-abs(i-j))&z==0}
        remain-=conn
        ans.append(sorted(conn))
    return ans
weights=[3,2,1,2,2,2,2,2]  # count/16
cache={}
def payoff(L):
    # L[d] is 8 times the conditional probability of this message.
    labels=tuple(i for i,v in enumerate(L) if v)
    if labels not in cache:
        cache[labels]=[comps(z,labels) for z in D]
    return sum(weights[z]*sum(max(L[i] for i in cell) for cell in cells)
               for z,cells in enumerate(cache[labels]))
def best():
    winners=[]
    score=-1
    raw=-1
    records=[]
    for mask in range(1<<14):
        # The h=1 response can be fixed at 0 by renaming the bit.
        L=tuple(sum(w*((mask>>(h-2+d%h))&1) for h,w in [(2,2),(4,1),(8,1)]) for d in D)
        value=payoff(L)+payoff(tuple(8-x for x in L))
        base=sum(weights[z]*sum(max(L[i::prefix(z)])-min(L[i::prefix(z)]) for i in range(prefix(z))) for z in D)
        if base>raw: raw=base;records=[]
        if base==raw:records.append((mask,L))
        if value>score:
            winners=[];score=value
        if value==score:winners.append((mask,L))
    assert F(raw,8*8*16)==F(7,128) and records[0][0]==973
    assert F(score,8*8*16)==F(3,8) and winners[0][0]==341
    print('Noisy slope over 5/16 times (1-2p):',F(raw,8*8*16),'winning maps:',len(records),'first:',records[0])
    return F(score,8*8*16),winners
if __name__=='__main__':
    a,win=best()
    print('One-way preserved sender, receiver may use conditional ensemble.')
    print('16384 codes up to exchanging outcomes. Best score',a,'winners',len(win))
    print('First three optimal maps, numerator of Pr(send 1|d) over 8:',win[:3])
    for L in [(0,4,0,4,0,4,0,4),(0,0,0,0,8,8,8,8),(0,8,0,8,0,8,0,8)]:
        print(L,F(payoff(L)+payoff(tuple(8-x for x in L)),8*8*16))
    oracle=Counter()
    for t in product([0,8],repeat=8):
        oracle[F(payoff(t)+payoff(tuple(8-x for x in t)),8*8*16)]+=1
    assert max(oracle)==F(1,2)
    print('Oracle conditional ensemble. Best noiseless bit',max(oracle),'winning maps',oracle[max(oracle)])
