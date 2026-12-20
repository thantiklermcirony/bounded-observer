"""Exact enumeration for d=5. Deduplicate only by colour-preserving isomorphisms.
The induced shell consists of coloured paths and cycles (maximum degree 2).
Run the full door dynamics on one representative per coloured class.
"""
import csv
from collections import Counter
from itertools import combinations,product
def enumerate_edges(caps,i=0):
    if i==len(caps):
        yield ()
        return
    choices=[j for j in range(i+1,len(caps)) if caps[j]]
    for k in range(min(len(choices),caps[i])+1):
        for sub in combinations(choices,k):
            for j in sub:caps[j]-=1
            prefix=tuple((i,j) for j in sub)
            for m in enumerate_edges(caps,i+1):yield prefix+m
            for j in sub:caps[j]+=1

def canonical(colours,m):
    n=len(colours)
    adj=[[] for _ in colours]
    for i,j in m:adj[i].append(j);adj[j].append(i)
    visited=set()
    words=[]
    for i in [u for u in range(n) if len(adj[u])<=1]+list(range(n)):
        if i in visited:continue
        cycle=len(adj[i])==2
        word=''
        while i not in visited:
            visited.add(i)
            word+=colours[i]
            for y in adj[i]:
                if y not in visited:
                    i=y
                    break
            else:break
        if cycle:
            words.append('C'+min(w[r:]+w[:r] for w in [word,word[::-1]] for r in range(len(w))))
        else:words.append('P'+min(word,word[::-1]))
    return tuple(sorted(words))

def exhaustive(out,general):
    signatures=set()
    unique={}
    variable=Counter()
    with (out/'shell-checks.csv').open('x',encoding='ascii',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['overlap','coloured_components','representative_edges','multiplicity',
                    'H4lr','H5ll','H5lr','H5rr','pair5','cut'])
        total=0
        for a,target in enumerate([152219,7726,538,56,10]):
            colours='L'*(4-a)+'S'*a+'R'*(4-a)
            reps={}
            counts=Counter()
            for m in enumerate_edges([1 if x=='S' else 2 for x in colours]):
                key=canonical(colours,m)
                reps.setdefault(key,m)
                counts[key]+=1
            assert sum(counts.values())==target
            var_counts=Counter()
            var_reps={}
            for key,m in reps.items():
                data,k=general(5,a,m)
                signatures.add(data)
                triple=(data[0],data[2],data[4])
                assert unique.setdefault(triple,k)==k
                w.writerow([a,' '.join(key),str(m),counts[key],*data,k])
                # Give every shell vertex a choice of zero or more extra walls
                # in its unfilled slots. Group by coloured path/cycle type again.
                cap=[(1 if s=='S' else 2)-sum(j in e for e in m) for j,s in enumerate(colours)]
                for delta in product(*(range(c+1) for c in cap)):
                    # Letter ranges must be disjoint. Use distinct triples for L, S, R.
                    decorated=''.join('ABCDEFHIJ'[3*'LSR'.index(c)+i] for c,i in zip(colours,delta))
                    vk=canonical(decorated,m)
                    var_counts[vk]+=counts[key]
                    var_reps.setdefault(vk,(m,tuple(i for i,z in enumerate(delta) for _ in range(z))))
            target2=[6563470,217640,9252,530,43][a]
            assert sum(var_counts.values())==target2
            for vk,(m,degrees) in var_reps.items():
                data,k=general(5,a,m,lowered=degrees)
                variable[data,k]+=var_counts[vk]
            print('at most three | overlap',a,'| labelled',target2,'| representatives',len(var_counts))
            total+=target
            print('overlap',a,'| labelled shells',target,'| coloured representatives',len(reps))
    print('Total labelled shells',total,'| full signatures',len(signatures),'| three-value signatures',len(unique))
    assert sum(variable.values())==6790935 and len(variable)==1325
    with (out/'variable-degree.csv').open('x',encoding='ascii',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['H4lr','H5ll','H5lr','H5rr','pair5','cut','multiplicity'])
        for (data,k),n in sorted(variable.items()):w.writerow([*data,k,n])
    print('Degree at most three, total',sum(variable.values()),'distinct signatures',len(variable))
    assert total==160549 and len(signatures)==268
    for omit in range(3):
        reduced={}
        clash=False
        for t,k in unique.items():
            z=t[:omit]+t[omit+1:]
            if reduced.setdefault(z,k)!=k:clash=True
        assert clash
    print('Each pair among H4lr, H5lr and pair5 has a collision. The triple determines the cut at d=5.')
