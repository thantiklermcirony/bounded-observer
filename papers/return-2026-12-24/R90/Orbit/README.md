# What it costs to put the observer's reference inside the system

[Overview](../README.md) · [Recovery theorem](../Recovery/README.md) · [Finite apparatus](../Inside/README.md) · [Code](check.py) · [Results](results.txt)

The simplest way to read the clock perfectly is to arrange for the rest of the system to carry exactly the energy missing from the clock. That solution changes how the pair is prepared. It trades an external phase standard for a particular physical correlation.

## 1 · Which phase can possibly be measured?

Give the clock energies $k=0,\ldots,h$ in units of $\hbar\omega$ and the reference energies $m$. Assume that after preparation there is no access to a common time origin. For the bare Hamiltonian $H_0=H_{\rm clock}+H_{\rm ref}$, average the pair over common translations. This deletes coherence between different values of $N=k+m$. Equivalently require that every effect commute with $H_0$. An overall advance of both parts cannot be observed this way. We vary a **relative** phase $z^k$ on the clock, with the setting hidden from the detector.

In the joint state after this average, write $a_{Nk}$ for the joint energy probabilities. Require $\sum_N a_{Nk}=b_k>0$, independent of the setting. Suppose first that each occupied total-energy block is pure. In a basis of normalized vectors $|N,k\rangle$ the subnormalized block state is

$$
\sum_k\sqrt{a_{Nk}}z^k|N,k\rangle .
$$

Phases fixed across settings can be put into the basis. Equivalently there is a trace-preserving encoding of the abstract clock input with Kraus maps

```math
V_N|k\rangle=\sqrt{a_{Nk}/b_k}\,|N,k\rangle .
```

This describes a preparation of the family and its mixtures. It does not promise a free covariant transfer of an arbitrary unknown external quantum state. The labels $k$ are orthogonal and $N$ is readable. The [recovery theorem](../Recovery/README.md) applies directly.

## 2 · Deterministic recovery and a sharp cost for probabilistic recovery

The channel is fully recoverable if and only if $a_{Nk}=m_N b_k$ where $m_N=\sum_k a_{Nk}$. Equivalently **the total energy must reveal nothing about the clock energy**. Necessity follows by applying the recovery theorem to a decoder followed by the launch test. For sufficiency, undo the sector isometry. With mixed blocks independence remains necessary by refining $N$ with a purification index. It is no longer sufficient in general. Dephasing all the labels would remove the phase information.

An independent pure reference with energy probabilities $p_m$ gives $a_{Nk}=b_k p_{N-k}$. This cannot meet the criterion for $h\ge1$ and finite support. At the lowest total energy only $k=0$ is possible. Equivalently $`\mathrm{Cov}(N,k)=\mathrm{Var}\,k>0`$. This excludes even an exact deterministic **binary** return test at the sufficient phases. The [precision result](../Precision/README.md) quantifies the residual at finite variance.

Now allow a heralded success flag, asking to recover the entire input state on success. The sharp probability for pure blocks is

$$
P_{\rm full}=\sum_N\min_{0\le k\le h}\frac{a_{Nk}}{b_k}.
$$

Indeed the composite success map sends every pure input to a multiple of itself. Every Kraus map of this composition must do so separately by positivity, hence is scalar by linearity on superpositions. Applied to $V_N$, the sum of their squared scalars for that sector cannot exceed the smallest input probability of occupying it. Conversely attenuate each label down to the smallest one in the sector and map it isometrically into a degenerate output memory. Zero minimum means discard that sector. The probability is independent of the state. This task is stronger than producing a specified histogram.

**Sharp independent reference bound.** For at most $L$ distinct available energies, even if they are unevenly spaced,

$$
P_{\rm full}=\sum_N\min_{0\le k\le h} p_{N-k}
\ \le\ \max(0,1-h/L).
$$

To see this write each minimum as the integral over $s>0$ of the indicator that the full run $N-h,\ldots,N$ lies in $`S_s=\{m:p_m\ge s\}`$. A nonempty set of $n$ energies can contain at most $`(n-h)_+`$ such runs, since each right endpoint has at least $h$ smaller members. This count is bounded by $`n(1-h/L)_+`$. Integrating uses $`\int|S_s|\,ds=1`$. A uniform pure reference on consecutive levels attains equality. Allowing a purification of a mixed reference proves the same upper bound. At $h=16$, a uniform 17-level reference recovers the entire clock only once per 17 trials. Its success on the weaker [two-preparation task](../Inside/README.md) can be much higher.

## 3 · A joint preparation removes the penalty

Choose $N=h$ exactly and use the isometry

$$
V|k\rangle=|k,h-k\rangle .
$$

Every relative phase is encoded at one total energy. Both individual reduced states on the input family are diagonal and independent of $z$. Yet the joint state is an isometric image of the entire clock. This uses $h+1$ distinct complementary reference energies. They are necessary for exact deterministic recovery in the model since an occupied total energy must allow all $k$. At $h=16$ this replaces the independent preparation by **17 correlated levels**. The invariant channel can preserve the energy label and the relative phase together.

For any desired logical effect $E$, $VEV^\dagger$ is an invariant effect on the pair. Complete the measurement on unused subspaces arbitrarily. This lifts both [coherent filters](../Coherent/README.md) and the ordinary raw layer reading into the same fixed-energy apparatus. For a contraction $K$, the success link $VKV^\dagger$ and a complementary failure link act within the total-energy block with a degenerate flag. This uses the assumed freedom to engineer interactions in that block. It does not require an external phase read at each trial. The [replay](results.txt) explicitly transforms between energy and position with a symmetric Hadamard matrix and checks both filters, all local marginals and the total-energy commutator.

The per-trial success for the outward coherent example can be as low as $1024/4^{16}$. If the entire output probability law is implemented to TV error $\eta$, the additional conditional error is bounded by $\eta/(1024/4^{16}-\eta)$. This follows by testing the indicator of the event minus its ideal conditional probability times the indicator of success. Thus $\eta=2\cdot10^{-10}$ is sufficient for conditional TV below 0.001 including the ideal error. Ordinary small unconditional errors need not suffice. No hardware accuracy of this order is assumed here.

## 4 · Time and dynamics

At fixed total energy the state is stationary under $H_0$. The variable $z$ is encoded by a relative preparation or relative interrogation. It does not arise from waiting under that same free Hamiltonian. The [internal apparatus](../Inside/README.md) introduces a separate interaction and a progress degree of freedom to create and copy records. Its full generator differs from $H_0$. This distinction resolves an apparent paradox about how a stationary system could change a blank record.

Joint time averaging and the distinction between relative and absolute information are established topics. [Reference frames and superselection](https://arxiv.org/abs/quant-ph/0610030) For relational time and finite-clock coding see [Höhn, Smith and Lock](https://arxiv.org/abs/1912.00033) and [Woods and Alhambra](https://arxiv.org/abs/1902.07725). The results here are deductions in finite quantum mechanics. Deriving that framework and the required interactions from more primitive observer assumptions remains open.
