# Which moving frames can carry their own calibration?

**R78 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [R77 meter bounds](../../../measure-2026-12-24/R77/Covariance/README.md) · [Lean](Frame.lean) · [Compiler](Lean-log.txt) · [Calculations](check.py) · [Results](results.txt)

A clock changes its calibration, turns, then returns to the same reading. Must it still know how to measure in every direction? We ask for agreement of the **rule** after the trip. The clock's axes can rotate.

**Conditional result.** In the class below, with at least two independent directions, requiring an invertible and independently bounded response in both directions and requiring the rule to survive actual closed trips leaves **three directions and unit phase gain up to orientation**. We start without a spatial inner product. A seven-direction rival survives every single-axis test and fails the closed-trip test. A separate finite protocol can estimate the gain from scalar readings.

The result concerns the dimension of a chosen space of frame controls. Identifying it with spatial dimension, or identifying these controls with physical changes of inertial frame, needs independent evidence. In particular, ordinary rotation-free infinitesimal boosts fail the two-way meter premise. This distinction matters for using the result in physics.

## 1. A bounded section and straight runs

Work on a finite real vector space $\mathbb R e\oplus V$, where $e=(1,0)$ is a rest standard and $d=\dim V\ge2$. The allowed positive readings form a closed cone

```math
C=\{(t,tv):t\ge0,\ v\in B\},
```

with $B$ compact convex and zero in its interior. The cone order is $p\le q$ when $q-p\in C$. No roundness or reflection symmetry of $B$ is assumed.

**Motion assumptions.** A direction $a\in V$ assigns an infinitesimal linear transformation $L_a$ depending linearly on $a$. Its exponential preserves $C$ in both directions at every real parameter. Normalize $L_a e=(0,a)$ and require $L_a(0,a)=q(a)e$. This last requirement fixes the longitudinal action. In particular the change of scale along a straight run has no infinitesimal longitudinal drag. It is stronger than mere continuity of motion.

For $a\ne0$, $q(a)$ is positive. A negative value takes $e$ out of the cone by a half cycle on its two-dimensional plane. Zero would keep $(1,sa)$ in $C$ for all $s$. For $k=\sqrt{q(a)}>0$ the orbit is
$$
\exp(sL_a)e=(\cosh(ks),\ a\sinh(ks)/k).
$$
Divide by the first coordinate and take both limits. Both $\pm a/k$ belong to $B$. A larger multiple $u a$ with $|u|k>1$ is impossible because $\cosh(ks)+uk\sinh(ks)$ becomes negative in one direction. Thus $B$ is exactly the unit ball of $q$. Bilinearity of $(a,v)\mapsto L_a(0,v)$ makes $q$ quadratic. Its polarization gives a positive inner product $\langle\ ,\ \rangle$. In these coordinates the preserved boundary is $`t^2=\|v\|^2`$. The same-axis bounded coordinate $\tanh(ks)$ composes by $(u+v)/(1+uv)$.

Write $L_a(t,v)=(b_a(v),ta+J_av)$. Differentiate the boundary equation at $(1,\pm v)$ for each unit $v$. Adding and subtracting gives $b_a(v)=\langle a,v\rangle$ and $\langle v,J_av\rangle=0$. Consequently
$$
\boxed{L_a(t,v)=(\langle a,v\rangle,\ ta+J_av),\qquad J_a^T=-J_a,\quad J_aa=0.}
$$
Linearity gives $J_ab=-J_ba$. The derived inner product belongs to this control space. A positive quadratic form has entered through a precise straight-motion assumption.

## 2. The extra requirement on a meter

For every unit $a$, require $L_a$ to be invertible as a linear map. Require **each** of $D=L_a,L_a^{-1}$ to satisfy
$$
0\le p\le e\quad\Longrightarrow\quad -e\le Dp\le e .
$$
These are the [R77 two-way tests](../../../measure-2026-12-24/R77/Covariance/README.md) transferred to the cone. An invertible motion $\exp(sL_a)$ need not have an invertible derivative $L_a$. Requiring the derivative to be a reversible meter is an extra hypothesis.

On the longitudinal plane $L_a$ interchanges the two coordinates. On $a^\perp$ it acts by $J_a$. For $p=(x,ua+w)$ with $w\perp a$ the test is

```math
u^2+\|w\|^2\le\min(x^2,(1-x)^2),\quad 0\le x\le1
\quad\Longrightarrow\quad
|u|+\sqrt{x^2+\|J_aw\|^2}\le1.
```

This holds precisely when the transverse map is a contraction. Sufficiency follows by squaring and using $(x-|u|)(1-x-|u|)\ge0$. For necessity, if some unit vector has gain $g>1$, set $x=1/2$, $u=1/2-h$, $`\|w\|^2=h(1-h)`$ in that direction, with $h=(g^2-1)/(2(g^2+1))$. This input violates the bound. Apply the same argument to the inverse. The two contractions force equality of transverse norms. Thus

```math
a\times v:=J_av,\quad
J_a^2v=a\langle a,v\rangle-\|a\|^2v .
```

This is a metric vector cross product. The seven-direction example below shows why the single-axis conditions are insufficient.

## 3. The closed trip that tests the rule

Let $G$ be a product of allowed motions which fixes $e$. It acts as a rotation $R$ on $V$, since each generator preserves $`t^2-\|v\|^2`$. Add one requirement,
$$
R J_a R^{-1}=J_{Ra}\qquad\text{for each such return and all }a.
$$
This asks that recalibrating the apparatus along a closed motion carry the direction rule along with it. The alternative is extra structure that can keep its own orientation while the apparatus turns. This hypothesis concerns only rotations actually obtained, with no assumption that every spatial rotation can be performed.

Choose orthonormal $a,b$ and put $c=J_ab$. The square rule makes $a,b,c$ orthonormal and gives the cyclic products $J_bc=a$, $J_ca=b$. Consider the four legs
$$
g_s=e^{sL_a}e^{sL_b}e^{-sL_a}e^{-sL_b}=I+s^2[L_a,L_b]+O(s^3).
$$
The rest displacement to order $s^2$ is $2c$. Close the path exactly by appending a final step on the right mapping $e$ to $g_s^{-1}e$. This exists by the straight-run formula, with generator $-2s^2L_c+O(s^3)$. Thus the spatial part of the closed path is $I+s^2D+O(s^3)$ with
$$
D=ab^T-ba^T+[J_a,J_b]-2J_c,\qquad Da=-2b,\quad Db=2a,\quad Dc=0 .
$$
The return requirement implies $[D,J_a]=J_{Da}$ by taking the coefficient of $s^2$.

Suppose there is a nonzero $x$ perpendicular to $a,b,c$. This complement is invariant under all three skew maps because their common three-plane is invariant. Polarize the square rule applied to $J_{a+x}^2 b$. The cross term gives $J_aJ_x b+J_xJ_ab=0$, hence $J_aJ_bx=-J_cx$. The other ordered pairs follow by cyclic exchange and reversal. Therefore on the complement,
$$
D=-4J_c,\qquad [D,J_a]=8J_b,\qquad J_{Da}=-2J_b.
$$
Agreement would require $10J_bx=0$. This is impossible because $`\|J_bx\|=\|x\|`$. Thus $d=3$. Conversely in three dimensions the cyclic products give one of the two ordinary oriented cross products. Proper rotations preserve it, and each closed motion is proper by continuity and determinant one. Both signs pass all requirements. One spatial direction would have no transverse calibration problem and was excluded.

### A sharp rival and a shorter proof under a stronger symmetry

Take seven basis vectors indexed modulo seven. Specify $e_j\times e_{j+1}=e_{j+3}$, its cyclic permutations and their negatives upon reversal. This is an octonionic cross product. See [Baez on the Fano plane](https://math.ucr.edu/home/baez/octonions/node4.html). The [exact check](check.py) verifies the polarized square identities for all 49 pairs, which proves them for all inputs by bilinearity. This rival meets the cone, straight-run, recovery and range requirements. All 168 tested orthogonal coordinate quadruples give a defect of length exactly 10 under closed transport.

If all proper rotations are frame symmetries from the start, there is a shorter restriction. A nonzero skew entry $`(J_{e_n})_{ij}`$ with $i\ne j$ must satisfy $\epsilon_n=\epsilon_i\epsilon_j$ for every sign list flipping exactly two axes. Flipping $i,j$ proves $n$ is distinct from both. Flipping $i$ and a fourth axis is then impossible. This argument only needs odd reversal in $a$ and a nonzero angular entry. [Lean](Frame.lean) proves the finite cardinality conclusion directly. A reflection of one of the three axes would also forbid that entry if the orientation label were held fixed.

## 4. Relation to moving observers and the earlier signed response

In three dimensions relax the meter bounds and permit a gain $\lambda$. With right-handed coordinates set $L_a=K_a+\lambda J_a$, where $K_a$ interchanges rest and the axis component and $J_a$ now denotes the ordinary rotation generator with zero time component. The [earlier signed operation](../../../measure-2026-12-24/R75/Orientation/README.md) follows algebraically. Write $H=tI+v\cdot\sigma$ in Pauli coordinates and $A=a\cdot\sigma$. Then
$$
T_A(H)=\frac{AH+HA}{2}-\frac{i\lambda}{2}[A,H]
\quad\longleftrightarrow\quad
L_a(t,v)=(a\cdot v,\ ta+\lambda a\times v).
$$
The finite map is $H\mapsto F_a(s)H F_a(s)^\dagger$ with $F_a(s)=\exp[(1-i\lambda)s A/2]$. This is a representation of the positive cone. It gives no derivation of a physical quantum state space, amplitudes or probabilities.

For $c=a\times b$,
$$
[L_a,L_b]=2\lambda L_c-(1+\lambda^2)J_c .
$$
An uncompensated commutator with no order-$`s^2`$ drift from rest would force $\lambda=0$, in conflict with invertible transverse calibration. The compensated loop instead rotates by $-(1+\lambda^2)s^2$ to leading order for orthonormal $a,b$. No real gain makes every closed frame rotation vanish. At unit gain this angular coefficient doubles relative to the untwisted case.

Ordinary pure boosts have $\lambda=0$. The resulting rotation on returning to rest is the [Thomas–Wigner effect](https://arxiv.org/abs/gr-qc/0501070). The $1+\lambda^2$ dependence has a geometric precedent in the hyperboloid connections of [Charles and Livine, equations 26–28](https://arxiv.org/pdf/1607.08359#page=11). The model here attaches the extra axial rotation to each controlled change. Equating $\lambda$ with a gravitational coupling, or insisting that a physical nonrotating gyroscope must undergo the unit-gain law, would need separate justification.

## 5. Eleven scalar settings that estimate the gain

Take the finite motion $B_n(s)=\exp(sL_n)$ for unit $n$. It acts on time and longitudinal displacement by a hyperbolic boost of rapidity $s$ and rotates the transverse components about $n$ by $\lambda s$. Use **body-fixed** commands. The product after commands $A,B,C$ is $ABC$, so the last matrix acts first on the rest column. Read the scalar $`E(G)=(Ge)_t`$. For a single step this is $\cosh s$. For two it is
$$
E(B_n(a)B_m(b))=\cosh a\cosh b+(n\cdot m)\sinh a\sinh b .
$$
Every such reading is blind to the gain. Collinear scalar readings at $0,b,2b$ with a common positive affine instrument $r(E)$ give the absolute scale $b>0$,
$$
\frac{r(\cosh 2b)-r(1)}{r(\cosh b)-r(1)}=2(1+\cosh b).
$$
This assumes repeatable equal steps. The ratio determines $b$ without a calibrated zero or slope.

### Exact return

Use $a=b=\log2$, $s=\pm1$, $r=\mathrm{arcosh}(25/16)$, and right-handed axes $x,y,z$. Define
$$
n_s(\phi)=\frac{(4\cos\phi,5s,4\sin\phi)}{\sqrt{41}},\qquad
G=B_x(a)B_y(sb)B_{n_s(\phi)}(-r).
$$
The rightmost column acting on rest is $(25/16,-3\cos\phi/4,-15s/16,-3\sin\phi/4)$. The middle transformation mixes time and $y$ and rotates the $x,z$ components. Taking the first component after the final multiplication gives
$$
\boxed{E(G)=1+\tfrac9{16}[1-\cos(\phi-s\lambda b)] .}
$$
The cone norm is one, so $E=1$ means exact return to rest. Every gain permits return. The azimuth of the required correction carries the information.

| Gain | $E(0)$ | $E(\pi)$ | $E(\pi/2)$ | $E(-\pi/2)$ |
|---:|---:|---:|---:|---:|
| −1 | 1.129803 | 1.995197 | 1.921916 | 1.203084 |
| 0 | 1 | 2.125000 | 1.562500 | 1.562500 |
| +1 | 1.129803 | 1.995197 | 1.203084 | 1.921916 |

These are positive-arm ($s=+1$) model readings in scalar units. Interchanging the two last columns gives the other arm.

### Unknown skew, strength and zero

The azimuth estimate survives considerable misspecification. Let the first direction have transverse projection $p(\cos\psi,\sin\psi)$ in the $x,z$ plane, and the return command a projection $q_s(\cos(\phi+\zeta),\sin(\phi+\zeta))$. Allow unknown positive first and return lengths and arbitrary longitudinal components held fixed within each quartet. The azimuth shift $\zeta$ and $\psi$ must be common across arms. Direct multiplication gives an affine reading
$$
r_s(\phi)=D_s-A_s\cos(\phi-\delta_s),\qquad
\delta_s=\psi-\zeta+s\lambda b.
$$
Here $A_s$ is the positive slope times $p q_s$ times the two positive hyperbolic sines of the outer lengths. Both transverse projections must be nonzero. Neither the intercept nor the amplitude needs to agree between arms.

Use four readings per arm and form
$$
W_s=r_s(\pi)-r_s(0)+i[r_s(-\pi/2)-r_s(\pi/2)]=2A_s e^{i\delta_s}.
$$
For $|2b\lambda|<\pi$,
$$
\boxed{\lambda=\mathrm{Arg}(W_+\overline{W_-})/(2b).}
$$
The nominal $b$ and $|\lambda|\le1$ even give $|2b\lambda|<\pi/2$, the interval used in the Lean uniqueness proof. The three collinear controls and eight azimuth settings count distinct queries, without a claim about minimum sample size. The assumed direction order fixes handedness. Unknown reversal flips the inferred sign.

**Error example.** For the nominal unscaled readings suppose each of the eleven scalars has absolute error at most $10^{-4}$. The collinear ratio lies in $(9/8\pm0.0002)/(1/4\pm0.0002)$ using interval division. Each $W_s$ has nominal length $9/8$ and complex error at most $`2\sqrt2\,10^{-4}`$. The largest direction error in a disk excluding zero is the arcsine of radius divided by center distance. Adding the two errors and propagating the inferred $b$ gives phase error below $0.000503$ and gain error below **0.0047** for $|\lambda|\le1$. The [interval calculation](results.txt) uses 200-bit Arb arithmetic. Smaller amplitudes or unstable controls require a new bound.

### Did the frame really return?

At exact rest closure $G$ is a spatial rotation $R$. The scalar comparator

```math
E(B_i(u)G B_j(v))=\cosh u\cosh v+\sinh u\sinh v\,R_{ij}
```

can read that rotation. It uses the same sequence of commands between two more steps, with a consistent reference and nonzero $u,v$. For the positive-arm closed triangles above the calculated entries are

| Gain | $R_{yx}$ | $R_{zx}$ |
|---:|---:|---:|
| −1 | −0.39671434 | +0.10295051 |
| 0 | −0.21951220 | 0 |
| +1 | −0.39671434 | −0.10295051 |

Each displayed value is within $10^{-8}$ in the interval evaluation. The comparisons refer to returning to the same state on the velocity hyperboloid. Spatial position and elapsed time of a physical traveller are different observables.

## 6. What can still be hidden

A command drift $\zeta_s=\zeta+s h b$ makes the scalar protocol return $\lambda-h$ exactly. A check of the carried orientation can expose some return-command errors. An unknown extra axial rotation of $-hu$ on **every** step of rapidity $u$ is a more serious rival. It commutes with that step's boost and changes the entire finite map to the one with gain $\lambda-h$. No experiment restricted to those same composite steps distinguishes the two explanations. This is the remaining physical calibration problem.

[Lean](Frame.lean) checks 28 statements including the finite cardinality implication, the transverse commutator contradiction given the product identities, the two-way bounds and witnesses, the four-coordinate bracket, response inversion, the nominal return, the collinear ratio and gain uniqueness on the stated interval. The construction of the cone, cross-product polarization, limiting closed motion and physical interpretation are written arguments. The [script](check.py) checks the seven-dimensional rival exactly, compares direct complex and real matrix exponentials, tests 192 skew-frame inversions and drift rivals, and encloses the reported rotation entries independently. These are deductions and simulated calibrations. No physical experiment has selected the assumptions.
