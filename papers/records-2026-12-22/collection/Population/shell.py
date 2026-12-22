"""A separated pair of exact-model peak brackets by integer trig bounds."""
from fractions import Fraction as F
from floor import SCALE, multiply
from math import factorial

def unit(x):
    def t(k):
        return sum((-1)**(i//2)*x**i/factorial(i) for i in range(k,16,2))
    assert 0<x<F(1,1000)
    return int(t(0)*SCALE),int(t(1)*SCALE)

def probe(n,x):
    # The sine ratio cancels j+1 in the weights. Coupling numerators are integers.
    theta=x/(n+1)
    step=unit(theta)
    v=step
    step2=multiply(step,step)
    total=0
    var=0
    a=n*(n+2)
    for j in range(2,2*n+1,2):
        v=multiply(v,step2)
        g=a-j*(j+2)//2
        square=(9*g*g+2*(a*a-6*a)*g-3*a*a)**2
        total+=square*v[1]
        var+=square*(j+1)
    assert step[1]*10000>SCALE
    assert (12*n+5)*F(1,SCALE)<F(1,10**35)
    return F(total,step[1]*var)

def main():
    err=F('.00009')/F('.032')
    assert 2*err+err**2<F('.0057')
    assert F('4.4')*11576<F('2.84')*23001
    for n in [11575,23000]:
        vals=[]
        for x in map(F,['2.84','3.66','4.4']):
            value=probe(n,x)
            vals.append(value)
            print('n=%d  x=%.2f  d=%.6f  nominal scaled numerator=%.7f'%(n,float(x),float(x)/(n+1)/1e-3*10**.5,float(value)))
        assert vals[1]-max(vals[0],vals[2])>F('.0114')+F('1e-20')
        print('Strict interior maximum, surviving both transfer and trig error budgets.')
    const=F('4.4e-7')
    assert 4**2/(1-8*const)**3<F('4.001')**2
    assert F('.54')*F('4.001')*const<F('9.6e-7')
    assert F('.00009')/4+F('.6')*F('1.44e-5')*F('3.163')<F('.00005')
    assert 2*(F(4,3)+F('7.2')/25)*F('.00005')**2<F('.000091')**2
    print('General pair response error < 5e-5. Scaled RMS error < 9.1e-5 per input variance.')
if __name__=='__main__':main()
