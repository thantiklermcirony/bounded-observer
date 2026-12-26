# How precisely must a quantum observer know when it is?

**Daniel John Murray · The Bounded Observer · R221 · Analytical draft for review**

[Guide](README.md) · [Numerical checks](relational.py)

Suppose a change in a hidden link looks exactly like a slight change in the age of the experiment. More particles help estimate that apparent age. Can the observer tell whether the link changed?

In the chain below even infinitely many signal particles cannot resolve the ambiguity alone. The required clock precision is set by the **time shift that imitates the missing link**. The shift can be many powers smaller than the age itself. A fast clock with too few distinct energies can give the wrong answer because it wraps around. Even an adequate clock leaves a physical cost at the comparator.

For three links and an unknown age anywhere from $T$ to $2T$, a two-level clock cannot guarantee more than **54.76%** correct in the short-time limit, even with unlimited signal. One 32-level example reaches above **91%** in a numerical evaluation of the limiting model at a finite scaled signal strength. We give the exact limiting optimization, a precision law and an obstruction to a strictly conserved readout.

## 1 · Same apparatus at every possible age

Take the closed, uncontrolled chain in R220 Control section 5. Use $\hbar=1$, $n\ge2$, real nonzero nearest-neighbour couplings $g_1,\ldots,g_{n-1},b g_n$ between sites $0,\ldots,n$, with $g_1>0$ and $`b\in\{0,1\}`$. Let $H_b$ be its one-particle hopping matrix with zero diagonal. We may add a common carrier above both operator norms, giving a positive one-particle Hamiltonian. In the fixed sector of $N$ noninteracting bosons this adds a scalar.

At launch all $N$ are at site zero. An independent finite clock starts in a chosen state and evolves with a time-independent generator $K_c\ge0$. The only joint operation allowed at the unknown reading is a single fixed binary measurement on site zero and that clock. It can depend on both proposed Hamiltonians and the promised window. It receives no time label and no access to hidden modes. The common launch and synchronized sampling of both systems, the couplings in relative units and preparation and readout capabilities are assumptions.

Ages range over $[T,\Lambda T]$ with fixed $\Lambda>1$. Maximize the worst probability of the right decision over **each** law and **every** age. This includes separate worst-case ages for the two laws. It is stronger than requiring high average accuracy at a randomly sampled instant. It is different from the stationary long-time averaging used in earlier clock-network studies and from the shared time bins of R220 Timing.

Write $`u_b(t)=(\exp(-iH_b t))_{00}`$ and $q_b=1-|u_b|^2$. The lost count $k$ equals $N$ minus the number found at zero. It is binomial with parameters $N,q_b(t)$. This follows by expanding the $`N`$th power of the single evolved creation mode. Hidden sectors with different lost counts are orthogonal. Thus the accessible signal is exactly diagonal, and every binary decision is equivalent to choosing a clock effect $0\le E_k\le I$ after each count. All outcomes are charged. For example, if the effect announces law zero then

```math
 P(0\mid b,t)=\sum_{k=0}^N\binom Nk q_b(t)^k(1-q_b(t))^{N-k}
 \mathrm{tr}\!\left(E_k e^{-iK_c t}\rho_c e^{iK_c t}\right).
```

Each apparatus including clock is finite. Its size may grow along a sequence of shorter experiments.

## 2 · The exact age ambiguity

Let $G=\prod_j g_j^2$. A return to zero depending on the last link first appears at length $2n$. Its unique shortest path contributes $(-1)^n Gt^{2n}/(2n)!$. All odd return terms vanish. Consequently

$$
 q_b(t)=g_1^2 t^2+O(t^4),\quad
 q_1(t)-q_0(t)=\frac{2(-1)^{n+1}G}{(2n)!}t^{2n}+O(t^{2n+2}).
$$

Both functions increase strictly near zero. The exact matched pair $t,h(t)$ with $q_1(h(t))=q_0(t)$ obeys

$$
 m=2n-1,\quad \theta=\frac{G T^m}{g_1^2(2n)!},\quad
 h(t)-t=(-1)^n\theta(t/T)^m[1+O(T^2)],\quad R=\Lambda^m. \tag{1}
$$

This follows by inverting the positive square roots, analytic from the right with derivative $g_1$. The remainder and its scaled derivative are uniform on the window. Restricting to pairs inside the window, $|h(t)-t|/\theta$ covers every compact interior subinterval of $[1,R]$ as $T\downarrow0$.

For each matched pair the count laws are **identical**, for every $N$. A stationary clock or the absence of any age-dependent reference gives optimal worst-case success exactly one half for small $T$. The failure persists even if every bit of count information is available. The exclusion of $n=1$ matters since cutting the first link then stops loss altogether.

Two costs are already necessary for a fixed advantage.

* At the same age $T$ the clock is identical in both cases. The count affinity (sum of square roots of paired probabilities) is $\cos^N(\arcsin\sqrt{q_1}-\arcsin\sqrt{q_0})$, with angle difference of magnitude $\sim g_1\theta$. Total variation is at most the square root of one minus squared affinity by Cauchy–Schwarz. Thus $N=\Omega((g_1\theta)^{-2})$.
* At a matched pair only the clock changes. The half trace distance of its states is bounded by $`\Delta K_c\,|h(t)-t|`$, where $\Delta K_c$ is its initial energy standard deviation. Purify the clock and use $1-\cos v\le v^2/2$ on two independent spectral samples to bound one minus squared overlap. Also $1-|\langle e^{-iK_c \Delta t}\rangle|^2\le2\langle K_c\rangle|\Delta t|$ since the energy is nonnegative. Thus both spread and mean must be $\Omega(\theta^{-1})$. These bounds allow a charged clock made from many parts.

## 3 · The limiting quantum decision

Assume $`g_1\sqrt N\,\theta\to a\in(0,\infty)`$ and first take clock energies $\xi_j/\theta$ with fixed $0\le \xi_j\le W$. Use a pure clock $\sum_j\sqrt{p_j}|j\rangle$ with probabilities $p_j$. Arbitrary phases are removable by a fixed change of basis. A mixed clock gives no improvement over a pure one with the same energy probabilities, since a purification has a single orthogonal direction per distinct occupied energy and can simulate ignoring the purifying system.

Set $s=1/(2a)$. Define a clock state and its shift by

```math
 \Gamma_{ij}=\sqrt{p_i p_j}\,\exp[-s^2(\xi_i-\xi_j)^2/2],
 \qquad \Gamma_v=e^{-iv\Xi}\Gamma e^{iv\Xi},\qquad
 \Xi=\mathrm{diag}(\xi_j).
```

The minus sign in the exponential is the loss of contrast from uncertainty in the count. The limiting optimal worst-case success is

```math
 P_*=\frac12+\frac14\min_{1\le v\le R}\|\Gamma-\Gamma_v\|_1 . \tag{2}
```

Here $`\|\cdot\|_1`$ is trace norm. Either sign of the time shift gives the same distance. This expression also applies to the best design with bandwidth $W/\theta$ after maximizing over probabilities on the whole interval $[0,W]$, as explained below.

### Achievability

Compute $\widehat t=q_0^{-1}(k/N)$, clipping the input to the range on $[0,2\Lambda T]$. Write $\tau=q_0^{-1}(q_b(t))$. Uniformly for the allowed $t$, the error $(\widehat t-\tau)/\theta$ tends in distribution to a centered Gaussian of standard deviation $s$. Indeed $Nq_b(t)\to\infty$ uniformly, so the standardized binomial converges to the unit Gaussian along every sequence of allowed ages. Linearization gives time deviation $\sqrt{q_b(1-q_b)/N}/q_0'(\tau)\sim1/(2g_1\sqrt N)$. The second-order time correction on bounded standardized counts is $O(1/(NT))=o(\theta)$ in fixed units. Clipping has vanishing probability.

In the effect for that count, rotate the clock basis back by $\widehat t$. The remaining shift in scaled units is $(t-\widehat t)/\theta$. Its deterministic part is zero under law zero and $(-1)^n(t/T)^m+o(1)$ under law one by (1). The centered Gaussian error dephases the clock exactly as in $\Gamma$. Estimate $x=t/T$ by $\widehat t/T$ clipped to $[1,\Lambda]$, which converges uniformly in probability. Use the binary effect for the difference $A(x)=\Gamma-\Gamma_{(-1)^n x^m}$ in this rotated basis.

For precision use $(I+A(A^2+\epsilon^2 I)^{-1/2})/2$ with fixed $\epsilon>0$. The effect varies continuously with $x$, making replacement of the estimated $x$ by the true $x$ harmless in the limit even though both operations use the same count. Complex conjugation followed by the shift interchanges the two states, so the two conditional success probabilities agree. Taking $\epsilon\downarrow0$ gives the equal-prior optimum since the gain from the positive spectral projector is one quarter the trace norm. Convergence is uniform for fixed dimension, for instance by bounding the scalar spectral error by $\epsilon$ per eigenvalue. This proves the lower bound in (2) with a static count-conditioned measurement.

### Converse, including arbitrary decisions on atypical counts

Fix $x$ strictly between $1$ and $\Lambda$. Draw $t$ uniformly on a small interval $I$ of width $w=\sqrt{T\theta}$ about $xT$. Give the laws equal weights and use ages $t$ under zero and $h(t)$ under one. For small $T$ both ages are allowed. This prior bounds worst-case success from above. It makes the complete count distributions identical. Conditional on $k$, the posterior over the base variable $t$ under both laws has density proportional to $q_0(t)^k(1-q_0(t))^{N-k}$ on $I$.

For clarity, under this prior the conditional law of $(t-\widehat t)/\theta$ tends to the same centered Gaussian for counts of total probability tending to one. Remove a margin $l=\sqrt{w\theta}$ from each end of $I$. The estimator lies in the remaining interval with probability tending to one by the previous binomial estimate, since $l/w\to0$ and $l/\theta\to\infty$. For these counts put $y=k/N$ and $p=q_0(t)$. The posterior in $p$ has a Jacobian $1/q_0'(t)$ with relative variation $O(w/T)$ on $I$. Without the Jacobian and truncation the density is beta with parameters $k+1,N-k+1$. Its mean differs from $y$ by at most $1/N$ and variance is asymptotic to $y(1-y)/N$. On bounded standardized intervals Taylor expansion of $k\log p+(N-k)\log(1-p)$ at $y$ gives a quadratic $-z^2/2$ plus a remainder bounded by a constant times $k^{-1/2}+(N-k)^{-1/2}$. Both counts diverge uniformly. Chebyshev controls the tails, so normalization gives Gaussian convergence, unchanged by the removed tails and slowly varying Jacobian. Applying $q_0^{-1}$ gives the stated time posterior.

In the basis rotated by $\widehat t$, the conditional clock hypotheses thus approach $\Gamma$ and $\Gamma_{(-1)^n x^m}$. Every effect is bounded by their optimal binary success, plus vanishing error. The discarded counts have vanishing weight. Minimize over $x$ and approach the endpoints by continuity. This proves (2).

### Arbitrary clock dimensions with a fixed scaled bandwidth

Represent the pure spectral law by its quantile $\xi(r)$, $`0<r<1`$, in $L^2[0,1]$ with unit vectors $e^{-iv\xi(r)}$. Their mixtures for Gaussian $v$ define the same trace-class states used above. For a discrete law this representation merely embeds each energy label as a normalized interval indicator. For any sequence of spectral laws on $[0,W]$ a subsequence of their bounded monotone quantiles converges in $L^2$ by diagonal selection at rational points and dominated convergence. Changing quantile by norm $\delta$ changes a vector at fixed $v$ by at most $|v|\delta$. On bounded time intervals the projectors are also uniformly Lipschitz in $v$ in trace norm. Thus the posterior mixtures in the converse converge in trace norm along the subsequence, first on bounded intervals by continuous approximation with a finite mesh and then by tightness. This gives the upper bound even for growing clock dimension. Conversely finite quantile approximations give arbitrarily close values on the compact shift interval. The maximum in this compactified problem is attained, and its value is the supremum achievable asymptotically by finite designs.

## 4 · The price of clock bandwidth

Let $P_W$ be the maximum in (2). At any fixed $a>0$ and $R>1$,

$$
 \Phi(a)-P_W=\Theta(W^{-2})\qquad(W\to\infty). \tag{3}
$$

Here $\Phi$ is the standard normal distribution function. The benchmark is the worst-case success with an exact time label for this Fock signal. At fixed known $t=xT$ the binomial means are separated by $2ax^m+o(1)$ standard deviations with variance ratio tending to one. Their likelihood ratio is monotone, so maximizing the difference in their distribution functions gives limiting equal-prior success $\Phi(ax^m)$. A midpoint threshold gives this success under either law uniformly by the same Gaussian limit. The worst age is the earliest.

For the lower bound on the deficit, take $v=1$ in (2). The state difference is a mixture of projectors at signed times with weights the difference of two normal densities of standard deviation $s$ centered at 0 and 1. Pair times $1/2-z$ and $1/2+z$ for $z>0$, and put $h(z)=\phi_s(1/2-z)-\phi_s(1/2+z)$ where $\phi_s$ is the centered normal density with standard deviation $s$. The paired weight is positive. Their pure-state half trace distance is at most $\min(1,Wz)$ by the variance estimate and $\Delta\Xi\le W/2$. The triangle inequality gives

```math
 \Phi(a)-P_W\ \ge\ \frac12\int_0^{1/W} h(z)(1-Wz)\,dz.
```

The right side is strictly positive at finite $W>0$ and asymptotic to $h'(0)/(12W^2)$, where $h'(0)=\phi_s(1/2)/s^2>0$.

For the opposite direction use the compactified problem with spectral amplitude $\sqrt{2/W}\sin(\pi\xi/W)$ on $[0,W]$. In the energy coordinate this means quantile probabilities equal to the squared amplitude times $d\xi$. Extend the amplitude by zero and Fourier transform with phase $e^{i t\xi}$ and normalization $1/\sqrt{2\pi}$. Squared magnitude gives a normalized time distribution and an admissible decision by integrating the transformed probability on a half-line. A shift of the clock translates this distribution by the same amount. The added noise $Z$ is symmetric, with variance $\pi^2/W^2$ by Parseval applied to the first derivative, since the amplitude vanishes at both endpoints. After the Gaussian shift noise of variance $s^2$, the midpoint decision at separation $v$ has success $E\Phi((v/2-Z)/s)$. Taylor expansion with bounded second derivative gives a deficit at most $C_s/W^2$ uniformly in $v$. Section 3 supplies finite approximations. This proves (3) in the order of limits stated, with no assertion of the exact coefficient.

The three-way division is now explicit. Signal count controls $a$, clock precision controls $W$, and spectral design determines whether some possible ages are indistinguishable through phase wrapping.

## 5 · Why a two-level clock can be too simple

For two levels spaced by $\xi/\theta$ the best amplitudes have equal weight. The diagonal entries of the difference cancel and the off-diagonal is proportional to the product of the two amplitudes. Equation (2) becomes

$$
 P_2(\xi)=\frac12\left[1+e^{-\xi^2/(8a^2)}
 \min_{1\le v\le R}|\sin(\xi v/2)|\right].
$$

Without the damping factor the best spacing is $2\pi/(R+1)$ and the maximum of the minimum sine is $\sin(\pi/(R+1))$. For smaller spacings the value at $v=1$ bounds the minimum. For larger spacings the phase interval has length at least $(R-1)\pi/(R+1)$. Either it contains a zero or its minimum is no larger than that of an interval of the same length centered on a peak. The bound is attained with the first interval centered on a peak. With damping, the optimal spacing is the smaller of $2\pi/(R+1)$ and the first positive solution of $\cot(\xi/2)=\xi/(2a^2)$, subject to the bandwidth ceiling.

Even if spacings and $N$ vary arbitrarily this undamped ceiling holds asymptotically. Apply the exact matched-pair test to the interval of scaled shifts from (1). The endpoints tend to $1,R$, and the same sine argument applies with their ratio. For three links and $\Lambda=2$, $R=32$ gives a ceiling of $0.5475281$ rounded up. Clock preparation can be arbitrary on these two energies.

For a numerical comparison take $a=2$, use 32 equally populated energies $\xi_j=2\pi j/34$, $0\le j<32$. The [script](relational.py) evaluates (2) on a shift mesh of spacing 0.01. The smallest success there is about 0.91924. A displacement change of size $\delta$ changes success by at most $W|\delta|/4$ by the variance bound, so the interpolation allowance reduces this to about 0.91208. The eigenvalue calculations are ordinary floating-point checks, without interval certification.

### How many distinct energies are necessary?

For a fixed target success $`1/2<P<1`$, sufficiently large fixed $a$ and a sufficiently large constant bandwidth $W$, the required number of distinct occupied clock energies grows as $\Theta(1+\log R)$ as $R$ increases. Take the short-time limit separately for each $R$. Constants can depend on $P$.

For necessity take $d$ occupied energies, subtract the first, and consider relative phases at shifts $2j$ for $0\le j\le Q^{d-1}$. Divide each of the $d-1$ phase circles into $Q$ equal arcs. Two of those samples share a box. At their positive separation $v$ all relative phases differ from one by at most $2\pi/Q$ in chord distance. If $2Q^{d-1}\le R/2$, this shift occurs at an exact matched pair for small enough $T$. The two clock states then have half trace distance at most $2\pi/Q$ by purification, even if their frequencies vary with $T$. Choose $Q$ with $2\pi/Q<2P-1$. The required number of distinct energies follows. A common energy offset has no effect.

For sufficiency put equal mass on $d$ independently drawn uniform frequencies in $[0,W]$. For $v\ge1$, the mean of the overlap $\varphi(v)=d^{-1}\sum_j e^{-i\xi_j v}$ has magnitude at most $2/W$. Each real or imaginary empirical deviation above $\delta$ in absolute value has probability at most $2e^{-d\delta^2/2}$. Indeed for a variable in $[-1,1]$ the log moment-generating function of its centered value has second derivative equal to the variance under an exponential tilt, bounded by one. Integrating twice and applying the exponential Markov inequality gives the estimate. On a mesh with spacing $\delta/W$ the union bound over both components succeeds with positive probability for $d\ge C_\delta(1+\log(RW/\delta))$. Between mesh points the overlap is $W$-Lipschitz. Choose $W$ large and $\delta$ small to make the full overlap uniformly small. The undiffused clock states then have half trace distance at least $\sqrt{1-(2/W+3\delta)^2}$. Each state loses at most $WE|Z_s|/2$ in half trace distance when averaged over centered Gaussian shifts $Z_s$ of standard deviation $s$. Taking $a$ sufficiently large proves the desired success throughout the window. The probabilistic proof concerns existence of a fixed design chosen before launch.

A bounded energy per clock component is possible. For equal-gap two-level constituents of gap $\omega$, round each target energy to the nearest multiple of $\omega$ in the ladder of $\lceil W/(\omega\theta)\rceil$ constituents. The scaled rounding error tends to zero for fixed $R$. Coherent preparation across excitation sectors and a sensitive readout are required. A product preparation has variance at most $M\omega^2/4$ on $M$ constituents, hence needs $\Omega(\theta^{-2})$ of them at fixed $\omega$. This order suffices at large enough $a$. Equal superpositions on independent constituents have undiffused overlap $|\cos(\omega\theta v/2)|^M$, uniformly small on $[1,R]$ for $M\theta^2$ fixed sufficiently large. To justify this last construction directly at finite $T$, use the count estimate of section 3 and project onto the clock state predicted under law zero. The time-estimation error divided by $\theta$ is tight and asymptotically Gaussian with standard deviation $1/(2a)$. On an error of size at most $\epsilon\theta$ the false-negative probability is at most $M\omega^2\epsilon^2\theta^2/4$, and under law one the residual shift has magnitude at least $\theta/2$ for small $\epsilon,T$. Choose the fixed value of $M\theta^2$ first, then $\epsilon$ small, then $a$ large to control the exceptional probability. This argument avoids assuming a bounded overall spectral width for product clocks.

## 6 · A clock made from a second chain

There is a way to supply an age reference using the very hopping law under test. Prepare a second chain known to have the final link cut. Start both at the same instant, read only the two initial sites, and retain only their counts. Each has its own hidden modes. Split a total of $L$ incident Fock particles with fixed fraction $f\in(0,1)$ in the test chain and $1-f$ in the reference, rounding to integers. Let $`A=g_1\sqrt L\,\theta\to A_0\in(0,\infty)`$. Then the optimal worst-case success for these two counts tends to

```math
 \Phi\!\left(A_0\sqrt{f(1-f)}\right). \tag{4}
```

An equal split is best. Relative to the known-age count experiment with the same target accuracy, **four times as many total particles** suffice and are necessary at the best split in this class. The reference uses the same static couplings, a known absence of the final link and extra particles. It supplies neither an absolute age label nor a phase standard.

For the lower bound invert $q_0$ separately on the two loss fractions as above, giving apparent times $\widehat t_{\rm signal},\widehat t_{\rm ref}$. In units of $\theta$ the signed difference $(-1)^n(\widehat t_{\rm ref}-\widehat t_{\rm signal})/\theta$ has means tending to zero and $x^m$ under the two laws, with Gaussian noise of limiting standard deviation $1/(2A_0\sqrt{f(1-f)})$ by independent counts. Use a threshold of $1/2$ for law one. The Gaussian limits are uniform along allowed age sequences, and $x^m\ge1$. For the reverse bound pick an interior age $t=xT$ under law zero. Under law one pick age $t+f(h(t)-t)$. Relative to the first pair of counts, the two apparent ages change to leading order by $(f-1)(h(t)-t)$ and $f(h(t)-t)$ respectively. Standardize the counts by their null standard deviations. Their joint mean separation tends in length to $2A_0 x^m\sqrt{f(1-f)}$ with limiting identity covariance. The equal-prior binary optimum for this pair converges to the midpoint Gaussian result. To see why arbitrary count decisions cannot improve it, Taylor expand each binomial log likelihood ratio on bounded standardized counts. For null probability $p$ and shift $\Delta$ with $d=\sqrt{M}\Delta/\sqrt{p(1-p)}$ bounded at sample size $M$, the result is $dZ-d^2/2+o(1)$ where $Z$ is the standardized null coordinate. The remainder tends to zero since both expected counts diverge. Tails are tight under both hypotheses. The resulting likelihood test is a half-space up to vanishing probability. Let $x\downarrow1$ to obtain (4). If a split fraction tends to an endpoint, comparing at identical ages or at fully matched ages bounds the advantage by the affinity estimate on the smaller arm, which then vanishes.

Calibration is essential. If the clock rate can differ between candidate descriptions by a factor $t/h(t)$, the matched pair gives identical clock states as well as identical signal records. This requires relative rate uncertainty of order $\theta/T$. With a sufficiently wide such allowance the worst-case success is one half for any particle count. A differential rate error $o(\theta/T)$ has vanishing effect on (4) and on (2) at bounded $W$. A common change of time units and reciprocal change of all rates makes no difference. This is one place where replacing an external observer with a second physical object makes a hidden assumption measurable.

### Sharp tolerance to a drifting reference

More generally let the reference chain advance by $(1+r\theta/T)t$ at actual age $t$, with unknown $|r|\le\rho$. This scales every reference hopping by the same factor. Require worst-case success over law, age and rate. Then the limit in (4) becomes

```math
 \Phi\!\left(A_0\sqrt{f(1-f)}\,\max(0,1-2\rho)\right).
```

For $\rho<1/2$ the signed statistic under the two laws is shifted by $(-1)^n r x$ in addition to the means just derived. Use threshold $\widehat x^m/2$ with $\widehat x$ obtained from the signal estimate as in section 3. The smaller distance to the threshold is at least $x^m/2-\rho x$ in the limiting normal experiment, minimized at $x=1$. For the converse, at interior $x$ use opposite clock rates $r_0=(-1)^n\rho$ and $r_1=-r_0$. Give law one an age shifted from $xT$ by $(-1)^n\theta v$. The two apparent age differences in units of $(-1)^n\theta$ are $v-x^m$ and $v-2\rho x$ to leading order. Take $v=f x^m+(1-f)2\rho x$ to minimize $f(v-x^m)^2+(1-f)(v-2\rho x)^2$. The likelihood argument above and $x\downarrow1$ prove the matching upper bound through $\rho=1/2$. Larger uncertainty includes this case, and fair guessing suffices there. The tolerance is a fraction of the apparent age shift, even when both chains are allowed large particle budgets at fixed $A_0$.

## 7 · The comparator cannot itself be invariant

A fixed decision rule and an exactly conserved local pointer are different physical requirements. Let $H$ be the uncoupled-clock plus chain Hamiltonian on the fixed $N$ signal sector and take the binary effect $E$, acting only at site zero and on the clock. Compress to that sector. Off-diagonal terms between different surviving occupations disappear since the hidden occupation would have to change. Thus $E$ is a diagonal array with blocks $E_k$ on the clock, tensored with identities on the hidden sectors. The diagonal blocks of $[H,E]$ are precisely $[K_c,E_k]$. Consequently if the joint commutator vanishes, the probabilities at a matched pair are identical. In fact the off-diagonal hopping blocks additionally force $E_{k+1}=E_k$ because the port hopping between those sectors is nonzero. With two count chains, commutation likewise forces constancy along every pair of adjacent loss sectors.

Quantitatively, let $`\gamma=\|[H,E]\|`$. For a matched pair of ages the differences of clock-effect expectations are bounded by $\gamma |h(t)-t|$ by integrating their derivative. The binomial weights agree. To attain worst-case success $P>1/2$ one needs

$$
 \gamma\ge\frac{2P-1}{|h(t)-t|}=\Omega(1/\theta).
$$

The order is attainable for a fixed finite spectral design at any strictly smaller target than its limit (2). In the smoothed construction of section 3 write $E_k$ as a function of the clipped $\widehat t$. Its derivative where defined is bounded by $C/\theta$ from the clock rotation plus $C_\epsilon/T$ from the smooth discrimination rule, with a global Lipschitz bound of the same order. Diagonal commutator blocks are bounded by $2W/\theta$. For adjacent counts,

$$
 |\widehat t(k+1)-\widehat t(k)|\le\frac{C}{g_1\sqrt{N(k+1)}} ,
$$

by the bounded derivative of the inverse of $\sqrt{q_0}$ near zero and the increment of $\sqrt{k/N}$. Multiplication by the port norm $g_1\sqrt{(N-k)(k+1)}$ then bounds each adjacent commutator block by $O(1/\theta)$. The full off-diagonal part is a weighted shift plus its adjoint, so its norm is bounded by twice the largest block bound. Excitations or register states do not multiply that bound again.

This is a sensitivity of a measurement effect to time translations, in frequency units. It is not a bound in joules on switching work. The internal clock resolves a real ambiguity, but the comparison still uses a supplied operation at a common unknown instant. A self-triggered interaction recording a bit in a separate register can change the Hamiltonian and the accessible history. The commutator argument places no blanket ban on such apparatus. The preparation of the clock, the comparison operation and persistent storage must then be explained by that enlarged model.

## 8 · Reproduction and limits

Run **python -B relational.py** with NumPy and SciPy. The finite-time check uses $n=2$, $g_1=g_2=1$, $q_0=\sin^2 t$, $q_1=1-\cos^4(t/\sqrt2)$, $\theta=T^3/24$ and the two-level comparison at $\xi=2\pi/9$. With age fraction $x$ and count-derived $\widehat x$ clipped to the window, set $v=(t-\widehat t)/\theta$. The conditional probability of announcing zero at the true input age equals $(1+\sin(\xi(\widehat x^3/2-v)))/2$ by the equatorial clock projection. Its dependence on the true age enters through the input state. The decision rule uses only the count and clock. The numerical inverse uses the principal arcsine branch, so at $T=0.4$ the inverse range ends at $\min(4T,\pi/2)$ before restricting to the observation window. At $T=0.4$ the worst absolute discrepancy from the short-time formula across the sample is about 0.267. At $T=0.05$ it is about 0.00389. The asymptotic expression is unreliable outside the short-time regime.

The two-chain test at $T=0.08$ and $A_0=2$ uses the same finite loss laws under the two hypotheses and independent counts. It checks splits of one quarter, one half and three quarters at the earliest age. The equal split gives approximately 84.13% success, near the predicted limit. The separate three-link examples use the limiting clock matrices. The software tests finite instances and floating-point inequalities. The uniform limits and lower bounds are analytical. None of these computations tests biological observers or establishes that a unique law of nature follows from the need for an internal clock.
