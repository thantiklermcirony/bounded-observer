# Read a clock without opening it

**R463 · Proposed experiment · No observations from hardware**

[The bound](Budget.md) · [Synthetic tests](probe.py) · [Results](probe.txt)

## Replace a thousand shift labels by a phase

Keep the fixed controller $V,P,Q,\rho$ of the [clock model](First.md). Write $z=e^{i\theta}$. On a probe eigenstate of eigenvalue $z$, the clock evolves by
$$
 F_j(z)=[V(zP+Q)]^j P=\sum_{k=1}^j z^k A_{j,k}.
$$
There is no constant term because the first use is certain. The coefficient $A_{j,k}$ sums the clock amplitudes with $k$ active uses. In particular $A_{j,1}=V(QV)^{j-1}P$. For a balanced input superposition of two eigenstates with eigenvalues $z,\bar z$, twice the output off-diagonal entry is

```math
 h_j(z)=\mathrm{Tr}[F_j(z)\rho F_j(\bar z)^*]
 =\sum_{k,\ell=1}^j z^{k+\ell}\mathrm{Tr}[A_{j,k}\rho A_{j,\ell}^*].
```

The lowest exponent, two, can only come from $k=\ell=1$. Its coefficient is **exactly $p_j$**, including mixed launches. This singles out one use even when histories with different counts interfere elsewhere.

Choose a uniformly random $`M`$th root of unity with $M>2L-2$. Repeat the same step with this phase for the entire run. Measure in the basis $(|+\rangle\pm z^{-2}|-\rangle)/\sqrt2$ where $|+\rangle,|-\rangle$ label the two eigenstates. Score the two signs as $+1,-1$. The conditional mean is $\Re(z^{-2}h_j(z))$. The grid average kills powers $1,\ldots,2L-2$, so the mean sign is $p_j$. One setting and one outcome suffice per trial. The grid is a classical calibration resource.

This uses a specified active phase coupling. If a black box supplies an ordinary gate on **three levels** with phases $z,\bar z,1$ up to a common phase, use a dummy in the third eigenstate. Swap the data with the dummy on $Q$, apply the gate once unconditionally and undo the swap. The same common phase is now paid on every path. A known controlled two-level phase gate also suffices. The setup is stronger than access to an arbitrary unknown qubit channel. See [prior work](Context.md).

## A dimension test with an explicit decision rule

Use a fixed stationary controller, independent preparations, trusted phase settings and readout, hidden inspection times and no fresh resources inside a run. Choose $N=100$ and $M=201$. The hypothesis under test is that there are at most 50 inactive levels in this architecture. For 12,000 independent launches each, estimate

* $p=p_2$ at inspection two.
* $\mu=S_{100}/100$ at a uniformly random inspection from 2 through 101.

Reject that dimension hypothesis only when the first sample mean is at most 0.53 **and** the second is at least 0.46. If $p>0.56$, the first sample has to miss its mean by at least 0.03. Otherwise the bound gives $\mu\le(1-0.44^2)/2=0.4032$. The second sample must then miss by more than 0.03. For either case Hoeffding's one-sided bound for signs is $\exp(-12000(0.03)^2/2)<0.00452$. With the ideal target $p=\mu=0.5$ the probability of failing to reject is at most twice this by a union bound.

The 24,000 preparations use an expected 642,000 steps. Gate bias, drift, postselection and informative timing can invalidate this rule. They would need independent control or explicit error allowances. Rejection excludes the specified small controller under these assumptions. It does not identify geometric weights or universal dynamics. An external off switch or an uncounted environment can also keep a stop effective.

## When only one relative phase is available

For an ordinary two-level gate with phases $z,1$ and a dummy in its stationary level, extract the first coefficient of $`\mathrm{Tr}[F_j(z)\rho F_j(1)^*]`$. The result is

```math
 a_j=\mathrm{Tr}[A_{j,1}\rho F_j(1)^*],\qquad |a_j|^2\le p_j
```

by Hilbert–Schmidt Cauchy–Schwarz. At $j=2$ the two counts occupy orthogonal clock spaces after the last rotation, so $a_2=p_2$. At $j=3$ the balanced Hadamard clock with only its first level active gives $a_3=0$ and $p_3=1/4$. Routing an opposite-phase qubit through a dummy in its second eigenstate likewise only supplies one relative phase, now $z^2$.

For the one-phase experiment, if the recovered real coefficients at ticks 2 and 1,000 lie within 0.001 of 0.5, the total survival is at least $0.499+998(0.499)^2$. By the same cumulative bound with $p\le0.501$ this forces at least **270 inactive levels**. The [check](probe.py) includes an integer comparison against 269.

With one active level an exact all-prefix condition recovers the full dimension requirement even with a single relative phase. Write $P=|\psi\rangle\langle\psi|$, $f_j(z)=F_j(z)\psi$ and $b_j(z)=\langle f_j(1),f_j(z)\rangle$ with the second slot linear. Then
$$
 b_{j+1}(z)-b_j(z)=(z-1)\langle f_j(1),P f_j(z)\rangle .
$$
For the target geometric channel this difference equals $(z-1)r^jz^j$. Polynomial equality through $L$ therefore forces $P f_j(1)\ne0$ and $P A_{j,1}\psi=0$ for $`2\le j<L`$ by looking at the coefficient of $z$ after division. These are precisely the losses $`p_j-p_{j+1}=\|P A_{j,1}\psi\|^2`$. Since $p_2=1-r>0$, the pair of endpoints already costs $L$ levels. This last argument requires all prefix polynomials, obtainable in principle from a grid of more than $L$ phases. Its rank-one step need not hold with a larger active space.
