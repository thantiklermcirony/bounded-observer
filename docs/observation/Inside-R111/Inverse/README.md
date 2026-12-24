[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R111/Inverse/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What can a family of internal clocks determine?

[R111](../README.md) · [Loaded clock](../../Inside-R110/Through/README.md) · [Matter identity](../../Inside-R110/Main/Identity.md) · [Geometric readout](../../Next-observation/README.md) · [Exact examples](../../../../papers/observation-2026-12-24/Inside-R111/Inverse/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R111/Inverse/results.txt)

**The dividing line is which directions the experiment can explore.** In the kinetic model below, six bounded launch directions suffice to recover the curvature of the field metric at a calibrated point from ideal time records. Allowing all launch directions and varying the gradient strength gives the unknown coupling on a whole open neighbourhood. Yet two different covariant actions agree on **every** plane-symmetric observation, even with perfect clocks and arbitrary repetitions. They disagree on the speed of a wave travelling across the plane.

## 1. From time records to the field along a path

Use the R110 homogeneous patch, with the clock already in its pressureless mean regime. Take
$$
ds^2=L^2(-dT^2+dx^2)+A(dy^2+dz^2),\qquad
G=h+H(q)dZ^2,\quad h=d\phi^2+e^{-\phi}dX^2+dw^2 .
$$
Here $q=(\phi,X,w)$ depends on $T$, $H>0$ is unknown and $C^2$, and $Z=\beta x$ has calibrated constant gradient. Use conformal time dots, $v=\dot q$, $R=\dot A>0$, $\ell=L/L_0$, $z=\ell/R$ for the clock density and known load $\lambda>0$. Outside the line element $z$ denotes the density. The reduced equations with $\kappa=3/2$ are

```math
\begin{aligned}
D_T v&=-Rv/A-\tfrac12\beta^2\nabla_h H,\qquad E=|v|_h^2+\beta^2 H,\\
\dot R&=\lambda\ell,\qquad
\dot L/L=(3AE/4+\lambda\ell)/R-R/(4A).
\end{aligned}
```

The gradient contributes $\beta^2 H$ and the indicated force by varying the spatial term of the wave-map action. Its own field equation holds since $\partial_x(AH\beta)=0$. The initial longitudinal rate is determined by the constraint. The momentum constraint vanishes.

Assume repeatable initial data and calibrated area, material length, phase gain and initial $`R_*`$. Allow a $C^2$ area gate $g$ supported within the closed observation interval. A balanced spin records a relative phase proportional to $`\int g z\,dA`$. Scaling the gate by any sufficiently small positive factor avoids phase wrapping and respects the pressure bound $c(|g|+A|g_A|)<1$, with $c=|\Omega|/(2m)$. The mean stress is unchanged. The derivative of the final Pauli $Y$ expectation at zero gate amplitude gives the integral times the calibrated gain. Equality for all gates implies equality of the continuous densities by testing with bumps. This takes ideal output probabilities over preparations. A single recorded bit has much less information.

The explicit load term cancels from one derivative. From $R_A=\lambda z$ and $\log z=\log\ell-\log R$ one obtains

```math
R=R_*+\lambda\int_{A_*}^A z(a)\,da,\qquad
E=\frac{4R^2}{3A}\left[(\log z)_A+\frac1{4A}\right].
```

The load still enters through $R$. Contraction of the field equation with $2v$ gives $`\dot E=-2R|v|_h^2/A`$. Thus
$$
\boxed{\beta^2 H(q(A))=E+\tfrac A2 E_A .}
$$
This reconstructs the quantity seen by the directional Ricci difference in the geometric readout, using ordinary clock gates. It makes no exponential ansatz for the meter. The map $dT=dA/R$ is known as well.

## 2. Six directions determine curvature

Supply fresh homogeneous local data at a common $`A_*,q_*,R_*,L_*`$, with fixed nonzero $\beta$. Prepare known unit velocities in an orthonormal frame of the supplied $h$. These are additional preparations. The original two incoming signs do not supply them. All six have the same initial gravitational constraint.

Write $U(T)=H(q(T))$ from section 1. Its initial derivatives give

```math
\dot U=dH(v),\qquad
\mathrm{Hess}_h H(v,v)=\ddot U+(R_*/A_*)\dot U+\tfrac12\beta^2|\nabla_h H|^2 .
```

These derivatives follow from the chain rule along the accelerated path, using $`d/dT=R\,d/dA`$. Exact gates approaching the initial endpoint determine the one-sided derivatives. Launch along the three axes $e_i$ and the three directions $(3e_i+4e_j)/5$ for $`i<j`$. The axes give the gradient and diagonal Hessian entries. For a pair, multiply the last quadratic form by 25, subtract 9 and 16 times the respective diagonal entries, then divide by 24.

In the sign convention of positive curvature for a round sphere, the mixed sectional curvature matrix for the unit vertical direction $n=H^{-1/2}\partial_Z$ is

```math
\langle\mathcal R(e_i,n)n,e_j\rangle
=-\frac{\mathrm{Hess}_h H(e_i,e_j)}{2H}
 +\frac{dH(e_i)dH(e_j)}{4H^2}.
```

Indeed $\nabla_{e_i}n=0$ and $\nabla_n n=-\nabla_h\log\sqrt H$ for horizontal lifts, giving $`-\mathrm{Hess}_h\sqrt H/\sqrt H`$. Components with one vertical index vanish and horizontal curvature is that of $h$. This completes the field curvature tensor **conditional on the base metric**. It says nothing about an arbitrary unknown base. Six directions count initial velocities, with a family of gates for each.

There is an exact ambiguity for a smaller family. Suppose the observed paths project locally to an isolated arc $X=F(\phi)$ in the $(\phi,X)$ plane. In the unsaturated meter $H=H_0+e^wD(\phi,X)$ add
$$
\Delta D=\epsilon\chi(\phi,X)[X-F(\phi)]^2
$$
with a smooth cutoff equal to one on a shorter arc and supported away from all other observed arcs. Apply the same outer saturation as in R110. Along those histories the value and first derivatives agree exactly, so the field trajectories, geometry and **every** gate result agree. On the shorter arc the field scalar curvature changes by

```math
-\frac{2\epsilon e^w}{H}\,|d(X-F(\phi))|_h^2 .
```

This follows by tracing the mixed curvature twice. Even the special meter identity survives locally. The construction applies, for instance, to sufficiently short early active segments of the two sign preparations, since $\dot\phi>0$ there and their $X$ values are separated.

## 3. A neighbourhood from one starting point

Keep the unit launch speed, allow every direction and let nonzero calibrated $\beta$ approach zero. Recover $U$ by dividing section 1's last formula by $\beta^2$ **before** the limit. Solutions depend continuously on $\beta^2$ on a common short interval because the local equations are Lipschitz there and the launch sphere is compact. At zero gradient the matter follows an $h$-geodesic with a known change of speed,

```math
q_{\rm free}(A)=\exp_{q_*}\!\left(\xi(A)v_*\right),\qquad
\xi(A)=A_*\int_{A_*}^A\frac{da}{a R_{\rm free}(a)} .
```

Indeed $D_T(Av)=0$. The free energy is $`A_*^2/A^2`$ and the free geometry is independent of launch direction and $H$. The increasing $\xi$ covers an interval from zero. Consequently the limiting values are $H$ at all points of a normal ball. Any two candidate couplings producing identical data under this menu coincide there, even without analyticity. At exactly $\beta=0$ the signal vanishes.

**Precision cost.** For a compactly supported smooth averaging kernel $\psi$ of unit integral set $W=(\psi-A\psi_A)/2$. Integrating twice by parts gives

```math
\beta^2\int\psi U\,dA
=\int\frac{W R^2}{3A^2}\,dA
-\frac43\int\left[(W/A)_A R^2+2(W/A)R\lambda z\right]\log z\,dA .
```

No derivative of the measured density is needed here. Suppose $z$ is reconstructed to uniform error $\delta$ within common positive lower and finite upper bounds. On a fixed compact interval the corresponding $R$ and $\log z$ errors are $O(\delta)$. For a fixed nonnegative smooth kernel rescaled to width $d\le1$, $`\|W\|_1=O(d^{-1})`$ and $`\|(W/A)_A\|_1=O(d^{-2})`$. Thus at an interior area the error in estimating $H(q_{\rm free})$ is

```math
O\!\left(d+\beta^2+\frac{\delta}{\beta^2 d^2}\right).
```

The first term bounds averaging bias for a uniformly Lipschitz trace. The second follows by integrating a trajectory difference inequality $`|{\Delta y}|_A\le C(|\Delta y|+\beta^2)`$ for the reduced state $y$ in area time, with common initial data. Here the left side means the upper derivative of the norm. Taking $d=\beta^2=\delta^{1/4}$ gives an $O(\delta^{1/4})$ upper bound in model units. Constants depend on the compact region and smoothness bounds. This estimate concerns values of $H$. Recovering curvature requires more derivatives.

**A finite way to reach that density precision.** Suppose a common upper bound $M$ and Lipschitz constant $D$ for $z$ are known and each launch is independently repeatable. Divide the fixed area interval into $K$ equal cells of half-width $b\le1$. At centre $a_j$ use

```math
g_j=\alpha b\,k((A-a_j)/b),\qquad
k(s)=(1-s^2)^3\ \text{for }|s|\le1,\quad k=0\ \text{otherwise}.
```

Here $k$ is $C^2$, $\int k=32/35=I$ and $|k'|\le6$. With calibrated positive gain $\gamma=|\Omega|L_0$, choose fixed $\alpha>0$ so $c\alpha(1+6A_{\max})<1$ and $\gamma\alpha I M\le\pi/4$. Each phase equals $\gamma\alpha b^2 I$ times a positive weighted mean of $z$. The terminal binary Pauli measurement has mean $\sin(\text{phase})$ with the corresponding axis orientation.

Take $N\ge K/(\varepsilon b^6)$ repetitions **per cell**. Each sample mean has variance at most $1/N$, so by Chebyshev and the union bound, with probability at least $1-\varepsilon$ all errors are at most $b^3$. Clip to $[-\sin(\pi/4),\sin(\pi/4)]$ before taking the inverse sine, whose derivative is at most $\sqrt2$ there. The scaled estimate as a constant on each cell has uniform error at most
$$
\delta=\left(2D+\frac{\sqrt2}{\gamma\alpha I}\right)b.
$$
Clip to the known positive density bounds. Thus a specified interior value on one chosen direction is approachable with finite menus at each resolution. The conservative total is $O(b^{-8}/\varepsilon)$ launches for fixed interval, with $O(b^{1/4})$ value accuracy under the preceding assumptions. Perfect calibration, reproducibility and access to increasingly fine material switches are real costs.

**Curvature with finite precision.** For the six fixed-gradient launches estimate each initial area derivative of $U$ of order $j=0,1,2$ by the same integral identity with

```math
\psi=d^{-1-j}k_j((A-A_*)/d),\qquad
\int_0^1 k_j(s)s^m\,ds=j!\,\delta_{jm}\quad(0\le m\le2).
```

Take a positive smooth bump inside $(0,1)$ times a quadratic polynomial. The three moment equations are solvable because the weighted Gram matrix of $1,s,s^2$ is positive definite. Taylor's formula and the preceding weight bounds give error

```math
O\!\left(d^{2-j}\omega(d)+\delta/(\beta^2 d^{2+j})\right)
```

where $\omega$ is a modulus of continuity of $U_{AA}$. Convert using $\dot U=R U_A$ and $\ddot U=R^2 U_{AA}+\lambda Rz U_A$. At fixed nonzero $\beta$, $d=\delta^{1/5}$ gives convergence for all three derivatives. If $U_{AA}$ is Lipschitz the curvature error is $O(\delta^{1/5})$ for fixed positive initial $H$. Divide the failure budget among the six launches. No uniform rate for the second derivative follows from continuity alone.

## 4. An exact blind spot even with every plane-symmetric probe

Now enlarge the matter laws. Add the following local term to the Lagrangian per invariant volume, with a positive constant $\eta$ in consistent units,
$$
C=d\phi\wedge dZ\wedge dX,\qquad
\Delta\mathcal L=-\frac{\eta}{2\cdot3!}C_{abc}C^{abc}.
$$
Whenever $\phi,Z,X$ depend only on $T,x$, these three covectors span at most two directions. Therefore $C=0$ everywhere. The first variation in the fields and metric vanishes even for variations outside the symmetry class. The stress, equations and all planar solutions agree exactly, including the incoming sign fronts, the clock load and all preparations above. There is no dependence on how accurately the clocks are read. This statement concerns the classical fields and the specified mean-stress apparatus.

To distinguish the laws, take the pre-activation plateau at the station with $`2.5<T<4`$. There $\phi=\log T$, $Z=x$, $X$ is constant and $H$ is locally independent of $X$. For a perturbation $u=\delta X$, the new three-form has linear components $C_{\hat0\hat x\hat i}=(T L^2)^{-1}\partial_{\hat i}u$ for $i=y,z$. In an orthonormal frame the quadratic derivative terms are
$$
\frac{e^{-\phi}}2\left[(\partial_{\hat0}u)^2-(\partial_{\hat x}u)^2-
\left(1-\frac{\eta e^\phi}{T^2L^4}\right)|\nabla_\perp u|^2\right].
$$
The scalar perturbation has zero linear stress on this plateau and decouples at linear order. Its local squared characteristic speed is one longitudinally and $1-\eta/(TL^4)$ transversely. Choosing $\eta=T_p L_p^4/4$ at a designated event $p$ gives transverse squared speed $3/4$ there and a positive gradient coefficient nearby. This change relative to the spacetime light cone cannot arise from relabelling the fields. No global stability claim for the modified theory follows. The added term lies outside the quadratic kinetic class of sections 1–3.

The conclusion is operational. Better clocks and more planar launches can determine an unknown coupling within the chosen class. A transverse launch tests a further assumption that all those observations share. To infer a bound on $\eta$ one would still need a separate preparation and arrival-time comparison in that direction.

## Replay

Run **python -B check.py** with the standard library. The script generates rational area series for the loaded forward equations, inverts them through the second time derivative of $H$ for three gradient strengths, and checks the six-direction reconstruction. It also evaluates the antisymmetric contraction directly for 15,625 planar triples and three spatial directions at an example event. It verifies the gate normalization and prints the quadratic factors of the one-sided kernels for the $C^2$ bump $s^3(1-s)^3$ on $[0,1]$, in ascending powers. These are algebraic checks. The neighbourhood and all-plane statements use the arguments above.
