# Can two species exchange a clock tick without gravity learning which one carried it?

[Overview](../README.md) · [R90 recovery](../../R90/README.md) · [Replay](check.py) · [Results](results.txt)

**Perfect clocks made separately from each species can coexist with complete loss of a phase shared between species.** The missing test moves one excitation coherently from one material to another while keeping the ordinary stress profile fixed. An unobserved field that can distinguish the allocations destroys part of the relative clock signal.

This gives a conditional route to a shared source law. In a local linear model in four spacetime dimensions, ten matched stress profiles fix equality of the species responses. Requiring a conserved response on eleven profiles of a single balanced mixture then leaves

$$
S=g\sum_s T_s .
$$

Here $T_s$ are the supplied matter stresses and $S$ is the source tensor coupled to the tested metric variables. The argument assumes neither an isotropic response nor equal coupling constants. It requires **new physical hypotheses** about which clocks remain recoverable, which metric modes can record them, and how a source depends on stress. Even $g=0$ survives. The calculation does not derive field equations for the metric.

## 1. A joint clock at fixed energy

Put two matched modes of species $s,t$ in the same laboratory. Use exactly one excitation, with two orthogonal allocations $|s\rangle=|1,0\rangle$ and $|t\rangle=|0,1\rangle$. Match their energy gap and their complete ordinary stress profile $T$. The two clock readings are

$$
|+\rangle=(|s\rangle+|t\rangle)/\sqrt2,\qquad
|-\rangle=(|s\rangle-|t\rangle)/\sqrt2.
$$

These are the launch and opposite phase of the two-level R90 relational clock. They belong to one total-energy sector. Each individual mode has the same reduced state for either sign. Coherent preparation and comparison across the species are necessary. If other conserved charges differ, supply compensators with identical net charges and include **their** stresses in the comparison, or omit this species pair.

Allow the geometric source vectors for the two alternatives to be $S_s(T),S_t(T)\in\mathbb R^m$, after subtracting any common background. Their difference is $\Delta$. A finite field register has orthogonal labels $r$, calibrated real profiles $x_r$ dual to the source coordinates, and initial state $\sum_r\sqrt{p_r}|r\rangle$, $p_r>0$, $\sum p_r=1$. Use the fixed interaction

$$
U|a,r\rangle=e^{-i x_r\cdot S_a(T)}|a,r\rangle,\qquad a=s,t.
$$

This is the exponential of a diagonal Hermitian interaction. It preserves both bare energy labels with a degenerate field register and dimensionless integrated phases. The same term produces a phase on the material at fixed field and a relative phase on the field at fixed material. Interpreting its coefficient as an **active** gravitational source requires precisely that common interaction, or an independent reciprocity calibration. A passive response to a dial alone cannot identify the active source.

The register and all its purifications are inaccessible during decoding. There is no indication of $r$ in a port, launch time or detector control. Use one binary measurement for the two sign preparations and count all trials. On tracing over the field the off-diagonal component of the clock is multiplied by

$$
C=\sum_r p_r e^{-i x_r\cdot\Delta}.
$$

The two resulting density matrices differ by a matrix with off-diagonal entries $C,\bar C$ and zero diagonal. Its eigenvalues are $\pm |C|$. A binary effect maximizes the difference of its yes probabilities by projecting onto the positive eigenspace. Thus the optimal equal-prior error is

```math
e_*=\frac{1-|C|}{2}.
```

The optimal measurement makes both conditional errors equal. At zero error all the field states must coincide up to a common phase, by equality in the triangle inequality. The clock has undergone only a correctable known phase. This recovers the full qubit including entanglement with another system. The formula is the two-level case of the label-preserving logic in R90.

**Failure of separate calibration.** In one source coordinate take $x=0,1$ with equal weights and couplings 0 and $\pi$ for a unit profile. Two copies of the same species have $\Delta=0$, so each such clock is perfect. The mixed pair has $C=0$. Both signs give the same density matrix. Even a product of many perfect within-species clocks misses this difference because none changes which species carries the stress.

## 2. How many field labels remove the ambiguity?

With a single known field setting every deterministic phase is correctable. Even two settings can hide an exact $2\pi$ difference. To infer equality from perfect correction, the profiles must separate **relative phases**, including their periodic ambiguity.

* With a prior bound $|\epsilon\Delta_j|\le\pi$ for every coordinate, use $x_0=0$ and $x_j=\epsilon e_j$ for the $m$ coordinate covectors. Here $\epsilon>0$ is a calibrated scale. Exact correction forces $\Delta=0$.
* Without any bound, add one profile $\epsilon(\alpha,\alpha^2,\ldots,\alpha^m)$ where $\alpha=2^{1/(m+1)}$. The first $m$ differences require $\epsilon\Delta_j=2\pi n_j$ for integers $n_j$. The last requires $\sum_j n_j\alpha^j$ to be an integer. Only the zero vector works. Indeed $X^{m+1}-2$ is irreducible over the rationals. A nontrivial monic factorization would have integral monic factors by the primitive polynomial lemma. Reducing modulo two would make both factors powers of $X$, forcing the constant product divisible by four. The lemma follows by clearing denominators and noting that a product of primitive integer polynomials is primitive, since reduction modulo any prime is an integral domain for polynomials.
* The unbounded count of $m+2$ is minimal **for this single finite diagonal interaction and the criterion of correctability**. With at most $m+1$ labels the matrix of profile differences either has a nontrivial kernel or is square invertible. In the latter case pull back any nonzero $2\pi$ integer vector. In both cases nonzero mismatches are invisible to correction. Multiple independently calibrated interactions change the count.

There is a quantitative check in the bounded case. Give the zero setting weight $1/2$ and each axis weight $1/(2m)$. If some decoder has balanced average error at most $e\le1/2$, then

```math
4e(1-e)\ge1-|C|^2
=4\sum_{r<s}p_rp_s\sin^2((x_r-x_s)\cdot\Delta/2)
\ge\frac{\epsilon^2}{m\pi^2}\sum_j\Delta_j^2 .
```

Keep just the pairs involving zero and use $|\sin(u/2)|\ge|u|/\pi$ for $|u|\le\pi$. For one coordinate the exact inversion is $|\epsilon\Delta|\le4\arcsin\sqrt e$. The coordinates and units are fixed by the apparatus. Their squared sum here is an error bound on calibrated components, with no spatial metric inferred from it. The unbounded irrational test has no comparable uniform stability. Multiples of an irrational can come arbitrarily close to integers by subdividing the unit interval and subtracting two fractional parts in the same subdivision.

These results also apply to a longer relative clock if its branches move excitation quanta one at a time between the same modes and the phase difference is linear in the transferred number. R90 then tests arbitrary label-preserving leakage. For the specified diagonal interaction just the two-state exchange is sufficient.

## 3. From identical clocks to a common tensor

Assume a local four-dimensional chart, symmetric contravariant stresses and a constant linear response without derivatives or hidden variables,

$$
S=\sum_s L_s(T_s),\qquad
L_s:\mathrm{Sym}^2(\mathbb R^4)\to\mathrm{Sym}^2(\mathbb R^4).
$$

These can be first variations around a fixed background. The ten entries of a symmetric matrix are independent coordinates. Grant the field sufficient dual profiles to distinguish all ten, as in section 2. For each tested pair of species assume recoverability of the joint clock for a common set of matched stress profiles. Require those pairs to connect the species, so equalities can be transported along the graph.

For a vector $v=(1,\mathbf n)$ write $T(v)=vv^{\mathsf T}$. Use the following ten spatial triples, listed in order.

| Profiles | Spatial triples |
|---|---|
| 1–3 | $(1,0,0),(0,1,0),(0,0,1)$ |
| 4–6 | $(-1,0,0),(0,-1,0),(0,0,-1)$ |
| 7–9 | $(3/5,4/5,0),(3/5,0,4/5),(0,3/5,4/5)$ |
| 10 | $(0,0,0)$ |

The first six span three time-space entries and three combinations of the diagonal entries. The next three add the three spatial cross terms. In a supplied Minkowski frame all nine have zero Lorentz trace. The tenth, a resting timelike profile, completes a basis. By sections 1 and 2, each tested pair satisfies $(L_s-L_t)T(v)=0$ on that basis. Hence $L_s=L_t=L$ throughout the connected component. With fewer spanning directions an unconstrained linear map can vanish on all tested inputs and still differ elsewhere.

**Null clocks alone leave a real ambiguity.** For two species put $L_\pm(T)=T\pm\eta^{-1}\mathrm{tr}(\eta T)$ with $\eta=\mathrm{diag}(1,-1,-1,-1)$. All nine null tests pass. Even the equally mixed source is exactly the ordinary total stress for every profile with equal shares. The two rest responses differ. This shows why a trace-sensitive test or a separate physical hypothesis is needed. The existence of timelike and null matched preparations for every relevant species is a strong input, particularly if the species have different masses or charges.

## 4. Conservation removes the remaining tensor freedom

Equality across species still allows 100 free real coefficients in the shared map. Add the following **independent compatibility test** on just one fixed balanced mixture, $T_s=T/\text{(number of species)}$. The total response to a conserved test stress must be conserved. This can arise if the geometric equation has identically vanishing divergence. No particular geometric field equation is used here.

In the local constant-coefficient model take $T(x)=vv^{\mathsf T} f(k_\mu x^\mu)$ with a smooth nonconstant scalar profile and any covector annihilating $v$. One may keep $f$ positive. The ordinary divergence vanishes identically. Requiring the same for $L(T)$ gives

$$
k^{\mathsf T} L(vv^{\mathsf T})=0 .
$$

Three covectors $k=(-n_j,\mathbf e_j)$ suffice for each listed $v$. Every column of the resulting matrix lies along $v$. Symmetry forces $L(T(v))=c_v T(v)$. Thus the ten basis stresses are eigenvectors with ten potentially distinct eigenvalues.

Use just one more direction $`v_*=(1,-1/2,-1/2,-1/2)`$. Its stress expands in the basis above with coefficients

```math
(-5/8,\,-3/4,\,-7/8,\,1/2,\,23/48,\,11/24,\,
25/48,\,25/48,\,25/48,\,1/4).
```

Every entry is nonzero. Comparing coefficients in the eigenvector equation forces all ten eigenvalues to equal $`c_{v_*}=g`$. The exact rank of the conservation constraints on the 100 unknowns rises from 81 to 90 to **99** as the ninth, tenth and eleventh directions are included. Eleven directions are minimal for these rank-one directional conservation tests alone. At most ten span a proper subspace or form a basis admitting different eigenvalues.

The joint quantum condition and the conservation condition play distinct roles. Conservation of a balanced mixture alone leaves the opposite species shifts of section 3. Clock recovery alone allows every common $L$. If one instead assumes separate source conservation for every possible interacting exchange of matter, one may already constrain the couplings by that stronger classical hypothesis. The present result does not claim quantum clocks are the only way to do so.

### Finite resolution

Let $B$ have the ten basis stresses as columns in upper-triangular coordinates. The exact maximum absolute row and column sums of $B^{-1}$ are 4 and 5. Suppose section 2's bounded challenges give error at most $e$ on every graph edge and basis profile. Put $d=2\pi\sqrt{10e(1-e)}/\epsilon$ and let $D$ be the graph diameter. Each species' response on every basis profile differs from the equally mixed response $\bar L$ by at most $Dd$ per component, by summing along paths and averaging.

For the eleven mixture tests suppose each component of $k^{\mathsf T}\bar L(T(v))$ has magnitude at most $\rho$ for the three specified covectors. Set $M_i=\bar L(T(v_i))$, $c_i=M_i^{00}$. Then $M_i=c_i T(v_i)+E_i$ with each entry of $E_i$ bounded by $2\rho$. In fact row $j$ differs from $n_j$ times row zero by at most $\rho$, and symmetry gives the same control on columns.

Write $\alpha$ for the eleven-direction expansion coefficients just displayed. Comparing responses to the last direction gives

```math
B\big(\alpha_i(c_i-c_*)\big)_{i=1}^{10}=E_*-\sum_i\alpha_i E_i .
```

The right side is bounded entrywise by $2\rho(1+11/2)$, since $\sum|\alpha_i|=11/2$. Multiplication by $B^{-1}$ and division by $\min|\alpha_i|=1/4$ give $`|c_i-c_*|\le208\rho`$. Every basis stress has entries of magnitude at most one. Using the column sum of $B^{-1}$ to return to ordinary coordinates gives the conservative bound

```math
\max_{s,a,b}|(L_s-c_* I)_{ab}|\le 5 Dd+1050\rho .
```

Here $a,b$ index tensor coordinates. The calibration errors, failure of stress matching and unknown extra couplings are outside this budget.

## 5. Check against the programme's expanding record

The earlier R73 null-edge rule adds a clock cost $(\Delta T)^2/(2d)$ and carrier cost $E$ to a log-scale increment. A compensated write replaces clock increment $d$ by $d(1-f)$ and supplies $E(f)=d(f-f^2/2)$ on each outgoing edge, leaving the ordinary sum unchanged. Split the two contributions by coefficients $g_T,g_E$ and compare writing $f$ with writing zero. Subtract common background and wave terms. The change in gravitational price at the write is

$$
\Delta_{\rm write}=(g_E-g_T)E(f).
$$

A coherent comparison of these allocations requires the remaining apparatus records to be retained or uncomputed. An independent field witness of section 1, calibrated to this price, would then distinguish unequal gains. This is an additional coupling test on the edge equation. R73 by itself specifies neither that witness nor an isolated coherent comparison.

At the later front R73 gives the altered increment $e-cdf$ against the unaltered $e$. The corresponding difference is

$$
\Delta_{\rm later}=(g_E-g_T)E(f)+g_T(Kf+Hf^2),\quad
K=d(1-c),\quad H=\frac d2\left(\frac d e c^2-1\right).
$$

For $d=2/147$, $e=2/161$, $c=\prod_{j=10}^{16}2(64+j)/(2(64+j)+1)$ the two coefficients are positive. With $f=1/4$ and both gains one, the immediate difference is zero and the later one is about $0.000150893107$. For equal hidden field weights and dimensionless phase gain 1000, the hypothetical later sign error is about $0.00142237$.

**Requiring perfect recovery at both times would force both gains to vanish** in this illustration with a separating field witness. Initially matched allocations have evolved into different local stresses. An observer cannot demand invisibility of an actual pressure or transport difference. The comparison in section 3 needs matching of the stress over the entire interaction region, including any supports holding the clocks together.

## 6. What does this leave open?

The test restricts the source seen by the available modes. Access only to a quotient of the tensor components leaves the complementary directions untested. Giving the decoder the field label permits conditional phase removal for arbitrary couplings. A detector calibrated separately for each field can hide the same ambiguity. Additional environmental records can spoil clock recovery even with perfectly universal gravity.

The assumption of an algebraic response is consequential. For example, in a flat chart a species-dependent term proportional to $(\partial^\mu\partial^\nu-\eta^{\mu\nu}\Box)\mathrm{tr}(\eta T_s)$ has identically vanishing divergence by commuting derivatives and vanishes on constant stresses. It evades homogeneous exchange tests and conservation alone. Finite spatial profiles and access at more than one scale would be needed to bound it.

The outstanding step is to derive why a physical gravitational field should provide these separating responses and why matched swaps should be exactly correctable. The calculation gives a finite route to testing those premises. It leaves the spacetime dimension, matter content, tensor description, value of $g$, dynamical field equation and actual apparatus unsettled.

Run **python -B check.py** with the standard library. The script checks the interference probabilities and bounds, the tensor ranks with integer elimination, the trace counterexample, and the expanding example with rational edge costs. These are calculations in stated models. No measured violations are reported.
