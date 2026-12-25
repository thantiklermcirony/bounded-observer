"""Resolution required by the ideal collinear model. No error distribution assumed."""
from fractions import Fraction as Q

# Three measured columns only, in keV. Table 1, p. 8, Prutchi & Prutchi (2012).
# https://www.diyphysics.com/wp-content/uploads/2012/01/Compton-Scattering-Experiment-by-Prutchi.pdf
observed = [('Cs',659,185,469),('Co1',1166,209,965),('Co2',1266,209,965),
            ('Na',503,170,333),('Ba',343,147,213)]


def slope(y,z):
    return z/(y*(y+z))


def band(row,h,edge):
    _,p,y,z=row
    pl,pu,yl,yu,zl,zu=p-h,p+h,y-h,y+h,z-h,z+h
    assert min(pl,yl,zl)>0 and pu>yl
    if not edge:
        return 1/yu-1/pl,1/yl-1/pu
    if pl>yu+zu or pu<yl+zl:
        return None
    a,b=min(yu,pu-zl),max(zl,pl-yu)
    c,d=max(yl,pl-zu),min(zu,pu-yl)
    assert all(yl<=x<=yu and zl<=w<=zu and pl<=x+w<=pu for x,w in [(a,b),(c,d)])
    return slope(a,b),slope(c,d)


def common(rows,h,edge):
    bands=[band(r,h,edge) for r in rows]
    if None in bands:
        return None
    lo=max(z[0] for z in bands)
    hi=min(z[1] for z in bands)
    if lo>hi:
        return None
    return lo,hi


def fit(rows,edge):
    lo,hi=Q(0),Q(40)
    for _ in range(55):
        h=(lo+hi)/2
        if common(rows,h,edge):
            hi=h
        else:
            lo=h
    assert common(rows,lo,edge) is None
    a,b=common(rows,hi,edge)
    print('all three' if edge else 'first two', 'minimum uniform movement',
          f'{float(hi):.8f}', 'keV | effective scale at threshold',
          f'{float(2/b):.4f} .. {float(2/a):.4f}')
    return hi


def main():
    print('Prutchi and Prutchi, Table 1. Same sources, measured columns only.')
    for label,p,y,z in observed:
        print(label, 'input minus return minus edge', p-y-z,
              '| scale from input and return', f'{2*p*y/(p-y):.4f}')
    for name,rows in [('All',observed),('No Co2',observed[:2]+observed[3:]),
                      ('No Co',observed[:1]+observed[3:])]:
        print(name)
        a,b = fit(rows,False),fit(rows,True)
        assert a<=b and b>=max(Q(abs(p-y-z),3) for _,p,y,z in rows)
        if name=='All':
            assert abs(b-Q(92,3))<Q(1,10**12)
    print('Calibration stress test only. No statistical significance assigned.')


if __name__=='__main__':
    main()
