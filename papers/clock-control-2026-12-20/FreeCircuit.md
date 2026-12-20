# Can a finite circuit reproduce the free waves?

[Three clock classification](Strip.md) · [Short shift](Shift.md) · [Exact examples](FreeCircuit.py)

No external source is needed for this test. A finite relation among neighbouring field values can still require an update using infinitely many neighbours. Here the distinction can already be seen in undriven waves.

## 1. Statement

Take the stable five-constant family in the [three-order analysis](Strip.md). Assume the following implementation over the chosen full ticks.

* There are a fixed finite number of linear state coordinates per spatial cell. One autonomous update is translation-invariant and uses finitely many offsets. Auxiliary coordinates and arbitrary fixed finite delays are allowed.
* A fixed linear translation-compatible readout reproduces a nonzero curvature plane wave at each of infinitely many distinct axial spatial phases. The frequency may be either of the two physical roots at each phase. Alternatively require visibility on an open patch of three-dimensional spatial phases.

**[P] Under these conditions the short shift is zero.** The result does not need an inverse update, unitarity, bounds on hidden states, any externally applied force, or local initialization. It applies also to a differentiable finite local dynamics and differentiable readout linearized at a uniform fixed state if the wave families lift differentiably there and have nonzero first-order reports. No claim follows for arbitrary nonlinear computation, infinite local spectra or a general quantum many-body evolution with no closed finite set of linear variables.

## 2. Axial proof

Use $z$ for the time multiplier and $x$ for the spatial multiplier along a full step. Put $D=x+x^{-1}-2$, $b=b_i>0$ and $q=b\delta$. The transverse axial equation, multiplied by $z$, is
$$
 P=A z^2+C z+E,\qquad
 A=1-q(x-1)^2,\quad E=1-q(x^{-1}-1)^2,\quad C=-2-b(1-2\delta)D.
$$
At $x\ne 1$ the off-diagonal step on the complementary spatial axes gives nonzero spatial curvature proportional to $D$ times its amplitude. These are genuine vacuum modes.

Let $M$ be the finite state update matrix over the ring of Laurent polynomials in the spatial translations. Its characteristic polynomial $\chi$ is monic in time. The Cayley-Hamilton identity gives the space-time recurrence $\chi$ for **every** state trajectory. The same recurrence holds after any readout commuting with these shifts. Thus a reported axial mode forces $\chi(z,x,1,1)=0$ after orienting the first axis along the wave. This argument works even for an initialization mixing different hidden frequencies. The readout need only commute with the finite recurrence on the trajectories in question. If some modes cancel, only those actually reported impose equations.

The discriminant is
$$
 C^2-4AE=\frac{b(x-1)^2}{x^2}\left[m(x-1)^2+4x\right],\qquad m=b(1-4\delta)+4\delta.
$$
At axial phase $\pi$ the strict stability margin gives $1-m>0$. For $m\ne0$ the bracket has two distinct roots since its discriminant is $16(1-m)$. For $m=0$ it is $4x$, also not a square in $\mathbb C(x)$. Thus $P$ is irreducible over $\mathbb C(x)$ in $z$. If it were coprime to the monic recurrence, a Bézout identity over this field, after clearing denominators, would preclude common roots except at finitely many $x$. Consequently $P$ divides the recurrence over the fraction field. Even one visible branch on infinitely many axial phases forces both roots algebraically.

For $q\ne0$, $A$ has a nonzero root. A root shared with $E$ must satisfy $x^2=1$ by the two formulas. The value $1$ is impossible and $-1$ would require $q=1/4$, which gives $m=b+1/b-1\ge1$, violating stability. Therefore $A$ and $E$ are coprime in $\mathbb C[x,x^{-1}]$. The primitive polynomial $P$ must divide the monic recurrence in that Laurent polynomial ring by Gauss's lemma. But then $A$ divides 1, impossible since the only Laurent units are monomials with nonzero coefficient. This proves $\delta=0$.

For a fixed supercell, include the sublattices among the state coordinates. On the axial mode each supercell translation has a monomial multiplier in $x$. Sampling every $r$ ticks in a frame translating by $j$ axial cells replaces $z$ by $z^r x^j$. Substitution into the monic recurrence gives a polynomial whose leading coefficient is a unit, yielding the same contradiction. This covers finite periodic microsteps, static shifts of the reporting stamp, and moving spatial origins that preserve the original time slices.

## 3. Open patches and clocks that tilt the time slices

In three dimensions put $X=x_1 x_2 x_3$, $B=\sum_i b_i(x_i+x_i^{-1}-2)$. The full Laurent equation is
$$
 F=z+z^{-1}-2-B[1-2\delta+\delta(zX+(zX)^{-1})].
$$
For nonzero spatial wave vector the spatial transverse tensors from [the classification](Strip.md) realize these scalar roots. Multiplying by $z$ gives coefficients $1-\delta BX$, $-2-(1-2\delta)B$ and $1-\delta B/X$. When $\delta\ne0$, a common irreducible divisor of the extreme coefficients would divide $X^2-1$, as neither has a common factor with $B$. At $X=\pm1$ the function $B$ is nonconstant, as seen by fixing $x_2=\pm1$ respectively and $x_3=x_1^{-1}$. This rules out a common divisor. The discriminant cannot be a square in the fraction field. A Laurent polynomial square in that field has a Laurent polynomial square root by unique factorization. Restricting this square root to an axis contradicts the axial discriminant. Thus $F$ is irreducible in the full space-time Laurent ring. A finite recurrence vanishing on an open real phase patch is divisible by $F$ there. Indeed the same Bézout argument as above would otherwise make a nonzero spatial Laurent polynomial vanish on an open patch, impossible by varying one phase at a time.

Take a primitive integer clock covector $g$. It grades each translation monomial by its rank $g\cdot v$. A fixed finite local forward update on those layers has a recurrence whose greatest-rank part is a **single** monomial, since the time polynomial is monic. The greatest-rank parts multiply in a product because the Laurent ring has no zero divisors. Hence the greatest-rank part of $F$ must itself be a unit. This is necessary even if the circuit has extra hidden solutions. The argument needs an open visible patch for the tilted clocks.

This fails for the original tick and for **each of the three surviving clocks**. In full cells take $g=(6,5,-5,-5)$, or a spatial permutation. The short shift $(1,1,1,1)$ has rank one. The top rank six is attained by the pure time term $z$ and by $zX x_1$, $zX/x_2$, $zX/x_3$. All have nonzero coefficients if $\delta\ne0$. None cancels. Thus requiring a finite explicit linear wave simulator along even one such order removes the shift. A readout deadline by itself does not require such a simulator.

## 4. Why the choice of time still matters

An unrestricted change of slicing escapes this obstruction. For the calibrated [short-shift example](Shift.md) take $r=3t-i-j-k$ as time in full cells. The spatial coordinates $(t,j,k)$ on each slice give an integer bijection. If $Y$ is the new time multiplier and $U,V,W$ the three spatial multipliers, then
$$
 z=UY^3,\quad x_1=Y^{-1},\quad x_2=VY^{-1},\quad x_3=WY^{-1},\quad zX=UVW.
$$
The extreme terms in $F$ are now $UY^3$ and $U^{-1}Y^{-3}$. Therefore the scalar equation has an explicit six-slice finite update in either direction. One can apply it componentwise to curvature. This realizes all required plane waves and need not enforce every tensor constraint on arbitrary extra states.

For the parameters of [the example](Shift.md), on the unit circle the factor $1-2\delta+\delta(UVW+(UVW)^{-1})$ is between $3/4$ and $5/4$. When $UY^3=1$ the symbol is positive unless all $x_i=1$. When $UY^3=-1$ it is at most $-4+3(5/4)<0$. These extrema alternate six times. Thus all six roots for nonzero tilted spatial phase are distinct and unit. At the origin the scalar equation has the usual affine ambiguity, so this observation alone does not prove stability of arbitrary extra states.

For comparison, at $\delta=0$ the pure time shift is the unique highest term for the original ticks and for all three specified orders. Solving that scalar equation directly advances each curvature component by finitely many local operations from earlier layers. This construction reproduces all the desired free waves. It need not eliminate the extra unconstrained initial data of the scalar implementation.

The layer condition concerns the actual causal clock. It cannot be replaced by existence of some convenient time coordinate, a finite formal stencil, a fit on one finite box, or a bounded amount of information in a single apparatus. The [integer and rational checks](FreeCircuit.py) verify the discriminant identity and extreme monomial counts at the calibrated examples. The general divisibility and root arguments are written proofs.

## 5. A single localized wave under any one of the three orders

**[P]** In the same finite linear three-order class the need for a finite-dimensional simulator and a visible frequency band can both be removed. Instead require one nonzero free curvature history with finite support on each future layer of the chosen primitive integer clock. For a half-history start late enough to include the entire homogeneous recurrence from its first window onward. Any one of the three individual orders suffices to force $\delta=0$. This argument covers the original time too. [The tick bound](Pulse.md) is stronger there because it needs only a finite duration.

**Why a changing record might have this property.** Suppose a finite input choice has finite fan-out at each affected site. Suppose every transmission needed to make another local record depend on it strictly advances the same chosen integer clock. Then only finitely many descendants can occur at or below any fixed future rank, by induction on that rank. It is enough that a nonzero difference survives into a free window, after the last drive has cleared the equation. Neither an upper bound on link lengths nor a bound on the amount of data at a site is needed. Distinguish strict advance from weak monotonicity, which could permit arbitrarily long chains at the same rank. The ordering concerns the actual causal paths and local reports. A filing convention alone supplies no such restriction.

**Proof.** Choose integer lattice coordinates in which the first coordinate is the clock. This is possible by the integer Euclidean algorithm since the row is primitive. Each fixed curvature component lives on one coset, so take its own origin. Write $R$ for the Laurent polynomial ring over the complex numbers in the three layer translations. A finite profile on the layer is exactly an element of $R$.

Assume $\delta\ne0$. In the new coordinates the irreducible symbol of section 3 gives the recurrence
$$
 p_0 f_{n+d}+p_1 f_{n+d-1}+\cdots+p_d f_n=0,
 \qquad p(s)=p_0+p_1s+\cdots+p_ds^d .
$$
Here $s$ represents a backward tick. Multiplication by a monomial and inversion of a translation are units or changes of Laurent coordinates. Thus $p$ is irreducible over $R[s]$ since its constant term is nonzero and no factor $s$ is present. Its constant term is the greatest-rank part of the symbol after translating that layer to rank zero. With two or more distinct monomials this is a nonunit in $R$.

Form the formal series $G(s)=\sum_{n\ge0}f_ns^n$. The recurrence says $pG=L$ is a polynomial of degree below $d$. Work in the integral domain $D=R[s]/(p)$, using unique factorization. The class of $s$ is nonzero and is not invertible, because $D/(s)=R/(p_0)$ is nonzero. Truncating $G$ just before term $s^m$ shows that the class of $L$ in $D$ is divisible by $s^m$ for every positive $m$. No convergence assumption is involved.

For completeness, $D$ is Noetherian by the Hilbert basis theorem, localization and quotient. In this case one can also start with a polynomial ring over the complex numbers and adjoin an inverse variable with the relation $xx'=1$ for each layer coordinate. If a nonzero $L$ in $D$ were divisible by all these powers, the principal ideals generated by $L/s^m$ would form an increasing chain. At stabilization two successive terms would generate the same ideal. Cancelling the nonzero later term makes $s$ a unit, a contradiction. Hence $p$ divides $L$ in $R[s]$. Its degree forces $L=0$ and then $G=0$, contrary to the observed difference.

The obstruction applies whenever the leading layer contains several terms. Conversely, if that layer is a single monomial, solving for it gives a finite scalar update on layers. Extra constraints on tensor initial data may still matter. This last statement constructs a scalar implementation only.

## 6. Why averaging the clocks loses the test

Take a rational weighted mean of the three rows, with nonnegative weights $w_i$ summing to one. Weight $w_i$ belongs to the row with positive spatial entry on axis $i$. Before rescaling to primitive integers, the clock is
$$
 g=(6,5(2w_1-1),5(2w_2-1),5(2w_3-1)).
$$
The shift $S$ always costs one unit. Pure time reaches rank six. For a nonzero short shift the highest rank of a shifted spatial difference is $1+5\max_i |2w_i-1|$.

* **Any weight zero.** At least one shifted term ties pure time. No coefficient at these distinct offsets cancels. A single nonzero free response with finite support per layer excludes the shift by section 5.
* **All weights positive.** Pure time is the unique leader. Even the equal average, with primitive row $(18,-5,-5,-5)$, gives a finite scalar update. Its extremal ranks are 18 and $-18$, requiring 36 layers. The same conclusion holds for every strict interior blend. For the calibrated small shifts of section 4, each such scalar update has simple unit roots at nonzero layer frequency. If its primitive time entry is $a$, the phase of the original $z$ winds $a$ times. The same alternating signs at $z=\pm1$ give exactly $2a$ distinct roots, the entire width.

Thus an apparatus advancing all the individual clocks strictly would face the obstruction. A device advancing only an average might fail to advance an individual clock at all. No claim that the latter apparatus is physically allowed follows from the scalar construction.

## 7. Can all three clocks move forward or stand still?

**[P] The price of allowing ties.** Assume a finite drive produces a curvature difference at infinitely many distinct events. Outside a finite set it obeys the scalar equation above. Suppose each changed event can be reached from one of finitely many seeds by a finite path of influence. Each step preserves or increases all three integer ranks. Then for a nonzero shift, **for each pair of clocks, infinitely many changed events share the same pair of readings**. The readings can differ between the three pairs. With finite fan-out there must also be an infinite path along which that pair eventually stops advancing. The path need only lead to affected events by finite continuations. Its own intermediate records need not be the measured curvature.

**Proof.** Fix any two rows and use their sum divided by the common integer divisor as time. This lies on the boundary in section 6. Each individual rank is bounded below by the smallest seed rank for that clock. At a fixed sum only finitely many integer pairs are possible. If every pair of readings labelled only finitely many changed events, every layer would have finite support. The difference would still be nonzero arbitrarily far above the finite drive, contradicting section 5. An infinite set of events with a fixed pair of readings thus exists.

Choose paths from the seeds to these events. The tree of their prefixes has finite branching and unbounded depth. At each stage choose a child with unbounded remaining depth. On the resulting infinite path both selected ranks are nondecreasing integers bounded by the endpoint readings, hence both eventually stay fixed. In particular, it suffices to rule out such a path for **one** designated pair to remove the shift. No bound on the number of simultaneous reports over the entire grid is required. Only descendants of the finite intervention matter.

**Exact example.** For the equal-average scalar update of section 6, write $e_0$ for a time step, $e_i$ for a spatial step and $S=(1,1,1,1)$. Each input offset $v$ of $F$ other than the leading $e_0$ sends information along $e_0-v$. All three rank changes are nonnegative by section 3. Their sum is strictly positive. Fix the pair $i,j$ and let $k$ be the remaining spatial axis. The only transmission that leaves both readings fixed comes from $v=S-e_k$. It has displacement and weight
$$
 d_k=-e_i-e_j,\qquad
 (g_i d_k,g_j d_k,g_k d_k)=(0,0,10),\qquad
 a_k=\delta b_k.
$$
Indeed the top offsets common to those two rows are exactly $e_0$ and $S-e_k$. The coefficient of the latter in $F$ is $-\delta b_k$. Solving for the leading value reverses this sign.

Start the scalar update at zero with a single unit impulse in its output at the origin. To reach $m d_k$ every step must preserve both ranks, so only the repeated use of this one link contributes. The response is exactly $(\delta b_k)^m$. At $\delta=-1/24$ and $b_k=1/4$ the magnitudes start at $1,1/96,1/9216,1/884736$. A meter insensitive below one part in a thousand of the initial amplitude misses everything on this ray after the first step. The [calculation](FreeCircuit.py) checks the individual links and propagates the entire scalar response through total rank 40 without discarding small values.

This example shows the loophole even with three weakly increasing clocks. It supplies a scalar impulse response only. Joint timestamps can be shared by many sites. A pair of clocks is useful for this test only if it constrains actual paths for a single intervention. Neither a rounded timestamp nor the absence of a detectable tail establishes such a constraint.

**Further test.** [The return route](Relay.md) constructs the driven tensor solution and compares closed paths with unknown station delays. [Finite filters](Ray.md) and [a moving array](Array.md) address two ways the signal could be misread.
