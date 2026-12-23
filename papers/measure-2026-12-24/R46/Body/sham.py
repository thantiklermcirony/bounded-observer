"""Energy-matched sham. A spare sign S on the sensor replaces the target of the fault.
Run with no arguments for L=255 or give L R w. Uses no saved numerical results.
"""
from finite import solve
from forecast import cases, T, pi, sqrt, np
import sys

def energy(L,R,w):
    width=w/4
    n=np.arange(-R,R+1)
    chi=np.cos(pi*n/(2*R+2))/sqrt(R+1)
    # The third gate of the first packet occupies [T,T+width).
    j=np.arange(-L,L+1)[:,None]-n[None,:]
    f=(width/(2*pi))*np.sinc(j*width/(2*pi))*np.exp(-1j*j*(T+width/2))@chi
    a=np.vdot(chi,f[L-R:L+R+1]).real
    b=np.vdot(f,f).real
    lam=pi/width
    mean=L+13+lam*a/2
    var=30+np.dot(n*chi,n*chi)+lam**2*(b/2-a*a/4)
    return mean,var,lam*a/2,lam**2*(b/2-a*a/4)

def compare(L,R,w):
    print('L R w',L,R,w,flush=True)
    m,v,de,dv=energy(L,R,w)
    print('expected mean %.12f variance %.12f density ratio %.8f'%(m,v,(m*m+v)/199))
    print('bare switch-off misses mean %.10g variance %.10g'%(de,dv))
    stats=[[],[]]
    for k,x,weight in cases:
        p,u,a=solve(k,x,False,True,L,R,w)
        q,y,b=solve(k,x,None,True,L,R,w)
        z=(p+q)/2
        mu=(u+y)/2
        var=(a+b)/2+(u-y)**2/4
        stats[x].append((float(weight),mu,var))
        sign=sum(z[i] for i in range(8) if (i//2)%2!=x)
        print('sham repair 1 k %3d correct word %.8f residual %.8f sign error %.8f syndrome error %.8f'%
              (k,z[2*x],sum(z[4:]),sign,sum(z[1::2])),flush=True)
        if (L,R,w) in ((255,112,.12),(1023,450,.048)):
            assert z[2*x]>.94 and sign<.02
    for x,s in enumerate(stats):
        avg=sum(weight*e for weight,e,_ in s)
        variance=sum(weight*(d+(e-avg)**2) for weight,e,d in s)
        assert abs(avg-m)<1e-9 and abs(variance-v)<2e-8
        print('source class',x,'mean %.10f variance %.10f'%(avg,variance))

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    compare(*((int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>1 else (255,112,.12)))
