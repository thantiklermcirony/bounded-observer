# Five laboratories can agree on durations without sharing a clock

**Daniel John Murray · Bounded Observer · R389 · 29 December 2026 · Written proof and finite certificates**

[Earlier exchange experiment](../Draft-R388/Three.md) · [What can stay invisible](../Draft-R388/Motion.md) · [Exact checks](patches.py) · [Output](patches.txt)

Suppose every pair of laboratories can reproduce just **one** common kind of two-state system. Each laboratory can compare its own systems by exchange. There is no clock present everywhere, no common spin direction and no record of simultaneous events at different laboratories. Every laboratory, considered alone, can miss a steady field shared by its systems. Even a pair of laboratories has no way to set its relative time scale from its one shared kind.

In the model below **five laboratories together can generically recover all their tested durations up to a single overall unit**. Four can fail continuously, even with perfect local records. In one version with five laboratories the comparisons also recover all the individual energy splittings up to that same unit. The distinction turns on whether signs can be chosen consistently around loops.

The physical input doing the work is reproducibility of a splitting at the two ends of each link. A universal time dilation affecting every local system alike can still hide in that input. The construction recovers neither simultaneous events nor spacetime distance.

## 1. What the observers have

At each laboratory $p$, each locally available kind $e$ is a qubit with a fixed traceless Hamiltonian $H_{pe}=\mathbf h_{pe}\cdot\boldsymbol\sigma$ in units $\hbar=1$. Scalar energies play no role. The splitting is $2|\mathbf h_{pe}|$. The vector coordinates come from the Pauli algebra. They specify no positions or directions in physical space.

Each edge $e=pq$ of a connected graph names a different kind available at its two ends. The comparison hypothesis is

$$
|\mathbf h_{pe}|=|\mathbf h_{qe}|.
\tag{1}
$$

Only this equality for each kind is assumed. The magnitude is unknown. There is no transported reference for what counts as a positive field. Exchanges between kinds **within** a laboratory have a fixed identification of their state spaces.

A local waiting instruction $u$ gives an unknown duration $t_p(u)$, common to the kinds there, repeatable, positive and strictly increasing for the positive settings used. It may be nonlinear and differ arbitrarily between laboratories. Each experiment starts with two independent maximally mixed systems. Read their exchange sign, wait under the two generators, and read the sign again. The joint mean of the sign product for kinds $e,f$ at the same station is

$$
R_{ef}(u)=\frac14\left|\mathrm{Tr}\left(e^{it_p(u)H_{pe}}e^{-it_p(u)H_{pf}}\right)\right|^2 .
$$

This is the [two-carrier identity](../Draft-R388/Three.md#2-two-carriers-and-three-delays). Independent trials estimate these means. Only the instruction has to recur across the local experiments.

Use the short branch $t_p(u)|\mathbf h_{pe}|<\pi/4$ for every observed kind and setting. This is a real prior bound on all candidate descriptions. Without a branch guarantee, isolated returns can hide whole turns. The exact theorem treats probabilities as known. Section 6 gives a finite rejection test with explicit error control in the collinear class.

## 2. Is a common local axis an extra assumption?

For each positive delay compute

$$
\theta_{ef}(u)=\arccos\sqrt{R_{ef}(u)} .
$$

At a fixed laboratory, suppose the angles at **four different delays** each form the distances of points on a line, with at least three distinct points. This can be tested by choosing two maximally separated endpoints and checking all distances as absolute differences of the distances to the first endpoint. No relative spacing of the four delays is specified.

**Local lemma.** In this branch the test forces the traceless generators to lie along one axis through zero. Conversely such a family, with three different fields, passes.

Here is the reason. Write $r_j=|\mathbf h_j|$ within this laboratory. The unit quaternion of the propagator is

```math
q_j(t)=(\cos r_jt,\ \sin(r_jt)\,\mathbf h_j/r_j),
```

with its continuous value at zero. The trace formula gives $R_{jk}=(q_j\cdot q_k)^2$. The dot products are positive by the short branch. Hence $\theta$ is the spherical angle of these unit vectors. Equality of a longest angle to the sum of the other two places three distinct vectors on a common great circle. For example, resolve the two endpoint vectors into components along and perpendicular to the middle one. The cosine addition formula forces their perpendicular components to be antiparallel. Thus the three quaternion columns have rank at most two. Distinct fields stay distinct on this branch.

Choose any triple of different fields. Rank three of their spatial columns $\mathbf h_j$ is impossible by the nonzero sine factors. If one field is zero, rank two of the remaining directions already contradicts the quaternion rank. Otherwise, suppose the three fields have rank two. Let $c$ span their one-dimensional space of linear relations. Scaling each quaternion by $r_j/\sin(r_jt)$ shows that at all four settings

$$
\sum_{j=1}^3 c_j r_jt\cot(r_jt)=0 .
\tag{2}
$$

Group equal radii and add their coefficients. If every grouped coefficient vanishes, a repeated pair would have to be identical or three distinct equal-length fields would be affinely collinear. The latter is impossible since a line meets a sphere in at most two points. So there are $k$ nonzero groups with $1\le k\le3$.

For clarity, (2) can have **at most $k$** positive roots on this branch. Write $z=t^2$. The expansion $x\cot x=1-\sum_{n\ge1} b_n x^{2n}$ has positive $b_n$ for $|x|<\pi$. Indeed the differential equation $x y'=y-y^2-x^2$ gives $(2n+1)b_n=\mathbf1_{n=1}+\sum_{a+b=n,\ a,b\ge1}b_a b_b$ and the nearest nonzero poles are at $\pm\pi$. Put $M(v)=\sum_j c_j (r_j^2)^v$. Its grouped form has $k$ distinct positive bases, so it has at most $k-1$ distinct real zeros. Divide by one exponential, differentiate and apply Rolle's theorem inductively. The signs of $M(0),M(1),\ldots$, ignoring zeros, thus change at most $k-1$ times. The coefficients of (2) in $z$ are $M(0),-b_1 M(1),-b_2 M(2),\ldots$, with at most $k$ changes. A convergent real power series with $s$ sign changes has at most $s$ distinct positive zeros in its convergence interval. When $s>0$, choose $\eta$ strictly between the exponents at the first change. The series $z^{1+\eta}(z^{-\eta}f(z))'$ has one fewer change. Rolle's theorem and induction prove the bound. This excludes four roots in (2).

Every triple of distinct fields therefore has rank at most one. This proves the lemma. Four settings are a sufficient test. No claim of minimality is needed.

## 3. The equations between laboratories

Choose a local axis only for the proof. Denote the signed fields along it by $h_{pe}$. The measured angles reduce to $|h_{pe}-h_{pf}|t_p(u)$. At laboratory $p$ choose local endpoint kinds $l,r$ at maximum separation. Define

$$
q_p(u)=\theta_{lr}(u),\qquad y_{pe}=\frac{\theta_{le}(u)}{q_p(u)} .
$$

The coordinates $y$ are independent of $u$ and run from zero to one. The unknowns are precisely a nonzero signed slope and an intercept at each laboratory,

$$
h_{pe}=a_p y_{pe}+b_p,\qquad
t_p(u)=q_p(u)/|a_p| .
\tag{3}
$$

Reversing the local axis changes both signs. The intercept is a common field, **not** a clock origin. It drops out of all the local angles. It also commutes with the local laws and every exchange.

Now choose an arbitrary orientation of the graph edges and try signs $`\sigma_e\in\{1,-1\}`$. Each trial is just a homogeneous linear system

$$
a_p y_{pe}+b_p=\sigma_e(a_q y_{qe}+b_q),\qquad e=pq .
\tag{4}
$$

A solution with all slopes nonzero, obeying the branch bound, realizes all the records satisfying the local equations by (3). Conversely every admissible account must appear. Sign changes at vertices multiply all incident signs by $-1$ without changing the inferred time units. Set the signs on any spanning tree to plus, starting from its root. Only the remaining signs need be tried. This exhausts the cases even when a splitting vanishes.

A sign assignment is **balanced** if its product around every cycle is positive. Then all signs can be switched to plus. Unbalanced signs concern relative field orientations within exchange comparisons. They carry no claim about spatial curvature.

## 4. Why five can succeed where four fail

Take a complete graph on five laboratories. Each uses four local kinds and compares all six pairs. There are ten kinds overall, with exactly one shared kind between any two laboratories. By “generic” we mean outside a finite union of zero sets of nonzero polynomials in the ten edge magnitudes. Fix any actual orientation choices. Exact degeneracies remain testable directly with (4).

**Theorem.** For generic nonzero splittings all admissible explanations give the same ratios $|a_p|/|a_q|$. This works for every underlying sign pattern, including unbalanced ones. In the unbalanced case the individual field magnitudes are also determined up to one common factor.

**Proof.** Use a generating solution of (3) for the argument. At each edge take the signed fields at its ends to be $x_e$ and $\rho_e x_e$ in the chosen edge order. Every alternative has fields $A_p h_{pe}+B_p$ with $A_p\ne0$. The new durations therefore equal the old ones divided by $|A_p|$. Write $L_\tau$ for the ten by five matrix with edge row $e_p^\top-\tau_e e_q^\top$, where $e_p$ is the coordinate vector of station $p$. Equation (4) becomes

```math
[\,\mathrm{diag}(x)L_{\sigma\rho}\ \ L_\sigma\,]
\binom{A}{B}=0 .
\tag{5}
```

The column ranks of row subsets of a signed incidence matrix are unchanged by switching signs at vertices, since this multiplies rows and columns by signs. Each block can be switched separately for tests of its minors. The rank of a connected signed incidence matrix is four for a balanced pattern, five otherwise. Its kernel values must propagate by the edge signs, so a negative cycle forces all to zero.

Expand the ten by ten determinant in (5) along its first five columns. Choosing five rows $R$ for those columns gives a term, up to sign,

$$
\prod_{e\in R}x_e\ \det L_{\sigma\rho}[R]\ \det L_\sigma[R^c].
$$

Different row choices yield different monomials. Hence any one nonzero term certifies full rank generically. The same argument works on smaller square minors with the corresponding number of rows per block.

Here are all cases.

1. **Both blocks unbalanced.** The finite certificate below gives full rank generically except when the two sign classes agree and can be switched to a single negative edge. In that exception $\rho$ is balanced. Switch the actual signs to all plus and the proposed signs to one negative. The nine positive edges already force $A$ and $B$ each constant by the spanning-tree argument below. The exceptional edge then requires the alternative field on it to be zero. This does not change the scale ratios.
2. **One block balanced.** The generic rank is nine. An unbalanced complete signed graph contains a negative triangle, since all cycles are sums of triangles. Take its three edges and attach the two remaining vertices by one edge each to different triangle vertices. This gives five independent rows of the unbalanced block. The complementary five edges are connected, so four of them give a tree for the balanced block. A nine by nine minor is generically nonzero by the same expansion after removing one redundant balanced column. If the first block is balanced, the only freedom is $A$ in its one-dimensional kernel, giving equal absolute slopes and $B=0$. If only the second block is balanced, $A=0$ and there is no admissible solution.
3. **Both blocks balanced.** Switch both actual and proposed signs to plus. Two edge-disjoint spanning trees suffice to give rank eight generically. Remove one column per block. A four-row incidence minor on a tree has determinant $\pm1$, by peeling leaves. Two disjoint trees therefore give a nonzero monomial in an eight by eight minor. Such trees exist even after deleting one edge. For example after deleting 34, take the paths 3–0–1–2–4 and 1–3–2–0–4. The freedom is exactly a common $A$ and a common $B$.

The first case uses a reproducible finite combinatorial proof. Set the four signs incident on station 0 to plus in each block. This leaves $2^6=64$ classes, one balanced. In each unbalanced class visit the 252 five-edge subsets. A subset is nonsingular precisely if **every** connected component, including isolated vertices, has a negative cycle. This follows from the kernel argument above. For each ordered pair of classes check whether one qualifying subset has qualifying complement for the other class. The [certificate](patches.py) uses integer comparisons only.

| Classes of the two unbalanced blocks | Cases | Complementary nonsingular rows |
|---|---:|---|
| Different | 3,906 | At least 24 choices in every case |
| Same, with no single-negative representative | 53 | Present in every case |
| Same, switchable to one negative | 10 | Absent in every case |

These counts and the case split prove the theorem. The finite proof has not been formalized in Lean. On a larger complete graph, apply it to overlapping sets of five stations. Common stations tie the scale factors. This is also a sufficient construction on networks covered by a connected chain of such groups.

**What the loop can reveal.** If $\rho$ is balanced, a small common shift of every signed field in a consistent orientation keeps all data unchanged. The short-branch inequalities remain strict for small shifts. If $\rho$ is unbalanced, only the first-block-balanced case can work generically. Every intercept $B_p$ vanishes. A steady field that each laboratory could hide independently is then fixed by the overlapping comparisons, up to the common unit. The proof never assumes anyone can transport an axis around a loop.

### Four laboratories can disagree continuously

On four stations 0 through 3 take the six signed fields, in edge order 01, 02, 03, 12, 13, 23, to be $2,3,5,11,19,31$, equal at both ends. Replace the local fields by $A_p h_{pe}+B_p$ using

| Station | $A_p$ | $B_p$ |
|---|---:|---:|
| 0 | 35 | −202 |
| 1 | 7 | −146 |
| 2 | 7/2 | −215/2 |
| 3 | 1 | −32 |

The opposite ends agree on all edges except 23, where they are $1$ and $-1$. All splittings therefore agree. Divide each local delay by its new slope. Every local exchange probability agrees with the first model at every matching instruction, yet the inferred ratios of durations change. For sufficiently short settings both descriptions lie within the branch. The sign class with just this negative edge has a second solution with $A_p=1$, $B_p=-31$ everywhere. Interpolating near the displayed solution gives continuous ambiguity. The six constraint rows have rank six here, and the slope projection of the kernel has rank two. These ranks and nonzero slopes persist for generic nearby magnitudes. With externally coherent orientation, the all-positive class alone would already admit two disjoint spanning trees on four stations. Allowing only reproducible **magnitudes** has a real cost.

## 5. A concrete test of the matching premise

Use magnitudes $2,3,5,11,19,31,47,73,101,151$ in edge order 01, 02, 03, 04, 12, 13, 14, 23, 24, 34. Take positive signed fields except for the appearance of kind 12 in laboratory 1. The [exact solver](patches.py) finds just one admissible sign class from the normalized local tables. The scale factors $|a_p|$ are in the ratios

$$
9:66:98:146:140.
$$

A separate test of the angle conversion uses different nonlinear delays $(k+0.1(p+1)k^2)/5000$ for settings $k=1,2,3,4$ at stations $p=0,\ldots,4$. The inversion does not receive those functions. It recovers the actual delays up to the choice of global unit. All calculations are synthetic.

Change the local field of kind 02 in laboratory 0 from 3 to 4, keeping its partner at 3. Every station still gives perfect local line data. **All 64 global sign classes now fail.** The same corruption in the all-positive starting example has a surviving explanation with a different sign class. Hence this test can reject incompatibility, but a pass does not certify the physical cause of the rates.

## 6. Separating error from incompatibility

Here is a conservative rejection certificate for the **collinear** class. It does not infer exact collinearity from noisy equality. Let $\widehat M_\sigma$ be a measured design matrix for (4), in the normalized $y$ coordinates. Use all columns except in the all-positive sign class, where we remove the always invisible common shift by fixing $b_0=0$. This subtraction is harmless for a rank obstruction even if it would change the branch bound. Suppose every matrix has a left inverse $D_\sigma$. Put $`C=\max_\sigma\|D_\sigma\|_\infty`$, with the maximum absolute row sum norm. If every coordinate has error bounded by $\epsilon<1/(2C)$, no table within the bounds fits. Indeed each row changes in at most two slope entries. A putative nonzero null vector $v$ for the true table would satisfy

```math
\|v\|_\infty \le 2C\epsilon\|v\|_\infty .
```

The corrupted example has such a certificate for every entry perturbation of magnitude strictly below $2021/39390070$ using exact rational elimination. This is a sufficient radius. No optimality is claimed.

For a finite experiment, estimate $L$ sign-product means at one common instruction per laboratory from $N$ fresh independent repetitions per mean, clipping the estimates into $[0,1]$. Taking $N\ge2\log(2L/\delta)/\eta^2$ bounds all mean errors by $\eta$ jointly with probability at least $1-\delta$. Then all angle errors are at most $h=\pi\sqrt{\eta}/2$, since $|\cos^2 x-\cos^2 y|\ge\sin^2(x-y)$ for $x,y\in[0,\pi/2]$. Choose the apparently most separated endpoints at each laboratory. When the gap between the largest and next largest measured angle exceeds $2h$, the endpoints are certified. For minimum measured endpoint span $q>0$, the normalized coordinate error is at most $2h/q$ by taking the ratio and using that the true numerator is at most its denominator. If the endpoints or the inverse margin are unresolved, report the test as inconclusive. The resources can be large. A failure of the hypothesis can also arise from a wrong branch, varying laws or inaccurate exchange operations.

## 7. What the common unit leaves open

All inferred durations are **intervals**. No epoch was observed. A common multiplier survives by multiplying every generator and dividing every duration by the same factor. Moreover a site-dependent factor applied to *all* the fields at a station can be absorbed into the local delay map. Data alone cannot distinguish such a universal change in local matter from a change in how that station measures time. Condition (1) is where this freedom is restricted. This is a test of shared rate standards, with no derivation of a gravitational redshift or metric. Even after recovering duration ratios, an unknown one-way delay can trade against a shift of the receiving clock's origin. Extra physical information is needed for simultaneity and propagation.

For background on affine patch alignment see [Gortler, Gotsman, Liu and Thurston](https://arxiv.org/abs/1011.5553). The incidence-minor argument is related to [Whiteley's work on unions of graphic matroids](https://doi.org/10.1137/0401025). The comparison here uses exchange probabilities, allows unrelated local time parametrizations, and retains independent sign choices on overlaps. Compare the distinct [event-stream question](../Draft-R376/Sharing.md) and [local exchange classification](../Draft-R388/Motion.md). No priority or experimental confirmation is claimed.
