# How control sets the memory exponent

**Daniel John Murray · Bounded Observer R448 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Clock construction](Clock.md) · [Smooth cutoff](Mask.md) · [Translation estimate](Translation.md) · [Single-event checks](Circuit.md)

In [R446](../Draft-R446/Main.md) the private dimension needed to imitate a phase process can grow with the number of visits. In [R447](../Draft-R447/Main.md) it stays bounded if the observer's total control is bounded. Here we determine the leading exponent **between** these regimes for the no-warning law. We use a clock for each rare event whose effect must be represented at the chosen accuracy.

## 1 · Contract

Use the scheduled control model in [R447](../Draft-R447/Growth.md). The duration is one. At each of $N$ visits a laboratory unitary $V_i$ precedes an independent application of $Z$ to the port with probability
$$
 p_N=(1-e^{-2\lambda/N})/2,\qquad \lambda>0 .
$$
Otherwise the port is unchanged. There is no warning. The prescribed controls satisfy $\sum_i\delta_i\le A_N$ for $`\delta_i=\|V_i-I\|`$ in operator norm, after removing arbitrary workspace-only factors as in R447. Laboratory dimension and passive references may be arbitrary finite. Initial working states, terminal visits and binary effects are unrestricted. The error is the largest absolute probability discrepancy over all these choices. No outside data or resets enter during the run.

The simulator starts in an independent pure state of dimension $m$ and uses the **same** joint unitary on port and private registers at each visit, with no external schedule for the device. Let $m_N$ be the least such dimension achieving uniform error at most $\epsilon$. The design can depend on $N,\lambda,\epsilon,A_N$. This question charges the private dimension, including clocks. It does not charge description complexity or impose locality of that unitary. The laboratory is allowed a prescribed sequence. A separate resource accounting is needed to build its control schedule internally.

## 2 · The result

Let $T_l=\Pr(\mathrm{Poisson}(\lambda)>l)$ for $l\ge0$, $T_{-1}=1$. Assume a strict gap

```math
 T_k<\epsilon<T_{k-1}.
```

Write $R_N=\min(N,1+A_N)$. Then for every $\nu>0$ there are constants $c>0$ and $C_\nu<\infty$ independent of $N$ and the budget sequence such that for all sufficiently large $N$,
$$
 \boxed{\displaystyle c R_N^k\le m_N\le C_\nu R_N^{k+\nu}.}
$$
In particular if $R_N\to\infty$ then $\log m_N/\log R_N\to k$. A bounded $R_N$ only requires a bounded dimension. The upper bound does not settle a constant prefactor or exclude logarithmic overhead. At a critical tolerance exactly equal to a Poisson tail the proof below spends slack which is unavailable.

For example, $\lambda=1$, $\epsilon=0.01$ gives $k=4$. For $A_N=N^{1/8}$, [R447](../Draft-R447/Growth.md) bounded the dimension between a constant times $N^{1/2}$ and a constant times $N^2$. The present result gives $m_N=N^{1/2+o(1)}$. The log dimension in bits is $(1/2+o(1))\log_2 N$. Neither the degree nor a register of this many qubits is asserted to be an intrinsic property of a physical qubit in isolation.

## 3 · Proof

**Necessity.** Apply [R447's grouped lower bound](../Draft-R447/Growth.md). Use up to $\lfloor A_N/2\rfloor$ nontrivial interventions, fixed before the run, and divide the duration into almost equal groups. The parity of the fresh flips in each group is independent. The rotating laboratory forces the rank lower bound on the part containing at least $k$ events. A bounded number of groups needs only the trivial lower bound for the claimed scaling.

**A distribution of event locations.** Draw $J$ with Poisson parameter $\lambda$ and, given $J$, take $J$ independent uniform locations on the unit interval. The joint generating function of the numbers in the $N$ intervals is
$$
 \mathbb E\left[(N^{-1}\sum_i z_i)^J\right]
 =\prod_i e^{(\lambda/N)(z_i-1)} .
$$
Thus interval counts are independent and their parities have exactly the prescribed probabilities. The calculation specifies the reference, with no insistence that the device contain a continuous variable.

**Truncation.** Keep sectors $0\le j\le k$ with their Poisson weights. Add all the remaining weight to sector zero. This changes any event probability by at most $T_k$, including at earlier terminal times. For $k=0$ the identity device suffices. Suppose $k\ge1$. Choose a fixed $\tau>0$ smaller than $\epsilon-T_k$. For $j\le k$ it suffices to approximate the conditional experiment within $\tau$.

**Clock lemma.** For arbitrary fixed $j\ge1$ and integer $h>j$, [Clock.md](Clock.md) gives such a device in dimension $M^j$ where
$$
 M=O_{h,j,\tau}\big((1+A_N)^{1+1/h}\big).
$$
Its only physical degrees of freedom besides the port are $j$ finite periodic registers. It has no access to the laboratory. A proof cutoff can depend on where the laboratory takes large actions. The installed gate and its starting state never depend on that information.

Take $h>k$ large enough that $k/h\le\nu$. Form the direct sum of the sector devices, launching a pure superposition with the stated weights as squared amplitudes. Sector labels are preserved so their contributions add after the private trace. Total dimension is at most $1+\sum_{j=1}^k M_j^j=O((1+A_N)^{k+\nu})$. The error is at most $T_k+\tau$.

If $N<1+A_N$, the no-warning [age register](../Draft-R446/Device.md) with cap $k$ has dimension $O(N^k)$ and its uniform error tends to $T_k<\epsilon$. The argument works also with scheduled controls because it couples the histories independently of the controls. Taking the better bound proves the theorem.

## 4 · Interpretation

The largest memory cost the examiner can enforce in this example is governed, to leading power, by how finely it can distinguish the times of rare events. An unlimited passive memory does not grant unlimited intervention. Conversely the [echo test](../Draft-R447/Echo.md) distinguishes two particular laws at bounded cost while the family of all allowed tests can require an increasing private space. Those are different tasks.

This result assumes independent reference increments and a known scalar time law. The periodic registers are a mathematical implementation of a simulator. They supply no inference about spatial geometry, the origin of time or the unique interactions in nature.
