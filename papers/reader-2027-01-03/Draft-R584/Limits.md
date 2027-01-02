# Identical short experiments can lead to opposite predictions

**Bounded Observer R584 · Exact counterexamples and a sharp time scale**  
[Earlier reconstruction](../Draft-R583/Repeat.md) · [Earlier ambiguity](../Draft-R583/Alias.md) · [Matrix checks](limits.py) · [Transcript](limits.txt)

Two devices can agree on **all** of the following data.

* The entire qubit channel for every delay on a fresh specimen, even for an input entangled with a reference.
* Every repeated record of loads, waits and occupation readings on the same specimen, with arbitrary delays and classical feedback.
* The exact mean energy of loading, equal to the optimum in the earlier reconstruction, and the exact cutoff on consecutive successes.
* Absence of extractable work on $m\ge2$ copies with joint port control.

The probability of a successful first load can be arbitrarily close to the optimum. Yet after preparing the hidden system through the same port, a single phase comparison can distinguish these two devices with **certainty**. The time needed for this family grows as the inverse square root of the probability deficit at fixed ladder length. We give an upper bound on distinguishability for every short experiment on this pair and an explicit protocol approaching that bound.

For a ladder length that is allowed to grow, only logarithmic time in the inverse deficit can suffice. At length 12 one example misses the ideal loading probability by less than seven billionths and the two models still make opposite deterministic predictions within $`15.000001\,T`$.

## 1. Two Hamiltonians

Use the qubit, faithful stationary product, waiting time $T$, bias $`0<r<1`$ and work restriction of [R583](../Draft-R583/Repeat.md). Write $w=\pi/T$ in units with $\hbar=1$. The geometric hidden ladder has $D\ge2$ levels. Put

$$
 \lambda_j=\frac{r^j}{\sum_{k=0}^{D-1}r^k},\qquad K=1-\lambda_{D-1}.
$$

The resting port has probabilities $(1,r)/(1+r)$. The hidden system also carries an independent, unobserved, fixed binary label $f$ with $\Pr(f=1)=r^{D-1}$. No port control or drift changes $f$. Its value remains fixed through all interventions on one specimen. All probabilities are positive. Section 6 gives a version with a single active ladder and no fixed label.

Take an integer $n\ge m$ and put $\delta=1/(2n)$. Add a shift $g_j$ to the energy gap between charge $j$ and charge $j+1$, for $j=0,\ldots,D-1$. Charge means port occupation plus ladder index. Let $b=0$ for the main example and take

```math
 g^A_j=\delta(b+ f\,{\bf1}_{j=0}),\qquad
 g^B_j=\delta(b+{\bf1}_{j=D-1}).
```

Write $`G_j=\sum_{i<j}g_i`$, so $G_0=0$. Define

$$
 \kappa=\frac{b+\lambda_{D-1}}{(1+r)K},\qquad
 a=\tfrac12-\kappa\delta,\qquad
 \eta=4a(1-a)=1-4\kappa^2\delta^2.
$$

Choose $n$ large enough that $\eta\ge1/2$. The same $a$ applies in both devices and on every pair. In units of $w$ the vacuum energy is zero, the full energy is $mD-1+G_D$, and in the ordered basis $|1,j-1\rangle,|0,j\rangle$ for $`1\le j<D`$ the matrix is

```math
 H_j/w=(mj-1+G_j)I+\Pi,\qquad
 \Pi=\begin{pmatrix}a&\sqrt{a(1-a)}\\ \sqrt{a(1-a)}&1-a\end{pmatrix}.
```

There is no coupling between distinct charges. The resting state is constant within each charge at fixed $f$, proving stationarity. Each interior level has a nonzero coupling.

### The work restriction is exact

First set $b=0$ and condition on any tuple of $m$ fixed labels. At total charge $s$ the populations are proportional to $r^s$. Before adding the shifts, the possible energies lie in $[ms-m,ms]$ in units of $w$. They are integers. The shifts add at most $m\delta\le1/2$, so an energy inversion across successive charges could occur only where the old energies were tied.

For a tie, every individual lower-side charge must be strictly below $D$ to use its upper energy. Every higher-side charge must be positive to use its lower energy. In A the higher side therefore collects every shift allowed by the fixed labels. In B the lower side collects none. In either case the higher energy remains at least the lower one. The population ordering rules out any work gain, since a unitary mixes energy probabilities by a doubly stochastic matrix. Port control preserves the label tuple, so averaging over tuples preserves this conclusion.

A stronger option is $r=1/2$, $b=m$, with $2^{D-1}$ equiprobable labels, only one of which acts as $f=1$. This has precisely the binary probabilities above. At total charge $s$ the extra common term is $m\delta s$. All other added shifts together lie in $[0,m\delta]$. Thus the successive energy intervals are ordered even across distinct label tuples, with populations proportional to $r^s$ throughout. The states are passive on $m$ copies even for unrestricted global control. This option requires the larger value of $\kappa$ from its own $b$.

## 2. Which data agree?

A wait $t$ on a charge pair has transfer probability $\eta\sin^2(wt/2)$, independent of the added scalar in that pair. The chance of $j$ consecutive successful loadings with delay $T$ is

$$
 s_j=\eta^j\sum_{i=0}^{D-1-j}\lambda_i,\quad 0\le j\le D,
 \qquad p=K\eta,\qquad s_D=0 .
$$

An empty sum is zero. In particular the probability deficit is

$$
 \epsilon=K-p=4K\kappa^2\delta^2=\frac{K\kappa^2}{n^2}.
$$

More generally, the whole drift difference is scalar on each charge for each label. States initially block diagonal in charge have identical evolution under either drift on such inputs. Any instrument whose every outcome preserves this block structure keeps the two branch states identical by induction. This includes arbitrary adaptive occupation measurements and reloads in the occupation basis. It also includes charge-covariant port instruments for which each outcome map commutes with the action of port phase rotations. A coherent phase intervention need not preserve this restriction.

For **fresh** input states, even every coherence measurement agrees. Set $a_0=a_D=0$, $a_j=a$ otherwise. For a starting hidden level $j$, the amplitude multiplying the port coherence $\rho_{10}$ in the reduced channel is

$$
 e^{-i(m-1+g_j)wt}
 (1-a_j+a_j e^{-iwt})(1-a_{j+1}+a_{j+1}e^{-iwt}).
$$

Indeed the occupied and empty return amplitudes are multiplied with the empty one conjugated. The other paths change the hidden level and cannot contribute to this coherence. The diagonal transition probabilities do not depend on $g_j$. The two boundary factors at $j=0,D-1$ are identical. Their shifted terms carry total weights $\lambda_0\Pr(f=1)=\lambda_{D-1}$ in A and $\lambda_{D-1}$ in B. Thus all four matrix units have identical outputs at every delay. Tensoring with an untouched reference preserves equality.

The mean energy increment of loading, in units of $w$, is

```math
 \frac{\mu}{w}
 =m-1+\sum_j\lambda_j\,\mathbb E_f g_j+(1+r)K a
 =m-1+\frac{1+r}{2}K .
```

Here the weighted shift is $\delta(b+\lambda_{D-1})$ in both models. All three data are exactly equal **between** the models. The common $p$ has the stated nonzero deficit relative to the reconstruction point. The earlier exact theorem is respected.

## 3. Preparation and an exact distinction

A single delay $T$ gives an imperfect swap when $a\ne1/2$. Two shorter waits and one port phase can perform a perfect swap on all pairs simultaneously. Choose

$$
 \theta=2\arcsin(1/\sqrt{2\eta}),\quad
 z=e^{-i\theta},\quad \alpha=1+(z-1)a,\quad
 \beta=(z-1)\sqrt{a(1-a)} .
$$

Wait $\theta/w$, apply the phase $-\beta^2/\alpha^2$ to the occupied port and wait $\theta/w$ again. The phase has unit modulus since $|\alpha|^2=|\beta|^2=1/2$. Up to an overall pair phase, each wait is $I+(z-1)\Pi$. Thus the occupied diagonal entry of the three operations is $-\beta^2+\beta^2=0$. Unitarity swaps the two basis states up to phases. The endpoint singletons remain singletons. All pulse settings are common to A and B.

Set the port to one and perform this exchange $D-1$ times, resetting the port on every attempt. Each exchange raises the hidden level by one unless it is already at the top. The final hidden level is certainly $D-1$ in both devices, independent of the binary label. The elapsed preparation time is

$$
 t_{\rm prep}=2(D-1)\theta/w\le2(D-1)T .
$$

Now prepare the port in the equal positive superposition. Wait $2lT$ for integer $0\le l\le n$. The integer parts of all energies rephase. The port acquires exactly the phase $e^{-2\pi i l g_{D-1}}$ relative to its empty state. At this last gap A has only the common term and B has the additional $\delta$. Their two pure port states have trace distance

$$
 \left|\sin(\pi l\delta)\right|=\sin\left(\frac{\pi l}{2n}\right).
$$

A measurement in the eigenbasis of the difference of the two density matrices attains this distance as total variation. At $l=n$ the two states are orthogonal. With $b=0$ a single measurement in the plus/minus basis returns plus with certainty in A and minus with certainty in B. All preparatory resets and phases are deliberate interventions. The no-work restriction covers a different class of cycles.

## 4. No faster short-record strategy can beat the limiting curve for this pair

Let $\Delta_n(t)$ be the supremum of total variation between the two **unconditional** output records for a single specimen initially at rest, with at most $t$ total free drift time. Common ancillary systems, ideal instantaneous controls through the port, resets, measurements, finite classical feedback and an untouched reference are allowed. The clock runs during every wait. The laboratory cannot coherently switch the drift off or interrogate another specimen in parallel. Success flags and failed attempts count in the record.

In units of $w$, $H_A-H_B$ is $-\delta$ times the full-state projector for $f=0$ and $+\delta$ times the projector on charges $1,\ldots,D-1$ for $f=1$. In each case a scalar energy shift centers the difference at operator norm $w\delta/2$ in physical units. Scalar shifts are irrelevant separately on each inaccessible label.

To prove the time bound, condition on the same label in the two models and purify the common input and every operation, keeping copies of all classical records. Finite adaptive branches can be synchronized at the union of their intervention times by applying the relevant controls conditionally and leaving the other branches alone. After a branch terminates let its unobserved system continue to evolve and preserve the saved output. Common controls preserve the inner product of the two joint pure states.

During a wait let $c$ be the absolute value of this inner product. Its derivative in magnitude is bounded by $(w\delta/2)\sqrt{1-c^2}$ wherever $`0<c<1`$. Indeed in differentiating the overlap only the relative drift remains. Align the phases instantaneously and resolve the second vector along the first and its orthogonal complement. The parallel contribution is purely imaginary by Hermiticity. The orthogonal contribution is bounded by the centered norm times $\sqrt{1-c^2}$. Consequently $\arccos c$ increases at rate at most $w\delta/2$, with the endpoint bound obtained by continuity. The difference in probability for any event is at most $\sqrt{1-c^2}$ because the two pure projectors differ by a matrix with nonzero eigenvalues $\pm\sqrt{1-c^2}$ when the states are distinct. Averaging the conditional bounds gives

```math
 \Delta_n(t)\le \sin\left(\min\left\{\frac{\pi}{2},\frac{\pi t}{4nT}\right\}\right).
```

The protocol of section 3 gives a lower bound by taking the largest integer $l\le n$ that fits after preparation, or zero if preparation does not fit. Thus

```math
 0\le \sin\left(\min\left\{\frac{\pi}{2},\frac{\pi t}{4nT}\right\}\right)-\Delta_n(t)
 \le \frac{\pi(t_{\rm prep}+2T)}{4nT}.
```

This follows from the slope bound for sine and rounding down to the nearest whole $2T$. In particular at fixed $D,r,m,b$,

```math
 \lim_{n\to\infty}\Delta_n(2nT\,u)=\sin\big(\tfrac\pi2\min\{u,1\}\big)
 \qquad (u\ge0).
```

Perfect discrimination requires at least $2nT=2\kappa T\sqrt{K/\epsilon}$ and is possible within one preparation time of that limit. Already $l=1$ yields a difference of order $\sqrt{\epsilon}$ in a bounded duration. A predictor given just the common data of section 2 must incur at least half the separation on one model, by the triangle inequality. This rules out a uniform error of smaller order for these data at fixed $D$. The upper bound in this section compares the particular A and B. It does not bound arbitrary unknown interiors.

## 5. The ladder length matters

With $b=0$, $\kappa=\lambda_{D-1}/[(1+r)K]$ decays as $r^{D-1}$ at fixed $r$. Hold $n$ and $m$ fixed and let $D$ grow. Then $\epsilon$ is of order $r^{2(D-1)}$, but a perfectly distinguishing protocol takes only $(D-1+2n+o(1))T$, of order $T\log(1/\epsilon)$. The pulse cost in time per rung tends to $T$. Operational bounds uniform in both $D$ and $t$ must account for the possibility that active controls make a previously rare level certain.

For example, $m=n=2$ and $r=1/2$ give the following values rounded from the formulas above.

| Hidden ladder length | $K-p$ | Preparation plus final wait in units of $T$ |
|---:|---:|---:|
| 3 | $2.65\times10^{-3}$ | 6.003942 |
| 8 | $1.72\times10^{-6}$ | 11.000008 |
| 12 | $6.63\times10^{-9}$ | 15.00000005 |
| 20 | $1.01\times10^{-13}$ | 23.00000000 |

These entries use pooled-port passivity. The protocol has $D-1$ resets for the rising exchanges and an additional preparation of the superposition. No bound is placed on the cost of producing those inputs or calibrating the controls. The perfect separation calculation assumes exact timing and control.

### A simpler experiment with a timing tolerance

For $b=0$, replace each exchange by a single wait of duration $T$ after loading the port to one. Leave the hidden system untouched when resetting the port. Perform the final plus/minus experiment after a nominal $2nT$. Suppose each loading wait has absolute error at most $h$ and the last wait has absolute error at most $h_R$. Keep preparations, frequency standard and readout ideal.

Before reaching the top, the probability of a missed upward step is bounded by

$$
 e=1-\eta+(wh/2)^2,
$$

because a timing error $u$ gives transfer probability $\eta\cos^2(wu/2)$. Take $e\le1$. At the end of the $D-1$ loads the top has probability at least $1-(D-1)e$ by the union bound. The bottom has probability at most $\lambda_0e^{D-1}$ because it requires starting there and missing every step. These bounds hold separately for every fixed label, even if timing offsets differ between models.

With the last wait exact, the minus probability in B is the top probability. In A it is at most $\lambda_{D-1}e^{D-1}$ because the bottom must coincide with $f=1$. To include the last timing error, the single-level coherence formula in section 2 is a convex sum of phases with frequencies bounded by $L=w(m+1+\delta)$. At $2nT$ these phases are all real signs. By $1-\cos v\le v^2/2$ the change in real coherence factor is at most $(Lh_R)^2/2$, so the minus probability changes by at most $(Lh_R)^2/4$ in each model. Thus

$$
 \Pr_B(-)-\Pr_A(-)\ \ge\
 1-(D-1)e-\lambda_{D-1}e^{D-1}-(Lh_R)^2/2.
$$

For $D=12$, $m=n=2$, $r=1/2$ and $h=h_R=0.01T$ the lower bound exceeds **0.99207**. The absolute timing tolerance on the last wait here is one percent of a single loading interval. Noise on the port or drift of the Hamiltonian itself would need separate bounds.

## 6. A single fully coupled ladder without any fixed label

One might object that the difference depends on a permanent unobserved label. The inverse-square-root obstruction also occurs on a single ladder with the full matrix algebra accessible. Take $D=5$, $r=(\sqrt5-1)/2$ and $b=2m$. Use

```math
 g^A_j=\delta(b+{\bf1}_{j=1}),\qquad
 g^B_j=\delta(b+{\bf1}_{j\in\{2,3\}}),\qquad
 \kappa=\frac{b+\lambda_1}{(1+r)K}.
```

Again take $n$ large enough that $\eta\ge1/2$. The extra cumulative shifts beyond the common term are now bounded by $2\delta$ per copy. Hence the shift $b\delta$ between adjacent total charges ensures global passivity on $m$ copies. All the data in section 2 agree. In the fresh channel formula the three interior factors are identical and the weights agree by $\lambda_1=\lambda_2+\lambda_3$. The resting product is stationary. Loading is an external preparation. Because the port off-diagonal block of the Hamiltonian is a nonzero multiple of the whole ladder shift, the argument in [Alias, section 1](../Draft-R583/Alias.md) generates every hidden matrix unit. There is no silent factor.

Use the exact exchanges to lower the hidden state to zero by four successive empty preparations, then raise it once to level 1. The final comparison at delay $2nT$ sees an extra gap shift $\delta$ only in A. It separates the devices perfectly. The cumulative shift differences lie in $[-\delta,\delta]$. The resulting relative drift bound now forbids perfect separation before $nT$. Thus the same order in $\epsilon$ holds with no inaccessible label, though the two-sided time bounds have a factor of two gap.

## Interpretation and checks

The [replay](limits.py) uses dense evolution for the channels, successive projections and full preparation sequence. It also enumerates rational energy extrema and checks the centered drift spans. The [transcript](limits.txt) covers 68 model pairs, 796 conditional order checks, 3,536 fresh matrix-unit comparisons, 780 probabilities for repeated loads and 681 phase contrasts. The uniform statements follow from the derivation above. The very small probability deficits in the ladder-length table are calculated by the positive formula for $\epsilon$ to avoid cancellation.

The limitation is specific. A fresh channel and every occupation record can leave a relative phase unresolved, although a particular preparation and a phase comparison determine it. The apparatus supplies calibrated timing, coherent control and fresh inputs. These examples do not classify all possible interventions or imply that a physical observer can provide these resources without cost.

## Appendix. A tiny violation of independence can invalidate a prediction at twice the delay

This is a different counterexample. Retain stationarity, full support, the qubit bias $q=1/3$ and the exact work restriction. Relax only the initial product assumption to small trace distance from the product of the actual marginals. Use the energy increment defined by locally resetting to one versus zero with the same hidden marginal. With unbounded energies across a sequence of finite models, even a fixed-time prediction from the three readings can then fail. Here the target of [Forecast](Forecast.md) is $D=2$.

Take an even integer $L\ge16m^2$ with $m\ge2$. Write $\epsilon_f=1/L$, $M=L/2-m$ and $N=L2^L$. The hidden system has two sectors. Conditional on the regular sector of probability $1-\epsilon_f$, use a hidden qubit and a maximally mixed multiplicity of size $N$. The rare sector of probability $\epsilon_f$ has a one-dimensional hidden space. The port acts identically across sectors. There is no exchange of sectors by the drift.

* In the regular sector use independent port and hidden qubits, each occupied with probability $q_+=(1/3-\epsilon_f(1-t))/(1-\epsilon_f)$. Use the balanced two-level ladder Hamiltonian of R583 with slope $m+1/2$ in place of $m$. In units of $w$, at charges $0,1,2$ the energies are respectively $0$, the pair $m-1/2,m+1/2$, and $2m$. The multiplicity is inert.
* In the rare sector use port occupation $q_F=1-t$ with occupied energy $-M/2$ and empty energy $M/2$, again in units of $w$.

Choose $t$ as the unique root on $[4^{-L}/16,4^{-L}]$ of

```math
 (2/3-\epsilon_f t)^4-(1-\epsilon_f)^2\,4^L t(1-t)=0.
```

The expression decreases strictly there. At the left endpoint its first term exceeds $(1/2)^4$ and its second term is less than $1/16$. At the right endpoint the first term is below $(2/3)^4$ while the second exceeds $1/2$. In particular $`1/4<q_+<1/3`$ and $t$ stays strictly positive, even if floating-point evaluation of $1-t$ would round to one.

The state commutes with the Hamiltonian and has full support. The total port occupation is exactly $1/3$. The trace distance from the product of the actual marginals is the average difference in the two conditional Bernoulli laws,

$$
 (1-\epsilon_f)(1/3-q_+)+\epsilon_f(q_F-1/3)
 =2\epsilon_f(q_F-1/3)<4\epsilon_f/3.
$$

### Even every global work cycle on $m$ copies is passive

Let $c=(1-\epsilon_f)(1-q_+)^2/N$. The root equation gives exactly $c=\epsilon_f\sqrt{t(1-t)}$. Thus each regular energy eigenvector at charge $j$ has probability $`c\,r_+^j`$ where $r_+=q_+/(1-q_+)$, and the rare occupied and empty vectors have probabilities $cR,c/R$ with $R=\sqrt{(1-t)/t}$.

For a product eigenvector write $d$ for rare empties minus rare occupied sites, and $s$ for total regular charge. Its probability is $c^m R^{-d} r_+^s$. Its energy in units of $w$ is $Md/2$ plus regular energy in $[0,2m^2]$. Since $M/2>2m^2$ and $R>3^{2m}$ while $r_+>1/3$, increasing $d$ always raises energy and lowers probability. At fixed $d$, regular energy at charge $s$ lies between $(m+1/2)s-m$ and $(m+1/2)s$, strictly ordered between successive charges. Within equal $d,s$ the probabilities coincide. This proves global passivity, including comparisons mixing sectors.

The large finite multiplicity serves only this global claim. Removing it gives hidden dimension three, with the same measurement predictions and exact passivity for joint port operations. Indeed the sectors are then fixed on each copy and the conditional order above is unchanged within each fixed tuple. Arbitrary cross-sector swaps in this smaller version are outside the port operation class.

### Three almost perfect readings, one almost opposite answer

After replacing the port state locally, the regular pair transfers perfectly at $T$ on an empty hidden site and the rare sector never transfers. Hence

$$
 p=(1-\epsilon_f)(1-q_+)=2/3-\epsilon_f t,\qquad s_2=0.
$$

The regular mean loading cost in units of $w$ is $m$, and the rare one is $-M$. Thus

$$
 \mu/w=(1-\epsilon_f)m-\epsilon_f M=m-\tfrac12,
$$

exactly the target. The rare sector compensates a finite energy discrepancy while carrying vanishing probability. At time $2T$ the ideal target rephases to identity. The regular sector instead implements $Z\otimes Z$, since the charge-one energies are half integers and both singleton energies are integers. The rare port rephases because $M$ is an integer. Preparing plus and reading minus therefore has probability $1-\epsilon_f$ instead of zero. This test needs no postselection.

The [checks](limits.py) bracket the root with rational arithmetic and enumerate the distinct energy and probability classes on $m$ copies. At $m=2$, $L=128$, the product distance is below $0.010417$, the probability deficit is below $1.36\times10^{-80}$ and the contrast is $0.9921875$. Numerical bounds in the transcript are displayed rounded. No finite precision in $1-t$ is used to establish faithfulness. This example exploits the lack of energy control. It rules out replacing independence by trace-distance closeness alone. It leaves open guarantees under additional restrictions on the loading energies of rare sectors.
