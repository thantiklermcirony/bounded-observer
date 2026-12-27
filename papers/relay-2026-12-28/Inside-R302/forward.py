"""R302. Exact existence certificate for 141 forward quiet probabilities.

Run with Python and NumPy. The centre was located by Newton steps in the
188 real phases with a minimum-norm right inverse. It is stored as tangent
half-angles times 10**16. Only a trial right inverse below uses a floating
solver. Every inequality in the existence certificate uses integers or
fractions. See Forward.md for error bounds and the map being certified.
"""

from fractions import Fraction as F
from math import isqrt, log, log10
import os

if __name__ == "__main__":
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np


M = 140
D = 252
Q = 10**30
H = 10**11  # finite difference parameter 1/H
B = (756*Q)**2  # common denominator of the trace estimates
C0 = 10**12  # denominator of the proposed right inverse
params = tuple(map(int, """
244063077309322 48631368875898112 -24424232050259936 52192971922048984
-5339167662065522 -2143594546772700 13312459608036064 -2216744265702148
252877758587745 -337968581029142528 11970278452629246 1901211828838638
-5834697886389646 14846628841823066 -7390485669892002 -439868681419911
-17383305342347288 -796983718023011 -20713437809321504 -9424593577540796
11697740919573114 -7243965874905316 -149727429530354 91684258609078928
44188126120315624 6984718307030909 3679486586290024 -7835217450969225
-21989522362017188 88365457092404464 597434810091059 -19439051296604540
4584753984176013 10599653646712016 2404873542101236 66729043566078264
-58253296388117312 967109661137258 381980630782998 -264594950938369888
1730965785190467 17787820887336622 2790627660091398 -10389817135112822
22758566793308104 -153448793837281 1649063806656832 9223971610818542
-20592457201727040 18611635034000208 5092692381423212 8871666872254702
-23347771661916864 15384329728483146 -13865447019960426 -16410487139228460
30499938553982396 27104479238174320 47451683649285096 -837579707534009
-8441252393763461 -103285567295411888 5110946623962910 9909510073642358
28957360914635936 -11130581656097090 -16855192392026974 2300667900014580
14261900417203890 68493759874451664 -25349452141038636 1222525497588216
30025334677826972 -471691537989712 2969026274812086 -115711759183542992
4685548968067699 167528144773106816 27899554395601564 26978923431731836
4087519915846826 -13772809003012306 12272020921350480 -14419221263744268
17020433571055302 -46440856113909312 16572664511916996 -15771094532789928
-3048797251582877 -6465696459381524 3806537967377990 -18779902445098640
-4322117395159614 278803496363304256 -13366545814026714 -1255570460561358
-37425551801582480 4570083195637891 -6001124909015948 12379500516193628
6188559836595268 -1839176497058427 23435494641068800 5487084396020423
28497522331657788 -3156776508050812 2628787716470736 -13241346156480356
-118902133555922336 -8117257049844009 -7234943650329808 -194540635298040160
-11815257404314720 8334813693397795 7435377586116320 -26138763268153928
-4184407663503657 -3117041974364561 5550549442111133 -1221027309361747
3405081745845852 23036948008418556 8751772861810760 -4404083913374719
-1873607694554854 -3617842646317752 -61647896968512272 -14344256356795148
-8270917493782405 -6822317356916416 -4953716368416253 2546570703976279
37111470341244456 10166351493013026 20279646345845948 17393399390941592
3575527261831554 28415924341089928 6806876097048500 -1040526299776024
-64497280819428976 1340929754875060 -14445083741076170 -31363614689795952
-786554944412937 11893012508907474 -9756116131680574 12956702598666318
598716841197235 -18531297673619128 232013454683587008 -3303073446014144
-4450944541838902 26155697087542828 -32446253442861628 6274315854457821
-12911244404827928 -2610621829792601 -9121105000278110 19107843203145668
-3753786381717908 -614320712192905344 2052213483257554 6805762997381275
1498779575486731 -7504947939282111 -3419687935658216 61297535241911272
-12852784067891632 106385586090172784 12326745693398778 -4685649082009214
5978323953562388 -3911024748539386 -2735597571219232 10067579118607
195645306047756864 -1561587101461262 873249005232792320 -8917834297775065
10833318607166642 -2056097829701197 -16080964612451282 34587243925268204
-78505188187116096 -5322987454626938 53151888645890480 -7632721438037774
""".split()))


def phase(t, moved):
    """Floor Q times each component of a rational unit complex phase."""
    den = 10**16
    x, y, w = den**2-t**2, 2*t*den, den**2+t**2
    if moved:
        # Multiply by exp(i * 2 arctan(1/(2H))).
        u, v = 4*H**2-1, 4*H
        x, y, w = x*u-y*v, x*v+y*u, w*(4*H**2+1)
    assert x*x+y*y == w*w
    return (Q*x)//w, (Q*y)//w


def quadratic(A, d):
    """Real part alone. Add the imaginary part's copy for the full trace.
    The input is scaled by Q and the result by B.
    """
    row = A.sum(axis=2)
    col = A.sum(axis=1)
    t = 756//d
    h = 192  # 756 * 16/63
    return ((t*row.sum(axis=1))**2
            - t*h*(row**2+col**2).sum(axis=1)
            + h*h*(A**2).sum(axis=(1, 2)))


def blocks(d, tangents):
    """All centres and their one-coordinate perturbations in parallel."""
    g = len(tangents)//(d-1)
    rotations = []
    for i in range(g):
        row = tangents[(d-1)*i:(d-1)*(i+1)]
        for j in range(d):
            rotations.append([(Q, 0)]+[phase(t, j == k+1) for k, t in enumerate(row)])
    phases = np.array(rotations, dtype=object)
    u = phases[:, :, 0, None]
    v = phases[:, :, 1, None]
    I = np.eye(d, dtype=int).astype(object)
    R, S = u*I, v*I  # M_1 = U
    a = isqrt(Q**2*64//63)
    b = isqrt(Q**2*2945//2961)
    out = np.empty((M+1, g, d), dtype=object)
    for j in range(M+1):
        out[j] = (quadratic(R, d)+quadratic(S, d)).reshape(g, d)
        if j < M:
            # Scale each column by the common low singular value,
            # add the projection on the all-ones axis, rotate each row.
            A = (d*b)*R + (a-b)*R.sum(axis=1, keepdims=True)
            C = (d*b)*S + (a-b)*S.sum(axis=1, keepdims=True)
            R, S = ((u*A-v*C)//(d*Q**2), (v*A+u*C)//(d*Q**2))
    base = out[:, :, 0]
    J = H*(out[:M, :, 1:]-base[:M, :, None])
    return base.sum(axis=1), J.reshape(M, -1)


def infinity(A):
    return max(np.abs(A).sum(axis=1))


def direct():
    """Floating cross-check with ordinary powers, independent of the trace code."""
    s = np.zeros(M+3)
    for d, raw in [(3, params[:8]), (4, params[8:])]:
        x = np.array(raw, dtype=float).reshape(-1, d-1)/10**16
        z = (1+1j*x)/(1-1j*x)
        u = np.column_stack((np.ones(len(x)), z))
        a, b = np.sqrt(64/63), np.sqrt(2945/2961)
        T = u[:, :, None]*(b*np.eye(d)+(a-b)/d)
        Y = np.broadcast_to(np.eye(d), T.shape)
        for j in range(len(s)):
            s[j] += np.sum(abs(Y)**2)/D
            Y = Y@T
    assert max(abs(s[:-1]-1)) < 1.e-11
    assert 1.048 < (1-s[-1])*D*47**2 < 1.051
    print("Independent centre check by direct matrix powers passed")


def certificate():
    assert len(params) == 188 and 4*3+60*4 == D
    g3, j3 = blocks(3, params[:8])
    g4, j4 = blocks(4, params[8:])
    residual = max(abs(g3[:M]+g4[:M]))
    nxt = F(g3[M]+g4[M], B)
    assert F(-1050, 1000) < nxt < F(-1049, 1000)
    J = np.hstack([j3, j4])
    # A floating calculation only proposes rational entries. Any suitable
    # integer matrix works, and all following tests are exact.
    trial = np.linalg.pinv(J.astype(float)/float(B))
    C = np.array([[int(round(x*C0)) for x in row] for row in trial], dtype=object)
    defect = infinity(J@C-B*C0*np.eye(M, dtype=int).astype(object))
    assert all(type(x) is int for x in [residual, defect, infinity(C)])
    assert residual*10**13 < B
    assert infinity(C) < C0
    assert defect*1000 < B*C0

    # Transport the integer checks to the true continuous equations.
    assert F(64, 63)**(M+1) < 10
    assert F(64, 63) < F(101, 100)**2
    assert F(101, 100)**(M+1) < 5
    assert 9*20000*10**23 < Q
    assert 4*(M+1)**2*10 < 800000
    entry_error = F(1, 10**23)
    jac_error = 2*H*entry_error + F(800000, 2*H) + F(3000, 12*H**2)
    rad = F(1, 10**10)
    contraction = F(1, 1000) + 188*(jac_error + 3*800000*rad)
    assert contraction < F(1, 20)
    assert F(residual, B) + 64*entry_error < F(1, 10**13)
    assert F(1, 10**13) + contraction*rad < rad
    assert 188*3000*rad + 64*entry_error < F(1, 1000)
    print("Certified 140 scalar equations in 188 phases")
    print("True centre residual < 1e-13, right inverse norm < 1, defect < 0.001")
    print("True derivative of correction map has norm < 0.05 on radius 1e-10")


def limits():
    a, b, c = F(64,253), F(2945,11891), F(63,253)
    assert a/c == F(64,63) and b/c == F(2945,2961)
    assert (64*a+188*b)/D == c and (a-b)/c == F(1,47)
    assert max(a-c,c-b)/(1-c) == F(1,190)
    h = M+1
    tail = c**h
    tv = tail/190
    print(f"Quiet through {h} ticks, common surviving probability {float(tail):.9e}")
    print(f"First-light time TV at most {float(tv):.9e} per independent launch")
    print(f"At least {float(F(9,10)/tv):.9e} launches for both errors <= 5 percent")
    h2 = tv/63/(1-a*a/c)
    assert 0 < h2 < F(828, 10**92)
    print(f"Stronger chi-square lower bound on launches {log(4.24)/float(h2):.9e}")
    f = F(16, 63)
    lam = a*a/c
    for eta in (F(0), F(1, 10**6), F(1, 100)):
        # A fixed operator-norm perturbation of the centre unitary.
        V = lam**h / (63*190*(1-lam))
        for t in range(1, h):
            g = c*(c/b)**t * (F(t, 10**13*47**2*D) +
                              eta*t*(t+1)*(a/c)**(t-1)*f*(1-f)/47**2)
            V += lam**t*g*g/(c*(1-c))
        if eta == 0:
            assert V < F(864, 10**41)
        elif eta == F(1, 100):
            assert V < F(2588, 10**15)
        print(f"Centre radius {float(eta):.0e}   chi-square cap {float(V):.8e}   "
              f"launches >= {log(4.24)/float(V):.8e}")
    print("The constructed first miss is at 142")
    for x in (1048, 1051):
        rel = F(x, 1000*47**2*D)
        print(f"Miss endpoint   relative={float(rel):.9e}  absolute={float(rel*tail*c):.9e}")
    print(f"Universal exact miss by tick {D*(D-1)+2}")
    bias = (64/a+188/b)/D-1/c
    assert bias > 0
    lg = log10(float(bias/(1+1/c))) - D*D*log10(float(1+1/b))
    print(f"Conservative recurrence floor through tick {D*D}, log10 {lg:.3f}")


if __name__ == "__main__":
    certificate()
    direct()
    limits()
