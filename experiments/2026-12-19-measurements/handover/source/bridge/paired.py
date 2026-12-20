"""Exact synthetic witnesses and converter for the existing reset study.
No network or hardware. Conversion checks counts, not trial order or timing.
"""
import argparse, csv, io
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
from collections import defaultdict
from hashlib import sha256
here=Path(__file__).resolve().parent
high={2,3,7,8,10,11,14,15,16,19}
fields='block panel setting shots ones m_ones both_ones'.split()
keys=set(product(range(30),range(2),range(20)))
def render(header,rows):
    f=io.StringIO()
    w=csv.writer(f,lineterminator='\n')
    w.writerow(header)
    w.writerows(rows)
    return f.getvalue().encode()
def convert(blob):
    p=csv.DictReader(io.StringIO(blob.decode('utf-8-sig')))
    if p.fieldnames!=fields:raise ValueError('Header must be '+','.join(fields))
    data={}
    for row in p:
        if None in row or None in row.values(): raise ValueError('Wrong column count')
        b,a,s,n,y,m,c=[int(row[k]) for k in fields]
        key=b,a,s
        if key not in keys or key in data or n!=5000:raise ValueError('Wrong index, duplicate or wrong cell size')
        if not (0<=m<=n and 0<=y<=n and max(0,m+y-n)<=c<=min(y,m)):
            raise ValueError('Impossible paired counts')
        data[key]=n,y,m,c
    if data.keys()!=keys:raise ValueError('Missing setting cells')
    joint=defaultdict(lambda:[0,0])
    counts=[]
    for (b,a,s),(n,y,m,c) in sorted(data.items()):
        h=int(s in high)
        counts.append((b,a,s,n,y))
        for mbit,total,ones in [(0,n-m,y-c),(1,m,c)]:
            pair=joint[b,a,h,mbit]
            pair[0]+=total
            pair[1]+=ones
    if min(p[0] for p in joint.values())==0: raise ValueError('At least one H,M training group is empty')
    return render(fields[:5],counts),render('block panel bit m shots ones'.split(),[(*k,*joint[k]) for k in sorted(joint)])
def constructed(group,k):
    with (here/'settings.csv').open(encoding='utf-8-sig') as f: settings=list(csv.DictReader(f))
    assert {int(r['setting']) for r in settings if r['bit']=='1'}==high
    rows=[]
    for b,p,s in sorted(keys):
        # Hand-chosen readout rates are examples, not estimates for the apparatus.
        h=int(s in high)
        m=1000+3000*h
        y=100 if group=='flat' else 80+5*round(20*float(settings[s]['ideal_probability_one']))
        c=m*y//5000+(2*h-1)*k
        rows.append((b,p,s,5000,y,m,c))
    return render(fields,rows)
def check(blob):
    # For each panel, certify equality of all three pairwise projections S-M, S-Y and M-Y.
    rows=list(csv.DictReader(io.StringIO(blob.decode())))
    a=[];u=defaultdict(int);g=defaultdict(int)
    for row in rows:
        b,p,s,n,y,m,c=map(int,row.values())
        a.append((b,p,s,n,y,m))
        u[b,p]+=c
        if b==0 and p==0:
            for mm,nn,yy in [(0,n-m,y-c),(1,m,c)]:
                g[int(s in high),mm,0]+=nn
                g[int(s in high),mm,1]+=yy
    def loss(selector):
        groups=defaultdict(lambda:[0,0])
        for h,m in product((0,1),repeat=2):
            k=selector(h,m)
            for i in range(2):groups[k][i]+=g[h,m,i]
        return sum(Q(y*(n-y),n) for n,y in groups.values())/100000
    rates=[Q(g[h,m,1],g[h,m,0]) for h,m in product((0,1),repeat=2)]
    losses=[loss(f) for f in (lambda h,m:0,lambda h,m:h,lambda h,m:m,lambda h,m:(h,m),lambda h,m:h==m)]
    return (tuple(a),tuple(sorted(u.items()))),rates,losses
def demo(path,create):
    output={}
    records=[]
    for group in ('flat','graded'):
        same=None
        for k,tag in [(-10,'minus'),(0,'zero'),(10,'plus')]:
            blob=constructed(group,k)
            a,b=convert(blob)
            pairwise,pr,ls=check(blob)
            if same is None:same=pairwise,a,ls[:3]
            assert same==(pairwise,a,ls[:3])
            gain=(ls[1]-ls[3])*10**6
            assert gain==(25 if k else 0)
            if group=='flat':assert ls[0]==ls[1]==ls[2] and ls[3]==ls[4]
            name=group+'-'+tag
            output[name+'-paired.csv']=blob
            output[group+'-counts.csv']=a
            output[name+'-joint.csv']=b
            records.append([group,k,*[float(d) for d in pr],*[float((ls[0]-v)*10**6) for v in ls[1:]],int(gain)])
    output['results.csv']=render('family k p00 p01 p10 p11 H_gain M_gain HM_gain equality_gain extra_over_H'.split(),records)
    if create:path.mkdir(exist_ok=False)
    for file,d in output.items():
        if create:(path/file).write_bytes(d)
        else:assert (path/file).read_bytes()==d,file
    blob=constructed('flat',0)
    for bad in (blob.split(b'\n',1)[0],blob+blob.splitlines()[1]+b'\n',blob.replace(b',5000,',b',4999,',1),
                blob.replace(b',100,1000,20\n',b',100,1000,101\n',1),blob.replace(b',100,1000,20\n',b',100,4999,20\n',1)):
        try: convert(bad)
        except ValueError: continue
        raise AssertionError('Invalid data accepted')
    print('Synthetic only. Exact pairwise and Brier checks passed. Five invalid inputs rejected.')
    print(output['results.csv'].decode())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='which',required=True)
    c=sub.add_parser('convert');c.add_argument('source',type=Path);c.add_argument('new_folder',type=Path)
    c=sub.add_parser('demo');c.add_argument('new_folder',type=Path)
    c=sub.add_parser('check')
    a=p.parse_args()
    if a.which=='convert':
        data=a.source.read_bytes()
        x,y=convert(data)
        a.new_folder.mkdir(exist_ok=False)
        for k,blob in [('counts.csv',x),('joint.csv',y)]: (a.new_folder/k).write_bytes(blob)
        print('Source SHA256',sha256(data).hexdigest())
        print('Count consistency only. Execution, pairing and timing need separate verification.')
    elif a.which=='demo':demo(a.new_folder,True)
    else:demo(here/'synthetic',False)
