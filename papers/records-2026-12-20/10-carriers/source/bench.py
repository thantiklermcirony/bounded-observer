"""Exact rational checks for the collective opening and an external scale check.
The two accelerator energies are literature inputs from Hohensee et al.,
arXiv 0904.2031. The electron mass is CODATA 2022. This is not raw data.
"""
import csv,math
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from copies import optimum, global_critical, share


def run():
    getcontext().prec=48
    unit=F(788,1000)
    fast,slow=F(61567,100000),F(17255,100000)
    assert fast**2+unit**2<1 and slow**2+(5*unit/4)**2<1
    assert F(360556,100000)**2>13
    for n in range(1,34):
        assert n*(3*unit+2*fast-F(360556,100000))+2*slow >= F(784,100000)
    assert F(360555,100000)**2<13
    assert F(11042192,100000)**2>12193 and F(1216553,100000)**2>148
    assert 34*F(360555,100000)-F(11042192,100000)-F(1216553,100000)==F(125,100000)
    h=((34*D(13).sqrt()-D(148).sqrt())**2-D(12193)).sqrt()/34
    assert abs((4+(D(87)/34)**2+h**2).sqrt()*34+D(148).sqrt()-D(13).sqrt()*34)<D('1e-42')
    assert abs(share(3.,34,15.)[2]-float(h))<1.e-12
    rows=[]
    for n in [32,33,34,35]:
        k,g=optimum(3.,n)
        rows.append(['pair',n,global_critical(n),k,g,str(h) if n==34 else ''])
    print("Momentum 3; n=34, transfer=15, transverse kick",h)
    for tag,E,mult in [('LEP','104.5',1),('Tevatron','300',2)]:
        m=D('0.00051099895069')
        x=(mult*m/D(E))**2
        ratio=(1-x).sqrt()
        change=1-ratio if mult==1 else (1/ratio)-1
        assert abs(change/(x/2)-1)<D('1e-9')
        print(tag,"threshold scale",change)
        rows.append([tag,E,'',mult,str(change),''])
    with open('bench.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['case','n_or_GeV','threshold','transfer_or_mass_factor',
                    'surplus_or_speed_difference','kick_if_transfer_15'])
        w.writerows(rows)
    print("PASS  33 rational exclusions, one exact opening and two literature scale checks.")


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    run()
