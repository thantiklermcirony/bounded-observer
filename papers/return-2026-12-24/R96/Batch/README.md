# Can a ring recover which photons belonged together?

[R96 overview](../README.md) · [Earlier ring](../../R95/Ring/README.md) · [Recoil calibration](../../R95/Bridge/README.md) · [Signal model](../../R95/Signal/README.md) · [Replay](check.py) · [Results](results.txt)

**Usually yes under independent orientations. Sometimes even the entire sky cannot tell.** In the classical leading-memory model, a ring can reconstruct a finite batch from one summed step without resolving the individual emission times. The first possible pairing ambiguity with distinct recovered momenta occurs at three events. Section 4 constructs it for the actual R94 A and B energies, with identical individual outgoing four-momenta and different pairings.

## 1 · What the ring must retain

Assume a known number $n$ of decays at rest in the same frame, each into two noncollinear photons and one massive daughter. Use the same far-field viewing geometry for all events. All stations compare the two signed polarizations before and after the entire batch, with a common sky convention and corrected relative response. The events need not be time-resolved. The step approximation and the subtraction of background motion have the limits in [Signal](../../R95/Signal/README.md).

At $w=e^{i\phi}$ on a great circle measure

```math
Z(w)=\sum_{j=1}^n C_j\,Y_j(w)/w,\qquad
Y_j=4w(H_{zz,j}-iH_{ze,j}).
```

Each event uses its own parent mass as unit. A common unknown nonzero complex gain is allowed. In fact each $C_j$ can be different, provided it is constant over the ring for that event. This model excludes station-dependent unknown phases, different unresolved locations with appreciable parallax, nonlinear interactions between events and windowing that misses part of the step. A single event-independent rotation of polarization axes is harmless. Changing handedness without recording it is a different ambiguity.

Assume the projected azimuths of all $3n$ outgoing particles are distinct, no axial products and no photons in the ring plane. These conditions hold almost surely under independent uniform rotations of the specified noncollinear decays. The [R95 rational formula](../../R95/Ring/README.md) gives $Z=P/Q$ of type $(d,d)$ with $d=4n$, monic $Q$ and $d$ distinct surviving poles. Its two endpoint values are

$$
Z(0)=Z(\infty)=-2\sum_j C_j .
$$

* **Any $8n+1$ distinct stations** recover $Z$ by linear interpolation. The cross-difference of competing fits has degree at most $2d$, and coprimality fixes the normalized coefficients.
* **Any $8n-1$** suffice within the nonaxial model when the endpoint value $L$ is known. Fit $(Z-L)/w$ of type $(d-2,d)$.
* **Generic $8n$** suffice with unknown gain under one more condition, proved in §3. These counts are sufficient. They are not lower bounds.

## 2 · Read each momentum before pairing anything

Write $`R_b=\mathrm{Res}_b Z=P(b)/Q'(b)`$. The $n$ reciprocal conjugate pole pairs belong to the daughters. For an unpaired photon pole $b$, put $a=1/\bar b$. Then

$$
\widehat{\mathbf p}=\frac{(2\Re a,2\Im a,1-|a|^2)}{1+|a|^2},\qquad
C_j E=-\frac{(1+|a|^2)R_b}{8(b-a)} .
$$

The missing factor of $b$ compared with the formula for $Y$ comes from using $Y/w$. Take the modulus to recover $\tilde E=|C_j|E$, then $\tilde{\mathbf p}=\tilde E\widehat{\mathbf p}$.

**The daughter can be recovered independently.** Let its true energy be $z$, transverse momentum magnitude $p$, vertical momentum $h$, azimuth $\chi$, and $k=\sqrt{z^2-p^2}>|h|$. Its outer and inner poles are $b_\pm=e^{i\chi}(z\pm k)/p$. At either pole the R95 quadratic factors obey $B(b_\pm)=-2b_\pm(h\pm k)$ and $D'(b_\pm)=\mp2k$. Therefore

$$
\mp\frac{R_{b_\pm}}{2b_\pm}=C_j\frac{(k\pm h)^2}{k}.
$$

Set $s_\pm=\sqrt{|R_{b_\pm}/(2b_\pm)|}$. The two positive square roots determine

$$
\tilde k=\frac{(s_++s_-)^2}{4},\qquad
\tilde h=\frac{s_+^2-s_-^2}{4},\qquad
v=\frac2{|b_+|+|b_-|},\qquad
\tilde z=\frac{\tilde k}{\sqrt{1-v^2}} .
$$

The scaled transverse vector is $\tilde z v(\cos\chi,\sin\chi)$. Every reconstructed four-vector of one event carries the same positive multiplier $|C_j|$.

Assign two photons to each daughter, using every photon once. Require zero total three-momentum in each triple, matching phases of the three inferred complex factors, and any specified mass or gain conditions. With an unknown common gain, all reconstructed parent energies must be equal. Divide the triple by its summed energy to recover normalized four-momenta. A valid partition reconstructs the measured sum by linearity. Absolute mass and distance need additional calibration.

**Why pairing is generically unique.** A false triple involving two events contains two nonparallel vectors from one and a single vector from the other. Conditional on the first event, the last vector lies in their plane with probability zero. For three different events condition on the first two vectors, almost surely nonparallel. Again coplanarity has probability zero. There are finitely many candidates. Thus only true triples can close, even with unknown positive scale factors. A continuous joint orientation density also suffices.

There is a deterministic matching margin once the legs have been reconstructed. Let $g$ be the smallest norm of a false three-momentum sum. If every recovered spatial vector is within $\epsilon$ of its correct scaled value and $g>6\epsilon$, the true sums have norm at most $3\epsilon$ and every false sum exceeds it. This bound starts after pole recovery. It does not convert detector noise directly into a momentum error.

For two events, a changed assignment sharing one photon with the original daughter would require two identical scaled photon momenta. Swapping complete pairs would require identical scaled daughter momenta. With distinct momenta of each species neither is possible. The next case is different.

For three, any ambiguity with distinct momenta must exchange the photons cyclically. A daughter retaining its original pair would reduce the other two to the unique case above. A daughter sharing just one member would require a duplicate photon. Taking both members of another pair would duplicate a daughter. Thus each daughter must receive one photon from each other event. Label the three daughters by the edges of a triangle. The two photons exchanged in opposite directions between adjacent edges are $L_i,U_i$ at vertex $i$. Orient them so the two assignments on edge $(i,i+1)$ are $L_i,U_{i+1}$ and $U_i,L_{i+1}$. Closure forces the same spatial increment $\mathbf U_i-\mathbf L_i$ at all vertices. With a common gain the reconstructed parent energies are equal, so the increment is common in all four components. Section 4 realizes this condition.

## 3 · One fewer station with an unknown gain

Fix the true $P,Q$ above. Suppose $|Q_0|\ne1$, where subscripts denote ascending coefficients. This additional condition is generic under independent rotations. The daughter root products have unit modulus. For the two photons in one event the product modulus is one exactly when the two vertical direction cosines sum to zero. For a fixed noncollinear shape this product varies nontrivially under rotation. The full product therefore hits one with probability zero.

In a competing physical batch with fewer than $d$ surviving finite poles, $Z$ is still bounded at zero and infinity by momentum conservation. In particular an axial product contributes a constant to $Z$. Such a competitor has both reduced degrees below $d$. Full degree requires all massive pairs and the endpoint identity.

Use $2d$ distinct unit-circle stations, $W(w)=\prod_j(w-w_j)$. A lower-degree competitor with both degrees at most $d-1$ is impossible by the cross-difference test. A physical full-degree competitor $N/H$ has monic denominator, the same endpoint equality within its own fit, and $n$ massive reciprocal pairs. As in the [single-event octagon](../../R95/Ring/README.md),

$$
NQ-PH=cW,\qquad c=N_d-P_d .
$$

For $c\ne0$, comparing constants and reducing modulo $Q$ gives

```math
H_0 Q_0=W_0,\qquad H=Q+cA,\qquad
A\equiv-W/P\pmod Q,\quad \deg A<d,\qquad
c=(W_0/Q_0-Q_0)/A_0.
```

If $A_0=0$ the constant constraint is impossible since $|Q_0|\ne1$. Otherwise there is only one alternate denominator. For $J^\sharp(w)=w^d\overline{J(1/\bar w)}$, a physical alternative requires $\deg\gcd(H,H^\sharp)\ge 2n$. This is a polynomial rank condition on the Sylvester matrix, whose nullity is the gcd degree. The following argument shows it generically fails.

1. Replace each conjugate station parameter $\bar w_j$ in the conjugated coefficient formulas by $1/w_j$. This is an identity on the unit circle. Both denominator formulas are now rational in independent station positions. To show a rank minor is generically nonzero on the circle it suffices to exhibit one complex specialization where it is nonzero. Indeed a polynomial vanishing on the whole product of circles is identically zero, by applying the univariate identity successively.
2. The roots of $Q$ and $Q^\sharp$ have exactly $2n$ common elements. Choose one such root $r$. As an algebraic specialization only, take the roots of $W$ to include their entire union except $r$. This uses $6n-1$ slots. Choose the remaining $2n+1$ freely, avoiding the true roots and zero. This evaluates the coefficient formulas, never a physical sample at a pole.
3. The remainder $A$ vanishes at every root of $Q$ except $r$, so is a nonzero multiple of $Q/(w-r)$. Thus $H$ moves only $r$, to $rW_0/Q_0^2$ by its constant coefficient. In the formally conjugated calculation the roots of the station polynomial are $1/w_j$ and its constant is $1/W_0$. The conjugated $Q$ loses only $1/r$. Reversing the result to form $H^\sharp$ moves the root $r$ to $rW_0\bar Q_0^2$.
4. The two new locations differ because $|Q_0|\ne1$. Choose the free product $W_0$ to avoid any further collision. Both remainder constants are nonzero, and the gcd now has degree $2n-1$. Thus the required rank deficiency is exceptional after clearing denominators.

This proves the claim for generic station positions for each such fixed batch. It gives no universal guarantee for every regular polygon or finite precision.

## 4 · Exact R94 ambiguity with every pole present

Use energy and momentum units $1/25$ of the parent, so the parent mass is 25 and the daughter mass $25/4$. Define three lower photons $L_i=(e_i,\mathbf l_i)$ with $e_i=6+i$, $i=0,1,2$. Define three upper photons $U_i=L_i+(1,\mathbf d)$. Use cyclic indices.

| Grouping | Three pairs | Energies, unordered within each pair |
|---|---|---|
| A | $L_i,U_{i+1}$ | (6,8), (7,9), (7,8) |
| B | $U_i,L_{i+1}$ | (7,7), (8,8), (6,9) |

Because $L_i+U_j=U_i+L_j$, the paired four-momentum and hence the daughter are identical on every edge of the cycle. The remaining question is whether the six null conditions and three equal daughter masses are jointly possible.

Put $x=|\mathbf d|^2$. The spatial Gram matrix $G$ of $(\mathbf l_0,\mathbf l_1,\mathbf l_2,\mathbf d)$ is specified by

$$
G_{ii}=e_i^2,\quad G_{33}=x,\quad
2G_{i3}=2e_i+1-x,\quad
2G_{ij}=(24-e_i-e_j)^2-625/16-e_i^2-e_j^2-2(e_i+e_j+1)+x
$$

for distinct $i,j<3$. These entries impose the required shells. Its determinant satisfies

$$
16384\det G=1024x^4-323968x^3+18436260x^2+671954663x-17097958604 .
$$

This polynomial changes sign between $18.77505964$ and $18.77505965$. The principal block on indices $0,1,3$ is positive definite at both 18 and 19, hence throughout by affine dependence. At a root the remaining scalar Schur complement is zero. Thus the matrix is positive semidefinite of rank three, giving actual spatial vectors. All product energies are positive.

The [exact arithmetic replay](check.py) verifies the quartic by five rational evaluations. For each of the 36 pairs of outgoing vectors the squared cross product exceeds 300 at both endpoints. It is a constant minus the square of an affine function, hence remains positive between them. The nine directions are therefore pairwise nonparallel. A generic ring sees all twelve poles. Still, with equal event gains **the full summed memory on every regular line of sight agrees for A and B**. Even an exact list of the individual outgoing four-vectors would be insufficient. Independent rotations usually break this coordinated arrangement.

## 5 · Which population experiment?

The counterexample uses all three rows exactly once in a common window. Without event tags, an independent binary photon detector then has blank probability equal to the product of all six single-photon miss probabilities. Under filter I detecting only level 6 at 80%, both tables give $1/5$. Under filter II detecting 6 and 9 at 40% each, both give $9/25$. Comparing filters without specifying the event-count law can mislead.

For three independent uniform row draws with replacement, filter I gives $(11/15)^3$ for either table. Filter II gives $(11/15)^3$ for A and $(59/75)^3$ for B. Both experiments differ from averaging the tensor over all rotations before fitting. That average vanishes by rotational symmetry. The reconstruction uses one realized angular pattern.

## 6 · Replay and conditioning

Run **python -B check.py** with NumPy. For $8n$ slightly perturbed stations the replay solves the endpoint quadratic and selects by approximate reciprocal pairing. It tests 19 additional angles. The longer $8n+1$ solver uses a different method. Subtract one reference value and divide by $w-w_0$. The result $g$ is strictly proper with the original poles. At disjoint sets of $d$ remaining nodes $s,t$ form matrices

$$
L_{st}=\frac{g(s)-g(t)}{s-t},\qquad
S_{st}=\frac{s g(s)-t g(t)}{s-t}.
$$

Each term $r/(w-b)$ gives $-r/[(s-b)(t-b)]$ in $L$ and $b$ times this in $S$. The two Cauchy matrices are invertible for distinct nodes and poles, so the eigenvalues of $L^{-1}S$ recover the poles. Residues follow by linear least squares. The replay uses greedy reciprocal pairing and checks all disjoint photon assignments by momentum error.

In [160 simulated trials per batch size](results.txt), half with independent complex gains, all clean cases recovered all scaled four-vector components within 0.01 after relabeling. Adding independent Gaussian noise of standard deviation $10^{-8}$ per real component of $Z$ left 160, 153 and 116 successes for one, two and three events. The median condition number grew from about 154 to 1.9 million. These are solver examples, without a physical noise calibration. Unknown event counts, identical repeated sources, angular averaging and coincident or unresolved poles obstruct stronger claims.
