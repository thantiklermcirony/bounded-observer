"""Separate second-experiment replay. Sources and terms in Replay.md."""
from replay import (D, root, hashlib, io, csv, sys, datetime, forecast, avg,
                    ZipFile, Path, ROUND_FLOOR, ROUND_CEILING)
if not __debug__:raise RuntimeError('Enable assertions')
plan='350835e754b7e0986e8bf8202f82135f8526de95acf5b9141a67b84dbd579f22'
assert hashlib.sha256((root/'SecondPlan.md').read_bytes()).hexdigest()==plan
source='876967e1cbe402b775d25392b773386325499b2343b18bf401d1825f2008a176'
url='https://data.4tu.nl/file/86781ed5-3d14-4ac1-89a9-5e5cddecd748/3ef090cd-4426-48e7-8e77-44d545491667'
def parse(raw):
    assert hashlib.sha256(raw).hexdigest()==source
    before=None
    with ZipFile(io.BytesIO(raw)) as z:
        for stage,start0,n in [('old',5426000,1047),('new',5425300,2871)]:
            rows=list(csv.reader(io.StringIO(z.read(f'bell_open_data_2_{stage}_detector.txt').decode('ascii'))))
            assert len(rows)==n
            start=(start0,5425100)
            for row in rows:
                stamp=datetime.fromisoformat(row[0])
                assert before is None or stamp>=before
                before=stamp
                day,run,t1,c1,t2,c2,a,b,ta,tb,ra,rb,ea,eb,ia,ib=map(int,row[1:])
                assert {a,b,c1,c2}<={0,1}
                flag='+' if c1==c2 else '-'
                gate=(4000,2500)[c2] if flag=='+' else 50000
                if not 0<=t1-start[c1]<50000 or not 0<=t2-start[c2]-250000<gate:continue
                if ea or eb or not (ia==0 or ia>250) or not (ib==0 or ib>250):continue
                yield f'{flag}{a}{b}', 2*int(10620<ra<=14320)-1,2*int(10620<rb<=14320)-1
def report(data):
    assert len(data)==300
    records={key:[] for key,x,y in data}
    values={key:[] for key in records}
    values['all']=[]
    for key,x,y in data:
        seq=records[key]
        if len(seq)>=4:
            preds=forecast(seq[-4:],x)
            row=[(p-y)**2 for p in preds]
            for j in (2,4):
                e=abs(preds[j]-y)
                row.extend([max(D(0),e-D('.01'))**2,min(D(2),e+D('.01'))**2])
            values[key].append(row)
            values['all'].append(row)
        seq.append((x,y))
    print('Hensen et al. (2016), 4TU.ResearchData, doi:10.4121/uuid:53644d31-d862-4f9f-9ad2-0b571874b829')
    print('input',source,'plan',plan)
    print('herald+settings n blank last mean rotated sine mean_lo mean_hi sine_lo sine_hi')
    for key,scores in sorted(values.items()):
        if not scores:
            print(key,0,'no eligible forecasts')
            continue
        a=avg(scores)
        band=[]
        for j,v in enumerate(a[5:]):
            q=v+D('1e-40')*(2*(j%2)-1)
            band.append(q.quantize(D('.000001'), rounding=ROUND_CEILING if j%2 else ROUND_FLOOR))
        print(key,len(scores),*[format(v,'.6f') for v in a[:5]],*band)
if __name__=='__main__':
    if len(sys.argv)>1:raw=Path(sys.argv[1]).read_bytes()
    else:
        from urllib.request import urlopen
        raw=urlopen(url,timeout=45).read()
    report(list(parse(raw)))
