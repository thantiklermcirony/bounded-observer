"""Population certificate for a well-mixed paired conversion chain."""
from fractions import Fraction as Q
from pathlib import Path
from math import factorial
import re

scale=10**32
def rows():
    data=Path(__file__).with_name('capture.txt').read_text(encoding='utf8')
    assert data.startswith('Integer endpoints divided by '+str(scale))
    return [[(Q(int(l),scale),Q(int(h),scale)) for l,h in
             re.findall(r'(?m)^Survival \S+ \[(\d+),(\d+)\]',s)] for s in data.split('Law ')[1:]]
def valid(N,table,t=15,show=False):
    # Threshold in particles. Hit k or below iff sum of N-k waiting times <= exposure.
    for j,((_,u),(v,_)) in enumerate(zip(table,table[1:])):
        assert 0<u<v<1
        k=int((u+v)*N/2)
        lower=Q(N,k+1)-Q(N,N+1)
        upper=Q(N,k)-1
        V=Q(N*N,3*k**3)-Q(1,3*N)
        b=Q(N,(k+1)**2)
        dl=1/u-1-upper
        dr=lower-(1/v-1)
        # Upper Bernstein tail using b, lower tail is sub-Gaussian.
        if dl<=b*t or dr<=0 or (dl-b*t)**2<2*V*t or dr**2<2*V*t:return False
        if show:print('Boundary',j,'threshold',k,'variance bound %.10g'%V)
    return True
def main():
    # A finite partial sum proves 2 exp(-15)<1e-6 without a numerical log.
    assert sum(Q(15**k,factorial(k)) for k in range(50))>2*10**6
    for title,table in zip(('Normalized','Binary'),rows()):
        assert len(table)==6
        N=next(i*10**7 for i in range(1,1001) if valid(i*10**7,table))
        print(title,'sufficient initial pairs',N)
        assert valid(N,table,show=True)
    print('Either adjacent error event <= exp(-15); per-case error below one in a million')
if __name__=='__main__':main()
