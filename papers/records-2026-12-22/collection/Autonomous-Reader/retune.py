"""Let two physical reference slopes vary, but give both designs the same incoming plateau."""
from waves import World,np
def test(n,small):
    lam=8.e-7 if small else .25
    print("n",n,"lambda reference",lam)
    hi,lo=World(n,2/3),World(n,.5)
    high,low=hi.solve(0,0),lo.solve(0,0)
    A,ha=hi.sensitivity(high)
    B,la=lo.sensitivity(low)
    def loss(q):
        return -q['energy'][2]/q['out'][0]**2
    target=hi.solve(lam,lam,tol=1.e-13)
    dy=hi.identity(high,target,ha)
    print("  target shifts %.11g  %.11g"%tuple(dy))
    l=np.linalg.solve(B,A.sum(axis=1))*lam
    for i in range(10):
        got=lo.solve(*l,tol=1.e-13)
        res=lo.identity(low,got,la)-dy
        if max(abs(res))<1.e-13:break
        l=l-np.linalg.solve(B,res)
    err=max(abs(target['out']-got['out']))
    print("  matched settings %.11g %.11g   error %.2e  iterations %d"%(*l,err,i+1))
    print("  clock loss per squared first reading: m=1/2 %.8f   m=2/3 %.8f"%(loss(got),loss(target)))
    assert err<2.e-11 and min(l)>0 and max(l)<lam
    assert loss(got)>.00467 and loss(target)<.00463
    if small:
        print("  inferred slope ratios %.8f %.8f"%tuple(np.sqrt(lam/l)))
    else:
        more=hi.solve(4*lam,4*lam)
        other=lo.solve(*(4*l))
        print("  double the input: new gain differences % .8g % .8g"%tuple(other['out']-more['out']))
    return l/lam
if __name__=='__main__':
    for small in (True,False):
        u=test(120,small)
        v=test(160,small)
        print("  setting ratio change",*[format(y,'.5f') for y in abs(v/u-1)])
        assert np.max(abs(v/u-1))<.01
