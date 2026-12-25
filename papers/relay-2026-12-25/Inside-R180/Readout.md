# What the clock weighs and what it can excite

**Daniel John Murray · Bounded Observer · R180 · Inverse problem**

[Guide](README.md) · [Continuum law](Limit.md) · [Finite experiment](Trial.md) · [Algebraic replay](readout.py) · [Transcript](readout.txt)

Imagine a calibration that says a clock is carrying extra inertia. Can the clock leave a record in the degrees of freedom responsible? At finite cutoff a precise sum rule ties those questions together. In a limit the order of the questions can matter.

We give two results for the free, gapped oscillator model of [Limit](Limit.md).

* A difference between static and dynamical measurements counts the part of a variance carried to unbounded frequencies. Distributed extra inertia alone gives no difference.
* Ideal static and dynamical data determine **all active finite-frequency pairs, their multiplicities, the distributed extra inertia and the list of concentrated products left by escaping modes**. This allows countably many finite-frequency modes, repeated frequencies and overlapping harmonics. It requires a calibrated family of inertias. It cannot recover the original frequencies that went to infinity or identify particle species.

## 1. The two readings

Use $\hbar=1$, positive bare inertia $M$ and the limiting Hamiltonian in Limit (6). Put

$$
 S=\tfrac12\sum_i\gamma_i Z_i^2,\quad \gamma_i=b_i k_i,\qquad
 W=a+\tfrac12\sum_j\xi_j Y_j^2,
$$

with all displayed products positive and summable, $a\ge0$ and independent standard normal coordinates. The $Z_i$ are retained oscillator momentum variables in the free vacuum. The $Y_j$ implement the integral over modes escaping to infinite frequency. An ordinary fixed summable model has $W=0$. Define

$$
 U_M=(M+S+W)^{-1},\qquad A_M(S)=\mathbb E_Y U_M,\qquad F(M)=\mathbb E U_M.
$$

The first observable is $F$, the ground dispersion curvature at rest. Varying $M$ means changing the clock's bare kinetic term while keeping the mode data, the volume, $a$ and $\xi_j$ fixed. This is an additional physical control. Changing a cavity's volume generally does not implement it.

For the second observable use an equal coherent two-path register. Prepare the free vacuum $\Omega$ at rest. One path gives the clock a momentum $p$, waits $t>0$ and returns it to rest. The other remains at rest. Impulses are ideal and coherent. In the central momentum fiber the register coherence, normalized to one at launch, has magnitude

$$
 |C_M(p,t)|=|\langle\Omega,e^{-it(H_0+D_p^{\rm eff})}\Omega\rangle|.
$$

A visible relative phase drops out. In the fiber model $1-|C|^2$ is the probability that the hidden output is orthogonal to the vacuum. One need only measure register coherence, by its two quadratures or by the two-copy comparison in [Trial](Trial.md). Narrow normalized packets approach the fiber result for fixed $p,t$ since the momentum derivative of the maximized expression in absolute value is bounded by the band limit divided by $M$. Take packet width to zero before dividing by powers of $p$.

Define the weak response
$$
 R_M(t)=\lim_{p\to0}\frac{4(1-|C_M(p,t)|^2)}{p^4 t^2}.
$$

For a finite occupation vector $\nu$ let $E_\nu=\sum_i \nu_i k_i$. Using $\mathrm{sinc}(x)=\sin(x)/x$, continuous at zero, gives

$$
 \boxed{R_M(t)=\sum_{\nu\ne0}
 |\langle\nu|A_M|\Omega\rangle|^2\mathrm{sinc}^2(E_\nu t/2).}       \tag{1}
$$

Indeed $2D_p^{\rm eff}/p^2$ differs from $A_M$ in norm by at most $`b_* p^2/(4M^3)`$ with $`b_*=\sup_i b_i`$ of the retained modes, or zero for no retained modes. This follows from the uniform estimate of Limit §2 before averaging over $W$. In the interaction picture subtract the scalar $p^2/(4M)$ from $D_p^{\rm eff}$, leaving norm at most $p^2/(4M)$. Project the first-order term away from the vacuum. Its normalized time integral gives (1) after squaring. Iterating the integral equation twice, leaving a unitary in the remainder, gives the explicit amplitude error

```math
 \left|\frac{2\sqrt{1-|C_M(p,t)|^2}}{p^2 t}-\sqrt{R_M(t)}\right|
 \le \frac{b_* p^2}{4M^3}+\frac{p^2 t}{16M^2}.                     \tag{2}
```

## 2. A missing part of the response

The weights of (1) sum to $`\mathrm{Var}_Z A_M`$ by completeness. Dominated convergence gives this sum as $R_M(0+)$, meaning the **normalized** short-duration limit. Differentiating under the expectation gives $-F'(M)=\mathbb E U_M^2$. Hence

```math
 \boxed{\mathcal D(M)=-F'(M)-F(M)^2-R_M(0+)
             =\mathbb E_Z\mathrm{Var}_Y(U_M\mid Z)\ge0.}           \tag{3}
```

The equality is the law of total variance. The physics enters through the particular readings of its terms. A deterministic $W=a$ yields zero. Any positive $\xi_j$ yields strict positivity because $W$ is then nonconstant and $w\mapsto1/(M+S+w)$ strictly decreases for every finite $S$.

For an ordinary summable model, the inverse inertia can be smaller than the bare inverse inertia yet satisfy (3) with zero difference. For an escaping single mode of fixed product $\xi>0$, with no retained coupling, $R_M(t)$ vanishes in the limiting experiment but the static variance is positive. The extra contribution can affect the kinetic law without allowing transitions at finite time and momentum. This does not establish an actual infinite-frequency field. It identifies a possible loss of information in a sequence of models.

### Order of limits

At each finite cutoff $n$ all modes are retained and $\mathcal D_n=0$. In the bounded-total classification of Limit the total vacuum variables converge in distribution to $S+W$, and their bounded inverse moments converge. For each fixed $t>0$, $R_{n,M}(t)\to R_M(t)$ along the classified subsequence. Apply (2) with a common bound on $`b_*`$, first pass to the finite-time limit at fixed $p$ by Limit §4 and then let $p\to0$. Therefore

$$
 \lim_{n\to\infty}\lim_{t\downarrow0}R_{n,M}(t)-
 \lim_{t\downarrow0}\lim_{n\to\infty}R_{n,M}(t)=\mathcal D(M).
$$

Making the observations shorter at every fixed resolution and improving the resolution of the model at every fixed duration need not commute. With product $\xi$ fixed and wave number $k\to\infty$, (1) has support at $2k$ and higher multiples. It is bounded by the static variance times $\min(1,1/(kt)^2)$. This makes the scale $t\sim1/k$ explicit.

### Finite precision

With $`0<h<M`$ the centered mass difference $J_h=[F(M-h)-F(M+h)]/(2h)$ satisfies

$$
 (1-h^2/M^2)J_h\le -F'(M)\le J_h
$$

by comparing $(X^2-h^2)^{-1}$ with $X^{-2}$ at $X=M+S+W$. For the dynamic term, let $L$ bound the sum of weights above excitation energy $K$. Since $1-\mathrm{sinc}^2 x\le x^2/3$, one has

$$
 0\le R_M(0+)-R_M(t)\le (Kt)^2/(12 M^2)+L .
$$

Subtracting a finite-duration reading without a justified tail bound can manufacture an apparent positive difference. With a strictly positive absolute precision floor on $R$ and a fixed minimum duration, this comparison alone cannot exclude a sufficiently fast **finite** oscillator when the response is consistent with zero. With exact data two incommensurate durations suffice against a single finite oscillator, since its first positive line cannot have coincident sinc zeros. Equation (2) also needs to be charged. With a known bound on signal error these inequalities can be combined by interval arithmetic. A negative value outside the total errors rejects the joint assumptions.

## 3. A reconstruction theorem for the limiting law

Assume the fixed positive frequencies are locally finite, the total product weight is bounded as in Limit §4, and the same clock can be loaded at calibrated bare inertias. Take ideal $F(M)$ and $R_M(t)$ for every $M,t>0$. There is no count bound or assumed lower spacing between unrelated harmonics. We now show exactly which parameters are determined by those data.

**Step 1. Recover a common transform.** The static measurement is

```math
 F(M)=\int_0^\infty e^{-Mx}\Phi(x)\,dx,\qquad
 \Phi(x)=e^{-ax}\prod_{\theta}(1+\theta x)^{-1/2},
```

where $\theta$ runs over the combined multiset of $\gamma_i$ and $\xi_j$. This follows by the elementary Laplace integral for a reciprocal and the Gaussian integral. The bounded continuous function $\Phi$ is determined uniquely. For instance equality at positive integer $M$ says that the two functions evaluated at $-\log y$ integrate equally against every polynomial on $`0<y<1`$. Uniform polynomial approximation then gives equality almost everywhere, hence everywhere by continuity.

Near zero, the coefficients of $-2(\log\Phi)'$ give $2a+\sum\theta$ and the power sums $\sum\theta^m$ for $m\ge2$, with alternating signs. Absolute convergence is justified by summability and boundedness of the products. The finite positive measure $\sum_\theta\theta^2\delta_\theta$ has bounded support. Its full moment sequence determines it by polynomial approximation on a compact interval containing both proposed supports. Divide each positive atom mass by its squared location to obtain the multiplicity. This determines the combined positive list, then $a$ from the constant coefficient. At this step a finite mode and a contribution from infinite frequency with the same product remain indistinguishable.

**Step 2. Recover the individual lines of (1).** Twice differentiating $t^2R_M(t)/2$ gives the cosine sum with the same nonnegative weights. Each differentiated series through order two converges uniformly on bounded intervals, since the weights sum to at most $1/M^2$ and $E_\nu\ge k_{\min}$. Multiply the cosine sum by $2\cos(E t)$ and take the long-time average. Dominated convergence gives exactly the combined weight of all levels at each $E>0$. This step uses long-time information, not a finite spectral resolution claim.

**Step 3. Understand a coincident line.** Only even occupations occur. Write $\nu_i=2n_i$ and $c_n=\sqrt{\binom{2n}n}/2^n$. With Hermite phases chosen in momentum space,

```math
 \langle 2\mathbf n|A_M|\Omega\rangle
 =\int_0^\infty e^{-Mx}\Phi(x)
    \prod_{i:n_i>0} c_{n_i}
       \left(\frac{-\gamma_i x}{1+\gamma_i x}\right)^{n_i}\,dx.       \tag{4}
```

For one standard normal $Z$, multiply the generating function $\exp(uZ-u^2/2)$ by $\exp(-x\gamma Z^2/2)$ and integrate. The result is $(1+x\gamma)^{-1/2}\exp[-u^2x\gamma/(2(1+x\gamma))]$. Reading its normalized even coefficients gives (4), using independence and the reciprocal integral. Every line allowed by a positive product has nonzero weight. At each fixed energy only finitely many occupation vectors contribute.

At a new fundamental line $E=2k$, remove the weights of all combinations of already recovered modes with lower frequencies. They are computed by (4) using the **same** $\Phi$, which was obtained before any assignment was made. A nonzero remainder can involve only one newly excited pair, since every other pair costs positive energy. That remainder as a function of bare inertia is

```math
 \tfrac12\sum_{\gamma:\ k_i=k} f_\gamma(M)^2,\qquad
 f_\gamma(M)=\int_0^\infty e^{-Mx}\Phi(x)\frac{\gamma x}{1+\gamma x}\,dx.       \tag{5}
```

**Step 4. Recover products even at one common frequency.** The functions $f_\gamma^2$ are linearly independent on $M>0$ for any finite set of distinct positive $\gamma$. To see this, expand the integrand of $f_\gamma$ at $x=0$ before its Laplace transform. The coefficient of $x^r$ for $r\ge1$ is a polynomial of degrees 1 through $r$ in $\gamma$ with leading coefficient $(-1)^{r-1}$ because $\Phi(0)=1$. Integrating to any fixed order multiplies this by $r!/M^{r+1}$. A Taylor remainder on a short initial interval and an exponentially small tail justify each finite asymptotic order.

The coefficient of $M^{-m-2}$ in the square, for $m\ge2$, has degrees from 2 through $m$, with nonzero leading coefficient

$$
 (-1)^{m-2}\sum_{r=1}^{m-1} r!(m-r)! .
$$

A vanishing finite linear combination therefore annihilates all powers $\gamma^m$, $m\ge2$, successively. Divide out the squared locations in the Vandermonde argument to get zero for every signed count. Thus (5) determines the product multiset at $k$, and $b_i=\gamma_i/k_i$. This reasoning needs exact asymptotic coefficients of functions known over an unbounded range of loads. Positive integer loads already suffice for the uniqueness argument in Steps 1 and 4 in fixed units.

**Step 5. Complete the classification.** Start at the least nonzero line and proceed upward. Repeated frequencies and integer harmonics cause no difficulty because contributions of lower modes are subtracted before solving (5). Equivalently, two different locally finite active assignments have a first frequency at which they differ. At twice that frequency (4) and (5) contradict equality of the data. After removing the identified finite products from the combined list, the remaining positive products are exactly the $\xi_j$ with their multiplicities. The value $a$ is already known. Conversely these parameters give (6) of [Limit](Limit.md) and hence both readings.

This is identification **within the stated model class**. The data do not say which spatial modes belong to one field, whether discarded modes were present at zero coupling, what the prelimit masses or frequencies of the escaping terms were, or which microscopic theory generated this limit. Stronger measurements than the ones assumed here may distinguish different microscopic regularizations at finite cutoff. None of these claims follows from a handful of noisy trials.

## 4. Checks and context

[The exact replay](readout.py) builds rational asymptotic coefficients with repeated products, verifies the triangular leading coefficients, and subtracts overlapping harmonics before recovering several assignments. [The finite trial](Trial.md) checks the two orders of the short-time limit for a single escaping mode. The infinite-list proof is analytic.

For related approaches to inferring properties of oscillator environments through a local probe, see [Nokkala and collaborators](https://arxiv.org/abs/1503.04635) and [network reconstruction by local coupling](https://arxiv.org/abs/1708.09625). The theorem above uses a particular inverse-inertia law, its ground state and the ability to change the bare inertia without changing the spectrum. It makes no claim of historical priority.
