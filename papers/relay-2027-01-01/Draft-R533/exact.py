"""Second parser and exact certificates for Memory.md. Standard library only."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from zipfile import ZipFile
from sys import argv

def check(file):
    assert sha256(Path(file).read_bytes()).hexdigest()=="5e10a3e6085cce998a2659e001597db46667afc0c2b0b947e7b310f1a23fc8b3"
    labels=[11,12,6,3]
    counts={a:{b:[0,0] for b in labels} for a in labels}
    with ZipFile(file) as z,z.open("ExpDataYuOh.csv") as stream:
        for row in stream:
            if row.startswith(b'o'):
                continue
            num=list(map(int,row.split(b',')))
            assert len(num)>=1994 and len(num)%2==0
            for j in range(2,1994,8):
                if num[j+2]!=13 or num[j+3]>=6 or num[j+1]<6:
                    continue
                a,b=num[j],num[j+4]
                if a in labels and b in labels:
                    counts[a][b][num[j+5]>=6]+=1
    print('First ray then bright counts / totals for probes 11 12 6 3')
    total=0
    for i,a in enumerate(labels):
        data=[counts[a][b] for b in labels]
        print(a,*(f'{hi}/{lo+hi}' for lo,hi in data))
        pos=[data[j][1-(j%2)] for j in range(4)]
        ns=[sum(v) for v in data]
        assert min(ns)>0
        means=[F(2*pos[j],ns[j])-1 for j in range(4)]
        x=(means[0]+means[1])/2
        y=(means[2]+means[3])/2
        assert x*x+y*y<=1
        print(f'  Equal-setting signed means Z={float(x):.8f} X={float(y):.8f}, squared radius={float(x*x+y*y):.8f}')
        matches=[j for j in range(4) if i//2==j//2]
        n=sum(ns)
        total+=n
        hit=sum(pos[j] if i%2==0 else ns[j]-pos[j] for j in matches)
        err=sum(ns[j] for j in matches)-hit
        plus=sum(pos[j] for j in range(4) if j not in matches)
        minus=n-hit-err-plus
        print(f'  counts for Y=2,14,4,0 in plus test {hit} {err} {plus} {minus}')
        for n4 in [plus,minus]:
            # Product (28-Y) > 800 times (28 - 2.186)^n, checked with integers.
            assert (26**hit * 14**err * 24**n4 * 28**(n-hit-err-n4)
                    * 1000**n > 800 * (28000-2186)**n)
        signed=(x,-x,y,-y)[i]
        cross=y if i<2 else x
        assert 3*(1-signed)+abs(cross)<F(1,2)
    print('Total qualifying triples:',total)
    print('All eight products satisfy the stronger 2.186 bound exactly.')
    print('All four signed response pairs lie in the unit disk by rational arithmetic.')

if __name__=='__main__':
    if not __debug__ or len(argv)!=2:
        raise SystemExit("python -B exact.py PATH_TO_ExpDataYuOh.csv.zip")
    check(argv[1])
