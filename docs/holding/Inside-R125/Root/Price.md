[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Root/Price.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# A sharp cost for reversing polarized records

[Reader and comparison](README.md) · [Gravitating Hamiltonian](Matter.md) · [Test](../../../../papers/records-2026-12-25/Inside-R125/Root/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R125/Root/check.txt) · [Formal steps](../../../../papers/records-2026-12-25/Inside-R125/Root/Root.lean)

This proof asks for a lower bound on something that gravitates. It uses the **standard deviation** of the generator on the actual input ensemble. A mean load, a norm cap on all possible states, a heat budget and a count of prepared bits pose different optimization problems.

## 1. What the apparatus must do

Fix a kinetic line and a logical sign. Let an arbitrary finite-dimensional Hamiltonian $H(a)$ act on the $N$ pointers and a $d$-level auxiliary space, starting from

```math
 \rho_0=\sigma_r^{\otimes N}\otimes I_d/d,\qquad
 \sigma_r=(I+rZ)/2,\qquad 0<r\le1.
```

Assume closed unitary dynamics, piecewise smooth in $a$. The logical sign and kinetic line are conserved throughout. They may control $H$ but cannot serve as an extra entropy sink. There is no fresh low-entropy register, external measurement or postselection. The output labels are the fixed $Z$ outcomes, with zero indicating plus. Use the integrated conditional spread

```math
 \mathcal A=\int \sqrt{\mathrm{tr}(\rho H^2)-(\mathrm{tr}\,\rho H)^2}\,da.
```

This quantity is unchanged by scalar offsets to $H$ and by positive reparametrizations with the corresponding generator transformation.

On minus let $J$ be the count of incorrect pointers, the number of zeros in the final string. Define $\delta=\mathbb E J-N(1-r)/2$. Let $w$ be the initial probability that the number of ones differs from $N/2$. Then

```math
 \boxed{\displaystyle
 \delta\ge0,\qquad
 \mathcal A\ge \sqrt w\,
 \arccos\sqrt{\min(1,\delta/(r w))}.}
 \tag{1}
```

At $\delta=0$, **the exact minimum is $\pi\sqrt w/2$**. The [collective reader](README.md) attains it. The bound also gives the exact entire tradeoff for $N=1$ through the target range from no reversal to full reversal. For larger $N$ the intermediate bound need not be sharp. If the per-pointer error exceeds the optimum by at most $e$ on this sign, substitute $\delta\le Ne$. The resulting bound can become uninformative at large $N$.

The plus branch already starts at the minimum mean error. It need not evolve if gravity is allowed to distinguish the two operations. If the gravitational load process at the calibrated kinetic line must be the same on both signs, then the generator spread is the same too. Its lower bound on minus applies on both, and the construction saturates it simultaneously. This is compatible with an unchanged plus density matrix. A mixed state can have nonzero Hamiltonian variance while commuting with its Hamiltonian.

## 2. The maximum reliability leaves no spare capacity

Write $q=(1-r)/2$ and $h$ for binary entropy. The initial entropy is $Nh(q)+\log d$. The final joint entropy is unchanged. On either sign, let $e_i$ be the probability that pointer $i$ is incorrect. By subadditivity, the entropy bound on the auxiliary and the entropy increase from dephasing each pointer,

```math
 Nh(q)+\log d
 \le \sum_i h(e_i)+\log d
 \le Nh\!\left(\frac1N\sum_i e_i\right)+\log d.
```

Thus the mean error cannot be less than $q$. Equality at $q$ forces all errors equal by strict concavity. It also forces diagonal pointer states, a maximally mixed auxiliary and a product output across these factors by equality in subadditivity. In particular the ideal reversal on minus has independent errors conditional on that sign. This proof permits arbitrary correlations during writing and is independent of the cost bound. It also shows why allowing a fresh blank with its own entropy deficit can change the result.

## 3. Converting measured error into forced motion

Use the basis of pointer strings and auxiliary labels. For input basis vector $i$ let $n_i$ be its number of ones. Its population is $p_i=p(n_i)$, where
$$
 p(k)=d^{-1}\left(\frac{1+r}{2}\right)^{N-k}
                \left(\frac{1-r}{2}\right)^k .
$$
At $r=1$ take the pure-pointer limit. For final unitary $U$, define
$$
 T_{ij}=|\langle\bar j|U|i\rangle|^2
$$
where the bar **complements the pointer string only**. This is a bistochastic matrix. Thus $n_j$ is the actual number of incorrect zeros for output $\bar j$, and
$$
 \delta=\sum_{ij}p_iT_{ij}(n_j-n_i).
$$

A quantitative rearrangement inequality is useful here. Choose a potential on the integers with
$$
 g(k+1)-g(k)=(1-r)p(k)=(1+r)p(k+1).
$$
For example $g(k)=-(1-r^2)p(k)/(2r)$. The sequence $p(k)$ is nonincreasing. For upward moves of $l-k$ steps each increment of $g$ is at most $(1-r)p(k)$. For downward moves each reversed step subtracts at least $(1+r)p(k)$. Hence in both directions
$$
 p(k)(l-k)-[g(l)-g(k)]\ge r p(k)|l-k|.
$$
Sum against $T$. The potential cancels by the two normalizations of $T$, giving
$$
 \delta\ \ge\ r\sum_{ij}p_iT_{ij}|n_j-n_i| . \tag{2}
$$
In the exact optimum no initially occupied vector may end outside its required weight space. At finite error, in particular, the unchanged component of an input $i$ has $j=\bar i$ and $|n_j-n_i|=|N-2n_i|$. Thus

```math
 \sum_{2n_i\ne N}p_i|\langle i|U|i\rangle|^2
 \ \le\ \sum_i p_i|N-2n_i|\,|\langle i|U|i\rangle|^2
 \ \le\ \delta/r .
```

The first inequality uses that nonzero integer differences are at least one. This is where the middle weight sector avoids the cost of orthogonal transfer.

## 4. From forced motion to generator variance

For each propagated pure input $|\psi_i(a)\rangle=U(a)|i\rangle$ let $v_i(a)=\Delta_{\psi_i(a)}H(a)$. In a phase convention with $\langle\psi_i|\dot\psi_i\rangle=0$, this equals the norm of its derivative. The absolute overlap $u_i(a)=|\langle i|\psi_i(a)\rangle|$ changes at rate at most $v_i\sqrt{1-u_i^2}$, by projecting $|i\rangle$ perpendicular to $|\psi_i\rangle$. Integrating the angle, taking endpoint limits if necessary, gives

```math
 \int v_i\,da\ge \arccos|\langle i|U|i\rangle|.
```

At every scale the variance in the mixture equals the weighted average of the pure variances plus the nonnegative classical variance of the component means. The triangle inequality for the integrated vector of components $\sqrt{p_i}v_i$ therefore yields

```math
 \mathcal A^2\ \ge\ \sum_i p_i\left(\int v_i\,da\right)^2
 \ \ge\ \sum_{2n_i\ne N}p_i\left(\arccos|\langle i|U|i\rangle|\right)^2 .
```

The function $F(x)=(\arccos\sqrt x)^2$ on $[0,1]$ is decreasing and convex. Setting $x=\cos^2 t$ gives $F'(x)=-2t/\sin(2t)$. Convexity follows since $\sin(2t)-2t\cos(2t)\ge0$ on $[0,\pi/2]$, by differentiating this last expression. Apply Jensen's inequality with the active weights $p_i/w$, then the bound from (2). This proves (1).

For the collective writer on minus, every active vector moves through a right angle in its two-dimensional span with its flipped partner and the other helper label. Every inactive vector stays put. The mean of $K$ is zero on each basis input and the occupied moving amplitudes share one angle. Hence both variance and length steps saturate at full reversal. With one pointer, stopping instead at angle $g\in[0,\pi/2]$ gives $\delta=r\cos^2 g$ and $\mathcal A=g$, saturating the finite-error bound.

The discontinuity in the demand for exact reversal is important. For one pointer the minimum is $\pi/2$ for every $r>0$. At $r=0$ the two requested states coincide and the minimum is zero. If the requested improvement is smaller than experimental error, the exact theorem cannot rule out an idle device.

## 5. Physical consequences and restrictions

In the specified positive-root model $`H_a=2\sqrt{P_0}\,a^2\sqrt\rho`$. Thus $\mathcal A$ is an integral of the spread of a particular gravitational source function. Moreover if every populated eigenvalue of $\rho$ is at least $P_0a^{-4}$, then

```math
 a^4\Delta\rho\ge \Delta H_a,\qquad
 \int a^4\Delta\rho\,da\ge\mathcal A .
```

Indeed for any two density eigenvalues the difference of their square roots is bounded by their absolute difference divided by $2\sqrt{P_0}a^{-2}$. Apply this bound to two independent draws from the spectral distribution and use the identity between variance and half the mean squared difference. The density floor holds in [the calibrated example](Matter.md). The sharpness statement concerns $\mathcal A$ itself. No claim of equality for the last density inequality is needed.

If the comparison is restricted to independent generators on each pointer with its own independent maximally mixed auxiliary, the joint conditional generator is their sum. Variances add throughout the factorized evolution. Each factor at optimum must reverse, so the same integrated-vector inequality gives $\mathcal A\ge\pi\sqrt N/2$ on minus. The simultaneous construction in [the material note](Matter.md) attains this. In the unrestricted case the minimum approaches $\pi/2$ for growing size at fixed $r>0$. The difference comes with a collective interaction. The factorized lower bound does not apply to all bounded-order or local dynamics.

The upper example spends a prepared polarization budget. Neither $\mathcal A$ nor the standard deviation of stress measures heat dissipated in preparing or restoring those pointers. A record can survive after the extra energy is gone. Conversely, indistinguishable stress histories can correspond to no readable record at all.

Related work includes the treatment of transformation times under a bandwidth constraint by Allan, Hörnedal and Andersson and the comparison of collective and parallel controls by Campaioli and colleagues. [Time-optimal quantum transformations with bounded bandwidth](https://quantum-journal.org/papers/q-2021-05-27-462/) · [Enhancing the charging power of quantum batteries](https://arxiv.org/abs/1612.04991). Here the measured quantity is the integrated conditional standard deviation with initially degenerate record energies. A claim of priority for the general geometric or passivity methods would require further review.

## Reproduction

Run Python with NumPy and assertions enabled using `python -B check.py`. The [saved output](../../../../papers/records-2026-12-25/Inside-R125/Root/check.txt) covers synthetic matrices, external entanglement and probes, pressure envelopes, partial monitors and finite transport inequalities. The displayed sample probabilities are rounded. In particular a majority success printed as 1.000000000 for $r<1$ is still strictly below one. The randomly generated unitary checks are deterministic illustrations. The algebra above supplies the continuum result.

Compile `lean -j4 -DwarningAsError=true Root.lean` with the project's Mathlib setup. The [21 selected statements](../../../../papers/records-2026-12-25/Inside-R125/Root/Root.lean) cover the scalar positive root, spectral moments, pressure inequalities, increments of the potential, its cancellation and the finite bistochastic bound, variance decomposition and the meter inequality. The quantum realization, continuous geometric length inequality, Jensen step, entropy argument and gravitational-process interpretation are written proofs. [Axiom report](../../../../papers/records-2026-12-25/Inside-R125/Root/Root-log.txt)
