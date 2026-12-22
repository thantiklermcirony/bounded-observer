[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Comparison/Control.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a faulty comparator imitate the two peaks?

[Amplitude identity](../../collection/Inside-Comparison/Arms.lean) · [Central count test](../../collection/Inside-Comparison/Peaks.lean) · [Stress test](../../collection/Inside-Comparison/control.py) · [Results](../../collection/Inside-Comparison/control.txt)

**Yes.** Equal sources with different losses on the two arms can imitate every count in the unequal-source experiment. A fixed gain error is correctable without knowing either dimension. A loss that follows the hidden assignment can survive a source swap. To separate these possibilities we need to retain the failures, change the routing and sometimes recombine the answers **before** anyone records which arm won.

## 1. Two tests of the same device

Take neutral sources of sizes $n,m\ge2$ with the [scalar response](../Inside-Cycles/Probe.md) $x=1/n$, $y=1/m$. The blank couples to answer labels $+,-$ with real positive amplitudes proportional to $x,y$. The matched generator in [Arms.lean](../../collection/Inside-Comparison/Arms.lean) leaves $nL-mR=0$ throughout, with $L,R$ the two answer vectors including any common transport coordinates. Starting blank, the occupied answer space therefore factors as

$$
|\psi\rangle\otimes|\chi\rangle,\qquad
|\psi\rangle=\frac{m|+\rangle+n|-\rangle}{\sqrt{n^2+m^2}}.
$$

The norm of $\chi$ sets the ready probability. In the three-state example with dimensionless exposure $t$ it is $`\|\chi\|^2=\sin^2(t\sqrt{x^2+y^2})`$. For arbitrary common exposure distributions, conditioning on a positive ready rate leaves the same answer state. This includes common detuning and identical extra propagation as long as the proportionality survives on **the same environment coordinates**. Two distinct baths can share rates yet leave distinguishable records of the arm.

On separate runs choose the readout after the interaction. A ready test must distinguish the answer space from blank without resolving the two answers if recombination follows.

* **Count.** In the label basis the plus probability is $p=m^2/(n^2+m^2)$.
* **Recombine.** Measure the projector onto $(|+\rangle-e^{i\phi}|-\rangle)/\sqrt2$. For a normalized ready density matrix $\rho$ the probability is $D_\phi=1/2-\mathrm{Re}(e^{i\phi}\rho_{+-})$. The ideal values are

$$
D_0=\frac{(m-n)^2}{2(m^2+n^2)},\qquad D_{\pi/2}=\frac12,\qquad
(2p-1)^2+(1-2D_0)^2=1 .
$$

For equal sources the difference port must be silent. For known proposed sizes one may instead project onto $(n|+\rangle-m|-\rangle)/\sqrt{n^2+m^2}$, which must be silent for that ordered pair. This weighted check requires a correctly calibrated analyser independent of the fitted data. Changing $\phi$ by $\pi$ reverses the fringe. A blocked arm should give $1/2$ after a balanced recombination. Exchange the output detectors too, so a dead detector cannot pass the null by itself.

A completely dephased mixture with the same counts gives $D_\phi=1/2$ at every phase. If each path has a normalized environment record, the off-diagonal element acquires their overlap, including its phase. A permanent orthogonal copy anywhere outside the analyser kills this fringe. A ready notification common to both arms can preserve it. This is the usual [which-path dephasing mechanism](https://www.nature.com/articles/36057). A test after irreversible label registration cannot assume access to the earlier phase. A trusted analyser tests coherence of the state it receives. Other coherent devices could prepare the same state.

**A numerical counterfeit.** In units of the common coupling take

```math
H=\begin{pmatrix}0&x&y\\ x&0&0\\ y&0&\Delta\end{pmatrix}.
```

At $n=m=3$ and $t=2$, a detuning $\Delta\simeq1.438595$ reproduces $p=9/13$ for the ideal $(2,3)$ comparator. Its $D_0\simeq0.490668$ differs from the predicted $1/26$. At $t=0.7$ the detuned plus probability falls to $0.521562$. A deliberate change of the common exposure and a phase scan both catch this example. If one samples the arms at different times or through different windows, the observed odds acquire the ratio of their integrated transport weights. With unconstrained windows this factor can be arbitrary. Averaging over the same time law for both arms is safe in the matched model.

## 2. Swap the sources and keep the failed trials

Write $R=(m/n)^2$. Let $\lambda>0$ be the ratio of squared arm gains times the ratio of detection efficiencies. Suppose this nuisance factor is fixed under rerouting and the measured odds factorize. In the forward, reversed and equal-source settings the **population** plus odds are

$$
O_F=\lambda R,\qquad O_R=\lambda/R,\qquad O_E=\lambda .
$$

Thus $(O_F/O_R)^{1/4}=m/n$ and $O_FO_R=O_E^2$. One can use the latter as a separate consistency check. This is a [cross-ratio cancellation](https://www.bnl.gov/userscenter/thesis/past-competitions/2019/thesis/thesis_christopher_dilks.pdf#page=56). Counts estimate odds with sampling error. Zero counts warrant interval bounds. The swap identifies only the ratio of the effective responses. A source-specific strength $g_n$ would replace $1/n$ by $g_n/n$ everywhere.

**Exact correction for the count experiment.** Take one independent ready result from the test setting and one from an equal-source reference. Keep the test result only if they disagree. The two discordant probabilities are $p_F(1-p_E)$ and $(1-p_F)p_E$, so the kept odds are $O_F/O_E=R$ exactly. The reversed test gives $1/R$. No numerical gain estimate is needed. The success probability per ready pair is the sum of the discordant probabilities. At $\lambda=1$ it is $1/2$. Each retained sign then costs four ready readings on average. The rule even tolerates a random gain common within each independent pair, since the two discordant probabilities remain in fixed proportion conditional on that gain.

**If an equal reference is unavailable**, use a forward and a reversed ready sign. Among discordances, the probability of forward plus is $q=R^2/(1+R^2)$. This would sharpen the split artificially if used directly. The following optional classical procedure recovers the target exactly.

1. Propose a fair random sign. Draw independent discordances. Success means the forward sign matches the proposed sign.
2. On a success emit the proposed sign. On the $`j`$th consecutive failure abandon this proposal with probability $1/(2j)$, otherwise continue. Restart with a fresh fair sign after abandonment.
3. For a success chance $z$ per draw, the chance of reaching draw $j+1$ is $(1-z)^j\binom{2j}{j}/4^j$. Summing gives mean draws $1/\sqrt z$ and acceptance probability $\sqrt z$ by the binomial series. This uses [Mendo's square-root construction](https://arxiv.org/pdf/1612.08923#page=5).

Consequently emitted plus odds are $\sqrt{q/(1-q)}=R$ and the expected discordances per output are $1/\sqrt{q(1-q)}=R+1/R$. Divide by the discordance probability to obtain mean ready pairs. Both correction procedures require extra preparations, memory and a stopping rule. They reconstruct a classical distribution and supply no evidence of coherence. The raw experiment, the correction and the alternative-basis experiment must be reported separately.

**An undetectable loss from the retained counts alone.** With equal sources start with a fair label. Retain plus with probability one and minus with probability $4/9$ on the forward assignment. Reverse those efficiencies on the other assignment. Both have the same total retention $13/18$. The retained signs have exactly the $(2,3)$ probabilities $9/13$ and $4/13$. The swap and a fair equal-source reference both pass the odds checks. This counterfeit can also arise from a hidden batch-dependent apparatus bias unrelated to the sources. Suitable controls include concealed random routing, sham swaps, equal sources in both assignments, independent arm injections, and recorded readiness, timing, rejects and detector identity. Arbitrary assignment-dependent filtering cannot be ruled out by the surviving labels.

## 3. How delicate is the first dip?

Draw one hidden assignment $B=\pm1$ per block with equal probabilities. Hold it fixed for $k$ independent ready signs. Let $J$ count plus signs. Conditional plus probabilities are $p,1-p$ for the two assignments. Redrawing the assignment for every sign instead yields a fair binomial. Copying one resolved sign into many registers also fails the independence requirement.

Put $d=\log R\ge0$ by ordering the sizes and $\delta=2p-1=\tanh(d/2)$. Up to a constant, the mass $M_j$ at $J=k/2+j$ equals $\binom{k}{k/2+j}\cosh(jd)$. Comparing consecutive masses on the right gives

```math
M_{j+1}>M_j
\iff (k+1)\delta\,\tanh((2j+1)d/2)>2j+1.
```

This follows by taking the difference and sum of the two hyperbolic cosines. For $d>0$, $\tanh(ud/2)/u$ decreases strictly with $u>0$ since $\sinh(2z)>2z$ for $z>0$. Once the outward masses begin to decrease, they keep decreasing. A tie can give a plateau. For even $k$ the first step has $j=0$ and the centre splits exactly when $(k+1)\delta^2>1$, as checked by [Peaks.correlation](../../collection/Inside-Comparison/Peaks.lean). For odd $k\ge3$ the central pair is tied by symmetry. Its outer neighbours beat it exactly when $k\delta^2>1$, by taking $j=1/2$.

For adjacent sizes $m=n+1$ write $N=n(n+1)$, which is even. Then $\delta=(2n+1)/(2N+1)$, and $\delta^{-2}=N+1-N/(4N+1)$. The first strict split is **at** $k=N$ for even blocks and at $k=N+1$ for odd blocks. At that first even size

$$
\frac{M_1}{M_0}-1=\frac{N}{N+2}\cosh d-1=\frac1{2N(N+2)} .
$$

The mathematical onset can be much smaller than sampling noise.

| Adjacent sizes | First even size | Neighbour excess relative to centre | Maximum absolute prior shift preserving both rising steps |
|---|---:|---:|---:|
| 2, 3 | 6 | 1.0417% | 0.007692 |
| 3, 4 | 12 | 0.2976% | 0.002857 |
| 4, 5 | 20 | 0.1136% | 0.001355 |
| 10, 11 | 110 | 0.00406% | 0.000108 |

**Prior distortion.** If the fraction of completed blocks assigned forward is $\alpha$, the two neighbour ratios at $N$ are

$$
\frac{N}{N+2}\big[\cosh d\ \pm(2\alpha-1)\sinh d\big].
$$

Both exceed one exactly when $|\alpha-1/2|<1/[2(2N+1)(2n+1)]$. The table gives rounded boundary values. With independent per-attempt retention rates $a_+,a_-$ and a rule requiring all $k$ attempts to be ready, the completed-block odds are $(a_+/a_-)^k$ under an initially fair assignment. Instead allocate balanced blocks, collect a fixed number of ready outputs within each, and publish all attempts. If a cap or timeout causes attrition, analyse that selection explicitly. Conditioning on completion can also bias the signs if run lengths depend on the answers.

**Response distortion.** For a still symmetric, independent experiment with contrast $\delta'>0$, the open interval

$$
\frac1{\sqrt{N+1}}<\delta'<\frac1{\sqrt{N-1}}
$$

ensures the first strict even split is $N$, with a strict centre maximum two steps earlier. A symmetric label flip rate $e$ changes the contrast to $(1-2e)\delta$. Equivalently the log odds must fall strictly between twice the inverse hyperbolic tangents of the displayed bounds. In the swap-only correction a change from $\lambda_F$ to $\lambda_R$ shifts the reconstructed log odds by $\tfrac12\log(\lambda_F/\lambda_R)$. These bounds apply when reversal still complements the output law and the contrast is constant. A fixed asymmetric gain in the raw data can break that symmetry.

For $3$ versus $4$ the neighbour ratios at $k=12$ are both $1.002976$. A prior of $0.51$ gives $0.992560$ and $1.013393$. A fair prior with 1% symmetric label flips gives $0.996731$ on each side. Both flaws erase the predicted central dip. Conversely a fair random block bias with the target contrast can create the full mixture from identical sources.

## 4. A check before revealing the assignment

There is a stronger bridge between the fringe and the count law. Suppose a hidden variable $\lambda$ is drawn once per block. Given it, the ready systems are independent copies of an arbitrary two-level density matrix $\rho_\lambda$. Allow any distribution of $\lambda$, including common gain drift. Require the same completed-block population in every readout setting. Randomly choose which observable to measure on each fresh copy after readiness.

Let $c_\lambda$ be the conditional mean label sign and let $v_\lambda$ be the two phase contrasts $(1-2D_0,1-2D_{\pi/2})$ conditional on $\lambda$. Write $C$ for the mean product of **two different** label signs in one block and $v$ for the average phase contrasts. The determinant of a density matrix is nonnegative, so $`c_\lambda^2+\|v_\lambda\|^2\le1`$. Conditional independence gives $C=\mathbb E c_\lambda^2$. Hence

```math
\boxed{\displaystyle
\epsilon=1-C-\|v\|^2
=\mathbb E[1-c_\lambda^2-\|v_\lambda\|^2]
+\mathbb E\|v_\lambda-v\|^2\ \ge0.}
```

**At equality** the conditional states are pure and their phase contrasts are identical almost surely. The only possible sign means are then $\pm\sqrt C$. If the average sign is zero and $C>0$, they must have equal weights. Thus these measurements force the entire symmetric two-binomial count law at every block size under the conditional-copy assumption. At $C=0$ the labels are fair. In the real positive ideal setting this gives $C=4D_0(1-D_0)$. A phase measurement on fresh runs predicts the central split through $(k+1)4D_0(1-D_0)>1$ for even $k$. Neither routing labels nor an absolute exposure clock enter this relation.

**Near equality** put $`q_\lambda=1-c_\lambda^2-\|v_\lambda\|^2`$. Then

$$
c_\lambda^2-C=\epsilon-q_\lambda-
(v_\lambda+v)\cdot(v_\lambda-v),\qquad
\mathbb E|c_\lambda^2-C|\le A=2\epsilon+2\sqrt\epsilon .
$$

This follows from $\mathbb E q_\lambda\le\epsilon$, the norm bound of one and Cauchy–Schwarz. For $C>0$ replace $c_\lambda$ by its sign times $\sqrt C$, assigning ties either way. The mean absolute change is at most $A/\sqrt C$. Couple the original and replaced Bernoulli trials by common uniform random numbers. By a union bound the chance of any difference in $k$ signs is at most $kA/(2\sqrt C)$. The change needed to balance the replaced mixture weights is at most $(|\mathbb E c_\lambda|+A/\sqrt C)/(2\sqrt C)$. Their sum, capped at one, bounds the total variation distance to the ideal balanced count distribution with parameter $\sqrt C$. A model gap between two bin probabilities survives if it exceeds twice that bound. This conservative test can be inconclusive near onset.

The identity concerns population quantities. Apply simultaneous uncertainty bounds before inferring a deficit or a dip. Correlated ready states, a readout chosen before preparation or label-dependent attrition can violate the assumptions. A classical controller that prepares the two required pure states at random would pass the equality test too. The test constrains the states and the count distribution, leaving their microscopic cause open.

## 5. What to measure first

Commit the block histogram before uncovering assignments. Reveal the routing log and test each conditional distribution against a binomial, including dependence between successive answers. Use independent exposure settings, source reversals and equal-source controls. Challenge common readiness by changing the ready window. Phase checks must use fresh coherent runs. Agreement of just the two-point correlation with $\delta^2$ is insufficient to infer the entire count law without the mixture assumption.

For a preselected adjacent pair, once symmetry and conditional independence are assumed, each sign $Y=\pm1$ multiplied by its revealed assignment $B$ has mean $\delta'$. Its distribution is independent of $B$, so the products are independent even within a block under those assumptions. For $L$ such products the two-sided 95% Hoeffding radius is $\sqrt{2\log(40)/L}$. Require the entire interval, widened for bounded systematic errors, to lie inside the contrast interval above. This checks the **model-implied onset**. Seeing the dip directly calls for independent blocks and uncertainty intervals on the neighbouring bin masses.

Let $h$ be the distance of the ideal contrast to the nearer interval boundary. The [table](../../collection/Inside-Comparison/control.txt) reports the conservative count $\lceil8\log(40)/h^2\rceil$ giving a radius at most $h/2$. For $3$ versus $4$ this is 4,202,666 ready products before any correction overhead. This planning value supplies neither a minimum nor guaranteed detection. Repeated looks, multiple comparisons or correlated preparations require a revised analysis.

Run **python -B control.py** with NumPy and SciPy. The [script](../../collection/Inside-Comparison/control.py) exponentiates the three-state Hamiltonian, tunes a false positive by root finding, checks fixed-gain corrections and the square-root series, then uses exact fractions for finite mass ratios and prior bounds. It generates [control.txt](../../collection/Inside-Comparison/control.txt) without sampling. The phase analysis, stopping rules and robustness bounds here are mathematical checks under explicit device assumptions. No physical trial was conducted.
