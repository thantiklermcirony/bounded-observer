"""Secondary analysis of the ideal nonselective intermediate-question circuit.
Exact binomial tail intervals per row with Bonferroni protection for 18 rows.
Assumes independent shots and constant p in each pooled circuit row.
"""
from math import log,log1p,lgamma,exp,sqrt,inf
from pathlib import Path
from ion_test import load
import sys,hashlib
def lower(k,n,alpha):
    if k==0:return 0.
    # solve Pr_p(N >= k) = alpha in p using log binomial coefficients
    terms=[(i,lgamma(n+1)-lgamma(i+1)-lgamma(n-i+1)) for i in range(k,n+1)]
    a,b=0.,1.
    for _ in range(50):
        p=(a+b)/2
        l,r=log(p),log1p(-p)
        prob=sum(exp(c+i*l+(n-i)*r) for i,c in terms)
        if prob<alpha:a=p
        else:b=p
    return (a+b)/2
def ci(k,n):
    alpha=.05/36
    return k/n,lower(k,n,alpha),1-lower(n-k,n,alpha)
def main():
    base=Path(sys.argv[1] if len(sys.argv)>1 else 'ion-data')
    source=Path(__file__).with_name('ion-files.txt').read_text(encoding='utf-8-sig')
    print("Date, gate, plus/n for empty, plus/n for double, residual, simultaneous 95% interval")
    print("Descriptive only unless binary sampling, independent shots and fixed within-row probabilities hold.")
    for line in source.splitlines():
        name,digest=line.split()
        p=base/name
        assert hashlib.sha256(p.read_bytes()).hexdigest()==digest
        raw,_=load(p)
        i,l,h=ci(*raw[''])
        for ax in ('x','y'):
            y,yl,yh=ci(*raw[ax*2])
            print(name[:10],ax,raw[''],raw[ax*2],f'{1-i-y:+.6f} [{1-h-yh:+.6f}, {1-l-yl:+.6f}]')
    print("The estimator is 1-p(empty)-p(double). The interval concerns a randomized pulse contrast, not an ideal operator without further assumptions.")
if __name__=="__main__":main()
