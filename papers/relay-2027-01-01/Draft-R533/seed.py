"""Exploratory one-bit test and exact selection counterexample from Seed-plan.md."""
from fractions import Fraction as F
from itertools import product
from math import log
from ion import parse
import sys

def table(R,C):
    aa,bb,cc = (R[:,j::4] for j in range(3))
    x,y,z = (C[:,j::4]>=6 for j in range(3))
    labels = (3,7,8,13)
    words = list(product([1,0],repeat=2))
    assert max(sum(max(sum(u==v for u,v in zip(row,w)) for w in pair)
                   for row in words) for pair in product(words,repeat=2))==6
    print('Preparation, successes for probes 7 and 8, accepted before probe filtering')
    k=n=0
    avg=F(0)
    for i,a in enumerate(labels):
        mask=(aa==a)&(bb==6)
        keep=mask&x&~y
        accept=F(int(keep.sum()),int(mask.sum()))
        out=[]
        for j,b in enumerate((7,8)):
            cell=keep&(cc==b)
            target=words[i][j]
            tot=int(cell.sum())
            win=int((cell&(z==target)).sum())
            avg+=F(win,8*tot)
            k+=win
            n+=tot
            out.append(f'{win}/{tot}')
            assert 0<=2*accept<=1
            for result in (0,1):
                rate=F(win if result==target else tot-win,tot)
                model=sum(F(1,2)*2*accept*(s==words[i][0])*rate for s in (0,1))
                assert model==accept*rate
        print(a,*out,f'{int(keep.sum())}/{int(mask.sum())} = {float(accept):.7f}')
    print(f'Ideal 29/36 = {29/36:.8f}, equal weight {float(avg):.8f}, pooled {k}/{n} = {k/n:.8f}')
    def beyond(h):
        return 8000**k * 2000**(n-k) >= 100*h**k*(10000-h)**(n-k)
    score=k*log(16/15)+(n-k)*log(4/5)
    print(f'Log factor vs .75 = {score:.8f}, threshold = {log(100):.8f}')
    if beyond(7500):
        lo,hi=7500,8000
        while hi-lo>1:
            m=(lo+hi)//2
            if beyond(m):lo=m
            else:hi=m
        assert beyond(lo) and not beyond(lo+1)
        print(f'Highest null cleared on .0001 grid: {lo/10000:.4f}')
    else:
        print('Did not clear .75 threshold')
    print('Selection model reproduced all eight conditional frequencies and four row rates exactly.')

if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit('python -B seed.py PATH_TO_ExpDataYuOh.csv.zip')
    table(*parse(sys.argv[1]))
