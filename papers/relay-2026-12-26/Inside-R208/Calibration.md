# When the probes can calibrate their own clock

**Daniel John Murray · The Bounded Observer · R208 · 26 December 2026 · Research draft**

[Guide](README.md) · [Fixed probes](Static.md) · [Identifying the dynamics](World.md) · [Finite tests](Tests.md)

A weak probe can register elapsed time even while attached to an unknown target. The useful event is a return to a particular superposition. The diagonal energy changes its amplitude at first order. A transition into the target and back needs two interactions. That difference lets the same device supply a clock, measure its own gains and read complex correlations using real settings.

## 1 · What the builder supplies

Use the ground state, positive generator $H$, labelled contraction ports $B_\ell$ closed under adjoints, and three levels $o,i,f$ of [Static §2](Static.md). Each port has slots $k=1,2,\ldots$ in known order. With $P$ the active projection, $Q$ the finished projection and $L=|f\rangle\langle i|$, keep a single Hamiltonian

```math
 H_{\rm all}=H+\sum_{\ell,k}\left(g_{\ell k}D_{\ell k}+\omega_{\ell k}Q_{\ell k}\right),
 \qquad D=2P+L\otimes B_\ell+L^*\otimes B_\ell^* .
```

The **numbers** in the two ladders may be unknown and different in the two candidate worlds. Assume for each port

```math
 g_{\ell k}=a_\ell r_\ell^k,\qquad \omega_{\ell k}=b_\ell q_\ell^k,\qquad
 a_\ell,b_\ell>0,\qquad 0<r_\ell<q_\ell<1,
```

with all products $r_\ell^p q_\ell^d$ distinct for distinct nonnegative integer pairs $(p,d)$. For finitely or countably many ports assume $\sum_{\ell,k}(3g_{\ell k}+\omega_{\ell k})<\infty$. Since $P\le D\le3P$, the perturbation is positive and norm convergent. Only finitely many slots leave idle in any trial.

For $z=i,f$ write $|\pm_z\rangle=(|o\rangle\pm|z\rangle)/\sqrt2$. Prepare either plus state or idle. Read in either real basis consisting of $`|+_z\rangle,|-_z\rangle`$ and the unused level. A single fixed six-outcome measurement suffices by choosing the basis independently with equal probabilities and reporting its label and result. Its effects are half the six projectors. Below we condition on the reported basis choices. A minus outcome in the matching basis is a **click**. In the $f$ basis scoring the three outcomes $+1,-1,0$ measures $Y=|o\rangle\langle f|+|f\rangle\langle o|$.

**Proposition.** Suppose every trial ends at a common elapsed time $T\ge0$ for all its slots, drawn independently of the experiment from an unknown bounded law with $\Pr(T>0)>0$. Put $\sigma=(\mathbb E T^2)^{1/2}$. Exact joint records over all finite selections determine

* every $g_{\ell k}\sigma$ and $\omega_{\ell k}\sigma$,
* the law of $X=T/\sigma$ and the conditional records throughout its support,
* every complex vacuum word of the ports evolved with $\sigma H$.

Thus [World §1](World.md) identifies the dynamics on the accessible cyclic space in these units. The law of $T$ can differ between candidates. A fixed unknown positive endpoint is included.

## 2 · The gain of a weak slot

For a single slot let $p_{i,k},p_{f,k}$ be its unconditional click probabilities in the two matching tests, suppressing the port. At elapsed time $t$ the projected evolution from $`+_i`$ to $`-_i`$ on the remaining system is

```math
 i g t\,U_0(t)+O(g^2t^2),
```

where $U_0$ omits that slot. At $g=0$ the gap acts only on $f$. One insertion of $D$ between these preparations and outcomes contributes $`\langle-_i|2P|+_i\rangle=-1`$ and the flip cannot contribute. The second-order remainder has norm at most $(3gt)^2/2$ by the unitary Duhamel formula. For the $f$ test the amplitude at $g=0$ is $(1-e^{-i\omega t})U_0(t)/2$. Switching on $g$ changes it in norm by at most $3gt$. As $g/\omega\to0$ these give

$$
 \sqrt{p_{i,k}}\sim \sigma a r^k,\qquad
 2\sqrt{p_{f,k}}\sim \sigma b q^k .
$$

Ratios of successive square roots give $r,q$ in the limit. Dividing by the corresponding powers and taking limits gives $\sigma a,\sigma b$. The exact geometric law then fixes even the strong slots. Each probability uses fresh trials of the same installed device.

## 3 · A clock made of target probes

Keep any base experiment fixed. Let $M$ be a bounded real score from its outcomes and $m(t)$ its expectation with no extra active slots at time $t$. Add $n$ distinct spare slots in the $i$ test. Let $F_t(g)$ be the operator on the base system obtained by projecting their joint evolution from all plus to all minus, with their gaps held fixed. If any one coupling vanishes, $F_t$ vanishes. The mixed derivative at zero is

$$
 \partial_1\cdots\partial_n F_t(0)=(it)^n U_0(t).
$$

Each slot occurs once. Every flip leaves that slot in $f$ and is killed by the projection. The remaining insertions act as scalars on the base system. The $n!$ time orderings cancel the simplex factorial. At any real couplings the same Duhamel expansion bounds the mixed derivative by $(3t)^n$, since all intermediate propagators are unitary. A further derivative, including a repeated index, is bounded by $(3t)^{n+1}$. Integrating on the parameter rectangle gives

```math
 \left\|\frac{F_t(g)}{\prod_j g_j}\right\|\le(3t)^n,\qquad
 \left\|\frac{F_t(g)}{\prod_j g_j}-(it)^n U_0(t)\right\|
 \le (3t)^{n+1}\sum_j g_j .
```

These bounds are uniform in the spare gaps and require no commutation between target ports. Measure the joint event, including the score of the original experiment. As all spare indices go to infinity,

```math
 \frac{\mathbb E[M\,\mathbf{1}_{\text{all clicks}}]}{\prod_j p_{i,k_j}}
 \longrightarrow \mathbb E[X^{2n}m(T)].
```

The denominator uses the separate one-slot trials. The numerator follows by sandwiching the base score operator between $`F_t^*`$ and $F_t$ and integrating. It need not factor at finite couplings.

Take $M=1$ to get every even moment of $X$, including order zero. Polynomials in $x^2$ are dense in the continuous functions on any compact nonnegative interval, by applying polynomial approximation after the change of variable $u=x^2$. This determines the law $\mu_X$ and, for each base score, the signed measure $m(\sigma x)d\mu_X(x)$. Continuity of the conditional expectation determines it everywhere on the support. Pick any positive support point for the remaining argument.

## 4 · Why real settings recover complex words

Work in the recovered units, so the generator is $\sigma H$ and all energies below are multiplied by $\sigma$. Fix the recovered endpoint $t>0$. Prepare $m$ slots in $`+_i`$ and take the product of their $Y$ scores. Its expectation extends to an entire function of the couplings and gaps by expanding both propagators $e^{\pm it H_{\rm all}}$ with the same complex parameters. Only real values are measured.

As in [Static §5](Static.md), the settings of one slot turn its Taylor series into a sum of powers $(r^p q^d)^k$ with constant coefficients. For any nonzero difference there is a largest base with nonzero coefficient, since only finitely many bases exceed any positive threshold. Divide by its $`k`$th power and pass to the limit by absolute convergence at one fixed large index. This contradicts equality of the measured tails. Apply this one slot at a time, avoiding the finitely many occupied indices. The full response and hence its mixed coefficient $[g_1\cdots g_m]$ are determined.

For $`S\subseteq\{1,\ldots,m\}`$ define

$$
 V_S(\tau)=\mathcal T\prod_{j\in S} B_{\ell_j}(-\tau_j),\qquad V_\varnothing=I .
$$

In a matrix element of the score, a slot active on the ket must be idle on the bra and conversely. At the mixed order each active slot must flip exactly once. With $\tau_j$ the time from that flip to the endpoint, the coefficient is

```math
 2^{-m}\sum_S (-i)^{|S|}i^{m-|S|}
 \int_{[0,t]^m}
 e^{-i\sum_{j\in S}\omega_j\tau_j+i\sum_{j\notin S}\omega_j\tau_j}
 \langle V_{S^c}(\tau)\Omega,V_S(\tau)\Omega\rangle\,d^m\tau .
```

This is the Fourier transform of an integrable density on $[-t,t]^m$. The terms occupy different signed orthants after reflecting the coordinates outside $S$. Their boundaries have zero volume. Fourier uniqueness on the cube recovers the **complex** density even though the measured transform is real. Its positive orthant contains only $`S=\{1,\ldots,m\}`$ and gives the desired time-ordered correlator times $2^{-m}(-i)^m$. Continuity on each open ordering simplex and positive-energy continuation in [Static §7](Static.md) give every word at arbitrary real times. No quarter-turn phase setting is used.

## 5 · Longer tails and remaining assumptions

The result also holds if $\mathbb E e^{\eta T}<\infty$ for some $\eta>0$. In §2 the two projected norms divided by $g$ and $\omega$ respectively are bounded by $3t$ and $(1/2+3g/\omega)t$. In §3 the squared bound $(3t)^{2n}$ is integrable for each fixed $n$. Dominated convergence therefore gives the same limits. Each finite signed measure above has an exponential moment in absolute variation. Its cosine transform is holomorphic in a strip about the real axis, with Taylor series at zero determined by the even moments. Equality there implies equality throughout the common strip. Fourier uniqueness for the even extensions gives equality on the nonnegative half-line, including any atom at zero.

**A check without geometric extrapolation.** If the support contains positive points approaching zero, §3 alone gives every conditional click curve there. It needs only a supply of slots with $g_j\to0$ and the measured denominators. For any fixed slot the two conditional square-root probabilities divided by $x$ tend respectively to $\sigma g$ and $\sigma(g+\omega/2)$ as $x\downarrow0$ along the support, by the same one-insertion expansion. This directly calibrates arbitrary individual slots. Section 4 still needs a uniqueness set for its analytic functions.

Two exact freedoms explain the calibration assumptions.

* For any $c>0$, replacing $(H,g,\omega,T)$ by $(cH,cg,c\omega,T/c)$ leaves every propagator unchanged. The recovered unit $\sigma$ transforms to $\sigma/c$.
* If the flip strength $h$ can vary independently of the diagonal term $2gP$, replacing $(h,B_\ell)$ by $(ch,B_\ell/c)$ for $c\ge1$ preserves the entire Hamiltonian and the contraction bound. Apply the same change to adjoint partners. A known ratio tying the two terms removes this ambiguity.

The ordered ladders, matching real axes, common endpoint, ground preparation and fresh trials remain physical inputs. The proof recovers the effective ports relative to those axes. Arbitrary phase drift or setting-dependent stopping can invalidate the inference. Recovering a random endpoint uses unbounded numbers of spare target probes across the family, even when three insertions suffice for [World §2](World.md). Coincidences can be extremely rare. This proof gives no uniform finite-data precision, no durable record by itself and no mechanism assembling the device.

For related work, [Burgarth and Yuasa](https://arxiv.org/abs/1104.0583) study identifiability up to unitary conjugation for controllable closed systems. [Brańczyk et al.](https://arxiv.org/abs/1112.4492) demonstrate self-calibrating state tomography with unknown rotations. The specific question here concerns the joint recovery of scale ratios, elapsed-time uncertainty and ordered correlations with the fixed ladder Hamiltonian. No priority claim is made.
