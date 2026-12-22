"""What a separate bound on unresolved variation could buy."""
from waves import *
from scipy.optimize import brentq
from wide import solve,bands
from domain import tail
def main():
    print('width  log_gap  necessary_slope_if_shared_arithmetic_ratio  central_slope_if_same_arithmetic_means')
    T=targets()
    def threshold(x):return brentq(lambda t:np.log(np.sinh(t)/t)-x,.001,10)
    for i,w in [(1,.05),(2,.1)]:
        g=-T[i]@np.array([-.5,1.,-.5])
        print(w,*('%.6f'%r for r in (g,threshold(g/2)/w,threshold(-T[i,1])/w)))
    print('examples max sampled absolute log slope of P(k) over all three windows')
    d=np.linspace(-.1,.1,5001)
    f=centers[:,None]*np.exp(d)
    t=interp(f)
    def slope(p):return np.max(abs(np.diff(np.log(p),axis=1))/(d[1]-d[0]))
    r=f**(NS-4)*t[:,:,0]**2
    print('Early %.4f Cos4 %.4f'%(slope(r),slope(f**(NS-4)*t[:,:,1]**2)))
    for m in [1,4,8,32]:print(m,'%.4f'%slope(r*(1+patch(f,m))))
    print('truncation at j=150000, outside contribution relative to sum over selected seed modes')
    limits=[min(min(g) for g in bands()),max(max(g) for g in bands())]
    for d in (5,9):print(d,'%.8g'%(max(tail(150000,k,d) for k in limits)/7))
    j,A,M,y,c=solve()
    loc=np.where(j==75900)[0][0]
    print('local power factors from j=75894 to 75906')
    print(' '.join('%.6f'%q for q in (1+A@c)[loc-6:loc+7]))
if __name__=='__main__':main()
