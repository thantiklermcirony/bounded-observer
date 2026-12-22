[All studies](../../ORDER.md) · [Original source](../../collection/Structure/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What happens to the clock as density becomes uneven?

[Chapter guide](README.md) · [Original clock](../Return-Field/Clock.md) · [Dynamics](../Return-Field/Dynamics.md) · [Parameters](../Return-Field/Repair.md) · [Calculation](../../collection/Structure/clock.py) · [Output](../../collection/Structure/clock.txt)

**An expanding solution can keep time while a density difference grows.** In one example the phase carries 15.29% more energy at one pole than at the equator. That ratio is increasing, and the clock works everywhere on the initial slice and for a short time around it. In a different solution even a 0.059% upper bound on the variation from the reference energy is insufficient. A small change over a short enough distance lets a future-directed signal encounter clock readings in the wrong order.

This limitation extends to a whole class of clocks. **No smooth scalar built from the metric, the return and its first derivatives, invariant under the retained frame changes, gives a timelike clock for every smooth expanding initial state in this model.** The obstruction uses exact constraint solutions. It applies when arbitrarily short spatial scales are allowed. Restricting derivatives changes the answer, as shown in §4.

## 1. A pointwise test

Use the classical four-field law of [Repair §§1–2](../Return-Field/Repair.md) with $U=e^{i\alpha}S$, $S$ valued in the unit three-sphere, $|\alpha|<\pi/2$, $c_m=\kappa/(2K)=2$ and signature $(-+++)$. Assume $dS$ has rank three and its kernel has a future unit timelike tangent $n$. This defines the rod observers. Write $D$ for the derivative projected orthogonally to $n$, a dot for differentiation of a scalar along $n$, $\theta=\nabla_\mu n^\mu$ for expansion and $a_n=\nabla_n n$ for acceleration.

$$
 v=\dot\alpha,\qquad e=\tfrac12(v^2+m^2\sin^2\alpha),\qquad
 h_e=\sqrt{A+2e/3},\qquad b=e+\tfrac32 h_e\alpha v .
$$

Here $h_e$ is the clock's calibration. In general it differs from $\theta/3$. The actual phase energy density divided by $\kappa$ is $e+|D\alpha|^2/2$. Set $W=m^2\sin\alpha\cos\alpha$ and $Q=D_\mu D^\mu\alpha+a_n\cdot D\alpha$, with both derivatives projected in the first term. Decomposing $\Box\alpha=W$ gives

```math
 \dot v=-\theta v-W+Q,\qquad
 \dot e=-\theta v^2+vQ,\qquad
 db=\left(1+\frac{\alpha v}{2h_e}\right)(v\,dv+W\,d\alpha)
      +\tfrac32 h_e(v\,d\alpha+\alpha\,dv).
```

For $b>0$ the precise test for a decreasing clock with timelike gradient is

$$
                       -\dot{\log b}>|D\log b|.                     \tag{1}
$$

In a local rest frame a future light ray has spatial speed one. Maximizing the rate of change of $\log b$ along such rays gives the difference between the two sides with reversed sign. Equality loses strictness. A spacelike gradient gives opposite time orders along different future directions. Smooth monotone rescaling cannot make a spacelike gradient timelike.

At a phase turn $v=0$ with $\alpha\ne0$, (1) becomes

$$
        \tfrac32 h_e\alpha(W-Q)>
                  |W D\alpha+\tfrac32 h_e\alpha Dv|.
$$

Even at a turn the force can keep the corrected clock running. A large enough spatial variation or a Laplacian opposing the force can spoil it.

There is a second reading. Let $\gamma$ be the unit target metric, $M^{ij}=g^{-1}(dS^i,dS^j)$ in target coordinates and

$$
             j=\sqrt{\det(M^{ik}\gamma_{kj})}.
$$

The pullback of the target volume form is closed. Its spacetime dual, with the sign chosen future, is $jn$ because it annihilates all three rod gradients and has norm squared $-j^2$. Thus $\nabla_\mu(jn^\mu)=0$. The rod volume density $j$ satisfies $\dot{\log j}=-\theta$ exactly and works as a decreasing clock wherever $\theta>|D\log j|$. All log readings use fixed reference units. Either successful reading gives full rank together with the rods since its derivative along their common kernel is nonzero.

## 2. Exact initial data

Choose a spatial three-sphere with unit metric $`\gamma=d\chi^2+\sin^2\chi\,d\Omega^2`$ and physical metric $h=a^2\psi^4\gamma$. Write $s=a^{-2}$ and use the positive normal derivative convention for the extrinsic curvature $K_{ij}$. Prescribe constant $`\alpha=\alpha_*`$ and zero normal derivative of $S$. The spatial map $S$ will be a diffeomorphism. Hence $n$ coincides with the slice normal everywhere on this slice. The momentum density vanishes, $Q=0$, and $`\theta=\mathrm{tr}\, K`$ there. With $`T=\mathrm{tr}(M\gamma)=|dS|_h^2`$ on the slice, the constraints become

```math
 \mathrm{div}\, K=d\theta,\qquad
 R_h+\theta^2-|K|^2=2\Lambda+2(v^2+m^2\sin^2\alpha_*+T).             \tag{2}
```

Indeed the Einstein normal component is half the left side, the matter density in units of $\kappa$ is half the parenthesis, and $c_m=2$. The round metric has scalar curvature six. Conformal rescaling gives $R_h=6s\psi^{-4}-8s\psi^{-5}\Delta_\gamma\psi$.

First take $S$ the identity so that $T=3s\psi^{-4}$. Let $r=\psi^2\sin\chi$ and take radial and two tangential eigenvalues of $K$ to be $L,B,B$ respectively, with

$$
 B=H(1+x),\qquad L=H(1+3x),\qquad x=\eta r^2 .
$$

The radial momentum equation is $B'=(r'/r)(L-B)$, where prime means $d/d\chi$. It holds identically, including by continuation at the poles where $L-B$ vanishes quadratically. The angular equations vanish by symmetry. The Hamiltonian equation fixes the phase speed up to sign. Choose the positive root when the following expression is positive.

```math
 V:=v^2=H^2(3+10x+7x^2)-\Lambda-m^2\sin^2\alpha_*
                  -4s\psi^{-5}\Delta_\gamma\psi .                  \tag{3}
```

The polynomial is $B^2+2LB$ divided by $H^2$. These data set the initial values only. The field equations evolve the metric and both parts of the return freely thereafter.

For the numerical examples use the [reference values](../Return-Field/Repair.md) $s=10^{-7}$, $A=\Lambda/3=0.00080594$, $C=0.00034124$, $H=\sqrt{A+C}$, $m=10^{11}$, $`\alpha_*=0`$, $V_0=3C$. The units set the ruler and speed of light to one. On this slice $b=e=V/2$ and

$$
       -\dot{\log b}=2\theta-3h_e,\qquad
       |D\log b|=\frac{|V'|}{a\psi^2 V},\qquad
       -\dot{\log e}=2\theta .                                     \tag{4}
$$

The ratios of phase energy below also have these instantaneous derivatives because the gradient energy and its first variation vanish on this slice.

## 3. Growing contrast with a working clock

Take $\psi=1+d\cos(k\chi)$, $k=102$, $d=0.01$, $\eta=0.001$. The cosine is a polynomial in $\cos\chi$ and hence smooth at the poles. Put $p=1-d$, $P=1+d$. At the pole and equator (3) yields

$$
 V_p=V_0+\frac{12s d k^2}{P^5},\qquad
 V_q=V_0+H^2(10x_q+7x_q^2)-\frac{4s d k^2}{p^5},\qquad x_q=\eta p^4 .
$$

Compare the rods starting at those two points after equal increments of their proper times $\tau$ from this specified slice. The pole is denser and expands more slowly. At $\tau=0$,

$$
 \frac{e_p}{e_q}=\frac{V_p}{V_q}\simeq1.1529003,\qquad
 \frac{d}{d\tau}\log\frac{e_p}{e_q}=10H x_q>0.0003253 .
$$

For $b_p/b_q$ the log derivative gains $3(h_{e,p}-h_{e,q})$ and exceeds $0.00254$. Both local densities decrease. This calculation establishes growth of their ratio at that instant. It does not identify a persistent cosmological growing mode.

**Bounds over the entire sphere.** The radial Laplacian is $`\partial_\chi^2+2\cot\chi\,\partial_\chi`$. The ratio $\sin(k\chi)/\sin\chi$ is a sum of $k$ unit complex exponentials with frequencies $k-1,k-3,\ldots,1-k$. Multiplying by $\cos\chi$ raises the maximum absolute frequency to $k$ with sum of absolute coefficients at most $k$. Thus $|\Delta_\gamma\psi|\le3dk^2$ and $|(\Delta_\gamma\psi)'|\le3dk^3$. Set

$$
 X=\eta P^4,\qquad Y=\eta(4P^3dk+2P^4),\qquad E=12s d k^2/p^5 .
$$

Then $0\le x\le X$, $|x'|\le Y$ and

$$
 V_0-E\le V\le V_0+H^2(10X+7X^2)+E,\qquad
 |V'|\le H^2(10+14X)Y+E(k+5dk/p).
$$

For the identity map $j=a^{-3}\psi^{-6}$. Substitution in (4) and the volume test gives the strict global inequalities below. The [check](../../collection/Structure/clock.py) uses fractions and integer square-root enclosures.

| Reading | Upper bound on spatial log gradient | Lower bound on negative proper log rate |
|---|---:|---:|
| Corrected energy $b$ | 0.00512 | 0.0995 |
| Rod density $j$ | 0.00200 | 0.1016 |

As a separate numerical cross-check, the script recomputes the curvature in proper radial distance $\ell$ from the areal radius $R=ar$ using $R_h=-4R_{\ell\ell}/R+2(1-R_\ell^2)/R^2$. It checks the constraint solution and finite-difference gradients at 12,000 interior points, then checks the failures in §5 by finite differences. These samples play no role in the global inequalities.

## 4. What extends in time?

The smooth initial data have local developments. In wave gauge the metric and the map satisfy a quasilinear wave system with common metric principal part. The potential adds smooth lower-order terms, and stress conservation from the map equation propagates the Einstein gauge constraints via the contracted Bianchi identity. For background on this reduction and the local existence and stability argument see [Rendall §6](https://pure.mpg.de/rest/items/item_152954_1/component/file_152953/content#page=18) and [Ringström §§9, 14–15](https://ems.press/books/esi/66/contents). Only local well-posedness and continuous dependence enter here.

Compactness and strictness extend the clock inequalities and the increase of the specified ratio to a nonzero time interval. Its length for the numerical example is unknown.

There is a separate **finite-interval existence result**. Fix $k=102$, let $\eta=d/10$ and take $d\downarrow0$. At zero the derivative of $V_p-V_q$ with respect to $d$ is $16s k^2-H^2>0$. Hence the denser pole and positive initial contrast growth persist for all sufficiently small positive $d$. These constraint data converge smoothly to the homogeneous data. On the compact background time interval of Repair from $1+z=10600$ to today, $b,j$ stay positive, the rods have full spatial rank and both log gradients are strictly timelike. Each property has a uniform margin by compactness. The smooth background extends a little past both endpoints.

In a fixed wave gauge relative to that background, iterate local continuous dependence across a finite cover of the slab, taking sufficiently high regularity for $C^2$ control of the fields. This preserves all these strict conditions on the corresponding slab for sufficiently small $d$. Thus some inhomogeneous solutions retain both clocks through the repeated phase reversals. The identification of the slabs uses a gauge, and the background redshift labels need no extension to the perturbed solution. There is no numerical lower bound here for the allowable amplitude and no assertion of sustained density growth over this interval.

## 5. Small ripples that break the clocks

For the next two tests set $\eta=0$, so $K=Hh$. Both families share the exact background values of the fields and first derivatives at a chosen equatorial point in orthonormal frames. Their second derivatives can differ. At that point both negative log rates in the examples are $3H\simeq0.10161$.

**Metric variation.** Keep the identity map, let $u=\cos\chi$ and choose

$$
 \psi=1+\frac{d}{k^2}\left(\sin(ku)-\tfrac12\sin(2ku)\right).
$$

Since $\Delta_\gamma f=(1-u^2)f_{uu}-3u f_u$, (3) gives

$$
 |V-V_0|\le\frac{4s d(3+6/k)}{(1-3d/(2k^2))^5}.
$$

At $u=0$, $\psi=1$, $\psi_u=\psi_{uu}=0$ and $\psi_{uuu}=3dk$. Thus $T'=0$, $V'=12s d k$, and

$$
               |D\log b|=\frac{12s d k}{a V_0}.
$$

For $d=0.5$, $k=10^6$, relative energy deviations stay below $0.000587$ while the spatial log gradient exceeds $0.185$ at the equator. The clock $b$ fails. The other reading works everywhere on this slice because $|D\log j|\le12d/[ak(1-3d/(2k^2))^3]<2\cdot10^{-9}$.

**Rod variation.** Set $\psi=1$ and map $\chi$ to

```math
 f(\chi)=\chi+\frac{d}{k}\sin\chi\,[1-\cos(k\cos\chi)]
```

with angular directions unchanged. The increment is odd in geodesic distance about each pole. For $k\ge1$, $`0<d<1/3`$, one has $|f'-1|\le3d$ and $|\sin f/\sin\chi-1|\le2d/k$. This gives a smooth diffeomorphism. Now (2) reads

$$
 T=s\left[(f')^2+2\left(\frac{\sin f}{\sin\chi}\right)^2\right],\qquad
 V=V_0+3s-T,\qquad
 j=a^{-3} f'\left(\frac{\sin f}{\sin\chi}\right)^2 .
$$

At the equator $f=\chi$, $f'=1$, $f''=dk$, so $T'=2s d k$. Hence

$$
 |D\log b|=\frac{2s d k}{a V_0},\qquad
 |D\log j|=\frac{d k}{a}.
$$

Take $d=0.02$, $k=10^8$. Throughout the sphere $|V-V_0|\le3s[(1+3d)^2-1]$, less than $0.000037 V_0$. At the equator the two spatial log gradients exceed $0.1235$ and $632$ respectively. Both clocks fail even though the rods themselves remain regular.

## 6. Why changing the formula alone cannot always work

**Claim.** Assume a single $C^1$ spacetime scalar $F(g,\alpha,S,d\alpha,dS)$, with fixed law parameters and a time orientation, invariant under constant left and right special-unitary calibrations. Require a timelike gradient on all smooth expanding constraint data in the first well with regular rods, including homogeneous turns. No such $F$ exists. The proof also works for a neighborhood of a homogeneous turn if smallness is imposed only on field values, first derivatives and extrinsic curvature, with no higher derivative bound.

**Step 1.** At a point with $D\alpha=0$ and isotropic rod matrix $M\gamma=sI$, the differential has the form

```math
                         dF=F_\alpha\,d\alpha+F_v\,dv+F_T\,dT .       \tag{5}
```

To see this, work in the rod rest frame and a target orthonormal frame. After spatial rotations the first derivative data are described by $v$, the rod Gram matrix, the mixed vector $g^{-1}(d\alpha,dS^i)$, and a fixed discrete orientation. The spatial rod matrix is invertible, so these coordinates are regular even for $v=0$. The calibration group acts transitively on the target with all rotations as point stabilizer. At the isotropic point the only invariant linear form on symmetric matrices is a multiple of trace, and the only invariant linear form on the mixed vector is zero. This proves (5).

**Step 2.** Fix a constant phase $`\alpha_*`$ and a homogeneous speed $`v_*>0`$. Choose $`H^2=A+(v_*^2+m^2\sin^2\alpha_*)/3`$. Repeat both exact families of §5 replacing $V_0$ by $`v_*^2`$. For each fixed $`v_*`$ take $d$ small and positive so $V$ remains positive uniformly for arbitrarily large $k$. At the equator all arguments of (5) as a linear form are the same for every $k$. Its time component is

```math
     \dot F=F_\alpha v_* - F_v(3Hv_*+W)-2H T F_T .
```

Indeed $Q=0$ and $\dot T=-2HT$ since the normal rod velocity vanishes on the entire slice and $K=Hh$. The time component is independent of $k$.

**Step 3.** In the metric family $T'=0$ and $`v'=6s d k/v_*`$. The spatial gradient of $F$ becomes unbounded unless $F_v=0$. In the rod family $T'=2s d k$. With $F_v=0$ already forced, timelikeness for all $k$ requires $F_T=0$ too. Arbitrarily small fixed $d$ suffices for each argument.

**Step 4.** Hold $`\alpha_*`$ fixed with $`\sin\alpha_*\cos\alpha_*\ne0`$ and take $`v_*\downarrow0`$. By continuity both coefficients still vanish at the homogeneous turn. There $d\alpha=0$ as well, so $dF=0$. This contradicts the clock requirement.

The unbounded-frequency limit is a test of a continuum law. The examples are smooth one by one and small in amplitude, while higher derivatives grow. This explains how the result coexists with §4. A physical resolution bound, control of spatial and temporal gradients, extra reference fields, or a clock with memory all change the question.

## 7. What one stored reading buys

Give each rod an ideal record $j_0$ of its own volume density on a common reference slice orthogonal to $n$. Transport that record with the rod, so $\dot j_0=0$. The increasing reading

$$
                     t=\log(j_0/j)
$$

then obeys $\dot t=\theta$. Its spatial gradient is **exactly zero on the reference slice** because all rods start at $t=0$ there. This repairs both failures in §5 on that slice and for a short interval around it, for each fixed example. The choice of a simultaneous reference and the stored real number are genuine extra inputs. A fixed universal formula for $j_0(S)$ cannot do this for arbitrary initial states.

There is a sufficient test for how long the repair works. Let $Y=Dt$, $B_{\mu\nu}=D_\mu n_\nu$ with both indices projected, and $\lambda$ the smallest eigenvalue of its symmetric part on the rest space. With $P$ denoting spatial projection, differentiating $Y_\mu=\nabla_\mu t+n_\mu\theta$ gives

```math
        (P\nabla_n Y)_\mu=D_\mu\theta+\theta(a_n)_\mu-B_\mu{}^\nu Y_\nu .
```

Taking the inner product with $Y$, the antisymmetric part drops out. An integrating factor along each rod gives, for $\tau\ge0$ while $\theta>0$,

```math
 |Y(\tau)|\le\int_0^\tau
 \exp\!\left[-\int_u^\tau\lambda(w)\,dw\right]
 \left(|D\theta|+\theta |a_n|\right)(u)\,du .
```

The same estimate follows at zeros of $Y$ by continuity or the upper right derivative. Whenever the right side stays below the local $\theta(\tau)$, the calibrated reading has timelike gradient. For instance if $\lambda\ge0$, $\theta\ge\theta_0>0$ and the parenthesis is at most $M$, then $M\tau<\theta_0$ suffices throughout that regime. The criterion uses the actual evolution, and provides no uniform lifetime as spatial frequencies grow. Errors in initial calibration would also require a bound on their spatial gradient. No memory device or physical cutoff is supplied here.
