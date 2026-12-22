"""Sensitivity to copying, channel access and inclusive correction errors."""
from fractions import Fraction as F
def interval(t):
    lo=F('.6732')-t*F('.0025')
    hi=F('.6732')+t*F('.0025')
    return 3*lo/(2*(1-lo)),3*hi/(2*(1-hi))
def rows(t):
    l,h=interval(t)
    return [float(t),float(l),float(h),max(0.,float(l/3-1)),float(1-h/4),float(l/2-1),float(1-h/5)]
def main():
    for t in (1,2,3,4):
        print('W box %d. Count times correction %.6f to %.6f, min mismatch at N=3 %.6f, at N=4 %.6f'%(tuple(rows(t)[:5])))
    l,h=interval(3)
    assert 2*F('1.19')<l<3*F('1.19') and h<4*F('.81')
    assert l<3<h and 1-h/4>F('.20')
    assert h<5*F('.64')
    assert 3*F('1.03')>l and 3*F('1.03')<h
    assert 2*3*F('1.03')==3*2*F('1.03')
    for n in range(1,502,2):
        u=F(n+1,2*n);d=F(1-n,2*n)
        assert n*(u+d)==1 and n*(u*u-d*d)==1 and u-d==1
        assert n*(u*u+d*d)*2==n+F(1,n)
        assert n*(2*(u-F(1,2))**3-u**3-d**3)+2*(-F(1,2))**3+1==0
    print('251 odd multiplicities checked. Pion anomaly factor always 1.')
    print('N=3, charged-current response 1.03: branching fraction %.7f'%(6*1.03/(3+6*1.03)))
if __name__=='__main__':main()
