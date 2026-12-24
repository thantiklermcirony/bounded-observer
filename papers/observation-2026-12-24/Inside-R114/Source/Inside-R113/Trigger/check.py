"""R113. Uniform parameter derivatives, interpolation nodes and exact ambiguity."""
from model import F, unit, bounded, enclose, xiMax, B, Ball
def point(e,x,load=B):
    return [z[0] for z in enclose(e,e,degree=0,order=10,xi=(x,x),load=load)]
def exact_match():
    print('J1 and J2 at the corners of the mimic test')
    loaded=[point(F(y),0) for y in ('.07','.08')]
    x0,x1=F('-1.06e-7'),F('-1.02e-7')
    wrong=[point(0,x,0) for x in (x0,x1)]
    for r in loaded+wrong:print(*[z.show(14) for z in r])
    assert wrong[1][0].hi<loaded[1][0].lo<loaded[0][0].hi<wrong[0][0].lo
    assert loaded[1][1].hi<wrong[1][1].lo<wrong[0][1].hi<loaded[0][1].lo
    slope=enclose(0,0,xi=(x0,x1),degree=1,axis='shear',load=0)
    assert all(t[1].hi<0 for t in slope)
    print('Dust rate slopes',*[t[1].show(8) for t in slope])
def derivatives():
    bounds={'eta':[('1.09e-8','1.23e-8'),('2.0e-7','3.00e-7')],
            'shear':[('.0714','.0716'),('.164','.165')]}
    bounds['eta'].append(('7.2e-10','7.6e-10'))
    bounds['shear'].append(('.0357','.0358'))
    for axis in ('eta','shear'):
        for lo in (0,4,8):
            both=enclose(lo,lo+4,axis=axis,degree=3)
            print(axis,lo,lo+4,'J1 J2 J3, first derivative and third / 6',flush=True)
            for j,((l,u),row) in enumerate(zip(bounds[axis],both)):
                radius=(F('3.5e-11') if j==1 else F('6e-14')) if axis=='eta' else F('.8')
                assert bounded(-row[1],F(l),F(u)),row[1].show(14)
                assert bounded(row[3],-radius,radius),row[3].show(15)
                print(' ',row[1].show(12),row[3].show(15))
def box3():
    limits={'eta':[(.0109,.0123),(.2,.30),(.00072,.00076)],
        'shear':[(.0714,.0716),(.164,.165),(.0357,.0358)],
        'load':[(-.008275,-.008267),(-.03416,-.03411),(-.002254,-.002251)]}
    for lo in (0,4,8):
        for axis in ('eta','shear','load'):
            marks=enclose(lo,lo+4,axis=axis,degree=1,load=Ball(0,unit//4096))
            scale=1 if axis=='shear' else 10**6
            print(lo,lo+4,axis,'scaled slopes',*[(r[1]*(-scale)).show(10) for r in marks])
            for (l,u),row in zip(limits[axis],marks):
                assert bounded(-row[1]*scale,F(str(l)),F(str(u)))
def make_table():
    print('Nodes in 1e-13, xi = -5e-5, 0, 5e-5')
    nodes=[]
    for i in range(13):
        row=[]
        for x in (-xiMax,0,xiMax):
            mark=point(i,x)
            pair=[]
            for value in mark:
                n=((value.lo+value.hi)*10**13+unit)//(unit*2)
                assert bounded(value,F(n-1,10**13),F(n+1,10**13))
                pair.append(n)
            row.append(pair)
        print('ROW',i,row,flush=True)
        nodes.append(row)
    assert nodes[0][2][1]+2<nodes[12][1][1]<nodes[0][1][1]-2
    print('Single clock ambiguity bracket passed')
if __name__=='__main__':
    exact_match()
    box3()
    derivatives()
    make_table()
    print('PASS')
