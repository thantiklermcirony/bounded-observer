"""Radial retarded solver. Inspect refinement, motion, time loss and independent adjoint."""
from waves import World, np

def check(n,m):
    w=World(n,m)
    a=w.solve(0.,0.)
    M,L=w.sensitivity(a)
    assert np.max(abs(a['out']-1))<1.e-9
    assert np.max(abs(a['coefs'][0]-w.g))<1.e-12
    print("n=%3d  mass %.7f  inverse residual %.1e  frozen energy %.9f"%
          (n,m,w.inverse_error,sum(a['energy'][:2])))
    print("  cubic coefficients: % .8f % .8f    % .8f % .8f   det % .6g"%
          (*M.ravel(),np.linalg.det(M)))
    assert np.linalg.det(M)<-1.e-5
    runs=[]
    for l in ([.000001,.25,1.] if n==160 else [1.]):
        r=w.solve(l,l)
        s=w.identity(a,r,L)
        mismatch=np.max(abs(r['out']-a['out']-s))
        work=r['energy']
        margin=r['margins']
        print("  lambda %.6g   two gains %.10f %.10f    gap %.6g  time margin %.6f"%
              (l,*r['out'],np.diff(r['out']).item(),margin[0]))
        print("  normalized clock loss %.9f   residual %.4g   adjoint error %.2g   iterations %d"%
              (-work[2]/r['out'][0]**2,sum(work),mismatch,r['it']))
        assert mismatch<1.e-9 and min(margin)>0
        assert max(r['shift'])<.02
        if n>=160:assert abs(sum(work))/work[1]<.0006
        if l==.000001:
            assert np.max(abs(s/l-M.sum(axis=1)))<1.e-7
            if m==.5:assert -work[2]/r['out'][0]**2>.00467
            if m==2/3:assert -work[2]/r['out'][0]**2<.00463
        if l==1.:runs.append(np.r_[M.ravel(),r['out']-1,work[1]])
    if n in (120,200) and m==7/12:
        fail=w.solve(6,6)
        print("  overload lambda=6: min temporal, radial, angular and Jacobian margins",
              *[format(x,'.6f') for x in fail['margins']])
        assert fail['margins'][0]<-.3 and fail['margins'][3]<0
    if n==120 and m==.5:
        try:w.solve(6,6)
        except ArithmeticError as e:
            print("  stopped trial lambda=6:",e,"during iteration, no physical conclusion")
    return runs[0]

if __name__=='__main__':
    tables=[]
    for n in (80,120,160,200):
        tables.append(np.array([check(n,m) for m in (.5,7/12,2/3)]))
    change=np.max(abs(tables[-1]-tables[-2]),axis=0)
    print("last refinement: maximum absolute changes",*[format(x,'.3g') for x in change])
    assert np.max(change)<2.e-5
