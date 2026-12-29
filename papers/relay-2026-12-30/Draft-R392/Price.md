# A price for faking incompatible measurements

**Daniel John Murray · Bounded Observer · R392 · 29 December 2026 · Written result**

[Earlier reset imitation](../Draft-R391/Rigidity.md) · [Numerical bounds](price.txt) · [Verification code](price.py) · [Guide](README.md)

An instrument can answer questions about a moving qubit by reading mutually commuting switches and preparing hidden copies of the answer. R391 gave a device that does this for every sequence. Can it keep doing so with precisely the resources the ideal reader uses?

**Answer under the accounting below.** Take the same finite device through a long sequence. Give it a fresh empty space for each binary answer. Isolate each answer after writing it. Even with arbitrary internal updates, a commuting device reproducing the ideal responses must either consume a growing reserve of initially available memory or export a positive amount of entropy beyond the announced answers. An ideal qubit can make those same records without that extra export. No common invariant initial state is assumed.

The cost of supplying choices, maintaining a clock and eventually erasing the common answer tape is outside this difference. An entropy transfer becomes a heat bound only with additional reservoir assumptions.

## 1. One stream of questions

The persistent carrier has dimension $d$. Include hidden memory that can affect later outcomes. Use two fixed binary instruments labelled $0,1$ with effects $E_{i,+}, E_{i,-}$. They can disturb the carrier arbitrarily. Write $C_i=E_{i,+}-E_{i,-}$. The alternative being tested is that $C_0,C_1$ commute. Even unsharp effects are allowed. Each question is uniform and independent of the carrier, of previous choices and of all earlier results.

After each reading independently choose among three waits. Use zero (the identity) with probability $1/2$ and $t_+,t_-$ with probability $1/4$ each. Waits are unitary on the carrier, independent of the answer and of the question. They may also be mixtures of such unitaries under the same independence. No earlier answer or choice can be read back from outside the carrier. Add an extra final reading to score the last transition.

* **Repeat test.** When the wait is zero and the next question repeats the first, score a failure if the two answers differ. Write $e$ for the conditional failure probability. Zero waits with different questions are still carried out.
* **Motion test.** On a nonzero wait, multiply the two answers. Multiply again by the entry below in the row of the **first** question. The column specifies the wait and the **next** question. Let $g$ be the conditional mean of this signed product.

| Initial question | $t_+,0$ | $t_+,1$ | $t_-,0$ | $t_-,1$ |
|---|---:|---:|---:|---:|
| 0 | + | − | + | + |
| 1 | + | + | − | + |

For the ideal carrier take $C_0=Z$, $C_1=X$, Lüders updates, $h=Y/2$, $t_+=7\pi/4$, $t_-=\pi/4$ and Heisenberg evolution $e^{ith}Qe^{-ith}$. The four second observables are $(Z+X),(-Z+X),(Z-X),(Z+X)$, each divided by $\sqrt2$. Every possible initial state gives $g=1/\sqrt2$ and $e=0$. The table uses a temporal CHSH comparison. See [Fritz on temporal CHSH](https://arxiv.org/abs/1005.3421). We allow arbitrary hidden updates in the competing explanation.

The paired tests overlap. Probabilities here are ensemble expectations at each position of the stream, averaged over everything preceding it. A finite sample frequency is not automatically one of those probabilities. [A separate finite test](Tail.md) controls false alarms on a single tape without treating its records as independent.

## 2. A price visible before the next reading

Fix the incoming state $\rho$ at one position. Let $\rho_{ia}$ be the subnormalized output on answer $a$, $\sigma_i=\rho_{i+}+\rho_{i-}$, $\Delta_i=\rho_{i+}-\rho_{i-}$ and $\sigma=(\sigma_0+\sigma_1)/2$. Use natural logarithms. The information left in the unread carrier about the choice is

$$
\chi=S(\sigma)-\tfrac12\sum_i S(\sigma_i)
    =\tfrac12\sum_i D(\sigma_i\Vert\sigma).
$$

Neither setting need preserve the source. A necessary inequality for the commuting explanation is

$$
\boxed{\displaystyle g\le \tfrac12+2\sqrt e+\sqrt\chi .} \tag{1}
$$

**First reduce to two late observables.** Denote the four effective late observables in the table by $Q_1,\ldots,Q_4$, including their waits. Put $Y_0=(Q_1+Q_4)/2$ and $Y_1=(Q_3-Q_2)/2$. They are Hermitian contractions. Then
$g=\tfrac12\sum_i\mathrm{Tr}(\Delta_i B_i)$
where $B_i=(Y_0+(-1)^iY_1)/2$.

**Turn repeatability into a norm bound.** Put $R_i=\sqrt{\sigma_i}$ and let $A_i=R_i^{-1}\Delta_i R_i^{-1}$ on its support, extended by zero. It is a Hermitian contraction since $-\sigma_i\le\Delta_i\le\sigma_i$. For Hermitian operators use the real positive semidefinite form $`(A,B)_i=\mathrm{Tr}(R_i A R_i B)`$. Every Hermitian contraction has squared length at most one by Hilbert–Schmidt Cauchy–Schwarz. If $e_i$ is the conditional repeat error at this setting, then $`(A_i,C_i)_i=1-2e_i`$. Thus replacing $A_i$ by $C_i$ in its correlation with $B_i$ costs at most $2\sqrt{e_i}$. The averaged cost is at most $2\sqrt e$.

**Use commutation only here.** On Hilbert–Schmidt vectors define $T_i R=B_i R C_i$. Both $T_0+T_1$ and $T_0-T_1$ have norm at most one. Diagonalize the two right actions together. For a column with eigenvalues $x,z\in[-1,1]$, the left action is a combination of $Y_0,Y_1$ with sum of absolute coefficients $(|x+z|+|x-z|)/2\le1$. With $M=(R_0+R_1)/2$ and $V=(R_0-R_1)/2$, expanding the remaining correlations yields

```math
\tfrac12\sum_i \langle R_i,T_i R_i\rangle
\le (\|M\|_2^2+\|V\|_2^2)/2+\|M\|_2\|V\|_2
\le 1/2+\|V\|_2 .
```

The squared norms sum to one. Also

```math
\|V\|_2^2\le\tfrac12\sum_i\|R_i-\sqrt{\sigma}\|_2^2\le\chi .
```

For the last inequality, diagonalize two states with eigenvalues $p_a,q_b$ and overlaps $u_{ab}$. Jensen applied to the weights $p_a|u_{ab}|^2$ and ratios $\sqrt{q_b/p_a}$ gives $`D(P\Vert Q)\ge-2\log\mathrm{Tr}\,\sqrt P\sqrt Q\ge\|\sqrt P-\sqrt Q\|_2^2`$, with the usual support convention. This proves (1).

## 3. Count the output tape exactly once

Implement each reading by a unitary on the carrier, one fresh blank answer bit and a fresh auxiliary system initially in state $\tau$. All these fresh systems are independent of the carrier and of prior trials. Dependence of the unitary and the auxiliary supply on the current setting is permitted. The setting acts as an external classical control and is returned intact. Include work stores, clocks or routing systems that can retain information in the carrier or auxiliary bill. An answer uses exactly its two orthogonal labels with no spare degrees of freedom. Once released it is unavailable to the carrier. The wait supplies no entropy sink. Let $b_i$ be the increase of the auxiliary marginal entropy for setting $i$ before disposal. Multiple auxiliary systems can be treated together. An empty supply gives $b_i=0$.

The joint entropy of output carrier, answer and auxiliaries equals $S(\rho)+S(\tau)$. Dephasing the answer can only increase entropy. The dephased answer together with the carrier has entropy

$$
S(\sigma_i)+S(\text{answer}\mid\text{carrier},i)
\le S(\sigma_i)+h_2(e_i),
$$

where $h_2$ is binary entropy in nats. Measuring the carrier again predicts the answer with error $e_i$. Data processing and the entropy of the binary error give the bound. The inequality also holds if the record was decohered by an environment counted among the auxiliaries. Subadditivity gives

$$
S(\rho)-S(\sigma_i)\le b_i+h_2(e_i).
$$

A perfectly repeatable answer adds **no independent entropy capacity** here. It can already be recovered from the carrier. If the pointer contains extra blank degrees of freedom they must be charged separately.

Average over settings. Mixing the waits cannot lower entropy. For successive unconditioned carrier states,

$$
\chi_k\le b_k+h_2(e_k)+S(\rho_{k+1})-S(\rho_k),
$$

where $b_k$ is the mean over the two settings. Sum over $N$ transitions. Apply concavity of square root and binary entropy to (1). Using bars for arithmetic means and $x_+=\max(0,x)$ gives

```math
\boxed{\displaystyle
\bar b+\frac{\log d-S(\rho_1)}{N}
\ \ge\ 
(\bar g-1/2-2\sqrt{\bar e})_+^2-h_2(\bar e).} \tag{2}
```

An incoming correlation with an isolated earlier answer does not change the argument. Each local unitary receives fresh independent supplies and the carrier marginal. Reusing earlier answers as controls, fresh pre-correlated supplies, a setting-dependent signal from the timer and uncounted memory can all invalidate the accounting.

If the auxiliaries are fresh Gibbs reservoirs at inverse temperature $\beta>0$ with unchanged Hamiltonians, positivity of relative entropy gives $\beta Q_i\ge b_i$ for energy $Q_i$ delivered to the reservoir. This is the setting of a heat bound. See [Reeb and Wolf](https://arxiv.org/abs/1306.4352) and [Abdelkhalek, Nakata and Reeb](https://arxiv.org/abs/1609.06981) for related thermal and measurement accounting. Without those inputs (2) prices entropy export. It says nothing about an absolute energy in joules.

## 4. Sharpening the bound and allowing noisy compatible probes

The same reasoning works whenever both effects are marginals of a **single joint measurement**, even if the two unsharp effects do not commute. For a joint POVM $G_{ab}$ define the isometry
$W\psi=\sum_{a,b}|ab\rangle\otimes\sqrt{G_{ab}}\psi$.
Then $C_i=W^\dagger S_i W$ for the two commuting label signs $S_i$. Right multiplication by $C_i$ on $R$ can be implemented by sending $R$ to $RW^\dagger$, multiplying by $S_i$ on the right and compressing on the right by $W$. These steps are an isometry and a contraction at the ends. Thus the sum and difference bounds on $T_i$ hold unchanged. This is the only place commutation was used.

Keep $`q=\|M\|_2^2`$ in section 2. The cross term is at most $\sqrt{q(1-q)}$. Averaging the logarithmic versions of the two affinity inequalities and using Cauchy–Schwarz gives

$$
\chi\ge -2\log\mathrm{Tr}(M\sqrt{\sigma})\ge-\log q.
$$

Apply Cauchy–Schwarz to the cross terms over positions, and Jensen to the logarithms. For $`x=(\bar g-1/2-2\sqrt{\bar e})_+`$ we get $x\le\sqrt{\bar q(1-\bar q)}$, hence $\bar q\le(1+\sqrt{1-4x^2})/2$. The sharper version of (2) is

$$
\boxed{\displaystyle
\bar b+\frac{\log d-S(\rho_1)}N
\ \ge\ 
-\log\frac{1+\sqrt{1-4x^2}}2-h_2(\bar e).} \tag{3}
$$

## 5. The scale of the difference

For exact ideal statistics the right side of (2) is $(3-2\sqrt2)/4$ nats. Equation (3) strengthens this to **0.0662916 bits per transition**. With no auxiliary entropy increase, $N$ such expected scores cost at least that many times $N$ bits of initial capacity. Even a pure eight-dimensional carrier with only three bits available cannot maintain the ideal scores through 46 transitions. This concerns the probability law, without postselecting a lucky run. It does not say a 46-step observation would establish a violation at high confidence.

There is a matched ideal implementation for the common recording resources. Start one qubit maximally mixed. Couple it unitarily to each fresh binary record by flipping the record in the negative eigenspace. Leave the recorded labels isolated and use the stated free rotations. The carrier remains maximally mixed on averaging and the answer process has the ideal scores. The unitary can leave the pointer coherent until final readout. Joint sign probabilities are the same by deferred measurement. No further entropy outlet is used. This construction takes the switching and timing controls as given.

For a commuting counterexample with extra resources, read one of two copies in the chosen basis, then replace both qubits with the corresponding known eigenstate pair. Rotate both during every wait. This simulates every sign history. Two fresh pure qubits per reading suffice by swapping the old carrier out after copying the sign into its record, then preparing the new pair controlled by that record inside the reading. The swapped-out carrier is charged. The lower bound (2) is a necessity result. The optimal asymptotic cost between these bounds is open. At the ideal motion score and a repeat failure rate of 0.001, (3) still gives 0.0194 bits per step. At 0.002 it no longer gives a positive lower bound. This is a limit of the estimate.

The conclusion depends on which resources a proposed universe supplies. A stream of accessible low-entropy auxiliaries can support a different underlying mechanism. [Minimal dimension and bandwidth](Minimal.md) investigates a separate constraint even when resets are free. [Calibration on one history](History.md) asks what a finite supply of extra entropy capacity implies for the earlier network proof.
