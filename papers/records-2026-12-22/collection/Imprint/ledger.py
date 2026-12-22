"""Thermal record ledger. Decimal arithmetic prevents cancellation at small contrasts."""
from bath import mpc,rho,c,kb,T
from decimal import Decimal as D,localcontext
from math import log,sqrt,pi
def profile(L=147.,amp=1e-5):
    with localcontext() as ctx:
        ctx.prec=70
        d=4*D(str(amp))
        N=D(str(rho*c**2*(L*mpc)**3/(kb*T)))
        def f(x):
            return x-D(4)/3*((1+x)**(D(3)/4)-1)
        price=(f(d)+f(-d))/2
        assert d*d/8<=price<=d*d/8*(1+d*d)
        assert abs(f(d)-(d*d/8-5*d**3/96))<d**4
        return [L,amp,float(N),float((1/(4*N)).sqrt()),float(price),float(price*N),
                float(price*N/D(2).ln()),float(1-2/(N*d*d))]
def table():
    return [profile(d,a) for d in [1.,10.,50.,100.,147.,300.] for a in [1.e-6,1.e-5,1.e-4]]
def check():
    print('L_Mpc  T_rms   E/kT   equilibrium_rms  free_energy_fraction  cost_nats  pure_bits_floor')
    for t in table():
        print(' '.join('%.8g'%v for v in t[:7]))
    print('Independent photon cell comparison, P_delta in Mpc^3 and rms per log k')
    P=4*kb*T/(rho*c**2*mpc**3)
    print('P_delta=%.10g'%P)
    for k in [.01,.017,.035,.065,.1]:
        print('k=%.3g delta_rms=%.8g T_rms=%.8g'%(k,sqrt(P*k**3/(2*pi**2)),sqrt(P*k**3/(2*pi**2))/4))
    print('10^-5 trial, 147 Mpc cube split evenly')
    N=profile()[2]
    print('passive sign max temperature contrast %.8g'%(1/(2*sqrt(N))))
    print('Chebyshev classification error upper %.8g'%(4/(N*(4.e-5)**2)*(1+4.e-5)**1.25))
    assert profile()[5]>1.e73
    assert 4/(N*(4.e-5)**2)*(1+4.e-5)**1.25<3.e-74
if __name__=='__main__':check()
