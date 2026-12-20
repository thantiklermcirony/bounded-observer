# Three clocks permit a reversal of the dispersion sign

[Four-clock proof](ORDER.md) · [Sky test](DISPERSION.md) · [Direct checks](Shift.py) · [Run](Shift.txt)

**Counterexample.** Drop one of the four forward orders. There is a finite linear law on the very same fields that passes the remaining three, reciprocity, conservation, gauge invariance and stability of every vacuum curvature mode. It preserves the constant response and leading wave speeds. It can give opposite quartic signs for waves travelling in opposite directions. A second field is unnecessary.

This result establishes the cost of dropping any one of these four orders, by the corresponding spatial sign flips. It does not rule out differently chosen triples with additional physical structure.

**Subsequent test.** [The pulse argument](Pulse.md) rules out this example under additional hypotheses on propagation in the stated ticks. A stable local equation alone does not guarantee a finite update.

## 1. A one-step change

Use the convention of [the order proof](ORDER.md) with $\alpha=(2,1,1,1)$. Drop the all-positive row and let $S$ translate by $v=(2,2,2,2)$ in doubled coordinates, sampling at the position plus $v$. Define
$$
 B=-1+\varepsilon(2-S-S^{-1}),\qquad |\varepsilon|\le1/16,\qquad
 W^{ij}=B H_{i0,j0}+\sum_{a=1}^3H_{ia,ja}.
$$
A repeated alternating index makes the corresponding term zero. The spatial term $H_{i0,j0}$ has only spatial differences. Its maximum absolute rank under any surviving clock is 10. The shift has rank 2 there. The deadline of 12 therefore holds. The shifts commute with the differences. The symmetric combination of opposite shifts is self-adjoint. All conservation, gradient and reciprocal work identities survive. On uniform curvature $B$ acts as $-1$.

For a unit $h_{11}$ at $(2,2,2,4)$ the response $W^{22}(0)$ is $\varepsilon$, by the $-d_3^2h_{11}$ term in $H_{20,20}$. The omitted rank is 52. This is a finite direct violation with a single tap on the record.

## 2. All formal vacuum modes remain bounded

For scalar $b\ne0$ use $p=(b,1,1,1)$. Trace reversal in [the Ricci formula](ORDER.md) gives
$$
 b R_{ij}=-p_i p_j W^{ij}+\tfrac12\delta_{ij}p_i\sum_a p_a W^{aa}.
$$
Both sides are polynomials in $b$, since the single inverse in $R$ is cancelled. The identity thus holds after substitution of the commuting operator $B$ without ever dividing by it. In vacuum the gradient cancellation in the Ricci equation yields
$$
 (d_0^2+B\sum_{i=1}^3d_i^2)K=0 .
$$
Indeed the coefficients of the Ricci contraction after multiplication by $b$ are $(1,b,b,b)$. Expansion gives the displayed operator applied to $h$ equal to a symmetrized gradient. Applying $K$ kills that gradient.

For real spatial phase $k$ put $s=\sum k_i$, $\ell=4\sum\sin^2(k_i/2)$. Use time multiplier $\exp(-\mathrm i\omega)$ so that positive $k_i$ describes travel in the positive direction on the small positive-frequency branch. The real symbol after reversing its overall sign is
$$
 4(2-2\cos\omega)+\ell[-1+\varepsilon(2-2\cos(s-\omega))].
$$
When $0<\ell\le12$ its value at zero is at most $-3\ell/4$ and at $\pi$ at least $16-12(5/4)=1$. Periodicity provides two distinct roots on the unit circle, one in each open half. This is a Laurent polynomial of degree one with conjugate extremes. The sign change ensures it is nonconstant. These are all its roots and both are simple. Thus every formal curvature history at this frequency is bounded. At zero spatial frequency the spatial entries of the multiplied Ricci equations force the second time differences to vanish, so the actual homogeneous curvature is zero.

## 3. A reading that changes sign

Let $q$ be physical wave number times the common spacing $a$, let $n$ be the incident unit wave vector, and set $k_i=q n_i$. A tick lasts $a/(2c)$. Expanding the symbol through degree four at $2\omega=q+O(q^3)$ gives
$$
 4\omega^2=q^2-\frac{q^4}{12}G_\varepsilon(n)+O(q^6),\qquad
 G_\varepsilon(n)=\sum_i n_i^4-\frac14+12\varepsilon\left(\sum_i n_i-\frac12\right)^2 .
$$
For example $4(2-2\cos\omega)=4\omega^2-\omega^4/3+O(\omega^6)$ and the shift term contributes $\varepsilon q^4(\sum n_i-1/2)^2$ on the left. In the physical interpretation of [the sky test](DISPERSION.md), the coefficient is $A_4=-G_\varepsilon(a/\hbar c)^2/12$.

At $\varepsilon=-1/24$ the positive axial wave has $G_\varepsilon=5/8$ and the negative axial wave has $G_\varepsilon=-3/8$. These are actual transverse waves. Taking only the off-diagonal spatial entry on the other two axes reduces the full equation to exactly this scalar symbol. The sign is reversed at fixed positive frequency convention. The leading speeds agree. The difference is at finite wavelength.

**What this changes.** The negative sign in every direction is a prediction of the four-order model if its grid is physical. Three of those clocks and stability alone allow more. The sky analysis retains the original comparison. A test of the alternative would also need the preferred spatial direction, the motion of the grid relative to the detector and a model of source and propagation effects. This example does not imply that such a preferred direction exists.


## 4. What the three clocks still fix

The [full classification](Strip.md) proves why the short shift matters. A first search restricted to translations with rank exactly zero would return no stable extra terms. The surviving one uses two units of spare rank. Under the linear finite assumptions it is the sole extra coefficient after stability. In the calibrated cubic case the two axial coefficients differ by $24\varepsilon$ in the order negative direction minus positive direction. A sufficiently precise comparison of waves sent in opposite directions can thus replace the omitted clock as a test for the extra coefficient, conditional on the same registration and physical propagation model.
