"""Rational bounds in Ceiling.md. No many-cycle dynamical integration."""
from fractions import Fraction as R
import math as m
A=R('0.00080594')
C=R('0.00034124')
M=10**11
Y=10600
LPL=1.616255e-35
RD=147*3.085677581491367e22
beta=M*LPL/(m.sqrt(m.pi)*RD)
def projection(b):
    return .58+1.e-9*(.58+6.4e7/b**2)
def table():
    rows=[]
    for b in [1.,2.,2.521325585,3.,4.,5.042651169,6.,7.,8.,9.,9.58103722,10.,15.,20.,30.]:
        g=projection(b)
        f=1.5*2.1e-49*100*6*(10*M/(Y*b))**2*g
        c=f*1.04*1.6e16
        target=1.e-6
        rows.append([b,g,f,c,.5*((target/f)**2-1),.5*((target/c)**2-1)])
    return rows

def check():
    # Force bound and envelope comparisons
    assert R(1024,27)<R('6.16')**2
    assert 18*R('.03')/M<R('.04') and A<R('.03')**2
    assert (R('6.2')/2)**2<10
    assert 5*2>R('3.1')**2
    assert 1/(1-R('0.03'))<R('1.04')
    # Comparison b=e+3H alpha v/2, in the low-H portion
    h=R('.05')
    assert R('1.5')*(3*R(22,7)/2+R('12.5')*h)/(1-R('2.36')*h)<10
    assert M*10/30>10**10
    assert (3*C/2)*10**25/(1+R('2.36')*h)>R('1.5')*(h*M)**2
    assert (1/h+R('6.2')+2)/20==R('1.41')
    assert 1/(1-R('1.41')/100)**100<R('4.2')
    assert R('1.1')*R('4.2')/R('.89')<6
    assert R(100,101)>R('.99')**2
    assert R(2,3)-A/M**2>R('.66')
    assert (3*10**48)**2 < R('.66')*(16*10**15)**6
    assert R('1.62e-35')/R('4.5e24')*M/R('1.77')*R('1.001')<R('2.1e-49')
    assert R('1.77')**2<R('3.14')
    assert (1+R(1,10**7))**3 < R('1.001')**4
    assert R('1.5')**4>4*R('1.01')
    J=3*C*Y**3
    Ju=J*(1+R('.00003'))
    md=R('0.000001')
    assert Ju<35000**2
    assert A+Ju/3<(R('2.02e-7')*M)**2
    assert R(1,3)+A/(J*(1-R('.00003')))<R('.578')**2
    assert R('.578')*(1+3*md)/(1-md)<R('.58')
    assert M*35000*(1+md)/Y**2<32*10**6
    assert R('.58')+R('1e-9')*(R('.58')+64*10**6)<R('.65')
    f=R('1.5')*R('2.1e-49')*100*6*(R(10*M,Y))**2*R('.65')
    assert f<R('1.1e-30') and f*R('1.04')*16*10**15<R('1.9e-14')
    assert (R('1e-6')/R('1.9e-14'))**2>1+2*10**15
    assert (R('1e-6')/R('1.1e-30'))**2>1+2*4*10**47
    assert beta<2.1e-49
    r=R('5.1e-6')
    bw=32100000
    err=R('8.5e-6')*R('.65')+R('3e-9')*r*bw
    vel=R('.7')*R('.65')+R('1.42e-9')*bw+r*R('1.03')+err
    assert vel<R('.51') and vel*R('1.000004')/R('.4')<R('1.28')
    assert R('1.28')/R('.65')<2
    for target in (R('2.63e-6'),R('3.57e-6')):
        for cap,n0 in ((R('4e-14'),8*10**16),(R('2.3e-30'),2*10**49)):
            assert (target*R('2.5')**2/cap)**2>1+2*n0
if __name__=="__main__":
    check()
    print("At 147 Mpc, beta before sphere factor = %.10g"%beta)
    print("rms growing ceilings for the ground reference; occupations needed for rms 1e-6")
    print("   k0          Y projection     H<=m       H<=3e59        N_low          N_all")
    for row in table():
        print("%12.8f  %.9f  %.6e  %.6e  %.6e  %.6e"%tuple(row))
    print("Rational checks passed.")
