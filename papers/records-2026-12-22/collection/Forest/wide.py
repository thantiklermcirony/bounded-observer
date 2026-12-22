"""An exact causal null space fitted to nine *global* discrete summary values."""
import numpy as np
from fractions import Fraction as F
from scipy.optimize import least_squares
from domain import indices,b,base,poly,hat,kernel
from waves import interp
def bound():
    total=F(1)
    for i in range(1,21):
        x=F(157*i,1000)
        total+=2*(1-x*x/6+x**4/120)**16
    cap=(1+F(20,49998))**11*(total+F(10,3**16))/7
    assert cap<1
    return float(cap)
def bands():
    groups=[]
    for k in indices:
        j=np.arange(k-13000,k+13001)
        dx=abs(np.log(b(j)/b(k)))
        groups.extend([j[abs(j-k)<=12],j[(abs(j-k)>12)&(dx<=.05)],j[(dx>.05)&(dx<=.10)]])
    assert min(min(g) for g in groups)>50000
    return groups

def columns(j,groups,stop):
    # The numerical fit sums |j-K| <= stop. No truncation defines the law.
    hi=int(max(j[-1],max(max(g) for g in groups)))+stop+1
    weights=np.zeros((hi,9))
    for i,g in enumerate(groups):
        weights[g,i]=base(g)/(7*g*poly(g))
    answer=np.zeros((len(j),9))
    for d in range(-stop,stop+1):
        answer+=hat(d)*weights[j+d]
    return answer*((2*(j%2)-1)*j*poly(j)/base(j))[:,None]
def means(j):
    out=[]
    for k in indices:
        dx=abs(np.log(b(j)/b(k)))
        for mask in [j==k,dx<=.05,dx<=.10]:
            weight=mask.astype(float)/j
            out.append(weight/weight.sum())
    return np.stack(out)
def solve():
    groups=bands()
    j=np.sort(np.concatenate(groups))
    assert len(np.unique(j))==len(j)
    A=columns(j,groups,64)
    M=means(j)
    t=interp(b(j))
    y=M@(2*np.log(abs(t[:,1]/t[:,0])))
    def residual(c):return M@np.log1p(A@c)-y
    def jac(c):return (M/(1+A@c))@A
    sol=least_squares(residual,np.tile([.3,.7,.7],3),jac=jac,
        bounds=(0.,.97),ftol=1e-13,xtol=1e-13,gtol=1e-13)
    assert sol.success
    return j,A,M,y,np.round(sol.x,10)
def main():
    j,A,M,y,c=solve()
    print('weights in centre, inner remainder and outer part')
    for k,row in zip(indices,c.reshape(3,3)):print(k,*('%.10f'%v for v in row))
    maxdev=bound()*max(abs(c))
    assert maxdev<1
    print('summation bound %.9f  min factor %.9f  max factor %.9f'%(bound(),1-maxdev,1+maxdev))
    t=1+A@c
    z=M@np.log(t)
    print('band min %.9f max %.9f shells %d'%(t.min(),t.max(),len(j)))
    print('centre width target geometric achieved geometric arithmetic')
    for i,row in enumerate(zip(np.exp(y),np.exp(z),M@t)):
        print(indices[i//3],(i%3)*.05,*('%.10f'%v for v in row))
    q=np.array([-.5,1.,-.5])
    print('ratio multipliers',*('%.9f'%v for v in np.exp(q@z.reshape(3,3))))
    print('log discrepancy %.6g'%max(abs(z-y)))
    assert max(abs(z-y))<2.e-8
    err=3**11/7*(2*(20/3.)**16/(15*64.**15)+len(j)*(20/3.e5)**16)
    print('conservative coefficient truncation bound %.6g'%err)
    groups=bands()
    v=np.concatenate([np.full(len(g),u) for g,u in zip(groups,c)])
    k=np.concatenate(groups)
    z0=v*base(k)/(k*poly(k)*7)
    check=[]
    for i in np.r_[np.arange(0,len(j),1999),np.searchsorted(j,indices)]:
        l=j[i]
        f=(2*(l%2)-1)*l*poly(l)/base(l)*(z0@(hat(l-k)-hat(l+k)))
        check.append(abs(f+1-t[i]))
    print('spot difference below 1e-11')
    assert max(check)<1.e-11
    full=np.arange(j[0]-100,j[-1]+101)
    dv=(columns(full,groups,64)@c)*base(full)/base(j).sum()
    local=max(abs(kernel(x,full)@dv) for x in np.linspace(0,.091,21))
    assert local<1.e-10
    print('local change below 1e-10, antipode %.7g'%(kernel(np.pi,full)@dv))
if __name__=='__main__':main()
