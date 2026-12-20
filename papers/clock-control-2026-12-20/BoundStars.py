"""PSR timing response, conditional mass sensitivity and an independent binary scale.

Run python -B BoundStars.py [path_to_primary_residuals.csv].
No network access or dependencies by default. Optional file audit requires NumPy.
Archibald et al. (2018), https://doi.org/10.5281/zenodo.1241122
Data-derived moments below and associated numerical results are adaptations
under CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/
They summarize weighted derivative projections, not a new timing solution.
"""
from fractions import Fraction as F
from math import pi, sqrt, hypot
from pathlib import Path
import sys

# Archibald et al., arXiv:1807.02059, Table E.2, days, light seconds, Hz.
PI, PO = 1.6293932, 327.25685
TI, TO = 55920.40771662, 56233.93512
SPIN = 365.953363080
AB, QI = 74.672629, .137405
SHA = "ea82e7e0a2ea3c7b6a8acfb2b01b87b41c8abd61f6ee1a56956f61aa4bb1887c"

def archive(path):
    import hashlib
    import numpy as np
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SHA
    with path.open() as inp:
        names = [x.strip() for x in inp.readline().split(',')]
    a = np.loadtxt(path, delimiter=',')
    assert a.shape == (27110, 43) and np.isfinite(a).all()
    assert names[:3] == ['# MJD (approx)', 'residual', 'uncertainty (phase)']
    idx = names.index('delta')
    assert (a[:,2] > 0).all()
    t = a[:,0]
    records = {}
    for cut,mask in enumerate((t > 0,t < np.median(t),t >= np.median(t))):
        b = a[mask]
        w = 1/b[:,2]
        X = np.delete(b[:,3:],idx-3,axis=1)*w[:,None]
        X = X[:,np.any(X,axis=0)]
        U,s,_ = np.linalg.svd(X/np.linalg.norm(X,axis=0),full_matrices=False)
        keep = s > s[0]*1e-10
        U = U[:,keep]
        assert U.shape == [(27110,39),(13555,35),(13555,37)][cut]
        def project(V):
            return V-U@(U.T@V)
        y = project(b[:,idx]*w)*1000/SPIN
        y2 = y@y
        if not cut:
            # The residual shift is relative to a model already fitting delta.
            residual = b[:,1]*w*1e9/SPIN
            assert abs(y@residual/y2+.061544523)<2e-6
            assert abs(1e9/SPIN/sqrt(y2)-.191002275)<2e-6
        for j in range(-3,4) if cut==0 else (-1,):
            angle = 2*pi*(2*(b[:,0]-TI)/PI+j*(b[:,0]-TO)/PO)
            P = project(np.column_stack((np.cos(angle),np.sin(angle)))*w[:,None])
            if not cut and j==-1:
                # Diagnostic when only the delta column is projected.
                direct = np.linalg.lstsq(
                    np.column_stack((np.cos(angle),np.sin(angle)))*w[:,None],y,rcond=None)[0]
                assert 24.5188 < np.linalg.norm(direct) < 24.5191
            G = (P.T@P)/y2
            z = (P.T@y)/y2
            records[cut,j] = tuple(float(x) for x in (G[0,0], G[0,1], G[1,1], z[0], z[1]))
    return records

# Rows from the cited data, compressed by archive() above. Columns are the
# normalized Gram entries 11,12,22 followed by two normalized cross terms.
MOMENTS = {
    (0, -3): (0.0009539948409, 6.59257502949e-05, 0.000800575623815, 0.00443669005962, 0.00128196933295),
    (0, -2): (0.000800581330447, 7.27146591676e-05, 0.000887030886567, -0.00418367697013, 0.00950518975422),
    (0, -1): (0.000788784225804, 0.000120003493105, 0.000752039194248, 0.000100191220212, -0.0249245183526),
    (0, 0): (6.43333356166e-07, -2.07315993108e-06, 8.54218526757e-06, 0.000129642277776, -0.000369287821757),
    (0, 1): (0.000730526309724, 6.6827505006e-05, 0.000810557731993, 0.00182082874289, 0.00685732133428),
    (0, 2): (0.000807785094561, 0.000127032083167, 0.000964412261333, -0.00305130230359, -0.00307241267336),
    (0, 3): (0.000863018278579, -1.90694621196e-05, 0.000928079185043, 0.000462293771293, -0.001713186121),
    (1, -1): (0.00093208684426, 0.000237523907032, 0.000765901611349, -0.00456193096125, -0.0265324619501),
    (2, -1): (0.000519679151774, 7.40459667724e-05, 0.00058221644095, 0.00246953135315, -0.0186779930315),
}

def score(t,b1,b2):
    a,b,c,h,k=t
    return 2*(b1*h+b2*k)-a*b1*b1-2*b*b1*b2-c*b2*b2

def solve(t):
    a,b,c,h,k=t
    det=a*c-b*b
    assert det>0 and a>0
    x,y=(c*h-b*k)/det,(a*k-b*h)/det
    assert abs(score(t,x,y)-h*x-k*y)<1e-12
    return x,y

def timing():
    # Rotating axes, n_inner=1, one unit of anomalous acceleration.
    for r in [F(str(PI))/F(str(PO))]+[F(j,37) for j in range(1,37)]:
        w=1-r
        A=(1+2/w)/(1-w*w)
        B=(1-2*w*A)/(w*w)
        assert -(w*w+3)*A-2*w*B==1 and -w*w*B-2*w*A==-1
        assert A+B==-3/(w*w*(1-w*w))
    r=PI/PO
    g=1500*r*r*AB*QI/((1-r)**2*(1-(1-r)**2)*(1+QI))
    print('J0337 circular frequency %.9f/day, gain %.6f ns per ppm.'%(2/PI-1/PO,g))
    print('CC BY-SA 4.0, derivative moments adapted from Archibald et al., doi:10.5281/zenodo.1241122')
    print('sample j   amplitude(ns/ppm)  fraction of squared signature')
    for key,t in MOMENTS.items():
        c=solve(t)
        print('%6s %2d   %10.5f         %8.5f'%(('full','early','late')[key[0]],key[1],hypot(*c),score(t,*c)))
    q=MOMENTS[0,-1]
    assert abs(hypot(*solve(q))/g-1)<.01
    assert all(score(q,*solve(q))>score(t,*solve(t)) for (h,j),t in MOMENTS.items() if h==0 and j!=-1)
    print('Full minus-sideband cosine and sine %.6f, %.6f.'%solve(q))
    for train in (1,2):
        print('Transfer %d to %d: %.6f'%(train,3-train,score(MOMENTS[3-train,-1],*solve(MOMENTS[train,-1]))))
    print('No amplitude fit, sine convention with coefficient -gain: %.6f'%score(q,0,-g))
    # Voisin et al., arXiv:2411.10066, equations 7-8. Distinct timing models.
    for name,lim in [('PL3',2.29e-6),('Planet',1.46e-6)]:
        print('%s |Delta| < %.3g, at assumed binding difference 0.10, |eta| < %.3g'%(name,lim,lim/.1))


def binding():
    # Surface energy B0+C/R^2-kD/R. Track the same equilibrium while k varies.
    cases=0
    for B0 in (F(21,4),F(9),F(100)):
        for C in (F(1),F(3),F(5)):
            for D in (F(1),F(2)):
                for k in (F(1,10),F(1,2),F(1)):
                    R=2*C/(k*D)
                    M=B0+C/R**2-k*D/R
                    assert -2*C/R**3+k*D/R**2==0
                    assert 6*C/R**4-2*k*D/R**3>0 and M>0
                    omega=-k*D/(R*M)
                    assert k*(-k*D**2/(2*C))/M==omega
                    if (B0,C,D,k)==(F(21,4),1,1,1):
                        assert omega==-F(1,10) and (M-B0)/M==-F(1,20)
                    cases+=1
    print(cases,'stationary spheres. Example gravity fraction -1/10, net mass defect -1/20.')

def scalar():
    # Pair interactions and projection onto the source direction.
    for u in (F(0),F(1,100),F(-1,3)):
        for p in (F(-1,100),F(1,20),u):
            delta=(1+p*u)/(1+u*u)-1
            assert delta==(p-u)*u/(1+u*u)
            if u==0:
                assert delta==0
    # Freire et al., arXiv:1205.1450, Table 1, eqs. (6), (7), (21).
    # Circular approximation with G_star=G_N for the weak-charge-zero example.
    p=0.35479073987*86400
    c=4*pi*pi/p*4.925490947e-6*.181*8.1/9.1
    budget=-(2.0-2*3.6)*1e-15
    print('J1738 circular coefficient %.9g, illustrative |charge gap| <= %.7f.'%(c,sqrt(budget/c)))
    print('With weak charge zero and pulsar charge 0.01, Delta=0, dipole %.2f fs/s.'%(-c*1e11))
    print('A transfer between stars needs a separate charge model. No new timing solution.')

if __name__=='__main__':
    if not __debug__ or len(sys.argv)>2:
        raise SystemExit('Use python -B BoundStars.py [csv] with assertions on.')
    if len(sys.argv)==2:
        m=archive(Path(sys.argv[1]))
        assert m.keys()==MOMENTS.keys()
        for k,v in m.items():
            assert all(abs(x-y)<1e-10 for x,y in zip(v,MOMENTS[k])), k
        print('All 27110 rows, nine projected comparisons and residual diagnostics checked.')
    binding()
    timing()
    scalar()
