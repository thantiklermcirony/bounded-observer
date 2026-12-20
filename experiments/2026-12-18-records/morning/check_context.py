"""Read-only checks for the scientific review and comparison protocol. No downloads."""
from fractions import Fraction as F
from math import exp, pi
from pathlib import Path
import sys

def review():
    # Original score rules only. See the numbered items on page four.
    rows = [
        ('Yeast', [F(3,4),F(3,5),F(3,4),F(1,2),F(3,5),F(2,5)], [0,0,0,0,1,1]),
        ('Cyanobacteria', [F(2,5),F(1,3)], [0,0]),
        ('Processors', [F(19,20),F(2,3),F(3,5),F(2,3),F(9,10)], [0,0,0,1,1]),
    ]
    rows.append(('Overall',sum([r[1] for r in rows],[]),sum([r[2] for r in rows],[])))
    for (label,p,y),ref in zip(rows,[.376,.136,.366,.335]):
        value=sum((a-b)**2 for a,b in zip(p,y))/len(p)
        print(label,len(p),sum(y),float(sum(p)),float(value))
        assert round(float(value),3)==ref
    assert len(p)==13 and sum(y)==4 and round(float(sum(p)),2)==8.12
    n=40000
    xs=[(2*i+1)/n-1 for i in range(n)]
    a=sum(2/n/(1+x*x) for x in xs)
    b=sum(2/n/(1+x*x)/(1+exp(-.1/(x*x)) if x<0 else 1) for x in xs)
    print('Model times',a,b,'relative change',b/a-1)
    assert abs(a-pi/2)<1e-8 and round(b,4)==1.3508 and round(100*(1-b/a),1)==14

def graph(file):
    # The 15 names in the historical section, held fixed across editorial changes.
    targets='''one_law_iff_quantum only_one_chance_rule no_clock_in_a_whole
    written_down_is_a_list to_be_a_point_takes_endless_room a_loop_iff_one_within_the_other
    what_lies_between before_is_felt how_far_you_are turned_keeps own_time_is_the_root
    a_body_keeps_its_own_time the_pair_is_one_body the_pull_counts_the_ways gravity_in_a_lawful_web'''.split()
    rows=[s.split('\t') for s in Path(file).read_text(encoding='utf-8').splitlines()]
    local={r[0] for r in rows}
    g={r[0]:set(r[4].split(','))&local for r in rows}
    both={n:set(ds) for n,ds in g.items()}
    for n,ds in g.items():
        for d in ds:both[d].add(n)
    def reach(n,edges):
        todo,seen=[n],set()
        while todo:
            t=todo.pop()
            if t not in seen:
                seen.add(t)
                todo.extend(edges[t]-seen)
        return seen
    prefix='InsideKernel.Reconstruction.'
    law=prefix+'Law'
    broad={law,prefix+'RecordWeb',prefix+'QuantumWeb'}
    group=reach(law,both)
    out=[]
    for k in targets:
        n,=(x for x in local if x.endswith('.'+k))
        up=reach(n,g)
        out.append((n in group,law in up,bool(up&broad)))
    counts=list(map(sum,zip(*out)))
    print('Historical targets',len(targets),'connected, directed, broader',counts)
    assert counts==[14,4,5]

if __name__=='__main__':
    review()
    if len(sys.argv)>1: graph(sys.argv[1])
