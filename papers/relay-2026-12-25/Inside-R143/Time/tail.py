"""A finite-time error bound based on winding number. Cross-check with the full matrix."""
from math import exp,expm1,factorial
from time_bound import leading
def ratio_bound(d,t):
    k=2*d+1
    y=t/(k+1)
    A=exp(t*t/(k+1))
    E=expm1(2*t)-2*t
    B=(1+2*y)*expm1(t*t/(k+1))+2*A*y*y/(1-y)
    error=E*(1+2*y)+(1-t+E)*B
    return (1-t)*(1+2*y),error
if __name__=='__main__':
    print('depth   time    numerical     1st       linear      product      interval halfwidth')
    for d in range(1,5):
        for t in (.12,.03,.0075,.001):
            a=leading(d,t)
            b=1-d*t/(d+1)
            c,w=ratio_bound(d,t)
            assert c>w and abs(a-c)<=w and abs(a-b)<abs(a-1)
            print('%2d   %7.4f   %.8f  1.0000   %.8f   %.8f  %.8f'%(d,t,a,b,c,w))
