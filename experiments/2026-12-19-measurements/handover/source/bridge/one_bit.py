"""Exploratory one-bit selection from H,M, for already audited files only.
No network or hardware. Lower mean squared forecast loss (Brier) is better.
"""
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import csv, argparse, io, hashlib
here=Path(__file__).resolve().parent
masks=[format(i,'04b') for i in range(16)]
def read(path):
    data=path.read_bytes()
    r=csv.DictReader(io.StringIO(data.decode('utf-8-sig')))
    if r.fieldnames!='block panel bit m shots ones'.split():raise ValueError('Unexpected joint header')
    d={}
    for line in r:
        if None in line or None in line.values():raise ValueError('Malformed row')
        b,p,h,m,n,y=map(int,line.values())
        key=(b,p,h,m)
        if key in d or not 0<=y<=n or n<=0:raise ValueError('Duplicate, invalid or empty cell')
        d[key]=n,y
    if set(d)!=set(product(range(30),range(2),range(2),range(2))):raise ValueError('Wrong block, panel or bit dimensions')
    if any(d[b,p,h,0][0]+d[b,p,h,1][0]!=50000 for b,p,h in product(range(30),range(2),range(2))):
        raise ValueError('Expected 50,000 trials per H class')
    return d,hashlib.sha256(data).hexdigest()
def forecast(data,mask):
    # Code order H,M = 00 01 10 11. Identical symbols pool training counts.
    prob={}
    for z in sorted(set(mask)):
        n=sum(a for (a,b),v in zip(data,mask) if v==z)
        y=sum(b for (a,b),v in zip(data,mask) if v==z)
        prob[z]=Q(y,n)
    return [prob[z] for z in mask]
def loss(data,pred):
    return sum(y*(1-t)**2+(n-y)*t**2 for (n,y),t in zip(data,pred))/sum(n for n,y in data)
def run(path):
    data,digest=read(path)
    records=[]
    for b,p in product(range(30),range(2)):
        def panel(a):
            return [data[b,a,h,m] for h,m in product(range(2),repeat=2)]
        train=panel(p)
        fitted={k:forecast(train,k) for k in masks+['0123']}
        # Select on the training panel alone. Complement ties favour a leading zero.
        choice=min(masks,key=lambda k:(loss(train,fitted[k]),k))
        test=panel(1-p)
        held={k:loss(test,pr) for k,pr in fitted.items()}
        gain=lambda k: (held['0000']-held[k])*1000000
        vals=[gain(k) for k in ('0011','0101','0110',choice,'0123')]
        records.append((b,p,choice,*vals,vals[3]-vals[0]))
    avg=[sum(row[i] for row in records)/len(records) for i in range(3,9)]
    return digest,records,avg
def validate():
    out=io.StringIO()
    wr=csv.writer(out,lineterminator='\n')
    wr.writerow('family k chosen_mask H M equality selected both selected_minus_H'.split())
    for group in ['flat','graded']:
        for k,label in [(-10,'minus'),(0,'zero'),(10,'plus')]:
            file=here/'synthetic'/(group+'-'+label+'-joint.csv')
            digest,records,avg=run(file)
            picks=Counter(r[2] for r in records)
            expect=('0110' if k else '0000') if group=='flat' else {-10:'0111',0:'0011',10:'0001'}[k]
            if picks!={expect:60}:raise ValueError((group,label,picks))
            target=Q(25 if k else 0) if group=='flat' else (Q(12482,300) if k else Q(2916,100))
            if avg[3]!=target:raise ValueError((avg[3],target))
            wr.writerow([group,k,expect,*[round(float(v),8) for v in avg]])
    return out.getvalue()
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('joint',nargs='?',type=Path)
    p.add_argument('--out',type=Path,help='Write the 60 held-out results to a new CSV')
    args=p.parse_args()
    if args.joint is None:
        print(validate(),end='')
    else:
        digest,rows,vals=run(args.joint)
        print('Exploratory. Audit of physical execution and timing is separate.')
        print('Input SHA256',digest)
        print('Selected masks by count',sorted(Counter(row[2] for row in rows).items()))
        print('Gains in millionths of Brier loss, averaged equally over blocks and directions')
        names='H M equality selected both selected_minus_H'.split()
        for name,value in zip(names,vals):print(name,round(float(value),8))
        if args.out:
            with args.out.open('x',newline='',encoding='utf-8') as f:
                w=csv.writer(f)
                w.writerow(['block','training_panel','mask']+names)
                for b,a,mask,*v in rows:w.writerow([b,a,mask,*map(float,v)])
