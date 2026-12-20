"""Run all tests, including direct propagation against graph-distance answers.
Run with Python 3.10+ without optimisation. Output CSVs go to a new directory.
"""
import argparse, csv, itertools, random
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
from echo import Walk,ROWS,MATCH,A,B,closed_form,cut,graph,example_rows,matchings
from recover import recover,inputs

def subsets(seq):
    for i in range(len(seq)+1):yield from itertools.combinations(seq,i)
def write(out,name,rows):
    with (out/name).open('x',newline='',encoding='ascii') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def pair_check():
    w=Walk(graph())
    for j in range(5):assert list(w.single(A,69,j))==list(w.single(B,69,j))
    print('All 25 one-particle amplitudes coincide at ticks 0 through 69.')
    for c in itertools.combinations(range(5),2):
        vs=[]
        for root in (A,B):
            v=list(w.pair(root,5,c,prune=False))
            assert v==list(w.pair(root,5,c,prune=True))
            vs.append(v)
        assert vs[0][:5]==vs[1][:5]
    print('All 100 two-particle return entries coincide through tick 4.')
    for root,label,num in [(A,'A',85376),(B,'B',90496)]:
        data=inputs(w,root)
        assert data[4]==F(num,390625)
        print(label,'H4lr H5ll H5lr H5rr pair5',*(str(v) for v in data))
        ans=recover(5,*data)
        assert ans['boundary']==len(cut(graph(),root))
        print(label,ans,'probability',float(data[4]**2))

def verify_families(out):
    results=[]
    rng=defaultdict(set)
    for h in range(5):
        rows=example_rows(h)
        for m in matchings():
            edges=graph(rows,m)
            w=Walk(edges)
            k=len(cut(edges,A))
            hh,u,z=closed_form(rows,m,A)
            vals=[v[0] for v in w.pair(A,5)]
            assert h==hh and vals[4]==F(u,15625) and vals[5]==F(z,390625)
            found=recover(5,*inputs(w,A,vals[5]))
            assert h==found['overlap'] and k==found['boundary']
            results.append(dict(overlap=h,matching=str(m),B4_numerator=u,B5_numerator=z,cut=k))
            rng[h,k].add(z)
    assert len(results)==525
    print('525 matchings with varied overlap, t4 and t5 formula vs propagation and decoded cut vs BFS.')
    for (h,k),v in sorted(rng.items()):
        print(' overlap',h,'cut',k,'t5 numerator range',min(v),max(v))
    assert all(not v&w for (h,k),v in rng.items() for (a,j),w in rng.items() if h==a and j!=k)
    assert 73984 in rng[1,7]&rng[2,6]
    write(out,'matching-checks.csv',results)

def partial(xs):
    if not xs:
        yield ()
        return
    yield from partial(xs[1:])
    for i in range(1,len(xs)):
        for v in partial(xs[1:i]+xs[i+1:]):yield ((xs[0],xs[i]),)+v

def general(d,h,m,changed=None,lowered=(),decode=True):
    # Exterior vertices are leaves. Number of such leaves independently gives the target.
    s=d-1
    l=range(3,3+s);r=range(3+s-h,3+2*s-h)
    X=list(range(3,3+2*s-h))
    edges=[(0,1),(0,2)]+[(1,x) for x in l]+[(2,x) for x in r]+[(X[i],X[j]) for i,j in m]
    nxt=3+len(X)
    for x in X:
        degree=d if x-3==changed else 3-lowered.count(x-3)
        missing=degree-sum(x in e for e in edges)
        assert missing>=0
        for _ in range(missing):
            edges.append((x,nxt));nxt+=1
    w=Walk(edges,d=d,n=nxt)
    k=len(cut(edges,0))
    assert k==nxt-3-len(X)
    data=inputs(w,0)
    if changed is not None or not decode:return data,k
    est=recover(d,*data)
    assert est['boundary']==k and est['overlap']==h and est['shell_weight']==2*len(m)+len(lowered)
    return data,k

def extended():
    tests=0
    for h in range(5):
        for m in partial(tuple(range(8-h))):
            general(5,h,m)
            tests+=1
    print('All labelled partial matching tests at d=5 for one representative per overlap:',tests)
    rng=random.Random(19122026)
    more=0
    for d in (6,7,8):
        for h in range(d):
            k=2*(d-1)-h
            for length in [0,k//2,rng.randint(0,k//2)]:
                labels=rng.sample(range(k),2*length)
                pairs=list(zip(labels[::2],labels[1::2]))
                general(d,h,pairs)
                more+=1
    print('Additional examples at d=6,7,8:',more)

def switched(out):
    results=[]
    for root,label,n in [(A,'A',6),(B,'B',4)]:
        edges=graph()
        inside=cut(edges,root)
        assert len(inside)==n
        ranges=defaultdict(list)
        for off in subsets(inside):
            w=Walk(edges,off)
            single=list(w.single(root,5))[-1]
            a=list(w.pair(root,5))[-1][0]
            assert a==F(closed_form(ROWS,MATCH,root,off)[2],390625)
            dormant=(3125*single+509)/16
            assert dormant==len(off)
            z=F(390625,64)*a
            assert z.denominator==1
            Fstat=z*z-244000*dormant
            ranges[dormant].append(z)
            from echo import identify
            cut_live=n-len(off)
            assert identify(single,a*a)==(label,cut_live)
            results.append(dict(root=label,off=str(off),dormant=len(off),active=cut_live,
                                single5=single,pair5=a,pair_probability=a*a,scaled_amp=z,statistic=Fstat))
        group=[r['statistic'] for r in results if r['root']==label]
        print(label, len(group),'masks. Statistic min/max',str(min(group)),str(max(group)))
        print(label,'ranges of scaled amplitude, in order of increasing dormant count',
              [(int(min(v)),int(max(v))) for _,v in sorted(ranges.items())])
    assert len(results)==80
    write(out,'switch-checks.csv',results)
    # Same expected dormant count but switch laws differ between the two tests.
    from echo import identify
    for root,label,n in [(A,'A',6),(B,'B',4)]:
        g=[r for r in results if r['root']==label]
        s=(g[0]['single5']+g[-1]['single5'])/2
        p=sum(r['pair_probability'] for r in g)/len(g)
        assert identify(s,p)==(label,F(n,2))

def failure():
    seven1,b1=general(7,4,((2,3),(0,6),(1,7)),lowered=(0,1,6,7),decode=False)
    seven2,b2=general(7,4,((0,4),(5,6)),lowered=(2,3),decode=False)
    assert seven1==seven2 and (b1,b2)==(2,6)
    print('d=7 with degrees allowed below three. Equal inputs, cuts 2 vs 6:',*(str(x) for x in seven1))
    one,k1=general(5,2,())
    two,k2=general(5,2,((0,3),(2,5)),3)
    assert one==two and (k1,k2)==(10,8)
    print('One changed degree. Five equal inputs but cuts 10 vs 8:',*(str(x) for x in one))
    # r x y u v z w = 0..6. The shortest-route counts to u and v are 1 and 2.
    e=((0,1),(0,2),(1,3),(1,4),(2,4),(3,5),(4,6),(5,6))
    assert set(cut(e,0))=={(3,5),(4,6)}
    def avg(off): return list(Walk(e,off,3,7).single(0,5))
    base=avg(())
    gains=[avg((edge,))[-1]-base[-1] for edge in cut(e,0)]
    assert gains==[F(16,243),F(64,243)]
    # Freeze the first crossing, or freeze the second only a quarter of the time.
    assert avg(((3,5),))==[(u+3*v)/4 for u,v in zip(avg(((4,6),)),base)]
    print('Seven-site check. Same expected uniform echo through tick 5. Mean live count 1 vs 7/4.')
    # Two masks of the original A have the same K but different t6 echoes.
    responses=[list(Walk(graph(),(e,)).single(A,6)) for e in ((4,10),(2,11))]
    assert responses[0][:6]==responses[1][:6]
    assert responses[0][6]-responses[1][6]==F(64,15625)
    print('A, same live count 5 but different tick-6 uniform amplitudes. Gap 64/15625.')

def main():
    if not __debug__:raise RuntimeError('Run without the -O flag')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path,help='a new directory')
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    pair_check()
    verify_families(args.out)
    extended()
    from shells import exhaustive
    exhaustive(args.out,general)
    switched(args.out)
    failure()
    print('All checks passed.')
if __name__=='__main__':main()
