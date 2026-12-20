"""Generate teaching problems from the exhaustive shell table. Standard library only.
Compare two equally priced binary observations for pairs with a common one-bit history.
"""
from pathlib import Path
from echo import Walk,cut
from fractions import Fraction as F
import csv,ast,random,json,hashlib,sys
from collections import defaultdict,Counter
from itertools import combinations,product

def world(row,shared):
    h=int(row['overlap'])
    xs=list(range(3,11-h))
    edges=[(0,1),(0,2)]+[(1,x) for x in xs[:4]]+[(2,x) for x in xs[-4:]]
    edges.extend((3+i,3+j) for i,j in ast.literal_eval(row['representative_edges']))
    outside=[]
    for x in xs:
        need=3-sum(x in e for e in edges)
        for _ in range(need):
            eligible=[j for j,vs in enumerate(outside) if x not in vs and len(vs)<5]
            if shared and eligible:
                j=eligible[0]
            else:
                j=len(outside)
                outside.append([])
            outside[j].append(x)
            edges.append((x,3+len(xs)+j))
    assert len(cut(edges,0))==int(row['cut'])
    w=Walk(edges,n=3+len(xs)+len(outside))
    assert list(w.pair(0,5))[-1][0]==F(row['pair5'])
    return w

def record(w):
    return tuple(tuple(w.single(0,5,j)) for j in range(5))

def run(table,out):
    groups=defaultdict(list)
    with table.open(newline='') as f:
        for row in csv.DictReader(f):
            groups[tuple(F(row[k]) for k in ('H4lr','H5ll','H5lr','H5rr'))].append(row)
    answers=[]
    exact={}
    histories=set()
    tasks=[]
    rng=random.Random(191220261)
    for key,rows in sorted(groups.items()):
        options=[(l,r) for l,r in combinations(rows,2) if l['cut']!=r['cut']]
        if not options:continue
        l,r=rng.choice(options)
        if rng.randrange(2):l,r=r,l
        group=len(tasks)//4+1
        candidates=[[world(row,False),world(row,True)] for row in [l,r]]
        baseline=record(candidates[0][0])
        assert baseline not in histories
        histories.add(baseline)
        for w in sum(candidates,[]):assert record(w)==baseline
        for i,j in product([0,1],repeat=2):
            a,b=candidates[0][i],candidates[1][j]
            pair=[F(z['pair5'])**2 for z in (l,r)]
            wait=[list(w.single(0,6))[-1]**2 for w in (a,b)]
            p=abs(pair[0]-pair[1]);w=abs(wait[0]-wait[1])
            best='pair' if p>w else 'wait' if w>p else 'tie'
            code=hashlib.sha256(f'echo-19-{group}-{i}-{j}'.encode()).hexdigest()[:10]
            exact[code]={'gap_pair':p,'gap_wait':w,'gap_oracle':max(p,w)}
            tasks.append(dict(id=code,left=a.edges,right=b.edges))
            answers.append(dict(id=code,group=group,shared_left=i,shared_right=j,
                         cut_left=l['cut'],cut_right=r['cut'],pair_left=str(pair[0]),pair_right=str(pair[1]),
                         wait_left=str(wait[0]),wait_right=str(wait[1]),best=best,
                         gap_pair=float(p),gap_wait=float(w),gap_oracle=float(max(p,w))))
    # Display each distinct ordered pair only once.
    raw_count=len(tasks)
    seen=set()
    keep=[]
    for idx,task in enumerate(tasks):
        key=(tuple(task['left']),tuple(task['right']))
        if key not in seen:
            keep.append(idx)
            seen.add(key)
    tasks=[tasks[i] for i in keep]
    answers=[answers[i] for i in keep]
    rng.shuffle(tasks)
    unique_tasks={x['id']:x for x in tasks}
    assert len(unique_tasks)==len(tasks)
    print('Layouts before removing repeats',raw_count)
    print('Cases',len(tasks),'families',group,'distinct ordered graph pairs',
          len({(tuple(x['left']),tuple(x['right'])) for x in tasks}))
    print('Larger population probability gap',dict(Counter(x['best'] for x in answers)))
    outcomes=defaultdict(set)
    for x in answers:outcomes[x['group']].add(x['best'])
    print('Families in which changing only exterior endpoints flips the better action',
          sum({'pair','wait'}<=o for o in outcomes.values()))
    for k in ['gap_pair','gap_wait','gap_oracle']:
        print(k,'mean percentage points',round(float(100*sum(exact[x['id']][k] for x in answers)/len(tasks)),7))
    fixed=sum(max(sum(exact[x['id']][k] for x in answers if x['group']==g) for k in ('gap_pair','gap_wait')) for g in outcomes)
    print('Maximum mean gap using only the common one-excitation record and knowledge of this task distribution, percentage points',round(float(fixed*100/len(answers)),7))
    assert fixed==sum(exact[x['id']]['gap_wait'] for x in answers)
    print('Minimum number of suboptimal decisions using only common histories',
        sum(min(sum(x['best']==a for x in answers if x['group']==g) for a in ['pair','wait']) for g in outcomes))
    out.mkdir(exist_ok=False,parents=True)
    with (out/'candidate-pairs.json').open('w') as f:json.dump(tasks,f,separators=(',',':'))
    with (out/'history-only.json').open('w') as f:
        hidden=[]
        for task in tasks:
            edges=task['left']
            count=1+max(max(e) for e in edges)
            cols=record(Walk(edges,n=count))
            hidden.append(dict(id=task['id'],columns=[[[str(value) for value in tick] for tick in col] for col in cols]))
        json.dump(hidden,f,separators=(',',':'))
    with (out/'answers.csv').open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(answers[0]),lineterminator='\n')
        wr.writeheader()
        wr.writerows(answers)
if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
