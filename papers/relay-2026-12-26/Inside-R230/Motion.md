# Does counting the same falling observers select a gravitational law?

**Daniel John Murray · The Bounded Observer · R230 · Analytical draft for independent review**

[Guide](README.md) · [Highest derivative and second order proofs](Twist.md) · [Alternative averages](Comparison.md) · [Worked example](Example.md) · [Proof scope](Checks.md)

## The question

Release a cloud of freely falling clocks. Give each clock its label and a schedule of when to contribute to the average. Run the experiment again with exactly the same launch, clocks and schedule. Allow small changes of the surrounding geometry after launch, so small that the metric and all of its derivatives through second order converge uniformly to the originals. This controls the tidal forces. Can the gravitational law now require an unbounded negative average energy density along the very same collection of labels?

**In the class below, excluding this one failure selects the Einstein tensor and a constant metric term.** The cloud has fixed extent. The gates are smooth. The starting speeds and even the entire initial geometry can be held exactly fixed. Two changes in the metric do different jobs. One changes where the clocks will be when they read. The other changes which source the trial field equation would require there.

There is a considerable price. We evaluate the field equation on prescribed geometries whether or not physically available matter can create them. We permit arbitrarily fine spatial structure and continuum averages. A clock does not directly read a required stress tensor. No Einstein solution is used to select the law in this argument.

## 1 · Premise and conclusion

Let $E^{ab}[g]$ be smooth in finitely many derivatives of a Lorentz metric on every four-dimensional metric jet of signature $+---$, symmetric, natural under coordinate changes (orientation allowed), and satisfy $\nabla_a E^{ab}=0$ identically. There are no additional background fields. We use $E=T$ as the source convention. For a unit vector $U$ write $E(U,U)=E^{ab}U_aU_b$.

Choose any local spacelike initial patch, launch its future unit normal geodesics, and stop before they cross. Write $\gamma_g(\tau,y)$ for the event on the geodesic with initial label $y$ at proper time $\tau$, with velocity $U_g$. Let $W(\tau,y)\ge0$ be a fixed smooth compactly supported weight inside the tube at positive times. It may include the initial number of clocks per coordinate volume. Define

```math
 L_W(g)=\int W(\tau,y)\,E[g]_{\gamma_g(\tau,y)}(U_g,U_g)\,d\tau\,d^3y .
```

The density is specified on the space of initial labels. Each label counts the same way on each run. In particular no later spatial volume Jacobian multiplies the integrand.

**Premise M.** For every such local experiment, $L_W(g_n)$ is bounded below along each sequence of smooth Lorentz metrics approaching $g$ in $C^2$ on a common compact tube and identical to $g$ on a fixed open slab around the initial patch. The support stays inside the geodesic charts. The bound can depend on the sequence. Compact subpatches with a buffer suffice.

**Conditional theorem.** M holds if and only if

$$
 E^{ab}=a(\mathrm{Ric}^{ab}-\tfrac12 R g^{ab})+b g^{ab}
$$

for constants $a,b$. Either sign of a one-sided bound gives the classification. In the smooth four-invariant action class of [Action](Action.md), defined on all of $\mathbb R^4$, this is equivalent to

$$
 F=aR+cP+dG+e.
$$

Here $P$ and $G$ are the Pontryagin and Euler scalars. Constant coefficients on those terms have no bulk response. The constant $e$ contributes $-eg/2$ in the inverse-metric convention. A nonzero attractive coupling and the values of constants are separate issues.

## 2 · Finding a direction that matters

The important algebraic step is [proved in detail here](Twist.md). For true differential order $r\ge3$ let $z$ be the list of metric derivatives of order $r$. In any direction $X=H\otimes p^{\otimes r}$ the dependence is **exactly affine** with lower derivatives held fixed,

$$
 E(z+sX)=E(z)+sD_z E[X].
$$

Indeed, the highest derivative in the divergence gives $p_a D_z E^{ab}[X]=0$. Differentiate with respect to $p$ and then $z$ in direction $X$. The mixed term vanishes by the original identity differentiated in the other direction. The remaining contraction of $D_z^2 E[X,X]$ vanishes against every covector. The ability to take $s$ large in the exact identity is essential.

Some spacelike $p$ and symmetric $H$ give a nonzero derivative at some jet. Otherwise polynomiality in $p$ and polarization would remove dependence on the order $r$ derivatives completely. That derivative annihilates $p$. Since its restriction to the Lorentzian perpendicular plane is nonzero, there is a unit timelike $u$ in that plane with nonzero energy contraction. Change the sign of $H$ to make it positive.

Realize the jet locally, and choose Gaussian coordinates around a short normal congruence containing that geodesic. Write

$$
 g=dt^2-h_{ij}(t,y)dy^idy^j,\quad u=\partial_t,\quad x=y^1,\quad dx=p
$$

where the last equality holds at the chosen event. Use $y$ both for spatial coordinates in this background and the initial labels. Place time zero a little earlier and choose a small later reading box. With a smooth extension of $H$, the coefficient

```math
 A(t,y)=D_z E[H\otimes(dx)^{\otimes r}]\,(\partial_t,\partial_t)
```

stays strictly positive there. Choose any nonzero smooth nonnegative $W$ supported inside this box with a buffer. No spatial dimension is subsequently shrunk.

## 3 · Two perturbations, the same launch

Take a smooth $\chi\ge0$ of positive integral, supported after launch and strictly before the reading box. Let $\eta$ be a smooth cutoff equal to one around the box with support disjoint from that of $\chi$. Use a fixed spatial cutoff equal to one along the required trajectories and their buffer. Suppressing this cutoff, set

```math
 g_n=g+2n^{-9/4}\chi(t)\cos(nx)\,dt^2
       + n^{-r+1/2}\eta(t) f(nx)H,\qquad f(s)=\cos(s-r\pi/2).
```

Thus $f^{(r)}=\cos$. Here $n$ is a dimensionless frequency in fixed chart units. The first term has $C^2$ size $O(n^{-1/4})$ and the second $O(n^{5/2-r})$. Both tend to zero. The metrics are Lorentzian for large $n$. Their Christoffel symbols converge in $C^1$, so standard continuous dependence of the geodesic and variational equations gives $C^1$ convergence of the labelled congruences on a fixed compact subpatch. In particular there is no formation of a focus on this subpatch. All the congruences are hypersurface orthogonal.

On the reading box only the second perturbation acts. The derivatives through order $r-1$ have errors $O(n^{-1/2})$ or smaller. The top derivative change is $n^{1/2}\cos(nx)X+O(n^{-1/2})$. Apply exact affinity at the perturbed lower derivatives and with the small top remainder included in the base point. Smoothness on compact jet sets makes the coefficient error $O(n^{-1/2})$, hence

```math
 E[g_n]\,(\partial_t,\partial_t)=n^{1/2}\cos(nx) A(t,y)+O(1)
```

uniformly, and all components are $O(n^{1/2})$. This use of affinity avoids a Taylor expansion across a diverging interval.

## 4 · Where the geodesics go

Dots denote proper-time derivatives. Uniformly in the initial labels,

$$
 \gamma_n(\tau,y)=(\tau,y)+n^{-5/4}\sin(ny^1)D(\tau,y)+O(n^{-3/2}),
$$

with the same error order after one proper-time derivative. The vector $D$ starts with zero position and velocity. It has $D^0=0$ and obeys

```math
 \frac{d}{d\tau}(h_{ij}\dot D^j)=\delta_i^1\chi(\tau),\qquad
 D^1(\tau,y)=\int_0^\tau h^{11}(s,y)\int_0^s\chi(v)\,dv\,ds>0
```

on the reading gate.

To verify the expansion, the connection changes by $O(n^{-5/4})$ on the first pulse and at most $O(n^{-3/2})$ on the second. Grönwall's inequality first bounds the position and velocity errors by $O(n^{-5/4})$. In the background $\Gamma^\mu_{00}$ is identically zero. The leading change to the force $-\Gamma^i_{00}$ on the first pulse is

$$
 n^{-5/4}h^{i1}\chi(t)\sin(nx).
$$

The time component has size $O(n^{-9/4})$. Replacing $x$ in this sine by $y^1$ costs $O(n^{-1/4})$ inside the sine and hence $O(n^{-3/2})$ in the force. All smooth coefficients can be evaluated on the original trajectory to that accuracy. The background linear velocity term is $-2\Gamma^i_{0j}\dot D^j$ with $2\Gamma^i_{0j}=h^{ik}\dot h_{kj}$. This gives the displayed equation. Integrating the remaining linear system with a uniformly $O(n^{-3/2})$ forcing proves the claimed error.

## 5 · The term that survives the average

On the trajectory, $nx=ny^1+n^{-1/4}\sin(ny^1)D^1+O(n^{-1/2})$. Taylor expansion now uses a **small** phase increment. The change to the velocity contraction and smooth coefficient costs $O(n^{-5/4})$ before multiplication by $n^{1/2}$. Consequently

```math
 \begin{aligned}
 L_W(g_n)
 &= n^{1/2}\int WA\cos(ny^1)
   -n^{1/4}\int WAD^1\sin^2(ny^1)+O(1)\\
 &= -\tfrac12 n^{1/4}\int WAD^1+O(1)\longrightarrow-\infty .
 \end{aligned}
```

All integrals use $`d\tau\,d^3y`$. The cosine average and the oscillatory part of the squared sine are $O(n^{-1})$ by integration by parts in the initial label. The nonoscillatory integral is strictly positive. Changing the sign of the first pulse reverses the divergence. [Lean](Record.lean) checks the last bounding inference along $n=m^4$ given the estimates. [The worked example](Example.md) illustrates the mechanism for the squared scalar curvature action.

This excludes every true order above two under M. [The second-order classification and the four-invariant specialization](Twist.md) finish the proof. Conversely, any second-order smooth tensor is continuous under these metric and flow limits, so its material integrals stay bounded.

## 6 · Why a bounded observer should care

Label counting has direct physical content. The initial number of clocks in each little group is conserved. A slight displacement can put a slightly higher density of them on one side of a rapidly alternating signal. The displacement tends to zero, even relative to one wavelength. The signal it weights grows faster. Replacing the label density with equal weight per current spatial volume removes precisely the effect used here. [Comparison](Comparison.md) shows that for irrotational free fall and a fixed smooth spacetime volume weight, **every smooth algebraic curvature action** passes the corresponding boundedness test.

Several limitations matter.

* This is an implication from a proposed regularity principle. Diffeomorphism covariance, conservation and finiteness of an observer do not establish M. Restricting to solutions with a common physical lower energy bound could make the test automatic for many laws. The issue is which disturbances are allowable.
* The earlier pulse can require large stresses outside the observation window. Perturbing an assigned metric is not an instruction to realize it using matter. The normal geodesics are passive tracers in this argument. The [wave experiment](Experiment.md) includes a gravitating recording medium and answers a different inverse question.
* A finite cutoff, restricted spatial bandwidth of the transported number density, a nonlocal field equation or additional fields changes the result. The fixed cloud is a continuum. A finite set of clocks need not approximate the oscillatory averages uniformly as $n$ increases.
* The argument chooses the origin of the energy contraction through a law. Knowledge of proper time alone supplies no energy readout. The theorem specifies what source would be required if the field equation were imposed on the chosen metric.

The next physical question is whether a restricted class of material histories can force the same conclusion without demanding that **all** these prescribed geometries be available. The difference between a fixed collection of observers and a fixed spatial sampling weight is an explicit place to look.
