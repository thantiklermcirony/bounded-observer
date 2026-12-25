# Two copies can compare motion with an unread clock

**R161 · A return test with unknown preparation weights and unknown elapsed time**

[Main paper](README.md) · [Calculation](clock.py) · [Numerical checks](clock.txt)

Imagine two copies of the same experiment. Open and close their gates together. Nobody reads how long they were open. Sometimes give the copies the same momentum and sometimes choose their momenta independently. The difference between those trials can reveal how many groups of levels there are and whether a group has split internally.

The important resource is sharing a duration **within** a pair. Independent clocks with identical delay statistics can lose this information. A counterexample below hides a third slope from every one-copy trial at every real momentum.

## 1. What the observer needs

Fix a finite Hermitian pencil $H(p)=B+A(p)$, with $A$ real-linear. For a direction $n$ use the binary return probability

```math
S_n(r,t)=\left|\mathrm{Tr}\,\rho e^{-it(B+rA(n))}\right|^2 .
```

Here $\rho$ is an unknown, fixed, positive definite density matrix on the sector being tested. It need not commute with the Hamiltonians. For example prepare the same purification each time, leave its reference idle and project back onto the initial joint state. Merely averaging probabilities of returning to different pure inputs generally gives another expression. The theorem also works for an exact implementation of this probability with other controls.

Assume two independent preparations and conditionally independent readouts, sharing a random duration $t$ drawn independently of the settings from a fixed atomless law on a bounded interval of nonnegative times. Atomless means that every individual time has probability zero. Neither a density nor a numerical time calibration is required. This is a mathematical limit. A finite list of clock ticks needs an additional check.

Choose $R,R'$ independently and uniformly from the integers $M,\ldots,2M-1$. Use the same direction for both copies. Drop the subscript $n$ temporarily. Measure three means over repetitions,

$$
b_M=\mathbb E S(R,t),\qquad
J_M=\mathbb E[S(R,t)S(R',t)],\qquad
K_M=\mathbb E[S(R,t)^2].
$$

For $J_M$ record whether both bits are one under independent radii. For $K_M$ give both copies the same radius and again record whether both bits are one. Squaring an individual bit would just return the bit itself. Denote the limits as $M\to\infty$ by $b,J,K$.

**Two-copy theorem on a ray.** The limits exist. The three conditions

$$
b<1,\qquad J=b^2,\qquad
K=b^2+\frac{(1-b)^2}{2}
$$

hold if and only if $A(n)$ has exactly two distinct slopes and the compression of $B$ to each slope subspace is scalar. The two slopes can have unequal multiplicities and carry unequal preparation weights. There is no need to know their separation in advance.

## 2. Why the comparisons work

Let $\alpha_j$ be the distinct eigenvalues of $A(n)$ with projections $P_j$. Write $B_j=P_jBP_j$ on the corresponding subspace. Let $Q_{jk}$ be the spectral projections of $B_j$ there, with eigenvalues $\beta_{jk}$. Set

$$
a_j(t)=\sum_k w_{jk}e^{-it\beta_{jk}},\quad
w_{jk}=\mathrm{Tr}(\rho Q_{jk})>0,\quad w_j=\sum_k w_{jk}.
$$

The return amplitude differs from $\sum_j a_j(t)e^{-ir\alpha_jt}$ by $O(1/r)$ uniformly on the stated time interval. To see this, take a skew-Hermitian matrix $D$ with diagonal blocks zero and $D_{jk}=-P_j B P_k/(\alpha_k-\alpha_j)$ for $j\ne k$. Conjugation by $e^{D/r}$ cancels the off-diagonal blocks of $B$ to first order, since $[D,A(n)]$ is their negative. The remaining generator error is $O(1/r)$ in norm by the convergent exponential expansion. Integrating the difference of the two unitary evolutions costs at most $|t|$ times this error. Undoing the conjugation costs another $O(1/r)$. Taking the trace against $\rho$ preserves the bound. The constants can depend on the fixed pencil, including its smallest distinct slope gap.

**Independent radii test the widths.** For any fixed $\omega\ne0$, averaging $e^{iR\omega t}$ over $R$ gives a geometric sum tending to zero except when $\omega t$ is a multiple of $2\pi$. These countably many delays carry zero probability. Thus the conditional mean of the return tends almost surely to

$$
D_0(t)=\sum_j|a_j(t)|^2.
$$

Bounded convergence gives $b=\mathbb E D_0$ and $J=\mathbb E D_0^2$. The condition $J=b^2$ says $D_0(t)$ is constant almost surely. A finite exponential polynomial constant on such a set is constant everywhere, by real analyticity and an accumulation point. In particular it equals $D_0(0)=\sum_j w_j^2$. Each $|a_j(t)|\le w_j$ must saturate for all times. Since each $w_{jk}>0$, any two different $\beta_{jk}$ within one group would break saturation. Hence each $B_j$ is scalar, say $\beta_j I$. Conversely those scalar compressions give the equality.

**Equal radii count the groups.** With the compressions scalar, group the terms by their distinct positive slope gaps $g$. Define

$$
c_g(t)=2\sum_{\alpha_j-\alpha_l=g}w_jw_l
e^{-it(\beta_j-\beta_l)},\qquad q_g=c_g(0)>0 .
$$

The leading probability is $b+\sum_g\mathrm{Re}(c_g(t)e^{-irgt})$, and $\sum_g q_g=1-b$. Taking its square and averaging over $R$ eliminates every nonconstant frequency except on another countable set of times. Consequently

$$
K-b^2=\frac12\sum_g\mathbb E|c_g(t)|^2
\le\frac12\sum_g q_g^2\le\frac12(1-b)^2 .
$$

If $b<1$ there is a gap. Equality in the last step permits exactly one distinct positive gap, so there are exactly two slopes. For two slopes the sole coefficient has constant modulus, and both inequalities are equalities. In particular unknown scalar offsets do not mimic extra slopes. The deficit from the upper bound is at least $`\sum_{g<h}q_g q_h`$ after the first equality test has passed.

## 3. How to compare axes

When the ray passes, write $\gamma_n>0$ for its full slope gap and $\delta_n$ for the difference between its compressed intercepts. The probability is

$$
S_n(r,t)=b_n+(1-b_n)\cos((r\gamma_n+\delta_n)t)+O(1/r).
$$

Add a known offset $h$ to the **radius** of just the second copy. Within this comparison use the same distribution of durations for both the zero and nonzero offset experiments. With $\phi(x)=\mathbb E\cos(xt)$, the same geometric-sum argument gives

$$
U_n(h)=\lim_{M\to\infty}\mathbb E[S_n(R,t)S_n(R+h,t)]
=b_n^2+\frac{(1-b_n)^2}{2}\phi(\gamma_n h).
$$

The intercept cancels. In particular $U_n(0)=K_n$ and

$$
\lim_{h\to0}\frac{K_n-U_n(h)}{h^2(1-b_n)^2}
=\frac{\gamma_n^2}{4}\mathbb E t^2 .
$$

To compare any system and direction to one fixed reference ray, randomly select either one for a pair of copies. Require the same unknown delay distribution for both choices, independent of that selection. The ratio of the limits gives the ratio of **squared half gaps**. The law of the clock may change from one such comparison to the next, since the reference is repeated each time. This identifies one table up to one overall positive factor. A common shift of the energy origin at any setting is invisible.

The iterated limit avoids any hidden speed assumption on averaging. For a simultaneous limit use the mean squared difference

$$
\mathbb E[(S_n(R+h,t)-S_n(R,t))^2].
$$

Obtain it by randomly and independently adding either zero or $h$ to each radius starting from the same $R$, and weighting the product of bits by $+4$ for matching offsets and $-4$ for different offsets. For $h\to0$ and $M|h|\to\infty$, the difference quotient is uniformly

$$
-(1-b_n)\gamma_n t\sin((R\gamma_n+\delta_n)t)
+O(|h|+1/(M|h|)).
$$

The squared difference mean divided by $2h^2(1-b_n)^2$ therefore gives the same limit. The price moves to resolution in the momentum offset and precision of the means. For example the bounded signed estimator needs the number of independent repetitions times $h^4$ tending to infinity to make its sampling error after division vanish by the elementary variance bound, with other parameters fixed. This is a sufficient scaling.

### From rays to one form

Test every basis vector and **both sums and differences** of distinct basis vectors. In each system let $C_i$ be the slope on axis $i$ with its spectral midpoint subtracted. Its square is $\gamma_i^2 I/4$. For a pair, the two-valued spectra of $C_i+C_j$ and $C_i-C_j$ imply

```math
\{C_i,C_j\}=a_+(C_i+C_j)+b_+ I
            =-a_-(C_i-C_j)-b_- I
```

for real coefficients, by the quadratic equations for those two matrices. If $C_i,C_j$ are independent modulo the identity, both linear coefficients vanish. Otherwise $C_j=uC_i+vI$, and the centered endpoints force $v=0$, so the anticommutator is again scalar. Hence $C(p)=\sum_i p_i C_i$ has $C(p)^2=G(p,p)I$ for a positive semidefinite form $G$. Its values on the tested directions equal the squared half gaps. Indeed on those directions the slope is nonscalar, so both signs of the square root occur. Use the comparisons above to require one common table across systems and check positive definiteness. The recovered table is up to a common scale set by the reference.

For clarity the scalar compressions on the axes also suffice to recover the intercept law. On axis $i$ write the two compressed values as $\beta_i^\pm$. Then

```math
\{C_i,B\}=(\beta_i^++\beta_i^-) C_i+
\frac{\gamma_i}{2}(\beta_i^+-\beta_i^-)I .
```

In dimension at least two, choose a nonzero direction orthogonal to $e_i$ in the recovered positive form. Its invertible centered matrix anticommutes with $C_i$, exchanging the two slope spaces. Thus their ranks are equal, and the average of $\beta_i^\pm$ equals the normalized trace $\mu$ of $B$ on every axis. In dimension one simply take this average as $\mu$. Solve $2G(e_i,z)=\gamma_i(\beta_i^+-\beta_i^-)/2$. Then $B-\mu I-C(z)$ anticommutes with every $C_i$. A scalar linear drift remains free. In one dimension unequal ranks can persist and the midpoint-centered matrix need not be traceless.

Why the extra directions? Two commuting diagonal slopes with sign pairs $(+,+),(+,-),(-,+)$ each have half gap one. Their sum also has half gap one. This gives a superficially positive definite table with off-diagonal $-1/2$. The difference has three distinct values. Omitting it can let the wrong family pass.

## 4. Where the clock still matters

**One-copy ambiguity.** In six dimensions take zero intercepts and a uniform preparation. Model A has slopes zero and one repeated three times each. Model B has slopes zero, one and two with multiplicities four, one and one. Their probabilities at elapsed time $t$ are

$$
S_A(r,t)=\frac{1+\cos(rt)}2,\qquad
S_B(r,t)=\frac12+\frac5{18}\cos(rt)+\frac4{18}\cos(2rt).
$$

Let B use any bounded atomless delay $T$. Let A use $T$ with probability $5/9$ and $2T$ otherwise, drawn afresh every trial. The mean of its one bit agrees with B for **every real radius**. Even selecting the next radius adaptively cannot separate these models with only independent one-bit trials, no clock information and the specified input. But $K_A=3/8$ and $K_B=1/4+41/648$. Sharing the duration within a pair exposes the third slope. Independent delay draws for the two copies would lose that distinction.

**A frozen clock can hide a split.** Give two equal doublets the same slopes but add $2\pi/T$ to the second doublet's entire energy. At a deterministic gate duration $T$ the added phase is exactly one for every radius. Its slope compressions are split and the observed bits are identical to the unsplit case. A finite clock grid can have the same failure. For a continuous target law a grid approximation coupled to it with uniform timing error $o(1/M)$ suffices for convergence of the unscaled means, since the energy norm is $O(M)$. Stronger control can be necessary for the small-offset quotients.

**An uncontrolled orientation rate can invent geometry.** On the two-dimensional setting plane compare $A(p)=p_1 Z+p_2 X$ and $A'(p)=p_1 Z+2p_2 X$ with Pauli matrices, normalized traces and zero intercepts. If each direction may rescale its own times independently, replace $t$ in the second model by

$$
t\sqrt{(n_1^2+n_2^2)/(n_1^2+4n_2^2)} .
$$

Every radial reading and every paired reading on that direction is unchanged. The forms have different shapes. Repeating a reference under the same delay law is an essential link.

**Visibility and precision.** An omitted slope or a hidden part of an intercept can survive every test on the visible support. Faithfulness is the assumption that prevents this. It does not set a lower bound on weights. An arbitrarily small visible weight or an arbitrarily small separation can require arbitrarily high precision or range. These are limiting tests with known, shared additive settings. Neither the momentum scale nor access to the sector can be inferred from clock cancellation alone.

## 5. Optional alternative with four fixed radii

If the two slope groups are expected to have equal preparation weight, there is another test. Use an absolutely continuous bounded delay and up to four independent copies sharing each draw. For $j=1,2,3,4$ write $C_j=2S_n(jr,t)-1$ and require

$$
\lim_{r\to\infty}\mathbb E(C_1C_3-C_2^2-C_2C_4+C_3^2)^2=0,
\qquad \lim_{r\to\infty}\mathbb E(C_1-C_2)^2>0.
$$

Each monomial uses a separate copy for **every** factor, with the signed bit taking values $+1,-1$. Select terms randomly with the appropriate weight. Under this convention there is no need to estimate the conditional probability in a single trial.

To prove the criterion, replace $C_j$ by $f_t(jrt)$, where $f_t(x)=2|\sum_k a_k(t)e^{-i\alpha_k x}|^2-1$. The error vanishes uniformly. Substitute $f_t(jx)$ into the unsquared residual. It is a finite sum of exponentials of $x$ with analytic coefficients in $t$. Combine coincident frequencies. Taking $x=rt$, the expected squared modulus tends to the sum of the expected squared moduli of the coefficients by Fourier decay of integrable functions. Thus vanishing forces an identity in $x$ for all $t$ by analyticity.

For any fixed $t$, if the real function $f_t$ has at least three frequencies, write $u>v\ge0$ for its largest and second largest frequencies including zero when present. In $f_t(2x)f_t(4x)-f_t(3x)^2$ the terms at $6u$ cancel. The largest remaining frequency is $4u+2v$, with nonzero coefficient from the unique choice of $v$ at $2x$ and $u$ at $4x$. The competing terms have frequencies at most $\max(2u+4v,3u+3v)$. The other determinant has maximum at most $3u+v$ after its top cancellation. It cannot cancel $4u+2v$. This proves the obstruction even with complex coefficients.

At $t=0$ every positive slope gap has a positive coefficient. A scalar slope would make the second test zero. The remaining possibility is a single opposite frequency pair with no constant term. Thus there are two groups of equal weight. Their two frequency coefficients remain nonzero near time zero, so the constant term must stay zero there. The argument of Section 2 forces both intercept compressions scalar. Conversely $C_j$ is then a cosine of $j r\gamma_n t+\delta_n t$ up to vanishing error. Its two adjacent determinants agree by the cosine addition law, and the second limit is one. This optional test rejects unequal group weights even when the two-copy criterion passes.

## 6. A clock with only two possible durations

The two-copy theorem can even use an atomic clock if the observer can refine the momentum menu. Draw $R$ uniformly from the $M^2$ settings

$$
R=M+j/M,\qquad j=0,\ldots,M^2-1 .
$$

For any fixed $\omega\ne0$ and $t>0$ the absolute geometric average of $e^{iR\omega t}$ is eventually at most $2/(M^2|1-e^{i\omega t/M}|)$, which vanishes. Assume the delay is bounded and positive almost surely, with **no nonzero common period in energy**. This means there is no $\Delta\ne0$ for which $\Delta t$ is an integer multiple of $2\pi$ almost surely. Two positive times with irrational ratio, both drawn with positive probability, suffice. Their actual values and probabilities need not be read. Noncommensurability remains a premise.

Now $J=b^2$ gives $D_0(t)=b$ almost surely but need not extend this identity analytically to zero. Use the same coefficients $c_g(t)$ as in Section 2 **before** assuming scalar compressions, replacing $w_j e^{-it\beta_j}$ by $a_j(t)$. At almost every sampled time,

```math
\sum_g |c_g(t)|^2\le
\left(2\sum_{j>l}|a_j(t)|\,|a_l(t)|\right)^2
=\left(\left(\sum_j|a_j(t)|\right)^2-b\right)^2\le(1-b)^2.
```

All quantities being squared are nonnegative. Equality in the $K$ test forces saturation almost surely, hence $\sum_j|a_j(t)|=1$. Since $|a_j|\le w_j$ and $\sum_j w_j=1$, all phases within each group agree almost surely. The no-common-period condition forces each compression to be scalar. The positive-gap argument and offset calibration now go through unchanged. A clock with one fixed duration fails the period condition exactly as in Section 4. This is a uniform requirement. In the main paper the device is fixed first and then a delay is drawn from a continuous distribution. Almost surely that delay avoids the particular device’s coincidences. No single preset delay has this guarantee against every device. Without an independent bound on the intercepts, nearly commensurate times can still make the test poorly conditioned.

[The replay](clock.py) uses synthetic spectra and exact rational Fourier coefficients for integer examples. It also illustrates reference calibration and clock failures. The limiting arguments are written proofs. No physical measurements were performed.
