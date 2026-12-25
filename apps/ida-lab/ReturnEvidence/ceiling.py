"""Check a retrospective ceiling on selective cue suppression in Chen et al."""
from pathlib import Path
from statistics import mean
import hashlib,sys
from io import BytesIO
import paired

def compare(x,y,j):
    dx=[row[j]-row[j+1] for row in x]  # positive if next reduces workload
    dy=[row[j+1]-row[j] for row in y]  # positive if next raises SART
    gain=mean(dx)
    extra=mean(max(-v,0) for v in dx)
    hindsight=mean(max(v,0) for v in dx)
    assert abs(hindsight-(gain+extra))<1e-10
    three=mean(row[j+1]-min(row[j:j+3]) for row in x)
    assert three>=extra
    # Using the observed within-row SART change as a strict veto is
    # another hindsight calculation, not a rule available at decision time.
    protected=mean(max(v,0) if b>=0 else 0 for v,b in zip(dx,dy))
    lost=mean(v if b<0 and v>0 else 0 for v,b in zip(dx,dy))
    assert abs(protected+lost-hindsight)<1e-10
    print('  no cue minus next, mean workload %.2f'%gain)
    print('  largest additional saving by withholding next %.2f'%extra)
    print('  largest additional saving allowing last as well %.2f'%three)
    print('  best binary gain vs none %.2f. Requiring SART at least unchanged %.2f'%(hindsight,protected))
    print('  SART lower in %d of %d paired rows with next vs none'%(sum(b<0 for b in dy),len(dy)))
    return dx

def run(path):
    data=Path(path).read_bytes()
    paired.require(hashlib.sha256(data).hexdigest()==paired.SHA256)
    book=paired.openpyxl.load_workbook(BytesIO(data),read_only=True,data_only=False,keep_links=False)
    try:
        k,x=paired.read_rows(book['NASA'])
        l,y=paired.read_rows(book['SART'])
        paired.require(k==l)
    finally:
        book.close()
    print('Retrospective replay of fixed scores, Experiment 2')
    print('Non-fatigue')
    a=compare(x,y,0)
    print('Fatigue')
    b=compare(x,y,3)
    print('Next vs none, lower/equal/higher workload. Rows non-fatigue, columns fatigue.')
    sign=lambda z:(z>0)-(z<0)
    counts=[[sum(sign(x)==i and sign(y)==j for x,y in zip(a,b)) for j in (1,0,-1)] for i in (1,0,-1)]
    assert sum(map(sum,counts))==25
    for row in counts:print(' ',*row)
    print('No inference that a row difference is stable for a person or a future visit.')

if __name__=='__main__':run(sys.argv[1])
