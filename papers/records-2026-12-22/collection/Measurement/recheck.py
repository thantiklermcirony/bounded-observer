"""Use the second circumference as a ruler. Keep first and follow-up runs separate."""
import numpy as np
from size import read,measurements,stats,dist
from longer import plan
from collections import defaultdict
from analyze import results
from ruler import change

def both():
    extra=defaultdict(list)
    for g in read("longer.txt",plan()):
        for row in g:extra[row[0][0]].append(row)
    assert set(extra)=={56,112,103,206,188,376} and all(len(v)==8 for v in extra.values())
    rows=measurements()
    return {m:(a,b,extra[m],extra[2*m]) for m,(_,_,_,_,_,a,b) in rows.items()}
def pooled(a,b,k=2,cut=slice(None)):
    first,se=stats(dist(a,k,cut))
    if not b:return first,se
    sub=slice(0,12) if cut.stop==6 else (slice(12,None) if cut.start==6 else cut)
    x,err=stats(dist(b,k,sub))
    return (first+2*x)/3,np.hypot(se,2*err)/3
def ratio(a,b,c,d,k=2,cut=slice(None)):
    u,v=pooled(a,c,k,cut)
    w,z=pooled(b,d,k,cut)
    return 8*u/w,(8*u/w)*np.hypot(v/u,z/w)
def main():
    print("M repeat4 se repeat8 se repeat_ratio se first_ratio se")
    groups=both()
    for m,(a,b,c,d) in groups.items():
        if not c:continue
        p,q=stats(dist(c)),stats(dist(d))
        print(m,*(format(v,'.6f') for v in (*p,*q,*ratio(c,d,[],[]),*ratio(a,b,[],[]))))
    print("M combined4 se combined8 se ratio se early late first_half second_half")
    for m,g in groups.items():
        a,b,c,d=g
        print(m,*(format(v,'.6f') for v in (*pooled(a,c),*pooled(b,d),*ratio(*g),ratio(*g,1)[0],
               ratio(*g,3)[0],ratio(*g,2,slice(0,6))[0],ratio(*g,2,slice(6,None))[0])))
    z=groups[32][1]
    delta=dist(z,3)-dist(z,2)
    print("M=64 late minus default mean, se, positive count",*map(lambda x:format(x,'.6f'),stats(delta)),sum(delta>0))
    print("M Q original_xi correlation_xi measured_new_units reference_new_units modified_new_units")
    from predict import centered
    for row in list(results())[:12]:
        M,T,Q,v=row[:4]
        m=min(groups,key=lambda m:abs(2*m-M))
        a,b,c,d=groups[m]
        xi=a[0][0][3]
        x=2*m/pooled(b,d)[0]
        print(M,Q,xi,format(x,'.5f'),format(v*x/xi,'.5f'),format(change(Q,M/x,0),'.5f'),
              centered(Q,M,x,True),flush=True)
if __name__=="__main__":main()
