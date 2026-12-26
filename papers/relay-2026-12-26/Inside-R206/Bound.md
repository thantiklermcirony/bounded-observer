# What a fixed number of particles costs a reader

**Daniel John Murray · The Bounded Observer · R206 · 26 December 2026**

[Guide](README.md) · [Calculation](bound.py) · [Results](bound.txt)

Can one moving particle leave ten readable copies of a bit in ten slower, separated groups? For a particular choice of the two possible source velocities, ten groups with fixed particle counts require **at least 131 reader particles** for 1% error per group. In the same one-species model, permitting coherent superpositions of zero and two particles makes the infimum of the total mean count **8.010025…** under the parity condition below.

These are bounds on the particles in the incident readers. They omit the source particle, production machinery, timing, phase references for the final measurement, storage after readout and the growing spatial separation needed to resolve narrow wave packets.

## 1 · The experiment being bounded

Use the asymptotic scattering representation for a single neutral scalar species of rest mass $m>0$, one spatial dimension and $`0<a\le1`$. The scattering operator multiplies a wave function by the product over unordered pairs of

$$
 S_a(t)=\frac{\sinh t-ia}{\sinh t+ia},\qquad t=|u-v|,
$$

where $u,v$ are rapidities. See [Lechner, Eq. 3.25](https://arxiv.org/pdf/math-ph/0601022#page=10) with $a=\sin b$, and [Theorem 6.3, Eq. 6.136](https://arxiv.org/pdf/math-ph/0601022#page=35). The proof below uses this scattering action as its physical input.

* The bit selects the state of **one** source particle. Its rapidity laws are $\mu_0,\mu_1$, including the case of coherent wave packets. The source and reader system start in a product state. The full reader state is the same for both bits. Readers may start entangled with one another.
* The $N$ readers have pairwise disjoint connected rapidity intervals $J_j$ disjoint from the source supports. Their complete scattered modes are those intervals of this same species. Statistics are read separately on each outgoing interval, allowing any local effect on its asymptotic mode space. There is no access to another interval or the outgoing source. No extra incident mode carrying a correlated phase reference bypasses the interaction. A fresh uncorrelated apparatus used only for decoding is already allowed by the effect description.
* Each reader decides the bit in one attempt, with failures included. Initially take equal priors. Write $\epsilon_j\le1/2$ for its allowed average error. No independence of the guesses is assumed. A bound on the chance **any** reader is wrong implies the same bound on each marginal error. The converse can fail.

Disjoint intervals give tensor factors of symmetric Fock space by the direct sum decomposition of the one-particle space. No particle labels inside an interval are needed. The result is about these outgoing mode factors. A spatial apparatus that also collects other modes would change the problem.

## 2 · What survives discarding the source

Write

$$
 A(t)=2\arctan(\sinh t/a),\qquad \phi(t)=A(t)-\pi,\qquad t\ge0.
$$

Then $S_a(t)=e^{i\phi(t)}$. All reader-reader phases, including those internal to one reader, commute with every source-reader phase. Apply their common unitary $W$ first in the calculation. Let $\tau_j$ be reader $j$'s reduced state after this common operation. For a source at rapidity $x$ let $U_{x,j}$ multiply an $n$-particle wave function in $J_j$ by

```math
 \exp\!\left(i\sum_{\ell=1}^n\phi(|x-v_\ell|)\right).
```

The vacuum has multiplier one. Conditional on $x$, the source operation factors over readers. After tracing out the source and the other readers the two states are exactly

```math
 \rho_{b,j}=\int U_{x,j}\tau_j U_{x,j}^*\,d\mu_b(x),\qquad b=0,1 .
```

Tracing the source removes off-diagonal rapidity coherences because the full scattering multiplier is diagonal there. Taking the partial trace over other readers removes their conditional unitaries, including for entangled reader states. The common operation $W$ can change their reduced states and is already included in $\tau_j$.

Put $`D_j=\|\rho_{0,j}-\rho_{1,j}\|_1/2`$. For equal priors the best success probability is $(1+D_j)/2$. Indeed maximizing the gain over a constant guess selects the positive spectral part of the trace-zero difference. Hence a necessary condition is $D_j\ge1-2\epsilon_j$.

## 3 · How much phase variation is available?

For any two rapidities $x,y$, let

$$
 g_{xy}(v)=\phi(|x-v|)-\phi(|y-v|),\qquad
 \Omega_j(x,y)=\sup_{J_j}g_{xy}-\inf_{J_j}g_{xy}.
$$

For $x\le y$ put $d=y-x$. On the three consecutive intervals separated by $x,y$, the values of $g_{xy}$ run monotonically

$$
 0\ \longrightarrow\ -A(d)\ \longrightarrow\ A(d)\ \longrightarrow\ 0 .
$$

In fact $A'=2a\cosh t/(a^2+\sinh^2t)$ is positive and decreasing, since its derivative has the sign of $`\sinh t\,(a^2-2-\sinh^2 t)`$. The middle interval uses positivity alone. The same variation statement holds on exchanging $x,y$. Disjointness and connectedness therefore give

$$
 \sum_j\Omega_j(x,y)\le k A(|x-y|).
$$

Take $k=1$ if all readers lie below both source supports or all above both, $k=2$ if all lie between the two ordered supports, and $k=4$ without an ordering condition. A reader allowed to combine two far-separated bands across the others need not obey this budget.

Take **one common coupling** $\gamma$ of the two source laws, that is, a joint distribution of $x,y$ with those marginals. Put $`b_j=\int\Omega_j\,d\gamma`$ and $`A_\gamma=\int A(|x-y|)\,d\gamma`$. Then $\sum b_j\le k A_\gamma$. All resulting total bounds hold with

```math
 A_*=\inf_{\gamma} A_\gamma\le\pi .
```

For two ideal sharp rapidities $`A_*=A(d)`$. For supports within $h$ of specified centers a distance $d$ apart, $`A_*\le A(d+2h)`$. Finite source energy adds a bound. With equal-prior mean source energy $\overline E$ in any one frame,

```math
 A_*\le A\!\left(2\,\mathrm{arcosh}(\overline E/m)\right).
```

Indeed $(\cosh x+\cosh y)/2\ge\cosh(|x-y|/2)$. Apply Jensen to the convex hyperbolic cosine and the concave $A$.

## 4 · The quadratic cost for number-diagonal readers

Assume $\tau_j$ is block diagonal in its scattered particle number, with mean $m_j$ and total $M=\sum m_j$. This includes fixed particle counts in each interval and also a globally fixed count of the entire scattered reader system. In the latter case the global state is invariant under a common number phase, $W$ preserves that symmetry and the partial trace gives each reader the local invariance. The same bound holds for arbitrary states when the permitted readouts commute with local number, since dephasing does not alter their probabilities.

In a fixed $n$ sector the relative unitary $`U_{y,j}^*U_{x,j}`$ has phases within a real interval of length $n\Omega_j$. If this length is at most $\pi$, rotate the interval midpoint to zero. Every unit vector then has expectation of the relative unitary with real part at least $\cos(n\Omega_j/2)$. For a mixed input take a purification and act trivially on the purifying factor. Its two pure outputs have trace distance $\sqrt{1-|\langle\psi_0,\psi_1\rangle|^2}$, by diagonalizing on their span. Discarding a factor cannot increase distance because it restricts the possible effects. For longer intervals use the bound one. Thus the conditional distance is at most

$$
 F(n\Omega_j),\qquad F(z)=\sin\big(\min(z,\pi)/2\big),\qquad z\ge0.
$$

This increasing concave bound can be averaged over $\gamma$ and the **same number distribution for each bit**. Convexity of the trace norm and Jensen give $D_j\le F(m_j b_j)$. Write $\Theta_j=2\arcsin(1-2\epsilon_j)$. For required errors strictly below $1/2$, every $m_j$ must be positive and

```math
 \boxed{\displaystyle
 \sum_j\frac{\Theta_j}{m_j}\le kA_*,
 \qquad
 M\ge\frac{(\sum_j\sqrt{\Theta_j})^2}{kA_*}.}
```

The second inequality is Cauchy–Schwarz. If $`A_*=0`$ no such records are possible. For a common target $\epsilon$ the lower bound is $`N^2\,2\arcsin(1-2\epsilon)/(kA_*)`$. The total mean reader energy is at least $m M$ in any frame.

For unequal prior probabilities $p,1-p$, the best error is at least $\min(p,1-p)(1-D_j)$ by comparing the weighted sum of conditional errors with the smaller prior times their unweighted sum. Thus a valid, possibly weaker, budget replaces $1-2\epsilon_j$ by $\max(0,1-\epsilon_j/\min(p,1-p))$ for $`0<p<1`$.

## 5 · When the coefficient is sharp

Consider two source centers $`x<y`$ and all readers below $x$. For prescribed integer counts $n_j\ge1$ and $0<\epsilon_j<1/2$, any strict inequality

```math
 \sum_j\Theta_j/n_j<A(y-x)
```

is achievable in the limit of narrow packets, with arbitrary initial correlations between readers permitted. Since $g_{xy}$ varies continuously and strictly through an interval of length $A(y-x)$ below $x$, choose separated reader intervals containing pairs of points whose differences in $g_{xy}$ are $\alpha_j/n_j$, with $\Theta_j<\alpha_j<\pi$. This is possible by leaving small gaps in the phase interval.

For the state **after** the common reader unitary $W$, choose a product over readers. In each factor place equal coherent amplitudes on two branches. One has all $n_j$ particles near the first point and one has them near the second. In the sharp limit the two bit-dependent output vectors of that reader have overlap magnitude $\cos(\alpha_j/2)$. They achieve distance $\sin(\alpha_j/2)$, strictly sufficient. Use $`W^*`$ on the chosen product to specify the incoming reader state independently of the bit. This precompensation preserves all counts but may require entanglement and knowledge of the interaction. It does not prove achievability for initially independent fixed-count readers.

For normalizable packets choose disjoint narrow subbands around the indicated points. For finite counts, continuity of the finitely many phase factors gives arbitrarily small uniform error on each branch, hence arbitrarily small state error. The strict margin survives for sufficiently narrow source and reader packets. This proves limiting sharpness in the indicated class, without asserting a uniform width or cost of preparation.

## 6 · The resource needed to evade the quadratic cost

Let $\mathcal D_j$ discard coherences between different particle numbers of reader $j$, and define

```math
 c_j=\tfrac12\|\tau_j-\mathcal D_j(\tau_j)\|_1 .
```

The conditional multipliers commute with dephasing. By the triangle inequality and §4, $D_j\le 2c_j+F(m_jb_j)$. Use $F(z)\le\min(1,z/2)\le\sqrt{z/2}$ and Cauchy–Schwarz. At equal priors, writing $\bar\epsilon$ for the mean of the error targets, we find

```math
 \boxed{\displaystyle
 \frac1N\sum_j c_j\ \ge\ \frac{1-2\bar\epsilon}{2}
 -\frac{\sqrt{kA_*M/2}}{2N}.}
```

If $M$ grows linearly and the average error goes to zero, the required mean coherence has lower limit at least $1/2$. A balanced superposition of vacuum and a normalized pair has $c_j=1/2$. The bound is on the reduced states after the common reader interaction. For an initially uncorrelated product of readers each $c_j$ is at most its incoming value, by applying the same dephasing to the global input, commuting it through $W$ and taking the partial trace. For entangled inputs global coherences can contribute.

## 7 · Sharp linear cost when parity is preserved

There is still a cost when number coherence is available. Assume each $\tau_j$ commutes with its local particle parity, as follows from globally definite scattered-reader parity. Vacuum and two particles may interfere under this condition. For a reader in the even sector with mean count $s$, the vacuum probability $p_0$ is at least $1-s/2$. The relative unitary acts as identity on the vacuum, so its expectation in the state has magnitude at least $\max(0,2p_0-1)$. The same purification argument bounds distinguishability by

$$
 H(s)=\sqrt{1-\max(0,1-s)^2}.
$$

On the odd sector $s\ge1$ and this is already one. The function is concave on $[0,\infty)$, so averaging over parity sectors and source rapidities yields $D_j\le H(m_j)$. Hence at equal priors

$$
 \boxed{\displaystyle m_j\ge1-2\sqrt{\epsilon_j(1-\epsilon_j)}.}
$$

Without parity restrictions the vacuum weight is still at least $1-m_j$, giving half this lower bound on $m_j$. No phase or bandwidth choice enters either lower bound.

For sharp source centers $`x<y`$ with $A(y-x)>\pi/2$, choose a slower reader center $`v_*`$ such that $`g_{xy}(v_*)=-\pi/2`$. The two-particle relative multiplier there is $-1$. Use readers prepared independently with amplitudes $\sqrt{1-q}$ for vacuum and $\sqrt q$ for a normalized pair, in disjoint intervals approaching $`v_*`$ for each fixed finite $N$. Each occupied reader contributes its own internal pair phase tending to $-1$. Two occupied readers have four mutual factors tending to $(-1)^4=1$. Thus in the narrow limit only known local phases survive in the reader-only operation. The bit-dependent local states after removing a common known phase are

```math
 \sqrt{1-q}\,|0\rangle\ \pm\ \sqrt q\,|\mathrm{pair}\rangle .
```

Measurement in the balanced plus/minus basis gives error $1/2-\sqrt{q(1-q)}$ on either branch. Taking $q$ just above $1/2-\sqrt{\epsilon(1-\epsilon)}$ gives strict slack for any positive target $\epsilon<1/2$. Continuity as in §5 gives realizations with arbitrarily little excess over the mean lower bound. The balanced choice approaches zero error. This argument uses a phase reference for comparing vacuum and pair within the same reader. A restriction to number-diagonal effects restores §4.

## 8 · Minimum source separation at a fixed particle budget

There is also a limit for readers that can use **arbitrary** particle-number coherence. Assume all readers lie on the same exterior side of the two possible source supports. For each pair $x,y$, the phase difference $g_{xy}$ has one sign on the entire reader interval. Choose the unitary or its adjoint to make its unwrapped phase $t$ nonnegative. Then $0\le t\le n A(|x-y|)$ on the $n$-particle sector. Taking its expectation in $\tau_j$ gives $\mathbb E[t]\le m_j A(|x-y|)$.

Use the trigonometric inequality in [Margolus and Levitin, Eq. 8](https://arxiv.org/pdf/quant-ph/9710043) for $t\ge0$,

$$
 \cos t\ge1-\frac2\pi(t+\sin t).
$$

Writing $z=\mathbb E[e^{it}]$, this implies $`\mathbb E[t]\ge\pi/2-(\pi/2)\mathrm{Re}\,z-\mathrm{Im}\,z`$. If $D_{xy}$ denotes the distance of the two conditional states in the integrand of §2, purification gives $|z|\le\sqrt{1-D_{xy}^2}$. Hence

```math
 m_j A(|x-y|)\ge\frac\pi2-\sqrt{\frac{\pi^2}{4}+1}\,\sqrt{1-D_{xy}^2}.
```

The right side is convex and increasing in $D_{xy}\in[0,1]$. Average over any coupling and use $`D_j\le\int D_{xy}\,d\gamma`$. Taking the infimum gives

```math
 \boxed{\displaystyle
 m_j A_*\ge\frac\pi2-2\sqrt{\frac{\pi^2}{4}+1}\sqrt{\epsilon_j(1-\epsilon_j)}.}
```

For a sequence approaching zero error and mean count at most one, this requires a limiting available phase of at least $\pi/2$. For increasingly narrow source packets with limiting gap $d$, this is

$$
 d\ge\mathrm{arsinh}(a).
$$

Section 7 reaches arbitrarily small error at mean one above this threshold. At equality one may approach the slower source from below with separated, ever narrower reader intervals. The limiting gap is therefore sharp when no fixed minimum velocity separation or observation time is imposed. The necessary mean source energy at that count and vanishing error is at least $m\cosh(\tfrac12\mathrm{arsinh}(a))$ by §3. This does not by itself give a bound on the full experimental energy optimized over frames.

At fixed gap $d$ and mean one, arbitrarily reliable transfer thus rules out $a>\sinh d$ in this model class. There is no implication that taking $a$ to zero at fixed apparatus is advantageous. The working velocities and widths can depend strongly on $a$. The identically free phase has zero variation and transmits no bit under these assumptions.

## 9 · Comparing both strategies at the same source gap

Set $`y-x=\mathrm{arsinh}(\sqrt3\,a)`$ so $A(y-x)=2\pi/3$. For ten slower readers at equal priors and $\epsilon=0.01$, the number-diagonal mean count must be at least $130.86943\ldots$. Thus fixed integer counts require at least 131 particles. With nine groups of 13 and one of 14,

```math
 2\arcsin(0.98)\,(9/13+1/14)=2.093342\ldots<2\pi/3 .
```

This gives the sharp fixed-count result in the class of §5. The lower bound excluding 130 and the construction at 131 both have strict slack, so sufficiently narrow nonzero source widths preserve the comparison. The parity-coherent strategy instead has infimum total mean count $10(1-2\sqrt{0.0099})=8.010025\ldots$ as the packet widths can be made arbitrarily small. The two costs use the same error metric. Neither includes the physical expense of preparing the apparatus.

The [replay](bound.txt) includes arbitrary mixed states, prior and phase checks, an entangled family with globally fixed particle number, and coherent readers. These are mathematical and synthetic comparisons. The bounds apply to a single scattered species, a source with one particle, independent initial source and readers, and access restricted to disjoint outgoing rapidity intervals. A second species with different couplings, an uncounted coherent reference mode bypassing the scattering, or access to multiple separated intervals can change the conclusion.

