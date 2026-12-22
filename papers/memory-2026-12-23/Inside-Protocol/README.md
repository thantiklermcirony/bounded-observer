# How long can a laboratory predict itself?

**Daniel John Murray · Bounded Observer · 22 December 2026 · R16 · Research note**

[All three studies](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/memory-2026-12-23/README.md) · [Duration bound in Lean](DurationTest.lean#L45) · [Finite sequence bound in Lean](Protocol.lean#L61) · [Numerical checks](protocol.txt) · [Code](protocol.py) · [Reproduce](Checks.md)

Imagine being given the state of a room and a clock. You can run your own experiments, remember the outcomes and choose your next operation. How well can you predict the results while leaving the entire exterior out of your simulation?

In a finite thermal world, one calibrated measurement of correlations across the boundary gives an error budget for **every finite sequence of such experiments up to a chosen total waiting time**. The measurement is a complex quantity assembled from many ordered correlations. It is not a single shot. Even if it is small, a preparation that is extremely rare at equilibrium can invalidate a prediction made without accounting for that preparation.

## 1. Statement

Fix a finite tensor split into lab $A$ and exterior $B$. The joint system starts in the faithful state $\rho=e^{-H/c}/Z$ with time-independent Hermitian $H$, $c>0$ and $\hbar=1$. Supply the energy scale $c$ and a valid upper bound $W$ on the full spectral width. Set

$$
u=\rho_A,\quad v=\rho_B,\quad \tau=u\otimes v,\quad
\lambda=\lambda_{\min}(u),\quad H_{\rm lab}=-c\log u.
$$

Predict the experiment using only $u$, $H_{\rm lab}$ and the specified lab operations. At each point on a fixed finite time grid the observer may apply any trace-preserving quantum operation on the lab and an initially independent memory. The memory may contain earlier measurement outcomes that control later interventions. The exterior is never directly operated on. Include all outcome branches, with no conditioning on success. During the waits only the system evolves, with the memory isolated or subject to the same independent operations in both models. Let $T$ be the sum of the nonnegative waiting times.

Read the ordered swap correlation $F(h)$ of [R15, section 4](https://thantiklermcirony.github.io/bounded-observer/records/Window/Which-law.pdf). For matrix units $E_{ab}=|a\rangle\langle b|\otimes I_B$ and $V=e^{-ihH}$ one needs

$$
C_{ab,ij}=\mathrm{Tr}(\rho E_{ab} V^\dagger E_{ij}V),\qquad
F(h)=\sum_{abij} C_{ab,ij} C_{ba,ji}.
$$

Here and below use independent trials on the equilibrium state to estimate the calibration data. A sequence of ordinary projective observations generally cannot supply these complex ordered correlations. Choose $h>0$ with $8hW\le\pi$. Define

```math
\beta=\frac{\pi\,\mathrm{Im}(F(h)^2)}{8ch}.
```

**Conditional result.** The total variation distance between the two entire outcome distributions and the trace distance between the two final lab-plus-memory states are each bounded above by

```math
\boxed{\displaystyle
\min\left\{1,\sqrt{\left(\frac12+\frac{(cT)^2}{\lambda}
                       \left(2+\frac{2W}{c}\right)\right)\beta}\right\}.}
```

For a target error $0<\epsilon<1$, if $0<\beta\le2\epsilon^2$, a sufficient horizon is

$$
T\le \frac1c\sqrt{\frac{\lambda}{2+2W/c}
          \left(\frac{\epsilon^2}{\beta}-\frac12\right)} .
$$

For example, $c=1$, $W=2$, $\lambda=1/4$, $\beta\le 10^{-4}$ certify error below 5% for $T=1$ since $\sqrt{24.5\times10^{-4}}<0.05$. These are hypothetical inputs. If $\beta=0$ the prediction is exact at every finite time under the assumptions. If the bound reaches one it gives no discrimination. A large upper bound alone does not establish that the simulation has failed.

## 2. From a local correlation to a global budget

Put $a=D(\rho\Vert\tau)$ and $b=D(\tau\Vert\rho)$ for quantum relative entropy in natural units. The two states have the same marginals, so

```math
J=a+b=\mathrm{Tr}\{(\rho-\tau)(\log\rho-\log\tau)\}
       =\mathrm{Tr}\{H(\tau-\rho)\}/c.
```

The doubled Hamiltonian $G=H\otimes I+I\otimes H$ has width at most $2W$. The two-copy reference $\rho\otimes\rho$ is Gibbs at the same scale. If $S$ exchanges the lab factors, the ordered correlation of $S$ is precisely $F$. Since $S=S^\dagger$ and $S^2=I$, both normalizers are one and the paired score of R15 section 7 is $\mathrm{Im}(F^2)$.

Direct differentiation gives $\mathrm{Im}F'(0)=2cJ$. Indeed the expectation of $G$ after exchanging the lab factors is twice the mean energy in $\tau$, and before exchange it is twice the mean in $\rho$. Thus the derivative of the paired score is $4cJ$. The short-wait inequality of R15 yields

$$
(2/\pi)h(4cJ)\le \mathrm{Im}(F(h)^2)\le h(4cJ),
\qquad J\le\beta\le(\pi/2)J.
$$

This is the link between a quantity accessible from the lab and the equilibrium comparison needed for the prediction. It still needs a calibration of $c$, a safe wait and the specified measurement access.

## 3. Run the comparison in the correct direction

For the proof only, adjoin the unseen state $v$ to the simulated lab. The comparison starts from $\tau$ and evolves with $K=-c\log\tau$. Since $\log\tau=\log u\otimes I+I\otimes\log v$, the ideal exterior stays in $v$ and independent of the rest. Choose the true generator $H_0=-c\log\rho$, shifting only the unobservable energy origin. Define

```math
L(t)=e^{-itK}-e^{-itH_0},\qquad R(t)=\mathrm{Tr}\{\tau L(t)^\dagger L(t)\}.
```

Weight the comparison by the **simulated** state $\tau$. Its correlations remain known throughout an arbitrary lab protocol. For $z=ct$ the [R14 phase estimate](https://github.com/thantiklermcirony/bounded-observer/blob/edeebeec5e6f75697b6bf6f3f7f13ff74cb2db9f/papers/witness-2026-12-22/PhaseBudget.lean) gives

```math
R(t)\le 2(z^2+|z|)\,b.
```

For many short waits the square root of this estimate is too large. A uniform width bound gives a second estimate that stays useful under subdivision.

Let $p_i$ be eigenvalues of $\tau$, $q_j$ eigenvalues of $\rho$, and $w_{ij}$ the squared eigenvector overlaps. If the extreme eigenvalues of $\rho$ are $m,M$ and the dimension is $n$, then $m\le q_j\le M$ and $nm^2\le p_i\le nM^2$. The latter follows by tracing the operator inequalities for $\rho$ over each factor and multiplying the resulting marginal bounds. Since $nm\le1\le nM$ and $M/m\le e^{W/c}$,

$$
|x_{ij}|=|\log p_i-\log q_j|\le 2W/c.
$$

Expanding in both eigenbases, $R$ is a sum of phase chord squares weighted by $p_i w_{ij}$. For $g(x)=x+e^{-x}-1$, the R14 scalar lemma gives $x^2\le(2+|x|)g(x)$. The phase chord has magnitude at most $|zx|$. Since $\sum p_i w_{ij}g(x_{ij})=b$, we obtain

$$
R(t)\le z^2(2+2W/c)b .
$$

## 4. The whole record, including feedback

Let $e_i$ denote the trace distance of the actual and comparison global states, including all memory, after the first $i$ waits and any intervening local operations. Trace distance is half the trace norm. Quantum Pinsker and contractivity give $2e_0^2\le a$. Let $\sigma_i$ be the **predicted** lab marginal immediately before wait $i$, averaged over histories. Use any $r_i$ satisfying $\sigma_i\le r_i u$. The best such number is the largest eigenvalue of $u^{-1/2}\sigma_i u^{-1/2}$. The choice $r_i=1/\lambda$ always works.

Use the triangle inequality with the true unitary applied to both inputs, followed by a comparison of the two unitaries on the ideal input alone. The trace distance in the second comparison is bounded by the norm of the difference of output purifications with a common initial purification. Its square is therefore bounded by

```math
\mathrm{Tr}\{(\sigma_i\otimes v)L(t_i)^\dagger L(t_i)\}\le r_i R(t_i).
```

The exterior is uncorrelated on the **ideal** trajectory even if the lab is entangled with its memory. This is why a marginal bound suffices here. Subsequent shared operations are contractive. In particular

$$
\max(0,e_{i+1}-e_i)^2\le r_i R(t_i).
$$

This proof applies to feedback as a channel on the lab and its memory. It does not promise low error after division by the probability of a rare, selected branch. A protocol whose choices alter the schedule must first be realized on a common time grid with identical free evolution between opportunities to intervene.

Write $z_i=ct_i$. Combining the two risk estimates separately at each wait gives

```math
S_*=\sum_i \sqrt{r_i\min\{2(z_i^2+|z_i|),\ z_i^2(2+2W/c)\}}.
```

The final distance satisfies

```math
e_k\le e_0+S_*\sqrt b,\qquad
e_k^2\le (1/2+S_*^2)(2e_0^2+b)\le(1/2+S_*^2)\beta .
```

The middle step is Cauchy–Schwarz. Using $`S_*\le cT\sqrt{(2+2W/c)/\lambda}`$ proves the headline result. Partial trace and final readout preserve the bound. Splitting any wait into smaller waits does not inflate the duration-only certificate. The tighter predicted $r_i$ can be used when the lab's own planned actions are known.

## 5. Why rare preparations matter

Take two qubits, $P=|1\rangle\langle1|$, $H=P\otimes(EI+Z)$, $E>1$, $c=1$. Write $p=e^{-E}\cosh(1)/(1+e^{-E}\cosh(1))$ for the probability of the excited lab state. Then $u=\mathrm{diag}(1-p,p)$ and $W=E+1$. The exterior has mean sign zero conditional on lab zero and $-\tanh(1)$ conditional on lab one. Hence

$$
J=p(1-p)\tanh(1).
$$

Locally discard the initial lab state and prepare $|+\rangle$. The exterior stays in $v$. Wait $\pi/2$. In the real reduced state the magnitude of the off-diagonal element is $p\tanh(1)/2$ since the two signs contribute opposite phases. The simulated state is pure with off-diagonal magnitude $1/2$. Their populations agree, so trace distance is at least $(1-p)/2$. The lab can distinguish the states with a suitable final measurement.

As $E$ increases, the measured budget $\beta$ tends to zero exponentially. Even multiplying it by the growing width cannot save the formula obtained by **deleting** the preparation factor. That false bound tends to zero, while the actual distance tends to one half. For the reset input the smallest admissible factor is $1/[2p(1-p)]$. The correct bound can reach one, indicating insufficient information for a useful guarantee.

| Energy offset | Computed entropy sum | Lab distance | Incorrect bound with factor one | Valid duration bound, capped |
|---:|---:|---:|---:|---:|
| 10 | 0.00005335 | 0.499983 | 0.070710 | 1 |
| 14 | 0.0000009772 | 0.500000 | 0.011041 | 1 |
| 18 | 0.00000001790 | 0.500000 | 0.001670 | 1 |

Values are rounded. See [the reproduction script](protocol.py) for the floating-point calculations. The limiting argument is independent of rounding.

## 6. What this closes and what it leaves open

The question answered here is whether a lab can certify an error tolerance for ignoring the rest of a **specified finite thermal system** during an experiment. The certificate uses the lab marginal and ordered correlations, an energy scale, a width bound, and specified interventions. It works for arbitrary finite memory and feedback on a fixed schedule. The fact that the ideal simulation uses only the lab state does not imply that an observer can measure the necessary quantities without cost.

The two central failure modes are unknown high frequencies and rare preparation. The first can make a single wait misleading. The second can amplify dynamics that had very little weight at equilibrium. The result does not select a prior tensor split, prove the actual universe is thermal, identify every hidden Hamiltonian or establish fundamental dynamics from boundedness.

For data, a rigorous upper confidence bound for the score, a lower bound on $\lambda$, and simultaneous uncertainty bounds on the other inputs would be necessary. No physical trials were performed. A negative score inconsistent with calibrated uncertainty would challenge the assumptions. It should not be clipped into evidence of closure.

### Scope of verification and related work

The two new Lean modules verify the scalar risk, finite-wait and accumulation steps with the hypotheses exposed. The identification of the measured slope, the partial-trace eigenvalue comparison, the quantum-channel argument, the improved mixed per-wait minimum and the rare-input construction are written mathematics. [Checks.md](Checks.md) identifies the boundary in detail.

The proof uses standard tools from quantum information. See [Wilde, Quantum Information Theory, chapter 11](https://fenix.tecnico.ulisboa.pt/downloadFile/2533893265759205/Quantum%20Information%20Theory%20%28Mark%20M.%20Wilde%5D%20%282017%29.pdf#page=347) on the quantum Pinsker inequality and [Beaudry and Renner](https://arxiv.org/abs/1107.0740) on data processing. [Adaptive channel discrimination](https://arxiv.org/abs/1803.02834) and [Hamiltonian learning via energy and entropy inequalities](https://arxiv.org/abs/2410.23284) are related lines of work. The working note makes no priority claim.
