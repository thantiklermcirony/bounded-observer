"""Transcriptions of published dimensionless gaps. See Evidence.md."""
from decimal import Decimal as D,getcontext
getcontext().prec=40
# Hasenbusch & Horgan Table 8. For repeated entries use the larger printed uncertainty.
# Balog & Hegedus Table 4, TBA column. The MC column repeats the earlier results.
rows=[
('0.125','0.863','0.002','0.8648334'),
('0.25','1.011','0.003','1.0110649'),
('0.5','1.228','0.003','1.2255987'),
('1','1.584','0.004','1.5821717'),
('2','2.309','0.010','2.3087261'),
('4','4.132','0.010','4.0611160')]
print('mL lattice quoted_error theory difference difference_over_quoted_error')
for i,row in enumerate(rows):
    l,obs,e,t=map(D,row)
    delta=obs-t
    print(*row,delta,delta/e)
    if i<5:assert abs(delta)<e
    else:assert delta>7*e
# Gromov, Kazakov & Vieira Table 1, absolute value of vacuum energy in mass units.
def upper(T,x,g1,g2):
    assert 0<x<T and g1>g2>0
    return max(T/g1,(T-x)/g2)
T=D(rows[0][0])
g1,g2=map(D,['11.2733646','1.74046938'])
a=upper(T,D('.1'),g1,g2)
b=upper(T,D('.1'),D('11.26'),D('1.73'))
print('conditional vacuum ceiling',a)
print('relaxed input ceiling',b)
assert a<D('.01437') and b<D('.01446')
