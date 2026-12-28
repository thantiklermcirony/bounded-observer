"""Cross-time pure-state overlap by whole steps on two copies, one answer.
Uses the same clock and archive constructions. No substep or inverse query.
"""
from small import np,near,Path,sys,schedules
from archive import construct
from fractions import Fraction as Rat

def run(seq,protected):
    n=len(seq)-1
    D,start,S=construct(n,1,seq[1:],protected)
    a,b=seq[0]
    R=np.array([[a,-b.conjugate()],[b,a.conjugate()]])
    x=np.eye(D,dtype=complex)[:,0]
    def step(v,z):
        q=v.copy()
        q[:2]=R@q[:2]
        return S(q,z)
    ref=step(x,-1)
    # N+1 phases integrate squared vector overlaps, of degree at most N.
    overlaps=[]
    yes=[]
    for z in np.exp(2j*np.pi*np.arange(n+1)/(n+1)):
        v=x.copy()
        for _ in range(n):
            v=step(v,z)
        near(abs(v[start(1)])**2+abs(v[start(2)])**2,1)
        yes.append(abs(v[start(1)])**2)
        overlaps.append(abs(np.vdot(ref,step(v,1)))**2)
    mode0=modeN=seq[0]
    for axis in seq[1:]:
        mode0=mode0-axis*np.vdot(axis,mode0)
        modeN=axis*np.vdot(axis,modeN)
    c=abs(mode0[0]*modeN[0])
    p=abs(np.vdot(seq[1],seq[0]))**2
    near(np.asarray(overlaps),0 if protected else 4*p*(1-p)*np.asarray(yes))
    if not protected:
        assert np.mean(overlaps)+1e-13>=64*c**4
    return np.mean(overlaps),np.asarray(yes)

if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=2:raise RuntimeError("Supply R341 path with assertions enabled.")
    print("Mean squared overlap. Last columns are antisymmetric probabilities.")
    for name,seq in schedules(Path(sys.argv[1])):
        m,y=run(seq,False)
        p,q=run(seq,True)
        near(y,q)
        print(f"{name:14} {m:.9f}   {p:.9f}    {(1-m)/2:.9f}   {(1-p)/2:.9f}")
    c=Rat("0.06541990")
    assert 16*c*c>=Rat("0.068476213")
    assert 64*c**4>Rat("0.00117")
    print("With this conditional Bao60 floor, 64c^4 rounded down to 10 decimal places:")
    print((64*c**4*10**10).__floor__(), "units of 1e-10")
