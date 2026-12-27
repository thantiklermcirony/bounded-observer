# What has to be measured besides the rule?

[Guide](README.md) · [Finite loop theorem](Web.md) · [Error bounds](Precision.md) · [Tight example](Fork.md) · [Lean](Record.lean)

[R181, §3](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-25/Inside-R181/Records.md) recovers unitary histories from an exact plateau in the rank of a Gram table. Here the device can branch. We want to test a proposed dynamics, with an unknown competing memory size, and count the missing readings. [Access](Access.md) treats learning the candidate and losing access to part of the comparisons.

## 1. What is a call?

A fixed source prepares a unit vector $e=e_0$. Each control $a$ uses a finite list of matrices $K_{ay}$ with $\sum_y K_{ay}^\dagger K_{ay}=I$. Include every output $y$, including failures. An outcome word $u$ leaves the **unnormalized** memory vector $v_u=K_u e$, in chronological order with the latest matrix on the left. The second device uses $T,f,w_u$ with the same controls and marks. Its memory dimension is arbitrary. A reset to the source starts a fresh trial. Within a trial each use acts on the memory left by the preceding use. Any fixed purification and persistent hidden records must be part of the model.

The calibrated interface maps $|a\rangle x$ to $\sum_y |a,y\rangle K_{ay}x$, and likewise for the second device. The input label is retained. The outside reader can keep reference systems, mix labels coherently and choose its next action from earlier results. It cannot intervene directly in hidden memory. Calibration requires interference of specified histories with stable relative phase, including different lengths. A synchronized bypass must leave the memory unchanged. Work registers on the paths being compared must be erasable. This is substantial physical access. Ordinary channel probabilities do not specify controlled interference, as illustrated by [Abbott et al., Eq. 5](https://arxiv.org/pdf/1810.09826#page=4). A discarded environment capable of distinguishing paths cannot simply be dropped.

## 2. One probability tests the continuation rules

Restrict the candidate to its reachable span of dimension $d$. From the empty word, retain independent extensions until they span it. Every retained word $u_j$ has length at most $d-1$ and $u_0$ is empty. Define

$$
S=[v_{u_j}],\qquad W=[w_{u_j}],\qquad F=WS^{-1},\qquad L_{ay}=S^{-1}K_{ay}S.
$$

The matrix $S$ is invertible in candidate coordinates. $W$ can be rank deficient. The observer never needs to read $F$ directly. Since $Fe=f$, the source is calibrated exactly. For each tuple $(a,y,j)$ consider the path difference

```math
d_{ayj}=w_{u_j(a,y)}-\sum_i(L_{ay})_{ij}w_{u_i}
       =(T_{ay}F-FK_{ay})v_{u_j}.
```

Let $`c=(1,-(L_{ay})_{:j})`$, $\ell=\sum_i|c_i|$ for this tuple and $Z=\sum_{ayj}\ell_{ayj}^2$. Prepare paths with amplitudes $e^{i\arg c_i}\sqrt{|c_i|/\ell}$ and project their tags onto amplitudes $\sqrt{|c_i|/\ell}$. Require the specified outputs along each path, with all unmatched alternatives kept orthogonal to the selected port. The selected vector is $d_{ayj}/\ell$. Choose the tuple randomly with probability $\ell^2/Z$.

The **unconditional** click probability is

```math
p=\frac{1}{Z}\sum_{a,y,j}\|d_{ayj}\|^2 .
```

Count each launched trial, including failed paths. The longest arm has at most $d$ uses. This is one randomized statistic with many settings. Its normalization, including repeated terms and zero outcomes, is part of the design.

If $p=0$, then $T_{ay}F=FK_{ay}$ for all letters and $w_u=Fv_u$ for all histories. Conversely those relations force $p=0$. [The formal proof](Record.lean) uses the sum of squared column lengths for each matrix, stored as a trace. Perfect agreement of all Gram entries also implies $p=0$ by expanding the squares.

## 3. An exact count of what the test misses

Put $\Psi_a(G)=\sum_y K_{ay}^\dagger G K_{ay}$. On the real space of Hermitian matrices with $H_{00}=0$ let

```math
\Delta(H)=(H-\Psi_a(H))_a,\qquad h=\dim_{\mathbb R}\ker\Delta .
```

**Theorem.** After a zero click probability, the possible complete history Gram tables correspond exactly to

$$
G=I+H\succeq0,\qquad H\in\ker\Delta,\qquad
\langle w_u,w_v\rangle=v_u^\dagger G v_v.
$$

Exactly $h$ additional real linear readings of this table suffice in the worst case and fewer cannot certify the candidate against all such alternatives. This count concerns noiseless linear expectations, including their real linear combinations. It places no lower bound on a nonlinear oracle, prior dimension constraints or extra access to the source.

**Proof.** Necessity follows by setting $G=F^\dagger F$. Completeness of $T$ gives $\Psi_a(G)=G$, and the source has unit norm. Conversely take $F=\sqrt G$ into its range, $f=Fe$, and prescribe $T_{ay}Fx=FK_{ay}x$. For $Fx=0$ the sum of the squared output norms is $x^\dagger Gx=0$. This makes every prescription well defined, and the same identity for all $x$ proves completeness. The columns of $FS$ span the resulting memory. Two realizations with the same $G$ agree up to an isometry between their reachable spans by matching those columns. In the positive definite case the construction is simply $T_{ay}=FK_{ay}F^{-1}$. Positive similarity changes also occur in [quantum Doob transforms](https://arxiv.org/pdf/2007.15659#page=8).

The real and imaginary entries of $S^\dagger H S$ separate all $H$ because $S$ is invertible. Select $h$ independent restrictions to the kernel by ordinary elimination. Norms and two-path interference supply them. With fewer, follow the replies of the candidate even if questions are adaptive. Some nonzero $H$ is invisible to every chosen functional. Both $I+\epsilon H$ and $I-\epsilon H$ are positive for small enough $\epsilon$ and give those very same replies. Some history comparison differs. This proves both directions.

For $h=0$ the randomized statistic alone suffices in exact arithmetic. Otherwise the extra measurements must separate the remaining weights or coherences. A fixed point equal to identity implies that all calibrated outside protocols agree, since the isometry $F$ can be carried through every call and commutes with outside operations. This says nothing about unreachable degrees of freedom.

## 4. Two useful special cases

**Reversible ports.** If the settings are equally sized input ports of a square unitary with equally sized outputs, its blocks obey $\sum_{ay}K_{ay}K_{ay}^\dagger=sI$ for $s$ settings, as well as completeness for each setting. For Hermitian common fixed $H$, expand $`\sum_{ay}\|HK_{ay}-K_{ay}H\|_F^2`$. Its first two parts are each $s\mathrm{tr}(H^2)$ and the cross terms sum to their negative. Thus $H$ commutes with every block. Conversely commutation and completeness imply fixedness. When the common commutant is scalar the source normalization removes the entire freedom. The extra output identity is required on the space used for this calculation. It echoes the [public port identity](https://github.com/thantiklermcirony/bounded-observer/blob/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L611-L650).

**Recorded jumps.** Give each directed transition its own mark, $K_{ij}=\sqrt{P_{ij}}|j\rangle\langle i|$, for one row-stochastic rule on reachable sites. The map $\Psi$ kills all off-diagonal entries and acts by $P$ on the diagonal. A harmonic function is constant on each closed communicating class by the maximum principle. On the remaining finite sites it is the expected value at first entry into a closed class. Entry occurs almost surely since each transient site has a path of bounded length and positive probability to some such class. Thus $h$ is the number of closed classes minus one. A return from every site to the initial site removes this freedom. [The fork](Fork.md) quantifies how little practical assurance an extremely rare return can supply.
