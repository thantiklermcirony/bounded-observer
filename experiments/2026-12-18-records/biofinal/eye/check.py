"""Exact finite feasibility of an additive duration table with bounded errors.
Usage: python check.py readings.csv 3 [bounds.csv]
Times in readings.csv can be blank. Optional bounds constrain differences.
"""
import csv,sys,json
from pathlib import Path
from fractions import Fraction as Q
def load(path):
    with Path(path).open(encoding='utf-8-sig') as f:
        header,*rows=csv.reader(f)
    if len(header)<2 or not rows:raise ValueError('Missing starts or marks')
    def labels(seq):
        if not all(seq) or len(seq)!=len(set(seq)):raise ValueError('Use distinct nonblank labels')
        return seq
    marks=labels(header[1:])
    if any(len(row)!=len(header) for row in rows):raise ValueError('Inconsistent row size')
    starts=labels([r[0] for r in rows])
    obs=[(row[0],j,Q(s.strip())) for row in rows for j,s in zip(marks,row[1:]) if s.strip()]
    if not obs:raise ValueError('At least one duration is required')
    return starts,marks,obs
def readbounds(path):
    with Path(path).open(encoding='utf-8-sig') as f:
        return [(r['first'],r['second'],Q(r['lower']),Q(r['upper'])) for r in csv.DictReader(f)]
def check(table,e,bounds=()):
    """A start i has potential -A_i. A mark j has potential B_j.
    For each edge u -> v of weight w, require p[v] <= p[u] + w.
    """
    if e<0:raise ValueError('Negative allowance')
    starts,marks,obs=table
    V=['S.'+s for s in starts]+['M.'+j for j in marks]
    edges=[]
    def interval(a,b,l,h,source):
        if l>h or a not in V or b not in V:raise ValueError((a,b,l,h))
        edges.extend([(a,b,h,source),(b,a,-l,source)])
    for i,j,t in obs:interval('S.'+i,'M.'+j,t-e,t+e,i+' / '+j)
    for a,b,l,h in bounds:interval(a,b,l,h,'external constraint')
    dist=dict.fromkeys(V,Q(0));previous={}
    # Bellman-Ford with a free source at every vertex
    for _ in V:
        last=None
        for u,v,w,k in edges:
            if dist[u]+w<dist[v]:
                previous[v]=(u,v,w,k)
                dist[v]=dist[u]+w;last=v
        if last is None:
            assert all(dist[v]-dist[u]<=w for u,v,w,k in edges)
            return dict(feasible=True,values={k:str(v) for k,v in dist.items()})
    for _ in V:last=previous[last][0]
    cyc=[];node=last
    while True:
        edge=previous[node];cyc.append(edge);node=edge[0]
        if node==last:break
    cyc=cyc[::-1];weight=sum(a[2] for a in cyc)
    assert weight<0 and all(cyc[i-1][1]==a[0] for i,a in enumerate(cyc))
    return dict(feasible=False,total_weight=str(weight),cycle=[(u,v,str(w),k) for u,v,w,k in cyc])
if __name__=='__main__':
    if len(sys.argv) not in (3,4):raise SystemExit(__doc__)
    print(json.dumps(check(load(sys.argv[1]),Q(sys.argv[2]),readbounds(sys.argv[3]) if len(sys.argv)==4 else []),indent=2))
