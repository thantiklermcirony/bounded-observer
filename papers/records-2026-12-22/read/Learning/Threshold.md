[All studies](../../ORDER.md) · [Original source](../../collection/Learning/Threshold.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When a third observation changes what can be known

**Daniel John Murray · The Bounded Observer · Research draft**  
[Overview](README.md) · [Apparatus](Instrument.md) · [Reproduce](Checks.md)

## Statement

Take four equally spaced events inside a system. At each event there are fresh probes of a common circular signal. The initial phase is unknown and uniform. A smoothly varying material parameter changes both the initial rate and its first change. We exhibit a scaling in which **any three phases converge in distribution to independent uniform angles, while the fourth phase is predictable from the first three**. Every three-coordinate marginal is uninformative about a missing dependence in the full four-coordinate law.

For a fixed finite number of independent equatorial qubits, this gives a limit of 50% correct for predicting a fresh binary measurement at time four from any two earlier sample times. A specified reader using 63 probes on each of two axes at three times approaches 78.4115%. The precise limiting score is given by a finite sum below. With increasing shot count and angular resolution *after* this limit, the rule approaches $1/2+1/\pi$. The number of sampling times, phase precision and available side information are separate resources.

## 1. The physical origin of the coefficients

Use the [previous homogeneous equations](../Clock-Test/Field.md). Write $x$ for log longitudinal stretch, $y$ for log transverse area, $H=\dot x$, $2h=\dot y>0$, $w=\dot\chi=W e^{-x-y}$. Dots are proper time derivatives. Total density and longitudinal pressure are $\rho,p$. Let primes here denote $y$ derivatives. Then

$$
 h^2+2Hh=\rho/(2K),\qquad
 2\dot h+3h^2=-p/(2K),\qquad
 \chi'=\frac{w}{2h}.
$$

Eliminate $H$ and $\dot h$ to get
$$
 D=(\log\chi')'=-\frac{H}{2h}-1-\frac{\dot h}{2h^2}
   =\frac{p-\rho}{8Kh^2},\qquad
 \chi'''=\chi'(D^2+D').
$$

The [clock and the support](Instrument.md) contribute to these equations. The kinetic clock has equal density and pressure. The uniform longitudinal magnetic field of density $u$ contributes $-2u$ to $p-\rho$. The pressureless loading contributes minus its density.

Consider an initially isotropic expansion rate $H=h=\sqrt{R/(6K)}$, allowing anisotropic stress. Let $R=R_0+s$ be the initial density, with $s$ the initial pressureless loading and $p_0$ independent of $s$. At release,
$$
 v(s)=\chi'(0)=\frac W2\sqrt{\frac{6K}{R}},\qquad
 a(s)=\chi''(0)=\frac{3v}4(p_0/R-1).
$$
Therefore
$$
 \partial_s v=-\frac v{2R},\qquad
 \partial_s a=\frac{3v(R-3p_0)}{8R^2}.
$$

For example, at cutoff 8 the [initial state](../../collection/Learning/birth.txt) gives $R_0\simeq1.724304,\ p_0\simeq1.677878$. On $0.001\le s\le1.001$, both derivatives are separated from zero. This is a numerical check of the inequalities for the chosen spin field. The theorem uses the inequalities as hypotheses. In particular it needs no extrapolation to infinite angular cutoff. For the finite model, positive $h$, invertible matrix products and smooth evolution give a common short existence interval on the compact parameter range.

## 2. Proof of the threshold

Take a compact interval of $s$ with a continuously differentiable probability density, independent of $\phi$ uniform on the circle. Assume $\chi(y;s)$ is smooth on a common neighborhood of release, $\chi(0;s)=0$ and both derivative conditions above hold. Fix a choice of transport. For increasing even integers $k$, put

$$
 d=k^{-\alpha},\quad 1/3<\alpha<1/2,\qquad
 \theta_j=\phi+2k\chi(jd;s)\pmod{2\pi},\quad j=1,2,3,4 .
$$

The same proof works whenever $d\to0$, $kd^2\to\infty$ and $kd^3\to0$. The density and geometry are kept fixed at each $s$ by scaling the clock inertia with $k$. This is an increasing resource limit.

For any integer vector $n$ put $M_r=\sum_j n_j j^r$. Consider the Fourier average of $\exp(i\sum n_j\theta_j)$. If $M_0\ne0$, averaging $\phi$ kills it. Otherwise its phase before reduction is

```math
 2kd\,M_1v(s)+kd^2\,M_2a(s)+O(kd^3).
```

The Taylor estimate holds uniformly with two parameter derivatives. If $M_1\ne0$, divide by $kd$ to obtain a phase with first derivative bounded away from zero and bounded second derivative. If $M_1=0$ and $M_2\ne0$, divide by $kd^2$ instead. In either case the integral tends to zero. Indeed, for the normalized phase $g$, density $f$ and diverging scale $\lambda$, integrate $e^{i\lambda g}=(e^{i\lambda g})'/(i\lambda g')$ by parts. The endpoint term and the integral with derivative of $f/g'$ are $O(1/\lambda)$.

With at most three nonzero entries, the three equations $M_0=M_1=M_2=0$ force $n=0$ by the Vandermonde determinant. For all four indices they leave exactly multiples of $(-1,3,-3,1)$. [Lean checks both statements](../../collection/Learning/Order.lean). For those multiples the phase tends uniformly to zero. Thus the limiting Fourier coefficients agree with the law

$$
 A,B,C\ \text{independent uniform},\qquad D_4=A-3B+3C\pmod{2\pi}.
$$

This determines weak convergence by uniform approximation with trigonometric polynomials, the [Fourier criterion](https://www2.math.upenn.edu/~gressman/analysis/09-equidistribution.html) applied in each coordinate. Equivalently every three-angle marginal tends to the uniform product while

```math
 \mathbb E\,e^{i(\theta_4-3\theta_3+3\theta_2-\theta_1)}\longrightarrow1.
```

No statement of total variation convergence for exact angles follows. At finite $k$ all four angles depend on just two continuous unknowns. Infinitely precise measurements can retain information that this limit discards.

### Why it bounds an observer

Each incoming probe is $(|0\rangle+e^{i\theta}|1\rangle)/\sqrt2$ in its logical basis, with independent copies conditional on the hidden preparation. The final sign is a fresh $X$ outcome with conditional mean $\cos\theta_4$. For at most two earlier times and a fixed finite copy budget, every entry of the difference between the two subnormalized input states for the future signs is an average of a trigonometric polynomial times $\cos\theta_4$. All those entries tend to zero by the preceding argument. In fixed dimension so does the trace norm. Even a joint measurement chosen separately at each $k$ loses its advantage. Fixed classical processing is included. One may supply all the copies at both chosen times to upper-bound a split budget.

This excludes a separate loading sensor, continuous monitoring, probe interaction with matter before the readings, adjustable sampling times, and additional time standards. Only the assigned product states enter the observation channel. The conclusion would be unjustified for arbitrary observers with other ways to learn $s$.

### Why a third time suffices

Let $A,B,C$ now denote the three recorded angular estimates. Store $P=2B-A$ before reading $C$. After reading $C$, store $E=C-P$. The next prediction is
$$
 F=C+(C-B)+E=3C-3B+A \pmod{2\pi}.
$$
The exact error in the absence of noise is the third difference

```math
 \theta_4-3\theta_3+3\theta_2-\theta_1
 =2k\int_{[0,d]^3}\chi'''(d+u+v+t;s)\,du\,dv\,dt .
```

It vanishes in this limit. The second difference that the observer measured is a double integral of $\chi'D$ times $2k$. This connects the forecast correction to stress. It does not identify a unique stress from one wrapped angle. The [algebra and noise bound](../../collection/Learning/Order.lean) hold for any consistent lifts before reduction. The initial prediction is a circular extrapolation with [a chord error bound](../../collection/Learning/Forecast.lean).

The exact-phase success ceiling is $\mathbb E[(1+|\cos\theta_4|)/2]=1/2+1/\pi$. For an ideal phase prediction, uncertainty remains in the test bit. The [finite rule](Instrument.md) estimates angles on a 256-bin circle and takes a predetermined sign from the forecast bin.

## 3. What this cannot select

Draw three independent uniform angles $U,V,T$. Program a classical hand with angle $U+(j-1)V+\binom{j-1}2 T$. The first three angles are uniform and independent since the integer triangular transformation has determinant one. The third difference vanishes exactly. Give each reading the same conditional binary noise. All the limiting four-time data in this experiment agree, without any gravity in the generator. This is a constructive reason the information result cannot identify a substrate.

The same proof also explains the general pattern. If a smooth phase has nonvanishing parameter derivatives of the first through order $r-1$ Taylor coefficients on the interval, take $kd^{r-1}\to\infty$ and $kd^r\to0$. The initial angle is again independent uniform. On $r+1$ successive times the moments through order $r-1$ now leave only multiples of the $`r`$th difference by polynomial interpolation. Any $r$ phases tend to independent uniform angles. All $r$ earlier times permit finite-difference prediction with sufficiently many samples. This generalization requires the extra derivative conditions. The explicit physical calculation here checks the case $r=3$.

[Finite probabilities and method](Checks.md) · [Physical implementation and failure tests](Instrument.md)
