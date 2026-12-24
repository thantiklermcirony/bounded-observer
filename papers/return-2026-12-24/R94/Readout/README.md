# How many people could read one excitation?

[R94 overview](../README.md) · [R93 internal levels](../../R93/Pair/README.md) · [R93 emission](../../R93/Escape/README.md) · [Calculation](check.py) · [Results](results.txt)

**One excitation can leave two perfect local answers if the source gives it up. With ten separate readers, at least one must be wrong at least 40% of the time.** Here each reader gets a single two-level cell, initially in its unique ground state. Give each reader a prepared blank with two states of equal energy instead and the source can retain its answer while writing arbitrarily many perfect copies, one at a time. Both calculations use ordinary quantum mechanics. Neither requires an escaping photon.

## 1. One excitation and several independent places to look

Take distinguishable copies of the R93 rotor pair in its specified symmetry sector. The lowest state is $G$, with mass $m$. The first excited state $B$ has gap $b=8/I$ for either proposed calibration in R93 units. Use two copies as a source and $R\ge1$ more as records. Assume internal modes on one comoving material element, fixed free energies and access to the stated couplings. No claim of instantaneous interaction between separated particles is needed.

Prepare one of two equally probable readings

$$
|s_\pm\rangle=(|BG\rangle\pm|GB\rangle)/\sqrt2,\qquad
|{\rm blank}\rangle=|G\rangle^{\otimes R}.
$$

The readings differ by a relative phase of $\pi$. For example, a difference in elapsed source proper times changes that phase by $`b\,\Delta\tau/\hbar`$ before comparison. Both readings have the same total energy and identical one-site marginals. This is a prepared relational bit. Waiting in the common rest frame cannot produce the difference.

Allow a unitary writer preserving the free energy, with no other energy or information register. Its accessible sector has exactly one $B$. Denote by $W(t)$ the spectral width of its Hamiltonian **within this sector**. Let $A$ bound $`\int W(t)\,dt/(2\hbar)`$. Require the final source to pass a projection back onto its own input reading with probability at least $F$ for each sign. Let $s_j$ be the optimal probability of guessing the sign from cell $j$ alone, counting every trial. Then

```math
\boxed{\max_{\rm writers}\ \min_j s_j
=\frac12+\frac{\min\{1-F,\ \sin^2(\min(A,\pi/2))\}}{2\lceil R/2\rceil}.}
```

The maximum allows arbitrary couplings inside the sector. Locality or a restriction to specified rotor matrix elements could lower it.

**Proof.** Write $p_j^\pm$ for the chance that cell $j$ contains $B$. Its reduced state is diagonal since the rest has different excitation numbers for its two alternatives. Comparing the two classical distributions gives $s_j=(1+|p_j^+-p_j^-|)/2$. Each sum $\sum_j p_j^\pm$ is at most $1-F$. It is also at most $\sin^2(\min(A,\pi/2))$. Indeed a record excitation is orthogonal to the entire initial state. The ray angle from the initial state is at most the integrated energy uncertainty divided by $\hbar$, and uncertainty is at most half the spectral width. The first inequality follows by removing the component of the Schrödinger velocity parallel to the state and bounding distance by path length. See [Anandan and Aharonov on quantum evolution](https://doi.org/10.1103/PhysRevLett.65.1697).

At least $\lceil R/2\rceil$ differences $p_j^+-p_j^-$ have one weak sign. Their absolute values sum to at most the corresponding excitation budget. This proves the bound, including odd $R$.

**Attainment.** Divide the cells into two sets as equally as possible. For each sign define $u_\pm$ as the initial joint state and $v_\pm$ as both source sites in $G$ with $B$ uniformly superposed over that sign's set. Use

$$
H_{\rm int}=i\hbar\frac{\theta}{T}
\sum_{\pm}(|v_\pm\rangle\langle u_\pm|-|u_\pm\rangle\langle v_\pm|),
\qquad \theta=\min(A,\arccos\sqrt F).
$$

Omit the rotation for an empty set. The two rotations are orthogonal. In time $T$ each active input becomes $`\cos\theta\,u_\pm+\sin\theta\,v_\pm`$, giving equality with width $2\hbar\theta/T$. In particular, once the entire excitation is transferred, a joint search for its location can read the bit perfectly for $R\ge2$ even when every individual reading is poor. Rechecking the same population after the coupling ends repeats that answer. It supplies no fresh independent trial.

| Cells | Maximum worst local success, full transfer allowed | With at least 90% source retention |
|---:|---:|---:|
| 1 or 2 | 1 | 0.55 |
| 3 or 4 | 0.75 | 0.525 |
| 10 | 0.60 | 0.51 |
| 101 | 0.509804 | 0.500980 |

The table allows $A\ge\pi/2$. With ten cells and 90% retention, **all ten** exceeding 51% success beyond joint sampling uncertainty would violate at least one premise. A reader with access to its neighbours is a different experiment.

**Prospective test.** Verify the sector, freeze the ten local decoding rules and blind the readers to the preparation. Run 10,000 independent trials per sign in random order. Measure the retained source and all local occupations on every trial. Suppose each sign shows at least 92% retention and every local rule reaches at least 53% over both signs. Subtract $\sqrt{\log(12/0.05)/(2N)}$ for each statistic with its own trial count $N$. By [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound the twelve lower bounds hold simultaneously with at least 95% coverage. They give $F>0.9034$ and worst success above $0.5182$, exceeding the ceiling $0.5097$. Different cells on one trial need not be independent. These are hypothetical counts and assume reliable apparatus calibration.

## 2. Why degeneracy changes the answer

Supply one extra internal two-state register with equal bare energies and a pure blank $|0\rangle$. Set $Z_s|s_\pm\rangle=\pm|s_\pm\rangle$ and let $Y$ be Pauli $Y$ on the register. The energy-preserving interaction $\hbar\theta Z_s\otimes Y/T$ for time $T$ sends

$$
|s_\pm\rangle |0\rangle\longmapsto
|s_\pm\rangle(\cos\theta |0\rangle\pm\sin\theta |1\rangle).
$$

At $\theta=\pi/4$ the two records are orthogonal. Each new blank can receive a copy. The gate preserves both source alternatives. Tracing out a perfect record destroys coherence **between** them. A maximally mixed blank is unchanged by either rotation. At finite $0\le A\le\pi/4$ the best success is $(1+\sin 2A)/2$. The two possible register states are each within angle $A$ of the blank, so their mutual angle is at most $2A$. Diagonalizing the difference of the two pure-state projectors gives this optimum. The same bound holds if the source is discarded, by purifying the two outputs with their source inputs separately rotated to a common initial state and allowing a measurement on the purification.

This extra register is a hypothesis. Within the original rotor family another pair preloaded with one $B$ has a degenerate two-dimensional subspace $BG,GB$ that can implement the same register. Its initial excitation costs $b$ above two grounds. It needs no *additional* excitation to receive the bit. Neither construction prices the preparation of pure blanks, protection against noise, timing or transport. The displayed gates describe an interaction interval with a chosen stopping time. Left running they undo the records periodically.

## 3. A storage bound without the one-excitation assumption

Suppose a record alone must identify $K$ equiprobable messages with mean success $s$. Its ground space has rank $`r<K`$ and every excitation costs at least $g>0$. Put $a=r/K$. For arbitrary mixed states, no side information and mean stored energy $\bar E$ above the ground,

```math
\frac{\bar E}{g}\ \ge\
\begin{cases}
[s-a]_+ & \text{if the reader cannot mix ground and excited sectors},\\
[\sqrt{(1-a)s}-\sqrt{a(1-s)}]_+^2 & \text{for any reader}.
\end{cases}
```

Here $`[z]_+=\max(z,0)`$. Both limits are tight if at least $K-r$ modes have energy $g$. At $r=1,K=2,s=0.99$, the two prices are $0.49g$ and $0.400501g$. A coherent reader may need a phase reference. The distinction is physical under [reference-frame restrictions](https://arxiv.org/abs/0711.0043). The unrestricted curve is closely related to the vacuum and dimension bounds of [Pauwels, Pironio and Tavakoli](https://arxiv.org/abs/2405.07231). Here is a direct derivation for mean population.

Let $P$ project onto the ground and $M_i$ be the effect guessing message $i$. Let $q_i$ be the population outside $P$ and $s_i$ the success on message $i$. For a block-diagonal reader, $s_i\le\mathrm{Tr}(PM_i)+q_i$. Average and use $\sum_i M_i=1$. Equality above $a$ uses the $r$ ground modes for $r$ messages and one distinct excited mode per remaining message with probability $(s-a)/(1-a)$, falling back to a ground label otherwise.

For a general reader purify each record and compare it to its normalized ground projection, choosing any ground state if necessary. Let $z_i$ be the probability of $M_i$ on that comparison state. Then $z_i\le\mathrm{Tr}(PM_i)$. Splitting the inner product by $M_i$ and $1-M_i$ and applying Cauchy–Schwarz gives

$$
1-q_i\le f(s_i,z_i),\quad
f(x,y)=(\sqrt{xy}+\sqrt{(1-x)(1-y)})^2 .
$$

This function is jointly concave. With $u=2x-1,v=2y-1$, write $2f-1=h=uv+\sqrt{1-u^2}\sqrt{1-v^2}$. Its two pure second derivatives are nonpositive and its Hessian determinant is $(1-h^2)/[(1-u^2)(1-v^2)]$ in the interior. Thus $1-\bar q\le f(s,\bar z)\le f(s,a)$ when $s\ge a$. Since $\bar E\ge g\bar q$, the claim follows. To attain it, take the $K$ Fourier basis columns on $r$ ground and $K-r$ excited modes. Normalize each column's two blocks to lengths $\sqrt{1-\bar q},\sqrt{\bar q}$ with $\bar q$ equal to the bound. Measuring in the original Fourier basis achieves the stated success. For $s\le a$, ground labels alone suffice.

## 4. What enters the stress

In R93, density-independent internal energies transported on a common trajectory add rest energy but no spatial stress in the element's rest frame. A stored excess $e$ per element contributes $ne$ to density and $n^2\partial_n e=0$ to pressure. A fraction $f$ of tagged elements contributes $fne$ at fixed composition. The cost per selected event does not shrink when the tags become sparse. The one-excitation writer merely reallocates existing rest energy. In contrast, the two escaping photons of a decay with gap $d$ and the recoiling daughter together contribute at least $d/3$ to volume-integrated trace pressure at emission under the free-product assumptions.

Neither the storage inequality nor the speed bound prices a complete measurement cycle. Switching, separation, irreversible reset and any emitted radiation need their own accounting. In particular [Reeb and Wolf's thermal erasure bound](https://arxiv.org/abs/1306.4352) concerns entropy reduction in contact with a specified reservoir. A record on an isolated degenerate register has no universal positive incremental energy or pressure requirement in these models.

Run **python -B check.py** with NumPy. The [replay](results.txt) checks finite gates, partial traces, adverse pulse sequences and both optimal encoding families. The bounds are written proofs. These are proposed tests, with no observational claim.
