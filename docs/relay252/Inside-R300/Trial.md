[Reading edition](../README.md) · [R300 overview](../R300.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R300/Trial.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R300/index.html)

# Can the device have written one ordinary record?

Daniel John Murray · Bounded Observer · R300 · 27 December 2026 UTC

[Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R300/trial.py) · [Results](../../../papers/relay-2026-12-28/Inside-R300/trial.txt)

Three random bits go through a four-state device. Only afterwards does the reader learn which bit to retrieve. A high score alone is inconclusive. Combine it with measurements on the three returned signals from a different input. **One output triple per trial suffices.** There is no need to interfere different trials, reconstruct the device or assume it preserves every input label.

## Two tests and one inequality

Use the same closed device and initialization in both tests. It has a private register of dimension four, initially in a fixed state $\rho$ independent of the inputs. Any purifying reference stays inaccessible. No extra memory, shared seed accessible to the decoder or flag indicating the experiment is allowed. The proof even allows an arbitrary joint unitary on the register and the three qubits in place of three fixed calls.

1. Send three qubits in $|+\rangle^{\otimes3}$. Keep the complete output triple $\sigma$. For the 63 nonidentity products of $I,X,Y,Z$, write $\mu_P=\mathrm{Tr}(\sigma P)$ and $`R=\|\mu\|_2`$.
2. Send a uniform basis word $w$. Choose an independent uniform index from the three positions **after** the calls. The decoder receives only that index and the private register. The laboratory checks all returned labels against $w$, without telling the decoder. Write $B$ for passing this check and $G$ for a correct bit guess. Score

```math
 X_{\rm trial}={\bf1}_{B\cap G}-\tfrac13{\bf1}_{B^c},\qquad S=\mathbb E X_{\rm trial}.
```

Here are three rival explanations. Any **one** suffices for the bound.

- The three possible decoder measurements are compatible. One common measurement followed by classical processing could supply all three answers.
- The private states for the eight words commute after conditioning on correct return. Zero-weight branches can be ignored.
- The private states commute when the returned signals go unread. Even the correct-return branches need not commute.

Under any of these,

$$
 \boxed{S\le \frac34+\frac R{12}},\qquad
 R^2=8\mathrm{Tr}(\sigma^2)-1 .
$$

If the basis labels always pass, $S$ is simply the bit accuracy. The target with $R=0$ and accuracy $(1+1/\sqrt3)/2$ exceeds this limit by about $0.038675$. In fact this accuracy requires $R\ge 2\sqrt3-3$ under the rivals, or purity at least $(1+(2\sqrt3-3)^2)/8$.

## Why it works

Let $p$ be the largest eigenvalue of $\rho$. Its eigenvector contributes a positive term of trace $p$ and rank at most four to $\sigma$, by tracing out the four-state register. Hence the top four eigenvalues of $\sigma$ sum to $v\ge p$. Squaring separately on the upper and lower halves gives $\mathrm{Tr}(\sigma^2)\ge[v^2+(1-v)^2]/4$. Orthogonality of Pauli products gives the displayed purity identity. Therefore $p\le(1+R)/2$. This is the support argument of R299, and does not use label preservation.

For word $w$, write $\omega_w$ for the private state without the return check and $\tau_w$ for the unnormalized successful part. The joint unitary has a word-to-same-word block $A_w$ with operator norm at most one. Thus

$$
 0\preceq\tau_w=A_w\rho A_w^\dagger\preceq pI,\qquad
 \tau_w\preceq\omega_w.
$$

For any joint guessed word $Y$ obtained by a measurement with effects $M_y$ on the private register,

```math
 \Pr(Y=w,B)=\tfrac18\sum_w\mathrm{Tr}(M_w\tau_w)
 \le p\,\mathrm{Tr}(I_4)/8=p/2.
```

In the first rival the joint word is available by definition. In the second, measure in a common eigenbasis of the $\tau_w$. Given that label, sample each possible answer with its original diagonal measurement probability. This produces a joint word with the required marginals on all successful branches. A wrong word answers at most two of the three questions correctly. Therefore $\Pr(G,B)\le 2\Pr(B)/3+p/6$. No penalty for failed returns is needed in these two cases.

In the third rival the same construction works for the $\omega_w$ only. Write $b=\Pr(B^c)$. The joint word has unconditional accuracy at most $p/2+b$, so $\Pr(G)\le 2/3+p/6+b/3$. Subtracting the penalty gives $S\le 2/3+p/6$ in this case too. In particular, with no return audit but an independently justified upper bound $`b_*`$, the unconditioned bit accuracy under this third rival is bounded by $`3/4+R/12+b_*/3`$.

**Two controls.** The [calculation](../../../papers/relay-2026-12-28/Inside-R300/trial.py) exhibits a commuting joint unitary example at $R=0$ with correct labels and score exactly $3/4$. Another device swaps the first two signals with a maximally mixed two-qubit register. Apply a controlled sign between the original first bit, now private, and the third signal. On the plus input the sign destroys the third signal's local coherence after tracing out the private bits. The returned triple is exactly $I/8$. On basis inputs the register has the first two bits perfectly, giving raw accuracy $5/6$. But three quarters of the words are returned incorrectly and the penalized score is $-1/24$. These controls use the broader joint-unitary model.

**Distance from an ordinary record.** Allow arbitrary $\omega_w$. For any complete dephasing $\mathcal D$ in a common private basis, apply the simulated decoder to the original states by first dephasing them. Its unconditional score differs from the real decoder's by at most

```math
 \eta=\tfrac18\sum_w\tfrac12\|\omega_w-\mathcal D(\omega_w)\|_1 .
```

Its answers arise from a joint measurement on the original states. The preceding whole-word bound still applies. Thus any positive excess $S-3/4-R/12$ lower bounds $\eta$ in **every** basis. This measures disturbance of the private ensemble, without identifying any particular physical memory coordinates.

## A prospective finite test

Use independent fresh trials. Allocate $n=2600$ triples separately to each of the 63 Pauli products. Measure each nonidentity factor locally and multiply the signs. Ignore identity factors. This needs only the three local axes. Reusing a triple across several estimates would require a different concentration proof. On another $m=250000$ basis trials collect the scores above.

Reject the union of the three rivals only if

```math
 \|\widehat\mu\|_2\le 0.22,\qquad \widehat S\ge0.780 .
```

**False rejection below $0.001$.** If $R\ge0.30$, project the empirical vector onto the fixed true direction $\mu/R$. The norm test forces a downward fluctuation of at least $0.08$. The direction need not be known to the laboratory. The weighted bounded-sum inequality for independent signs gives probability at most $\exp(-n\cdot0.08^2/2)$. Otherwise the rival bound gives $S\le0.775$ and the score must fluctuate upward by at least $0.005$. Its range has length $4/3$, giving probability at most $\exp(-2m\cdot0.005^2/(4/3)^2)$. For a fixed device the applicable bound is one or the other. Their maximum is below $0.000884$.

**Power at the specified ideal target.** All 63 sign means are zero. Each $`Z=\sqrt n\,\widehat\mu_P`$ has $\mathbb E e^{tZ}\le e^{t^2/2}$ from the fair-sign moment generating function. For $0<\lambda<1/2$, average this inequality at $`t=\sqrt{2\lambda}\,g`$ over an independent standard normal $g$ to get $\mathbb E e^{\lambda Z^2}\le(1-2\lambda)^{-1/2}$. Multiplying the 63 bounds and optimizing the exponential tail gives, with $q=n\cdot0.22^2$,

```math
 \Pr(\|\widehat\mu\|_2>0.22)
 \le \exp\big((63-q+63\log(q/63))/2\big).
```

The ideal scores lie in $[0,1]$. Add $\exp[-2m((1+1/\sqrt3)/2-0.780)^2]$ for a low score. The total missed-detection bound is below $0.000067$ at this target.

**A quantitative reading.** At the same norm cutoff, a score of at least $0.784$ excludes even $\eta\le0.004$ in any common basis with the same false-rejection bound. Indeed for $R<0.30$ such a device has $S\le0.779$, leaving the same margin of $0.005$. The missed-detection bound for this stronger test at the ideal target is below $0.000085$.

**Missing readings.** Never discard trials. Score an unverified return as $-1/3$ and a verified return with no guess as zero. If a calibrated Pauli sign can be erased after the measurement, enter zero for each missing sign and record the 63 missing fractions $f_P$. Use $`\|\widehat\mu_{\rm filled}\|_2+\|f\|_2`$ in place of the empirical norm. This bounds the norm of every completion. The false-rejection guarantee survives even selective erasures under this model. Loss that changes the measurement itself requires a separate calibration. The ideal power calculation assumes complete readings.

These are design bounds for 413800 triples, with no measurements on a physical device. A small $R$ alone does not certify fresh dephasing on other inputs. A violation challenges the rivals under the stated dimension, control and independence assumptions. An extra private register, advance knowledge of the index or access to the laboratory's records would change the question.
