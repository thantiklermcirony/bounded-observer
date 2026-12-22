[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Mixtures.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can an observer see the average in one trial?

[Guide](README.md) · [Local source law](Excess.md) · [Causal bound](Locality.md) · [Numerical checks](../../collection/Local-Gravity/checks.py)

A device can conserve stress at every point and still assign incompatible probabilities to the same preparation. This chapter tests the extra assumption needed to turn a mean field into an individual record.

## 1. Hold the apparatus fixed

Choose **one** of the two instruments, say the lighter design. The question here differs from the earlier test that compared different instruments. This time keep its Hamiltonian, initial reference, controller, carrier and initial classical gravitational data fixed. Change only the occupation $n$ of the prepared signal mode. An idle field takes the other $2-n$ quanta. Use the [matched construction](Excess.md), with the same compact plateau and a common state on all other modes. All these states have the same total mean stress on the initial slice.

Let
$$
 D=\frac{H^3 x^2}{8\pi}[I-8.5E_0]>0
$$
for this lighter design. For the material sample near time seven and $n=0,1,2$ the deterministic clock law predicts respectively
$$
 0,\qquad D+o(D),\qquad 2D+o(D).
$$
For $n=0$ the entire excitation in the patch is a constant idle field. It does no work on the apparatus. The two freely advancing clocks agree after correcting their initial slopes. For the heavier design reverse the orientation of the reported difference. The small terms here can be kept below $D/10$ using the strict regime of [Turning](../Clock-Tail/Turning.md). $D$ is a calculated scale for specified settings. No numerical amplitude or detector size is claimed.

## 2. One bit suffices

Compare $\rho_0,\rho_2$ and $\rho_c=(\rho_0+\rho_2)/2$. The last can be prepared by tossing a fair coin and forgetting the result. The mean law uses $u=1$ for it. Ask for a bit which fires inside the middle interval $(D/2,3D/2)$. In the ideal mean model its three probabilities are $0,0,1$ in that order.

This test can be embedded in [the carrier equations](Fluid.md). Use their classical comparison clock and a smooth function of $Y/D$ equal to one on $[0.8,1.2]$ and zero outside $(0.5,1.5)$. Use a nonnegative unit-integral pulse supported on $|T-7|<0.01$ near the central worldline. The relative drift in the leading unit response is at most $0.01(0.00758)/0.00517<0.015$ by [Turning](../Clock-Tail/Turning.md). Take the unloaded corrections small first and then the carrier perturbation below $0.05D$. The finite-time estimates also apply at zero amplitude, where the unloaded value is exactly zero and only an absolute error is needed. The proper-time rotation approaches a full flip for the middle case. For a fixed setting the rule is the same for all preparations. Its resolution is allowed to improve as $D$ shrinks. No finite laboratory resolution follows from this limit.

For an apparatus described by a fixed quantum effect on the initial input, with no preparation flag or other state-dependent input, its firing probability obeys
$$
 p_c=(p_0+p_2)/2 .
$$
Consequently $p_0,p_2\le\delta$ and $p_c\ge1-\delta$ require **$\delta\ge1/2$**. This statement needs only mixture consistency. It applies even with arbitrarily large apparatus and no locality constraint. It rules out using the above deterministic average as an individually resolvable record with conventional preparation statistics.

A possible objection is that an actual coin selects a branch. There is a second decomposition of the same density matrix, into the equally weighted states
$$
 |\pm\rangle=(|0,2\rangle\pm|2,0\rangle)/\sqrt2 .
$$
All products of two or fewer initial field operators have zero matrix element between the two endpoints. Transferring two quanta between modes takes four ladder operations. Both pure states have the same quadratic sources as $\rho_c$. Each therefore gives the middle result in the mean model, while both endpoint pure states give the outer result. Even assigning the deterministic rule only to *pure* inputs conflicts with decomposition independence. One may postulate extra preparation data or fundamental nonlinear statistics. Those choices abandon a premise of the test.

## 3. A sharper question for local measurements

Use a bit with its threshold near $Y=D$ that distinguishes the two **endpoints**. The same mean model predicts success approaching one. Under the local fixed-input assumptions in [Locality](Locality.md), any ordinary causal measurement on one copy has success at most
$$
 \tfrac12+(6/e-1)/\pi = 0.8842880921\ldots .
$$
The preparation label is absent. The partners of the two excited modes cannot yet reach the observer. Both usable quadratures have overlapping distributions for the two preparations. This is a test of a particular link between a quantum input and the observer's record. There is no such bound here for two different choices of hardware or access to the distant modes. A theory which grants access to the initial density operator via an additional classical field need not be an ordinary local quantum measurement. It must then explain how that field is set and how it responds to alternative preparations.

## 4. Why blurring only the mean cannot generally fix this

**Bounded effect lemma.** For finitely many oscillator modes, let $0\le E\le I$ be an effect. Suppose its probability depends only on the first and symmetrized second moments for every state supported on finitely many occupation vectors. Then $E$ is a scalar. A fixed positive *mean* occupation budget covering only such states below that budget gives the same conclusion. A hard cutoff on support or a fixed occupation sector changes the claim.

Proof. Compress to total occupation at most $N\ge2$. Any Hermitian matrix with zero trace and zero moments can be added with sufficiently small positive and negative coefficients to the normalized identity there. The probability must be unchanged. By finite-dimensional linear algebra the compressed effect is in the real span of the compressed identity, linear quadratures and quadratic moments. In normal order this is the span of $I,a_i,a_i^\dagger,a_i a_j,a_i^\dagger a_j,a_i^\dagger a_j^\dagger$ with Hermiticity imposed. Their coefficients are fixed already by matrix elements between the vacuum, one-particle and two-particle vectors. Thus the coefficients agree as $N$ grows. Diagonal elements on large occupations force each number coefficient to vanish. Off-diagonal elements between number vectors differing by the corresponding move grow like $\sqrt n$ or $n$ along a suitable sequence and force each other nonconstant coefficient to vanish. In the two-mode transfer case take both occupations large. The remaining identity coefficient gives the full bounded operator by density. For a mean budget, dilute any finite pair with identical moments by the same sufficiently large vacuum fraction, then cancel it using affinity. This proves the claim.

An entire probability distribution depending **only** on these moments on that domain, even through an arbitrary classical randomization, cannot be an informative quantum measurement. Each event would give such an effect. A mean reading alone can of course be quadratic. A measurement of it generally requires higher moments to predict the distribution.

If an unbiased real record has means $0,2D$ at the endpoints, its variance in their mixture is at least $D^2$ by the variance of the conditional means. More generally for a quantum measurement with first moment operator $A$, its second moment is at least $A^2$ as a quadratic form on the common domain. Dilate the measurement to a spectral measurement of $B$ with isometry $V$. The difference on a vector $v$ is $`\|(I-VV^*)BVv\|^2`$. The ideal spectral measurement attains the lower bound. Calibration on the three states alone does **not** fix $A$.

## 5. Scope and related work

The tension between deterministic expectation sourcing and quantum preparation statistics has a substantial history. See [Tilloy and Diósi on monitored sources](https://arxiv.org/abs/1509.08705) and [Oppenheim and collaborators on classical diffusion and quantum decoherence](https://arxiv.org/abs/2203.01982). Here the extra test is a particular local clock and carrier with matched initial gravity, a causal information ceiling and a [specific fluctuating observable](Record.md). No claim of experimental exclusion, a universal failure of semiclassical approximations, or a proof of quantized gravity follows.
