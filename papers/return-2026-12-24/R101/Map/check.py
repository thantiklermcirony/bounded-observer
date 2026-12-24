"""Blindly reconstruct Sycamore repetition layouts from sign records.

Offline check: python -B check.py
Recompute using the original archive: python -B check.py --source PATH
See README.md and Plan.txt. Google Quantum AI, Zenodo 11403595, CC BY 4.0.
"""
import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
import random
import re
import zipfile
import numpy as np

HERE=Path(__file__).resolve().parent
N=100_000
SAMPLES=(0,1,3,2,4,5,6,7,8,9,10,11,12)
def components(C):
    left=set(range(len(C)))
    parts=[]
    while left:
        comp={min(left)}
        frontier=comp
        while frontier:
            links=set(np.flatnonzero(np.any(4*np.abs(C[sorted(frontier)])>N,axis=0)))
            frontier=links-comp
            comp.update(frontier)
        parts.append(sorted(comp))
        left-=comp
    singles=np.array([c[0] for c in parts if len(c)==1])
    groups=np.array([c for c in parts if len(c)>1])
    assert len(singles)==21 and groups.shape==(20,20),[len(c) for c in parts]
    return singles,groups

def anchor(V):
    # V[g,i,p] holds the signed triple sum for track candidate g,
    # event i and unordered pair p among the inferred singletons.
    pairs=np.array(list(itertools.combinations(range(21),2)))
    vals=np.abs(V.reshape(20,-1))
    big=np.sort(vals,axis=1)
    assert np.all(big[:,-1]>big[:,-2])
    k=np.argmax(vals,axis=1)
    ends=pairs[k%len(pairs)]
    start=k//len(pairs)
    # Recover a path. Data qubits are vertices, repeated meters identify edges.
    counts=np.bincount(ends.ravel(),minlength=21)
    assert (counts==1).sum()==2 and (counts==2).sum()==19
    route=[int(np.flatnonzero(counts==1)[0])]
    edges=[]
    for _ in range(20):
        options=[i for i in range(20) if route[-1] in ends[i] and i not in edges]
        assert len(options)==1
        i=options[0]
        edges.append(i)
        route.append(int(ends[i].sum()-route[-1]))
    assert len(set(route))==21
    return ends,start,np.array(route),np.array(edges),np.min(big[:,-1]-big[:,-2])

def topology(walk):
    W=np.zeros((20,20),np.int64)
    W[walk[:-1],walk[1:]]=W[walk[1:],walk[:-1]]=1
    return W

def backward(C,G,term,walk,data=None,saved=None,pilot=None):
    # In data mode collect integer certificates for each step.
    v=np.arange(20)
    cc=C[G[:,:,None],G[:,None,:]]
    rows=np.zeros_like(G)
    rows[:,19]=term
    keep=np.ones_like(rows,dtype=bool)
    keep[v,term]=False
    if data is not None:
        W=topology(walk).astype(np.float64)
        M=np.ascontiguousarray(data[:,G].transpose(1,0,2))
        if pilot is not None:
            P=np.ascontiguousarray(data[:,pilot].transpose(1,0,2))
            P=P[:,:,1:]*P[:,:,:-1]
        R=M.sum(2)-M[v,:,term]
        saved=np.zeros((18,20,21),np.int64)
    for t in range(18,0,-1):
        b=rows[:,t+1]
        a=cc[v,b].copy()
        a[~keep]=-N-1
        choice=a.argmax(1)
        if saved is not None:
            if data is not None:
                h=W@((R*R) if pilot is None else P[:,:,t-1]).astype(np.float64)
                u=np.einsum('vst,vs->vt',M,h*M[v,:,b])
                saved[t-1,:,:20]=u.astype(np.int64)
                saved[t-1,:,20]=h.sum(1).astype(np.int64)
            raw=saved[t-1,:,:20]
            # Subtracting E[H] is independent of the candidate.
            # Rank by E[candidate_sign * H]/E[candidate_sign].
            for j in range(20):
                ok=np.flatnonzero(a[j]*4>=N)
                if len(ok):
                    best=int(ok[0])
                    for i in ok[1:]:
                        if raw[j,i]*a[j,best]<raw[j,best]*a[j,i]:
                            best=i
                    choice[j]=best
        rows[:,t]=choice
        keep[v,choice]=False
        if data is not None:
            R-=M[v,:,choice]
    rows[:,0]=keep.argmax(1)
    return G[v[:,None],rows],saved

def lag(sample,ordered,walk):
    # Moments for every directed path edge and consecutive gap pair.
    Y=sample[:,ordered[walk]]
    D=Y[:,:,1:]*Y[:,:,:-1]
    counts=D.sum(axis=0).astype(np.int64)
    plus=(D[:,1:,1:]*D[:,:-1,:-1]).sum(0).astype(np.int64)
    minus=(D[:,1:,:-1]*D[:,:-1,1:]).sum(0).astype(np.int64)
    return np.r_[counts.ravel(),plus.ravel(),minus.ravel()]

def orient(stats):
    u=stats[:380].reshape(20,19)
    a,b=stats[380:].reshape(2,19,18)
    skew=(a-b)*N-u[1:,1:]*u[:-1,:-1]+u[1:,:-1]*u[:-1,1:]
    return skew.sum(1)

def paired(sample,rows,walk):
    Y=sample[:,rows[walk]]
    d=Y[:,:,1:]*Y[:,:,:-1]
    D=((d[::2]-d[1::2])/2).astype(np.int8)
    A=(D[:,1:,1:]*D[:,:-1,:-1]).sum(axis=(1,2))
    B=(D[:,1:,:-1]*D[:,:-1,1:]).sum(axis=(1,2))
    z=A-B
    assert max(abs(z))<=684
    return np.stack([np.bincount(684+x,minlength=1369) for x in [z,A,B]]).astype(np.int32)

def discover(X):
    assert X.shape==(200000,421)
    X=1-2*X.astype(np.float32)
    fit=(np.arange(200000)%1000)<500
    A=X[fit]
    C=(A.T@A).astype(np.int64)
    singles,G=components(C)
    L,R=np.triu_indices(21,1)
    F=A[:,singles]
    pairs=F[:,L]*F[:,R]
    V=((A[:,G.ravel()].T@pairs).reshape(20,20,210)).astype(np.int64)
    ends,term,route,walk,diff=anchor(V)
    rows,W=backward(C,G,term,walk,data=A)
    greedy,_=backward(C,G,term,walk)
    local,H=backward(C,G,term,walk,data=A,pilot=greedy)
    info=dict(C=C.astype(np.int32),V=V.astype(np.int32),W=W.astype(np.int32),H=H.astype(np.int32))
    held=X[~fit]
    for p,track in (('wide',rows),('local',local)):
        info[p+'_lag']=lag(A,track,walk).astype(np.int32)
        info[p+'_held']=lag(held,track,walk).astype(np.int32)
        info[p+'_paired']=paired(held,track,walk)
    return info

def target(circuit,perm):
    # Separate scoring step using the official circuit after blind reconstruction.
    lines=circuit.decode().splitlines()
    ml=[list(map(int,l.split()[1:])) for l in lines if l.startswith('M ')]
    cz=[np.array(list(map(int,l.split()[1:]))).reshape(-1,2) for l in lines if l.startswith('CZ ')]
    assert len(ml)==21 and ml[:-1]==[ml[0]]*20 and len(cz)==40
    inv=np.argsort(perm)
    rows=inv[:400].reshape(20,20).T
    pairs=np.empty((20,2),int)
    for i,j in enumerate(ml[0]):
        for stage in (0,1):
            links=[]
            for block in cz[stage::2]:
                mates=[next(e for e in pair if e!=j) for pair in block if j in pair]
                assert len(mates)==1
                links+=mates
            assert len(set(links))==1
            pairs[i,stage]=inv[400+ml[-1].index(links[0])]
    return np.c_[rows,pairs].astype(np.int32)

METHODS=("wide","local")

def replay(obs,method):
    C,V=obs["C"],obs["V"]
    W=obs["W" if method=="wide" else "H"]
    lag,held=obs[method+"_lag"],obs[method+"_held"]
    C=C.astype(np.int64)
    singles,G=components(C)
    ends,term,route,walk,diff=anchor(V.astype(np.int64))
    order,_=backward(C,G,term,walk,saved=W.astype(np.int64))
    greedy,_=backward(C,G,term,walk)
    assert np.array_equal(np.sort(order,axis=1),G)
    # A positive skew means the second meter visits the shared singleton
    # earlier. For the first meter the shared singleton is its second visit.
    skew=orient(lag.astype(np.int64))
    heldskew=orient(held.astype(np.int64))
    assert skew.sum()!=0
    path=np.column_stack((route[:-1],route[1:]))
    if skew.sum()<0:path=path[:,::-1]
    contacts=np.empty_like(ends)
    contacts[walk]=singles[path]
    counts,A,B=obs[method+'_paired']
    assert counts.sum()==A.sum()==B.sum()==N//2
    grid=(np.arange(-684,685)/171)*np.sign(skew.sum())
    active=counts>0
    log10e=np.sum(np.log10(1+grid[active]/4)*counts[active])
    pairmean=np.sum(grid*counts)/(N//2)
    direct,reverse=(A,B) if skew.sum()>0 else (B,A)
    value=np.arange(-684,685)/171
    assert (reverse[abs(value)>2]==0).all()
    reverse_mean=np.sum(value*reverse)/(N//2)
    direct_mean=np.sum(value*direct)/(N//2)
    assert abs(direct_mean-reverse_mean-pairmean)<1e-12
    mask=reverse>0
    reverse_log=np.sum(np.log10(1+value[mask]/4)*reverse[mask])
    return dict(tracks=order,greedy=greedy,contacts=contacts,pairmean=pairmean,log10e=log10e,
                direct_mean=direct_mean,reverse_mean=reverse_mean,reverse_log=reverse_log,
                margin=int(diff),skew=skew,heldskew=heldskew,walk=walk)

def score(answer,guess):
    g=guess
    truth=np.array([next(t for t in answer if g['tracks'][i,0] in t[:20]) for i in range(20)])
    assert np.array_equal(np.sort(g['tracks'],1),np.sort(truth[:,:20],1))
    wrong=np.count_nonzero(g['tracks']!=truth[:,:20])
    greedy=np.count_nonzero(g['greedy']!=truth[:,:20])
    edges=sum(len(set(a)&set(b)) for a,b in zip(g['contacts'],truth[:,20:]))
    ordered=np.sum(g['contacts']==truth[:,20:])
    factor=1 if ordered==40 else -1
    lag=g['skew']*np.sign(g['skew'].sum())*factor
    hold=g['heldskew']*np.sign(g['skew'].sum())*factor
    assert ordered in [0,40]
    return (edges,int(greedy),int(wrong),int(ordered),g['margin']/N,int((lag>0).sum()),int((hold>0).sum()),
            float(lag.sum()/N**2/342),float(hold.sum()/N**2/342),float(g["pairmean"]),float(g["log10e"]))

def extract(read,k):
    sha={}
    def get(name):
        s=read(f'sample_{k:03d}/'+name)
        sha[name]=hashlib.sha256(s).hexdigest()
        return s
    x=np.unpackbits(np.frombuffer(get('measurements.b8'),np.uint8).reshape(200000,53),
                    axis=1,bitorder='little')[:,:421]
    randomizer=random.Random(101000+k)
    perm=np.array(sorted(range(421),key=lambda _:randomizer.random()))
    z=discover(x[:,perm])
    pred={m:replay(z,m) for m in METHODS}
    answer=target(get('circuit_ideal.stim'),perm)
    for m in METHODS:score(answer,pred[m])
    return {**z,'truth':answer},sha

def controls(obs,guess):
    C=obs['C'].astype(np.int64)
    truth=obs['truth']
    # Give raw pairs a head start with the true last event and singleton set.
    final=np.unique(truth[:,20:])
    corr=abs(C[truth[:,19,None],final[None,:]])
    picked=final[np.argsort(-corr,axis=1,kind='stable')[:,:2]]
    correct=sum(len(set(a)&set(b)) for a,b in zip(truth[:,20:],picked))
    # Single linkage margin for the unlabelled components.
    single,G=components(C)
    masked=abs(C)
    internal=N
    for group in G:
        Q=masked[np.ix_(group,group)]
        chosen=[0]
        pending=set(range(1,20))
        while pending:
            m,k=max((int(Q[j,k]),k) for j in chosen for k in pending)
            internal=min(internal,m)
            chosen.append(k)
            pending.remove(k)
        masked[np.ix_(group,group)]=0
    np.fill_diagonal(masked,0)
    cross=int(masked.max())
    budget=min((internal-N//4-1)//2,(N//4-cross-1)//2,(guess['margin']-1)//4)
    return correct,internal/N,cross/N,budget

def canonical(order):
    # An oriented two-layer path supplies an address for all 421 columns.
    allpairs=order[:,20:]
    begin=list(set(allpairs[:,0])-set(allpairs[:,1]))
    assert len(begin)==1
    data=[begin[0]]
    rows=[]
    for _ in range(20):
        j,=np.flatnonzero(allpairs[:,0]==data[-1])
        rows.append(order[j,:20])
        data.append(allpairs[j,1])
    columns=np.r_[data,np.ravel(rows)]
    assert np.array_equal(np.sort(columns),np.arange(421))
    return columns

def validate(obs):
    w=replay(obs,'wide')
    l=replay(obs,'local')
    answer=obs['truth']
    sw=score(answer,w)
    sl=score(answer,l)
    assert sw[0]==sl[0]==sw[3]==sl[3]==40
    eq=canonical(answer)==canonical(np.c_[l['tracks'],l['contacts']])
    assert eq.all()
    assert sl[2]==0 and sw[8]>0 and sl[8]>0 and sl[10]>0
    return (*controls(obs,l),sl[0],sl[1],sw[2],sl[2],sl[3],sl[5],sl[6],
            sl[7],sl[8],sl[9],sl[10],sw[7],sw[8],sw[10],l["direct_mean"],l["reverse_mean"],l["reverse_log"])

def symmetry():
    # Two noiseless-stage-equivalent schedules with no internal sign switch.
    # Three data signs, two meters, two rounds, one terminal measurement.
    # All initial strings and inter-round flip patterns receive equal weight.
    tables=[]
    for direction in [1,-1]:
        law={}
        for a in itertools.product([1,-1],repeat=6):
            first=np.array(a[:3])
            second=first*np.array(a[3:])
            result=[]
            for x in (first,second):
                records=np.ones(2,int)
                for port in ([0,1] if direction==1 else [1,0]):
                    records*=x[port:port+2]
                result+=list(records)
            key=tuple(result+list(second))
            law[key]=law.get(key,0)+1
        tables.append(law)
    assert tables[0]==tables[1]
    # A flip of the shared data sign between layers changes the later parity.
    checks=[]
    for stage in ([0,1],[1,0]):
        x=np.ones(3,int)
        r=x[stage[0]:stage[0]+2].copy()
        x[1]*=-1
        r*=x[stage[1]:stage[1]+2]
        checks.append(tuple(map(int,r)))
    assert checks==[(-1,1),(1,-1)]
    print('Equal passive laws for opposite schedules, 64 input patterns. Active flips:',checks)

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('--source',type=Path,help='Original zip or extracted directory')
    q=cli.parse_args().source
    db=json.loads((HERE/'source.json').read_text())
    archive=zipfile.ZipFile(q) if q and q.is_file() else None
    def read(name):
        if archive is not None:
            return archive.read('sycamore_repetition_code_d21/'+name)
        return (q/name).read_bytes()
    print('Google Quantum AI, Zenodo 11403595. Selected and transformed counts. CC BY 4.0.')
    print('Sample | pair hits min-tree max-cross edits triples | time errors greedy/wide/local | ordered | local votes train/held | train held paired log10E | wide train held log10E')
    data=[]
    with np.load(HERE/'moments.npz',allow_pickle=False) as z:
        for k in SAMPLES:
            obs={key:value for key,value in ((s[4:],z[s]) for s in z.files if s.startswith(f'{k:03d}_'))}
            if q:
                new,sha=extract(read,k)
                assert sha==db['hashes'][str(k)] and new.keys()==obs.keys()
                for key in new:
                    assert np.array_equal(new[key],obs[key]),(k,key)
            a=validate(obs)
            data.append(a)
            print(('%03d     %02d %.5f %.5f %4d %02d      %2d %2d %2d  %2d    %2d %2d     '
                   '%.7f %.7f %.7f %.3f | %.7f %.7f %.3f')%(k,*a[:18]),flush=True)
    if archive:archive.close()
    T=np.array(data)
    for title,r in [('All',T),('007-012',T[-6:])]:
        print(title,'layouts',len(r),'slots',421*len(r),'meter events',400*len(r))
        print('  pair hits, triple hits, greedy errors, wide errors, local errors, ordered contacts, individual fit/held votes')
        print(' ', *r[:,[0,4,5,6,7,8,9,10]].sum(0).astype(int))
        print('  Worst spatial replacement guarantee %d shots, smallest local paired log10 E %.4f'%(
              r[:,3].min(),r[:,14].min()))
    print('Local paired validation. Forward, reverse and additional reverse-only log10 E')
    for k,r in zip(SAMPLES,T):
        print('%03d   %.7f  %.7f  %.3f'%(k,*r[18:]))
    assert np.min(T[:,19:])>0
    symmetry()

if __name__=='__main__':
    main()
