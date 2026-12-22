[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Initial/Channels.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a detector report even the mean of an averaged geometry?

[Chapter guide](README.md) · [Original echo](../Initial-Data/Echo.md) · [Earlier mixture test](../Local-Gravity/Mixtures.md) · [Exact calculation](../../collection/Quantum-Initial/channels.py) · [Results](../../collection/Quantum-Initial/channels.txt)

In the earlier echo, two sets of waves started with the same total stress and curvature. Their light pulses returned at different times. Now prepare a random branch, with no extra input telling the detector the probability used. There are two distinct calculations.

1. Evolve each branch and average the return times.
2. Put the average stress in a single evolving geometry, keeping the waves coupled to that common geometry throughout. Calculate one return time.

We can separate these answers even if the detector is noisy and we ask only for its **expected reading**. At mirror distance $0.020$, in normalized model units, the balanced first answer exceeds the second by about $2.8243\times10^{-12}$ in proper time. The analogous gap for returned frequency fraction is about $4.5453\times10^{-10}$. These small effects have rigorous numerical bounds below. They are not measurements.

The point of this comparison is the status of the averaged geometry. Using a nonlinear differential equation to estimate a population mean is legitimate. Interpreting its answer as the exact expectation of a fixed detector on the supplied quantum input is a stronger claim. The earlier [mixture test](../Local-Gravity/Mixtures.md) ruled out one sharp binary readout of a mean. Here the mean itself fails the one-input test. We can also quantify the best bias with more copies, test a detector of fixed finite memory given arbitrarily many copies, and give an exact estimator when the memory restriction is relaxed.

## 1. A common metric with full feedback

Retain the geometry and dynamics in [Echo §§1–2](../Initial-Data/Echo.md), with coupling $\kappa=3/2$, $\Lambda=0$, and branch $k=+1$ with probability $p$ or $k=-1$ with probability $1-p$. Write $q=2p-1$. The chosen source prescription is

```math
                  T_{\rm source}=p\,T_+[g]+(1-p)\,T_-[g].
```

Both sets of fields solve their wave equations in the same metric $g$. The weights stay fixed. Each contribution is separately conserved. This is a specified classical mean-source rule for two alternatives. For example an ideal sector model would use orthogonal tags and a block-diagonal stress, with the displayed branch stresses as its expectations on a common trial geometry. Such tags remove cross terms for every relative phase. We do not derive this prescription from a renormalized quantum field theory. Actually preparing both sets of waves with amplitudes $\sqrt p,\sqrt{1-p}$ in different species is an alternative classical implementation of the weighted stress. That is different input data from a lottery between branches.

Use the common conformal path coordinate $ds=dt/A$, with $s=2d$ upon return from a comoving mirror at $d$. Put
$$
 a=AH,\qquad b=AK,\qquad c=A/B,\qquad
 u_k=A U_k,\qquad v_k=k A V_k .
$$
Here $A,B$ are longitudinal and transverse scale factors and $H,K$ their proper expansion rates. As in the earlier example $U_k=kr_k/A$, $V_k=-\dot r_k$, where $r_k$ is the wave amplitude. Primes below mean $d/ds$. The branch equations are $u_k'=-v_k,\ v_k'=u_k-2bv_k$. Average $x=\mathbb E u_k^2,\ y=\mathbb E u_k v_k,\ z=\mathbb E v_k^2$ with the stated weights. Then

```math
\begin{aligned}
 A'&=aA,& a'&=\tfrac32 x-2ab,& b'&=\tfrac32 c^2-2b^2,& c'&=(a-b)c,\\
 x'&=-2y,& y'&=x-z-2by,& z'&=2y-4bz,\\
 T'&=A,& f'&=-af .
\end{aligned} \tag{1}
```

Every initial variable equals one except the proper return time $T(0)=0$ and $y(0)=q$. The returned frequency fraction is $f=1/A$. The initial constraint $2ab+b^2=3(x+z+2c^2)/4$ holds and its residual has derivative $-4b$ times itself, directly by (1). The only hidden input is the signed correlation $y(0)$. The evolution accounts for the geometry acting back on the two sets of waves.

## 2. A test that survives arbitrary unbiased readout noise

Fix the initial detector, all ancillas and interactions, and a readout with a finite mean. Any loss events must carry a prescribed output in this first test. Suppose the source is given once as $\rho_p=p\rho_++(1-p)\rho_-$. There is no outside setting, hidden register, alternate clock initialization or precomputed metric depending on $p$. Fixed linear quantum dynamics and the Born rule imply
$$
                    M(0)=\tfrac12[M(1)+M(-1)] ,
$$
where the argument of $M$ is $q$. The same identity follows just from the ordinary law of total expectation for a classical lottery with fixed conditional detector statistics.

An off-diagonal process cannot evade this identity for a prediction independent of relative phase. For the orthogonal preparations $`\sqrt p\,|+\rangle+e^{i\theta}\sqrt{1-p}\,|-\rangle`$, average the predictions at phases $\theta,\theta+\pi$. All off-diagonal contributions to any one-copy expectation cancel. The mean-source prescription with diagonal stress gives the same answer for both phases. A fixed protocol matching every phase must still obey the displayed identity after averaging. A model with a phase-dependent stress, or a protocol promised just one particular pure state family, needs a different test.

At $s=1/25$, exact intervals for $[g(1)+g(-1)]/2-g(0)$ for either target $g=T,f$ are

| Target | Lower | Upper |
|---|---:|---:|
| Return time | $2824318\times10^{-18}$ | $2824319\times10^{-18}$ |
| Frequency fraction | $454529130\times10^{-18}$ | $454529131\times10^{-18}$ |

If the absolute systematic error of the mean is at most $\delta$ on the three preparations, the gap is at most $2\delta$. Hence adding zero-mean noise cannot by itself repair the discrepancy. An arbitrarily weak systematic nonlinearity in calibration might easily conceal it. The numerical values assume exact input settings. In particular this is not an experimental claim that such a precision is available.

For the broader mixture issue see [Fedida and Kent](https://arxiv.org/abs/2412.12288). [Tilloy and Diósi](https://arxiv.org/abs/1509.08705) illustrate how a stochastic matter record can change the source prescription.

## 3. A sharp bias hierarchy for a fixed number of copies

Now allow $n$ independent copies of $\rho_p$ in any joint detector. A fixed protocol may include adaptive decisions and arbitrary quantum memory. Pad a shorter run by ignoring the outstanding copies. Every expectation is a polynomial in $q$ of degree at most $n$, by expanding the tensor product. For $n$ copies of the *same pure state* described in §2 one may average over the common phase. Only terms with equal branch counts on the bra and ket survive. The result is again a polynomial of degree at most $n$. Worst error over all phases dominates phase-averaged error. This argument requires no loss selection. If outcomes are discarded in a state-dependent way, conditional statistics can be rational instead.

With accessible orthogonal branch labels the bias limit is sharp. Every degree-$`n`$ polynomial can be expanded in $\binom nj p^j(1-p)^{n-j}$. Count the plus branches and report the coefficient at that count. This is the elementary binary form of [Brun's polynomial measurement construction](https://arxiv.org/abs/quant-ph/0401067). Without accessible labels this still gives a lower bound on bias. Copies refer to additional independently prepared inputs. They are not produced by copying an unknown quantum state.

**Why every finite order appears.** The leading powers of $q$ in (1) can be recovered without neglecting gravitational feedback. For coefficient extraction set $s=\epsilon u,\ q=\lambda/\epsilon^3$ and define
$$
 \alpha=\epsilon a,\quad\beta=\epsilon b,\quad
 X=\epsilon^2 x,\quad Z=\epsilon^2 z,\quad Y=\epsilon^3 y,\quad L=T/\epsilon .
$$
This is formal bookkeeping on the power series. No preparation outside $-1\le q\le1$ is used. With a dot for $d/du$ we obtain

```math
\begin{aligned}
 \dot\alpha&=\tfrac32 X-2\alpha\beta,&
 \dot\beta&=\tfrac32\epsilon^2 c^2-2\beta^2,&
 \dot c&=(\alpha-\beta)c,\\
 \dot X&=-2Y,& \dot Z&=2Y-4\beta Z,&
 \dot Y&=\epsilon^2(X-Z)-2\beta Y,\\
 \dot A&=\alpha A,&\dot f&=-\alpha f,&\dot L&=A .
\end{aligned}
```

All initial entries and right sides have nonnegative powers of $\epsilon$. Therefore the degree in $q$ of the $s^j$ coefficient of $f$ is at most $\lfloor j/3\rfloor$, and for $T$ at most $\lfloor(j-1)/3\rfloor$ when $j\ge1$. At $\epsilon=0$, $\beta=0$, $Y=\lambda$, $X=-2\lambda u$ and $\alpha=-3\lambda u^2/2$. Consequently $A=e^{-\lambda u^3/2}$ and $f=e^{\lambda u^3/2}$. For each fixed $m\ge1$,
$$
 [q^m]T=\frac{(-1)^m s^{3m+1}}{2^m m!(3m+1)}+O(s^{3m+2}),
 \qquad [q^m]f=\frac{s^{3m}}{2^m m!}+O(s^{3m+1}). \tag{2}
$$
Uniform convergence for small paths is proved in §6. In particular the single-copy discrepancy starts at $s^7/56$ in time and $s^6/8$ in frequency. Both endpoint predictions agree with the earlier classical solution.

**Optimal worst bias.** Write $B_n(g)$ for the least uniform absolute difference on $[-1,1]$ between $g$ and a degree-$`n`$ polynomial at a fixed path $s$. Put $m=n+1$. Then
$$
 \boxed{
 B_n(T)=\frac{s^{3m+1}}{2^{2m-1}m!(3m+1)}(1+O(s)),\qquad
 B_n(f)=\frac{s^{3m}}{2^{2m-1}m!}(1+O(s)).} \tag{3}
$$
To verify this, remove all lower-degree terms at the displayed orders. The residual is the leading coefficient times $q^m$ plus a uniformly smaller remainder. The Chebyshev polynomial $C_m(q)=\cos(m\arccos q)$ has leading coefficient $2^{m-1}$ and alternates between $+1$ and $-1$ at $m+1$ ordered points. Subtracting $q^m-2^{1-m}C_m$ attains error $2^{1-m}$ for the monomial. A better polynomial would force its difference from this one to have at least $m$ roots. Uniform remainders change the best error by at most their uniform norm. This proves (3) for fixed $n$ as $s\downarrow0$.

At $s=1/25$ the [rational checks](../../collection/Quantum-Initial/channels.txt) give the following enclosures. These are **errors in means**. Small bias alone offers no guarantee of high accuracy per trial.

| Copies | Time | Frequency fraction |
|---:|---:|---:|
| 1 | $`[1.41215,1.41217]\,10^{-12}`$ | $`[2.27263,2.27266]\,10^{-10}`$ |
| 2 | $`[5.07416,5.07420]\,10^{-18}`$ | $`[1.16507,1.16509]\,10^{-15}`$ |
| 3 | $`[1.49987,1.49989]\,10^{-23}`$ | $`[4.47991,4.47995]\,10^{-21}`$ |

## 4. Can a stationary finite memory use fresh copies until it succeeds?

Suppose at each step a fixed receiver uses one independent mixed input $\rho_p$ and an internal memory of total dimension $D$, including any retained classical control states. It can halt with a bounded report or continue. The same step is used again. There is no external counter or path through the apparatus recording the number of previous attempts. The test allows arbitrarily many rounds and requires eventual halting with probability one. A record that includes a separate running clock would need its state counted. The target here is a numerical report encoded in a terminal outcome, not the number of steps spent generating it.

Write $M(q)$ for the trace-nonincreasing continuation map on the memory and $l(q)$ for the linear functional giving the unnormalized expected terminal report in one step. Both are affine in $q$. For initial memory $\sigma$ independent of the source, the expected report is
$$
       \lim_{r\uparrow1} l(q)[I-r M(q)]^{-1}\sigma .
$$
The series converges by bounded reports and the sum of terminal probabilities. In real coordinates on Hermitian matrices the inverse for $`0<r<1`$ has size $D^2$. By the adjugate formula this expression before the limit is a ratio of two degree-at-most-$`D^2`$ polynomials. The limiting function satisfies a nontrivial relation $Q(q)g(q)=P(q)$ of the same degree bounds. Indeed normalize the joint coefficient vector and pass to a convergent subsequence. A zero limiting denominator polynomial would force the numerator to vanish identically too. This argument also permits unreachable nonhalting subspaces. A finite hard cap with postselection and nonzero success probability gives the same kind of relation with degree bounded by the cap. For classical finite-state protocols compare [Mossel and Peres](https://arxiv.org/abs/math/0304143).

**For all but at most countably many sufficiently short positive paths, neither target is rational in $q$ of any degree.** To see this, fix a degree bound $h$ and consider the $2h+2$ functions $q^j,q^j g(s,q)$ for $0\le j\le h$. At any $s>0$ rescale the coefficient arrays by replacing $q$ formally with $\lambda/s^3$, absorbing the factors of $s^{-3j}$ by column scaling, and dividing $T$ by $s$ in the time case. These operations preserve linear dependence of the columns. By (2) the rescaled Taylor coefficients are analytic in $s$ down to zero. At zero the respective targets in the two tests are

```math
 \int_0^1 e^{-\lambda u^3/2}\,du ,\qquad e^{\lambda/2}.
```

Both are entire with infinitely many nonzero coefficients, hence cannot be rational. The columns at zero are linearly independent, witnessed by some finite minor. Its determinant is analytic and can vanish only at isolated points of $`0<s<1/6`$. Taking the union over $h$ proves the assertion. The same argument excludes any polynomial relation of bounded bidegree by using columns $\lambda^i g^j$ instead. An entire function algebraic over the complex polynomials has at most polynomial growth, by the root bound applied outside the zeros of the leading polynomial coefficient, so is a polynomial. Only the rational case is needed here.

For the **specific** distance $d=0.020$, §6 gives a finite ten-setting test excluding exact stationary readout with $D\le2$. We make no inference about all dimensions at this specific distance from the generic theorem.

## 5. How much can be done with finite expected work?

There is an exact counterweight to the impossibility results. Suppose the detector can use fresh orthogonal branch labels, independent randomness and an unbounded counter and workspace. At $s=1/25$ it can return a bounded number in $[0,1]$ with exactly the required mean, using **fewer than 1.015 input copies on average** for either observable. Individual reports can be very noisy.

Write $g(s,q)=\sum_{j,m}a_{jm}s^j q^m$. The bound $\sum_m|a_{jm}|\le6^j$ is proved below. Set $r=6s=6/25$. Use the constant baseline from the terms $j=0,1,2$. This is $s+s^2/2$ for $T$ and $1-s+3s^2/4$ for $f$.

1. Draw $J\ge3$ with probability $(1-r)r^{J-3}$.
2. At order $J$ select exponent $m$ with probability $|a_{Jm}|/6^J$. On the leftover probability output the baseline.
3. Take the product of $m$ independent branch signs, equal to one for $m=0$. Multiply it by $\mathrm{sgn}(a_{Jm})r^3/(1-r)$ and add it to the baseline.

The product has mean $q^m$. The expected contribution of each term is exactly $a_{Jm}s^Jq^m$. The amplitude $216/11875$ leaves both baselines inside $[0,1]$ even after either signed correction. The result can itself be used as a probability of reporting one bit. Since $m\le\lfloor J/3\rfloor$, the expected number of copies is at most
$$
              \sum_{l\ge1}\Pr[J\ge3l]=1/(1-r^3)=15625/15409 .
$$
All required probabilities are rational and can be sampled with fair bits. The order is almost surely finite, with no deterministic upper bound. The coefficient recursion uses polynomially many integer operations in $J$ on integers of polynomial bit length, so its expected computational work is finite as well. This is a simulation of one expectation, with access to the labels. It reconstructs neither the full record distribution nor a physical coupling of a mirror to the metric.

## 6. Reproducing the bounds

The [calculation](../../collection/Quantum-Initial/channels.py) uses ordinary integer and rational arithmetic. The coefficients in (1) are polynomials in $q$. Take their coefficient sum norm, which is submultiplicative. The single majorant $Y'=6Y^2,\ Y(0)=1$ dominates every row by induction. The initial norms are at most one, each row's sum of absolute multipliers is at most six, and the coefficients of $Y^2$ dominate those of $Y$. Thus the norm in order $j$ is at most $6^j$. Absolute convergence gives a solution of (1) for $6|s|<1$ with real $|q|\le1$, and analytic coefficient functions for the arguments above. The positive scale factors on the short path follow from their exponential evolution.

In the script each order $j$ is stored multiplied by $2^j j!$, so the recursion needs only integers. At order $N=108$ the tail norm is bounded by $e=(6s)^{N+1}/(1-6s)$. The script compares the endpoints to the original time and frequency checks, and bounds the gap using $2e$ for truncation. For each $n$ it expands the truncated target as $\sum_i b_i C_i$ using the binomial formula for powers of cosine. The exact best bias lies within $\sum_{i>n+1}|b_i|+e$ of $|b_{n+1}|$ by alternation.

Two exact tests exclude a rational representation of degree at most four for each target at this path.

* If $g=\sum d_j q^j$ is such a ratio analytic near zero, its shifted Hankel matrix $`(d_{i+j+1})_{0\le i,j\le4}`$ is singular by the coefficient recurrence from $Qg=P$. The computed matrix $H$ has $`5e\|H^{-1}\|_\infty<1`$. Hence the true one is invertible by the geometric series for the inverse perturbation.
* For $h=D^2$ sample $2h+2$ equally spaced values of $q$ from $-1$ through 1. Form rows $(1,\ldots,q^h,g,\ldots,gq^h)$ using the truncated $g$. For a rational detector the corresponding matrix is singular. If $S$ is the computed matrix, some sampled response must therefore differ from the actual target by at least $`1/[(h+1)\|S^{-1}\|_\infty]-e`$. The [log](../../collection/Quantum-Initial/channels.txt) records strictly positive lower certificates for $D=1,2$. For $D=2$ they are of order $10^{-55}$ in time and $10^{-52}$ in frequency. Their role is mathematical, with no claim of practical detectability.

Here $`\|\cdot\|_\infty`$ is maximum absolute row sum. A different source law, state-dependent classical preparation data, a continuously evolving external clock, a detector whose dynamics themselves depend nonlinearly on the input state or direct access to the microscopic preparation changes the problem. The result gives a restriction on exact readout, without selecting a unique theory of gravity.
