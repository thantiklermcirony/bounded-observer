# A three-detector check at real separations

**R211 · Finite support · Prediction inside the [hidden-speed model](Mixtures.md)**

Place a probe of $B$ in the middle and two probes of $F$ one unit away on either side. Measure the product of the three centered readings. Rotate the whole arrangement from axis one to axis three, including all detector shapes. Every two-point function of the listed fields is invariant. A lack of rotation symmetry can be seen in the product without any continuation to complex time.

## Point limit and finite support

For each outer detector relative to the middle one write the displacement $(t,u,v,w)$, with $u$ along the line of detectors before rotation. Under a quarter turn interchanging axes one and three up to sign, put

$$
D_1=u^2+v^2+w^2/c^2-t^2,\qquad
D_3=u^2/c^2+v^2+w^2-t^2.
$$

On the separated regions with $D_j>0$, the real value of $W_c$ is $(8\pi/c)D_j^{-2}$, obtained directly as the spacelike boundary value of the Laplace function. By the two cross contractions the triple kernel on orientation $j$ is

$$
T_j=2a^2(8\pi/c)^2(D_{j,L}D_{j,R})^{-2}.
$$

All three fields commute across the separated supports in both orientations. The point limit has $T_3/T_1=c^8$. Thus a factor two in the propagation front becomes a factor **256** in the product. The absolute signal is proportional to $a^2$. At zero mixing both signals vanish and the ratio is undefined.

Use smooth nonnegative unit-integral functions for each of the three smears. Each support lies within spatial radius $1/200$ of its center, and within time $1/200$ of zero. Use time units fixed by the ordinary cone and the separation. For either pair we have $0.99\le|u|\le1.01$, $v^2+w^2\le0.0001$, $|t|\le0.01$. Set $c=2$. Throughout the entire product of the three supports,

$$
0.98\le D_1\le1.0202,\qquad
0.244925\le D_3\le0.255125.
$$

Consequently for the smeared expectations $C_j$,

$$
217 < (0.98/0.255125)^4\le C_3/C_1
\le (1.0202/0.244925)^4 < 302.
$$

The pointwise inequalities survive integration against the same nonnegative product after changing variables by the rotation. The two pairs share the middle instrument. No independence of the displacement errors is required. [Detector.lean](Detector.lean) checks the lower bound including positive averaging. [detectors.py](detectors.py) checks it with fractions and also integrates an example with rectangular supports by quadrature. The rectangular example concerns separated kernels with smooth interior approximants.

## A decision with finite records

If the measured triple products have simultaneous absolute error bounds $\epsilon_j$ and the measured intervals are disjoint, equal means are rejected at the coverage level of the bounds. A positive common scale cancels. Orientation-dependent gains, offsets, delays and baseline subtraction must be controlled separately. Signed smears would invalidate the positive averaging bound.

Suppose runs are independent for each orientation, and each one-run product has variance at most $V_j$. For $N_j$ samples use $\epsilon_j=\sqrt{2 V_j/(\alpha N_j)}$ for the mean. Chebyshev and a union bound give simultaneous coverage at least $1-\alpha$. On that event separation is guaranteed when $C_3-C_1>2(\epsilon_1+\epsilon_3)$. With a common bound $V$ and common $N$, it suffices that $N>32V/[\alpha(216 C_1)^2]$, using any strictly positive prior lower bound in place of $C_1$. A small $a$ can make this cost very large. Smooth smearing makes the vacuum polynomial moments finite in the example. A trustworthy variance bound and control of detector systematics are additional requirements.

A positive triple by itself cannot identify a preferred direction. The comparison uses two orientations, a fixed calibrated response and the same pair geometry. There is no claim that these particular fields exist in a laboratory or that nature violates rotation symmetry.
