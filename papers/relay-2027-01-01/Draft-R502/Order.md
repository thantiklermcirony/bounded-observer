# Can the order of three events test both a clock and a law of motion?

**Daniel John Murray · The Bounded Observer · R502 · Written theorem for review**

[Guide](README.md) · [The two-ring test](Rings.md) · [Model calculations](forecast.py) · [Formal scope](Kernels.md)

Suppose the observer can tell which event arrived first but never sees its arrival time. Three independently generated marks suffice for a joint test of the law of motion and the distribution of the marks. There is one exact ambiguity beyond the unit of time. A clock can skip whole periods in which everything tested returns.

## 1. What must be available

Use a finite-dimensional, time-homogeneous quantum Markov semigroup $\Phi_t=e^{tL}$ on observables. Each map is unital and completely positive. Reset each trial to the same faithful state $\rho$, which need not be stationary. Use sharp binary signs with Lüders update and the same dynamics between readings. The available controls must include the signs used in a proposed law and the signs needed to expand its commutators.

Let the proposals be $`D_A=i[H_*,A]`$ for a common dimensionless Hermitian $`H_*`$ and a finite family of measured signs $A$. The score uses $D_A$ only in linear combinations of signed correlations. One need never construct the candidate dynamics.

Generate up to three independent, identically distributed nonnegative times from the start of each trial. Assume an atomless law, finite times almost surely, independent of the apparatus and the read results. Only the order of the marks is used. Write $q(u)$ for their physical quantile at $`0<u<1`$. It can have jumps. Quantiles are used in the proof and need never be computed by the experimentalist.

For two read times $s\le t$ the mean product is

```math
C_{XY}(s,t)=\tfrac12 \rho\Phi_s(\{X,\Phi_{t-s}Y\}).
```

This follows directly by summing the signed first projectors. Extend bilinearly over Hermitian operators. Denote the $`j`$th arrival among $k$ marks by $T_{j:k}$. Write $D=D_A$ and measure

```math
\begin{aligned}
S_A={}&2-2\,\mathbb E C_{AA}(0,T_{1:1})
+\mathbb E C_{AD}(0,T_{1:2})\\
&-\mathbb E C_{DA}(T_{1:2},T_{2:2})
+\tfrac13\mathbb E C_{DD}(T_{1:3},T_{2:3}).
\end{aligned}
```

All correlations are evaluated in separate trials with at most two reads. In the last setting one starts three clocks, reads at the first and second arrivals and ignores the third. No retrospective choice of measurement time is needed.

## 2. Joint identification theorem

Assume at least one measured sign moves, meaning $LA\ne0$ for some $A$. Form the common period group

```math
\mathcal P=\{p\in\mathbb R:\ e^{pL} A=A\ \text{for every tested } A\}.
```

Negative exponents here are inverse linear maps. They are never implemented as physical processes. This closed subgroup is either zero or $P\mathbb Z$ for $P>0$. Indeed periods approaching zero would force every $LA=0$ by differentiation, and otherwise the smallest positive period generates the group.

**Theorem.** Each $S_A$ is nonnegative. The sum vanishes if and only if a single $T>0$ satisfies
$$
D_A=TLA\quad\text{for every tested sign},\qquad
q(u)-Tu\in\mathcal P\quad\text{for almost every }u.
$$
Thus in the absence of common nonzero periods the marks must be uniform on $[0,T]$. The same conclusion holds for a continuous quantile starting at zero. With a periodic return the only extra freedom is a starting delay or skipped gaps of whole common periods. If all tested signs are fixed, the score vanishes exactly for zero proposed derivatives and the clock is unrestricted.

This is a test of a joint model. A positive minimum cannot by itself say whether the clock, the dynamics or another assumption failed. The observer learns the generator in units of the fitted time scale. Changing every physical speed by the same factor and dividing the times by it cannot be detected here.

## 3. Proof from observable correlations

**The path space.** There are real Hilbert vectors $v_t(X)$ linear in Hermitian $X$ with
$$
\langle v_s(X),v_t(Y)\rangle=C_{XY}(s,t),\qquad s\le t .
$$
For a finite ordered set of times this follows by induction. When adjoining time $t$ after $s$, give $v_t(Y)$ the old component $v_s(\Phi_{t-s}Y)$. It has exactly the required earlier inner products by the semigroup rule. The missing quadratic form at $t$ is
$$
\rho\Phi_s\left(\Phi_{t-s}(Y^2)-(\Phi_{t-s}Y)^2\right)\ge0
$$
by Schwarz. Add it in an orthogonal space. Thus every finite Gram test passes. Quotient the formal vector space by its null vectors and complete it. These vectors encode two-time correlations and impose no common classical outcome for several incompatible reads. They are continuous in physical time, and $`\|v_t(Y)\|\le\|Y\|_{\rm op}`$.

**A squared error.** Define

```math
r_A(u)=v_{q(u)}(A)-v_0(A)-\int_0^u v_{q(s)}(D)\,ds .
```

Expanding the square gives exactly

```math
\boxed{ S_A=\int_0^1\|r_A(u)\|^2\,du .}
```

In quantile coordinates the first mark has uniform density for one mark and density $2(1-s)$ for the first of two. The ordered pair from two marks has density 2 on $`s<t`$. The first two of three have density $6(1-t)$ there. These are exactly the weights from the two cross terms and the double integral in the square. All interchanges are justified by bounded vectors. The score is quadratic in the proposal. A nonzero change $D'$ has strictly positive quadratic coefficient since a vanishing integral primitive would imply $v_{q(s)}(D')=0$ almost everywhere. This is impossible for $D'\ne0$ by faithfulness and injectivity of $\Phi_t$ applied to the positive operator $(D')^2$. For several signs the only flat directions of the fit are common commutants.

**Necessity.** At score zero project the path identity against $v_0(F)$ for every Hermitian $F$. Faithfulness makes the symmetrized product at time zero an inner product. Thus

```math
\Phi_{q(u)}A=A+\int_0^u\Phi_{q(s)}D_A\,ds=:a_A(u)
```

almost everywhere, and at every continuity point of $q$ by continuity. Each $a_A$ is absolutely continuous. At almost every interior point the monotone quantile is continuous and differentiable with finite derivative, and all the integral derivatives exist. Differentiating gives
$$
q'(u)\Phi_{q(u)}LA=\Phi_{q(u)}D_A .
$$
Equality of the derivatives follows even with jumps elsewhere by taking differences along the full-measure equality set. Invert the linear exponential. A moving sign forces $q'(u)$ to equal a single nonnegative constant $T$ almost everywhere and $D_A=TLA$ for every sign.

Simply integrating this derivative of the quantile could lose singular changes. Instead use the absolutely continuous function $a_A$. It satisfies $a_A'=TLa_A$ almost everywhere with $a_A(0)=A$, hence $a_A(u)=\Phi_{Tu}A$. This proves the period condition. If $T=0$, the marks would lie in a countable period group almost surely, contradicting the atomless law. In the periodic case the integer multiple of $P$ in $q(u)-Tu$ cannot decrease. Between sufficiently close equality points the increase of $Tu$ is less than $P$ and $q$ is nondecreasing. Chain such points and use nonnegativity near zero. In the fixed-sign case the derivative equation gives $D_A=0$ for every sign.

**Sufficiency.** Write $J=LA$. For a moving model $TJ=D_A$ with $T>0$, so $`\{A,J\}=0`$ by the commutator form. Since $A^2=I$, the Lindblad product defect

```math
L(A^2)-\{A,LA\}=\sum_\nu [J_\nu,A]^*[J_\nu,A]
```

vanishes and each jump $J_\nu$ commutes with $A$. Applying $L$ to $`\{A,J\}=0`$ now gives $`\{A,L^2 A\}=-2J^2`$ since mixed product defects with $A$ vanish.

These relations imply the actual vector identity

```math
v_t(A)=v_0(A)+\int_0^t v_s(J)\,ds.
```

Indeed the squared increment of $v_t(A)$ over $h>0$ is $h^2\rho\Phi_t(J^2)+O(h^3)$ by Taylor expansion of $C_{AA}(t,t+h)$. Its inner product with $v_t(J)$ is $h\rho\Phi_t(J^2)+O(h^2)$. Thus subtracting $h v_t(J)$ leaves a vector of norm $O(h^{3/2})$, uniformly on compact time intervals. Sum over a refining partition.

If two nonnegative times differ by a common period, their $A$ vectors coincide because their mutual inner product is 1. The same holds for their $J$ vectors by differentiating the vector identity with both times shifted together. Therefore the period condition allows replacing $q(u)$ by $Tu$ both in the endpoint and in the integrand. A change of variable proves $r_A=0$ almost everywhere. For fixed signs the vector is constant by the same inner-product calculation.

**From signs to a law.** When the commutator proposals agree on a generating set of signs at positive $T$, the jump terms commute with the whole generated algebra. The generators agree on products by the product rule. If $`H_*`$ belongs to that algebra the two evolutions agree there at all times in the recovered units by exponentiation. This does not identify spectator dynamics.

## 4. Attempts to fool the clock

Take a spin turning at angular rate 1.7 with physical quantile $q(u)=0.8u$. The best dimensionless turn is 1.36. A quadratic quantile in the same interval cannot achieve zero. Adding a single gap of $2\pi/1.7$ after quantile 0.37 restores exact agreement. Another sign rotating at an irrational multiple of the frequency detects that gap. [Calculations](forecast.txt) independently compare the ordered correlations with the integrated square for smooth test cases.

For the **same** nonuniform quantile under different absolute time units, all numerical rates change together, so there is no external second. For independent sampling errors, expand each $D$ in signs and propagate each coefficient's absolute value into the uncertainty. For example, if after this propagation each of the four expectations has error at most $h$ on one simultaneous confidence event, the total error is at most $13h/3$. A fitted law needs simultaneous coverage over its candidate set or independent validation. Exact zero cannot be established from rounded data. Near-periods can be hidden to arbitrary precision even when no exact common period exists. No stability claim for recovering an arbitrary mark distribution is made.

## 5. Relation to the programme

[R462](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R462/Rule.md) characterized a clock through a particular single-interval comparison. This design changes the comparison by generating multiple marks and using their arrival order. [R421](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R421/Wait.md) examined independent calibration with controlled drives. Here a proposed generator and the clock law are tested together through a finite set of ideal sign averages. The remaining clock assumption is independence with a common law. In particular, state-dependent arrival times cannot be substituted without a further argument.

For related work using time traces see [Zhang and Sarovar](https://arxiv.org/abs/1401.5780). This note does not claim priority. The ordered-arrival result is a mathematical identification within a quantum model and does not supply the physical origin of time.
