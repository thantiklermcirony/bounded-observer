[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Cycles/Balance.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What exact restoration requires of the interaction

[Guide](README.md) · [Formal rule](../../collection/Inside-Cycles/Balance.lean#L56) · [Pointer](../../collection/Inside-Cycles/Dual.lean#L97) · [Numerical tests](../../collection/Inside-Cycles/bench.py) · [Output](../../collection/Inside-Cycles/bench.txt) · [Global condition](Boundary.md)

**Question.** Can an observer learn a property of a source, return it with all correlations intact, and have its requirement of restoration determine the interaction? In the three-mode, two-channel model below it determines a particular combination of the pair tests. A separate scale, direct exchange and the existence of simultaneous control remain free.

## 1. Fix the experiment before solving it

There are two like carriers on modes 1 and 3 and a conjugate on mode 2. They share one frame. Use the fundamental $V_n=\mathbb C^n$ and its dual, with $n>1$. Let $P$ and $Q$ project on the normalized singlets of 23 and 12. Let $S$ exchange the outer labels. The two placements $U$ and $V=SU$ put the same incoming information on either end. It may be correlated with any spectator. Write $x=1/n$. Contracting the matched labels gives

$$
PU=U,\quad PV=xU,\qquad QU=xV,\quad QV=V.
$$

As inclusion maps, $U^\dagger V=xI$. For any nonzero common input the two images are independent. Define $K=P+Q-I$. Then $KU=xV$ and $KV=xU$. On the orthogonal complement of the two placements, $K=-I$. This distinction drives the [thermal test](Neutral.md).

Take a neutral pointer with two basis states. Encode its two branches as $U|0\rangle$ and $V|1\rangle$. A controlled exchange $C=\mathrm{diag}(I,S)$ does this from a source at $U$ and also decodes it. Require return for arbitrary stopping times. In finite dimension this is exactly invariance of the encoded space under the time-independent generator, by differentiation at zero and the exponential series. The inverse question concerns a reader with this encoding that acts trivially on the incoming information.

## 2. Solve for the generator

Allow sums of terms that each involve at most two of the three matter modes and any pointer matrix. Require each matter term to commute with the common $U(n)$ action. The two-like tensor decomposes into two inequivalent irreducible spaces, symmetric and alternating. In a mixed pair, scalar and traceless matrices give the two spaces. Schur's lemma therefore allows identity and exchange on like modes, identity and singlet test on unlike modes. See [Bondesan and Quella, sections 5.2–5.3](https://arxiv.org/pdf/1405.2971#page=24) for the mixed-tensor diagram algebra. These representation choices are physical inputs. The Lean calculation starts with the resulting span.

Write the forward block $L=i_0I+aP+bQ+cS$ with complex coefficients and the reverse block $L^\dagger$. Exact conversion on both branches requires $LU=hV$ and $L^\dagger V=\bar h U$. The first gives $i_0+a=0$ and $h=c+bx$. The second gives $i_0+b=0$ and $h=c+ax$. Thus

$$
\boxed{L=a(P+Q-I)+cS,\qquad h=c+a/n.}
$$

[Balance.rule](../../collection/Inside-Cycles/Balance.lean#L56) proves both directions. If one starts only on branch zero, the first derivative must land in the encoded plane. If $h\ne0$, invariance along that trajectory and the second derivative force the image of branch one to lie there too. Here each allowed operator acts on the placements by scalars independently of the spectator.

For diagonal blocks written in the same basis the conditions are $c_{00}+b_{00}x=0$ and $c_{11}+a_{11}x=0$. With the same coefficients across two distinct sizes, each of these four coefficients vanishes. The diagonal energies on the encoded plane are then independent of size. Without the controlled exchange, keeping the same placement $U$ on both branches instead gives $c+bx=0$ for the mixing block. At two sizes this removes both terms and leaves a constant.

Hence the size-dependent part of the encoded generator in this class has one form. Pure exchange $a=0$ is equally legal and reads nothing. Couplings that depend on size, extra modes, time scheduling and many-body terms lie outside the classification. For instance $a=n,c=0$ gives a constant response even with perfectly balanced bonds. To interpret a rate as $1/n$, fix $c=0$, choose a common real scale $a=g>0$, remove detuning, and calibrate. A reference coupling $g(2P-I)$ on $U$ gives the unit rate if the same $g$ is available.

## 3. Give back what was measured

With $\hbar=1$ and $X$ the pointer flip, choose $H=gX\otimes K$ in pointer-first order. From the preceding action,

$$
C e^{-itH} C (I_2\otimes U)=(I_2\otimes U)(e^{-igtX/n}\otimes I).
$$

[ContinuousPair.pointer](../../collection/Inside-Cycles/Dual.lean#L97) checks the full exponential for a complex parameter, including all outside columns. A blank pointer flips with probability $\sin^2(gt/n)$. A single binary sample cannot identify an arbitrary integer. In the promised set $`\{2,3,4\}`$ two pulses of lengths $6\pi,3\pi$ in units of $1/g$ suffice. The first flips exactly for 4. If it did not flip, the second flips exactly for 2.

In the pure phase-clock model of [Signed](Signed.md), finite orthogonal labels have rates $|\lambda_i|\le1$ and weights $w_i$. Exact separation needs vanishing Fourier averages at gaps $1/12,2/12,3/12$. Let $T$ be dimensionless exposure. Set $u_i=\cos(T\lambda_i/12)$, $b=\cos(T/12)$ and $a=\sqrt{2}/2$. If $T<9\pi$, every $(u_i-b)(u_i-a)^2$ is nonnegative, while its weighted average by the three cosine equations is $-(a+b)<0$. Equal weights at $-1,-1/3,1/3,1$ attain the bound with sine terms cancelling by symmetry. [Band.length](../../collection/Inside-Cycles/Duration.lean#L22) and [Band.attained](../../collection/Inside-Cycles/Duration.lean#L62) certify the cosine argument. More general noncommuting controls are outside this optimality result.

A diagnostic of false restoration is $K_\delta=K+\delta(P-Q)$. On the two placements it squares to $\Omega^2 I$, $\Omega^2=x^2+\delta^2(1-x^2)$. With $\tau=gt$ the flip probability is $\sin^2(\Omega\tau)$ while the weight **outside** the returned placement is

$$
\frac{\delta^2(1-x^2)}{\Omega^2}\sin^2(\Omega\tau).
$$

Indeed $K_\delta U=xV+\delta(U-xV)$, with perpendicular terms. At $n=3,\ \delta=\sqrt{5/32}$ the flip law is identical to the balanced two-colour law for every time. At $\tau=1.21$ it loses 17.97% of the return weight. The [full tensor calculation](../../collection/Inside-Cycles/bench.txt) also fails the return test if the centering term $-I$ is omitted. In the pointer coupling that term changes the relative phase.

## 4. A check without a clock or a coherent pointer

For the earlier [three-spin proposal](Lab.md), use only simultaneous evolution under $H_0=\alpha P+\beta Q+\gamma I$ with real coefficients. Prepare either placement and test either placement. Write $q_{V\leftarrow U}$ for the crossed probability and $q_{U\leftarrow U},q_{V\leftarrow V}$ for the two survival probabilities. Use the same distribution of pulse parameters for each setting. For fixed couplings of like sign,

$$
\boxed{p=q_{V\leftarrow U}-
\sqrt{(1-q_{U\leftarrow U})(1-q_{V\leftarrow V})},\qquad p=1/n^2.}
$$

To derive it, drop the global phase. On the two-placement plane $J=\alpha P+\beta Q$ satisfies $J^2-(\alpha+\beta)J+\alpha\beta(1-p)I=0$. Set $\Delta^2=(\alpha-\beta)^2/4+\alpha\beta p$. The propagator after removing its mean energy is $`\cos(\Delta t)I-i[\sin(\Delta t)/\Delta]\,(J-(\alpha+\beta)I/2)`$. The loss from $U$ comes from the component of $\beta xV$ orthogonal to $U$. The loss from $V$ similarly uses $\alpha xU$. The crossed amplitude is $x[\cos(\Delta t)-i(\alpha+\beta)\sin(\Delta t)/(2\Delta)]$. With $h=p(1-p)[\sin(\Delta t)/\Delta]^2$ this gives

$$
(1-q_{U\leftarrow U},1-q_{V\leftarrow V},q_{V\leftarrow U}-p)
=h(\beta^2,\alpha^2,\alpha\beta).
$$

Use the continuous limit at zero. Common time jitter only averages $h$. Even an arbitrary common multiplicative fluctuation in the two couplings works because it multiplies all three entries by the same square as well as changing $h$. Opposite signs require addition in the boxed formula. Varying the ratio makes the subtraction underestimate $p$ by Cauchy–Schwarz, strictly unless the two weighted coupling variables are nonnegatively proportional or one is zero. At $n=2,t=\pi$ mix $(1,0)$ and $(0,1)$ equally in all settings and the inferred value is $-1/8$.

**Experiment.** Randomize the three settings and repeat at several pulse durations and nominal bond ratios. Include a zero-duration direct measurement of $p$, reversed cross-test and known ratio drift. Check whether the corrected estimate stays at that reference. Estimate uncertainties on the underlying probabilities before applying the square root, especially near zero loss. A result consistent with the identity checks the two-projector dynamics. Any two real rank-one projectors with overlap $x$ give the same algebra. Identifying $x$ with inverse dimension requires independent evidence for the singlet construction. The published [Qiao experiment](https://arxiv.org/pdf/2001.02277v2#page=5) uses a different preparation and supplies no such three-setting test.

## 5. Why a fixed digital circuit can run out of answers

In the unnormalized basis $U,D=V-xU$, $P$ keeps only the first component and $Q=SPS$. Exchange takes $U$ to $xU+D$ and $D$ to $(1-x^2)U-xD$. A finite sequence of these operations with fixed workspace matrices, additions and branches gives polynomial coordinates in $x$. [Rigidity](../../collection/Inside-Cycles/Rigidity.lean#L64) proves that a finite list of real polynomial amplitudes whose squares sum to one at infinitely many distinct arguments must be constant. The equality is a polynomial identity. Each component is then bounded on the entire real line. Split complex amplitudes into real and imaginary parts and retain all outcome and environment labels.

The argument survives adding any **fixed** number of clean normalized singlet pairs if each must be returned. A matching permutes which conjugate belongs to each carrier. Like swaps permute the matching. A matched projector fixes it. An unmatched projector reconnects two pairs with factor $1/n$ from contraction of their common index. Rejection is subtraction from identity. Closing a final matching against the original one gives one free index per cycle of the relative permutation $\sigma$, hence $`n^{\#\mathrm{cycles}(\sigma)-k}`$ for $k$ pairs. Linear combinations, fixed control amplitudes and finite branches preserve polynomial dependence. To include one unknown incoming state, test exact restoration on half a singlet with its untouched external partner.

[Oracle.loops](../../collection/Inside-Cycles/Diagrams.lean#L14) and [Oracle.same](../../collection/Inside-Cycles/Diagrams.lean#L58) check the normalized exchange-law evaluation and the polynomial obstruction for this diagram grammar. The translation from a laboratory circuit into the grammar is a hypothesis to audit. Exact restoration at infinitely many sizes would put unit norm in the return amplitudes and make their entire record constant. An unreturned system, conditioning on selected successful trials, approximate recovery, an unbounded loop, a finite promise or an arbitrary analog interaction can evade the argument. The [32-reflection construction](Phase.md) uses the finite promise. The continuous reader uses simultaneous evolution with nonpolynomial dependence on $x$.

These results narrow the permitted couplings for a given task. To infer a universal dynamical law one must still explain why the relevant degrees of freedom, controls, locality, energy normalization and type of clock are physically available.
