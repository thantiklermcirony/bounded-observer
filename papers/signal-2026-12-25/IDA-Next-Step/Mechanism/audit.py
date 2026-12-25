"""Fixed-sample aggregate audit for three randomized reminder probabilities."""
import csv
import sys
from math import log,sqrt
from pathlib import Path

fields=['late_percent','time','assigned','errors','unknown']
def audit(rows,alpha=.05):
    if not 0<alpha<1:
        raise ValueError('alpha must be strictly between zero and one')
    cells={}
    for row in rows:
        if set(row)!=set(fields):raise ValueError('wrong fields')
        q=int(row['late_percent'])
        time=row['time']
        n,e,u=[int(row[f]) for f in fields[2:]]
        if (q,time) in cells or q not in (25,50,75) or time not in ('late','on'):
            raise ValueError('duplicate or unrecognized cell')
        if n<0 or min(e,u)<0 or e+u>n:raise ValueError('impossible roster')
        cells[q,time]=(n,e,u)
    if len(cells)!=6:raise ValueError('need six rows, including empty cells')
    bands=[]
    for q in (25,50,75):
        l,e,u=cells[q,'late']
        t,f,w=cells[q,'on']
        if not l or not t:
            bands.append((-1.,1.))
            continue
        # Simultaneous two-sided Hoeffding bounds on differences, conditional on sizes.
        d=sqrt(.5*(1/l+1/t)*log(6/alpha))
        bands.append((max(-1., e/l-(f+w)/t-d), min(1.,(e+u)/l-f/t+d)))
    reversed_pairs=[(i,j) for i in range(3) for j in range(i+1,3) if bands[i][1]<bands[j][0]]
    decreasing=all(bands[i][0]>bands[i+1][1] for i in range(2))
    verdict='rising gap detected' if reversed_pairs else (
        'both drops resolved' if decreasing else 'ordering unresolved')
    return bands,verdict

def run(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        r=csv.DictReader(f)
        if r.fieldnames!=fields:raise ValueError('use the template header')
        bands,decision=audit(r)
    for p,(lo,hi) in zip([25,50,75],bands):
        print('%2d%% late   %+6.2f to %+6.2f points'%(p,100*lo,100*hi))
    print(decision)

def fixtures():
    for tag,spreads,missing in [('backup',[.8,.5,.2],0),('reversal',[.2,.5,.8],0),
                                  ('missing',[.2,.5,.8],.65)]:
        rows=[]
        for i,s in enumerate(spreads,1):
            for time,n,m in [('late',i*500,s),('on',(4-i)*500,0)]:
                a=round(n*missing)
                rows.append(dict(zip(fields,[i*25,time,n,round((n-a)*m),a])))
        yield tag,rows

if __name__=='__main__':
    if len(sys.argv)>1:
        run(Path(sys.argv[1]))
    else:
        for tag,rows in fixtures():
            print('Invented',tag)
            run(Path(__file__).with_name(tag+'.csv'))
            bands,v=audit(rows)
            assert v=={'backup':'both drops resolved','reversal':'rising gap detected',
                       'missing':'ordering unresolved'}[tag]
            with Path(__file__).with_name(tag+'.csv').open() as f:
                assert (bands,v)==audit(csv.DictReader(f))
        for bad in (rows[1:],rows+rows[:1],[dict(rows[0],errors=501)]+rows[1:]):
            try:audit(bad)
            except ValueError:continue
            raise AssertionError('accepted invalid rows')
        assert audit([dict(rows[0],assigned=0,errors=0,unknown=0)]+rows[1:])[0][0]==(-1.,1.)
        print('Rejected incomplete, duplicate and impossible rosters. Empty cell stays unknown.')
