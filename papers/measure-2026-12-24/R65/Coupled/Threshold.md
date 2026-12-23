# An eighth-power threshold from the waves themselves

**R65 · Necessity and sufficiency in the coupled model**  
[Model](README.md) · [Concentration](Control.md) · [History uniqueness](../History/README.md) · [Lean checks](../History/History.lean)

Consider the full finite-volume dynamics (2) in the [coupled paper](README.md), with the fixed calibrated profile in §4 or the retuned profile of §6 for a sufficiently small but fixed positive elastic band. Keep the scalar band $[1,2]$. Use the specified initial Gaussian and independent vacua. The only final access is to the three-level memory. Take $h=\mathcal V^{-1}\to0$ in the stated action units and $\epsilon\to0$ with allowed windings. The drive strength $a$ is a common real setting independent of $K,\beta$.

**Theorem.** Within this family, allowing any sufficiently small $|a|$ at each size, there exists a sequence of settings and memory measurements with average success tending to one on the three equally likely laws if and only if
$$
                    \mathcal V\epsilon^8\ \longrightarrow\ \infty .
$$
Sufficiency holds uniformly in the specified bias. Necessity holds even at zero bias. A fixed positive coefficient multiplying $\epsilon^{-8}$ is insufficient for asymptotically perfect success. The statement is about a limit. It does not specify a minimum finite volume for 99% accuracy.

The power follows from two requirements on the **same** interaction. It must be too weak to label the memory alternatives in the other degrees of freedom, but strong enough to put different phases on those alternatives. This argument does not factor the outgoing state into independent waves.

## 1. The driven comparison paths separate

For each level use (3) with the actual drive in the radicand and mode matrices. The proof of [Control §3](Control.md) applies verbatim to each driven block. Initial data still agree and the uniform constants hold on a sufficiently small closed interval of drives by smooth dependence. For any bounded-coefficient collective quadratic test $A$ let $m_j$ be its classical comparison value at doubling. For the exact normalized block vector $\psi_j$,

```math
               \|(A-m_j)\psi_j\|\le C\sqrt h . \tag{1}
```

Here and below a quadratic test can select just the reference modes.

First omit elastic waves. At $a=\epsilon=0$ differentiate the driven paths with respect to $a$. Permutation symmetry makes each first variation of a scalar quantity zero. Indeed the derivative is an invariant linear functional of a trace-free $d_j$, and so is zero. In particular all branches have the same clock to first order. The diagonal shape derivative has the form $`y\,d_j`$ because a three by three linear map commuting with all permutations has constant diagonal and constant off-diagonal entries. The mode variations obey the equations in §3 of the coupled paper with direction $d_j$ in place of $T_1$ and forcing $+w$ in place of $-f_y$. The solution $y$ cannot be identically zero. If it were, the moment variations would vanish by their zero data, and the shape equation would require $w=0$, contrary to $R>0$.

For each pair the difference in the directional scalar coefficient $b_n$ therefore has nonzero first variation
$$
 -2 V^{4/3}y\sum_i n_i^2(d_{ji}-d_{li})
$$
on at least one axis. The [first-variation theorem](../History/README.md) applied to the **comparison** oscillator shows that at doubling some covariance entry has a nonzero first derivative of its difference, at a frequency strictly between 1 and 2. This uses only the covariance ODE in (3). Continuity gives an open region of wave vectors with one strict sign. Choose a smooth nonnegative test weight there, together with its opposite for the real modes. Select that moment entry with a constant symmetric matrix and scale to operator norm at most one. Integrating gives a nonzero derivative of $m_j-m_l$.

With the elastic band the comparison derivatives and calibrated $w$ change continuously in the small-band limit by §6. The same three scalar tests keep nonzero derivatives for a sufficiently low fixed band. At finite volumes the derivatives converge by the differentiated Riemann sum argument. At $a=0$ all block dynamics are identical even at nonzero strength. The mean value theorem and uniform smoothness thus give, for each pair with its chosen test,
$$
               |m_j-m_l|\ge c |a|,\qquad c>0 , \tag{2}
$$
for all sufficiently small $|a|,\epsilon,h$. One may take the smallest of the three positive constants. This avoids dividing an uncontrolled finite-size error by a tiny drive.

## 2. Contrast cannot be purchased with a stronger drive

Let $\mu_j$ be the actual quantum mean of the test, $\sigma_j$ its standard deviation and $F=|\langle\psi_l,\psi_j\rangle|$. Equation (1) controls the variance, but it only bounds the error of each mean by $O(\sqrt h)$. To cover the critical regime we need the **first-moment refinement below**. It yields $|\mu_j-m_j|=O(h)$.

For a self-adjoint test, project the cross matrix element on each centered state and subtract. Cauchy–Schwarz on the components orthogonal to those states gives
$$
 |\mu_j-\mu_l| F\le(\sigma_j+\sigma_l)\sqrt{1-F^2}.
$$
On any subsequence with $|a|\ge c_0\sqrt h$, (2) gives a mean gap at least $c|a|/2$ for small $h$, and (1) gives $\sigma_j\le C\sqrt h$. Hence $F\le(1+c^2 a^2/(16C^2 h))^{-1/2}$. All off-diagonal memory entries have magnitude $F/3$ for their respective pairs. The [row bound](../History/README.md) rules out perfect success on that subsequence and forces success to chance if $|a|/\sqrt h\to\infty$.

## 3. Contrast alone cannot resolve a sign

Perfect success therefore requires $|a|/\sqrt h\to0$. In this regime the estimate of [§5](README.md) holds without imposing the phase calibration. It approximates each exact branch by the common undriven state times its scalar phase to error $o(1)$. Each relative phase has magnitude at most $C|a|\epsilon^4/h$ by the exact symmetry and response analysis. If $h/\epsilon^8$ stays bounded below on any subsequence, then
$$
 \frac{|a|\epsilon^4}{h}=\frac{|a|}{\sqrt h}\frac{\epsilon^4}{\sqrt h}\longrightarrow0
$$
on that subsequence. All three memories approach the same blank and the best average success tends to $1/3$, a contradiction. Thus $h/\epsilon^8\to0$. Conversely the setting of [§5](README.md) provides perfect success in the limit when this holds.

## 4. First-moment refinement at the critical scale

Here is the missing half power in the mean. Use the frozen evolution and fixed observables from Control, now for any driven block. Denote by $e$ the supremum of the **absolute scalar errors** $|\langle A\rangle-a_A|$ in those tests at the current time. The norm estimate (8) there is $O(\sqrt h)$, including on the frozen meshes. Initially $e=0$.

For $D$ and $B=(i/h)[D,A]$ in Control write $d,b$ for their comparison values. Then
$$
 |\langle D-d\rangle|+|\langle B-b\rangle|\le C(e+h).
$$
For scalar functions of position or momentum this is Taylor expansion with bounded second derivatives and (8). For a quadratic test with coefficients depending on $q$ subtract its value with the matrices frozen at the comparison position $`q_*`$. The constant-matrix test has mean error at most $C e$. Factor the difference into a sum of
$`(q_i-q_{*,i}) O_i(q)`$ by the integral form of the first derivative. Each $O_i$ is a collective quadratic test with bounded Lipschitz coefficients. By the product estimate in Control it differs on the state from its scalar comparison value by $O(\sqrt h)$ in norm. Cauchy–Schwarz against the position fluctuation makes the remaining expectation $O(h)$. The scalar comparison part costs $O(e)$.

In the resolvent integral of Control put $r=(d+u)^{-1}$ and $\delta=(R_D-r)\psi=-rR_D(D-d)\psi$. Uniform graph estimates give

```math
 \|\delta\|\le C r^2\sqrt h,\quad
 \|W\delta\|\le C r\sqrt h,\quad
 \langle\psi,\delta\rangle=
 -r^2\langle D-d\rangle+
 r^2\langle(D-d)\psi,R_D(D-d)\psi\rangle .
```

The last term is $O(r^3 h)$. Expand $\langle r\psi+\delta,B(r\psi+\delta)\rangle$. In each mixed term replace $B\psi$ by $b\psi$ with norm error $O(\sqrt h)$. The double remainder is bounded by $`C\|\delta\|\|W\delta\|`$. Consequently
$$
 |\langle R_D B R_D\rangle-r^2 b|\le C r^2(e+h).
$$
Integrating against $\sqrt u/\pi$ is legitimate since $d$ has positive lower and finite upper bounds. The scalar expectation equation gives $`e(V)\le C\int_1^V(e(v)+h)\,dv`$, hence $e\le C'h$. Frozen means converge to the actual means since vectors converge strongly and test images are uniformly bounded and converge weakly by closedness. This supplies the estimate used in §2.

## Limits of the converse

The drive is one common scalar times a fixed profile (or its calibrated elastic modification), with the prescribed bands and preparation. The theorem permits arbitrary memory measurements at the end. It does not cover varying the profile without uniform nondegeneracy, squeezing the inputs, reading the waves jointly, changing the initial memory or applying additional feedback. We do not infer an eighth-power law for all observers.

## 5. What the Lean implication assumes

The [formal statement](../History/History.lean) named `WaveThreshold.threshold` takes the scalar estimates as hypotheses and proves the equivalence of limits. For each finite size take $p$ to be the optimal average success over the allowed small drives and memory measurements at fixed bias. The maximum exists by compactness and continuous dependence of the finite-size unitary on the drive (use the same graph estimate as (5) in Control). Let $a$ be an optimizing amplitude, $m=|a|/\sqrt h$, $t=\sqrt h/\epsilon^4$, and $f$ the maximum absolute pair overlap over labels and laws at that setting. Then
$$
 3p\le1+2f,\qquad
 m f\le C(\sqrt{1-f^2}+\sqrt h),\qquad
 t(p-1/3-C(m+m^2))\le Cm .
$$
The middle inequality follows before discarding the $O(h)$ error between means and centers. For the last one, compare the memory with the blank using the norm estimate in §3 and the phase bound $Cm/t$. The blank gives average success $1/3$ under any measurement. Let $q$ denote calibrated success, using a random guess outside the small-$`t`$ regime. The sufficient estimate gives $q\ge1-C(t+t^2+\delta)$ where $\delta\to0$ covers $\sqrt h$ and calibration errors. Use the same larger $\delta$ in the middle bound. Constants may be increased on a finite prefix or one may reindex a tail. Lean proves $p\to1$ if and only if $t^2\to0$ from these bounds. The analytic derivation of the hypotheses is written mathematics. The constructive choice works simultaneously over biases, while optimality at a single known bias suffices for the impossibility direction.
