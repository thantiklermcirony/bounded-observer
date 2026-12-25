"""Floating two-channel billiard. Compare dynamics with reduced action."""
from math import sqrt


def ray(M,K,P,c,sgn):
    # positive momentum magnitude on the indicated outgoing branch
    u=c-sgn*P/M
    h=K-P**2/(2*M)
    assert h>0
    v=sqrt(u*u+2*h/M)
    p=sgn*2*h/(u+v)
    assert abs((P-p)**2/(2*M)+c*abs(p)-K)<1e-12
    return p,v


def cycle(M,K,P,c1,c2,L):
    x,t,S=0.,0.,0.
    for c,s in ((c1,1),(c2,-1)):
        p,v=ray(M,K,P,c,s)
        t+=L/v
        x+=L/v*(P-p)/M
        S+=L*abs(p)
        assert abs(s*v-(s*c-(P-p)/M))<1e-12
    return x,t,S


if __name__=='__main__':
    for M in (1,3,40,100):
        for K in (.5,.8,1.,1.2):
            for P in (-.3,0.,.3):
                f=lambda k,p:cycle(M,k,p,1.,3.,2.)
                x,t,S=f(K,P)
                h=1e-5
                assert abs(x+(f(K,P+h)[2]-f(K,P-h)[2])/(2*h))<1e-8
                assert abs(t-(f(K+h,P)[2]-f(K-h,P)[2])/(2*h))<1e-8
                rev=cycle(M,K,-P,3.,1.,2.)
                assert abs(x+rev[0])+abs(t-rev[1])+abs(S-rev[2])<1e-12
    print('48 cycles. Energy, flight speeds, reversal and both action derivatives passed.')
    print('M   shift/L       scaled shift    weak limit    duration/L')
    for M in (1,10,100,1000,10000):
        x,t,S=cycle(M,1.,0.,1.,3.,1.)
        assert abs(x-(1/sqrt(1+2/M)-3/sqrt(9+2/M)))<1e-12
        print(f'{M:<5} {x:+.8f}   {x*M:+.8f}    {-8/9:+.8f}   {t:.7f}')
    assert abs(x*M+8/9)<.0002
    print('No shift when the two speeds coincide.')
    assert cycle(1.,.6,0.,2.,2.,1.)[0]==0
