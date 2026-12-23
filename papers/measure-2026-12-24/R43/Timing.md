# Reading without a timestamp

**R43 supplement · 23 December 2026** · [Main paper](Constant-probe.pdf) · [Exact and numerical checks](timing.py) · [Results](timing.txt) · [Five Lean steps](Timing.lean) · [Compiler report](Timing-log.txt)

A reader may be able to sample the apparatus without being told where it is in its cycle. In the resonant examples of R43 the best decision rate under a single uniform unknown phase is **21/32**. The earlier R40 optimal pairwise midpoint clock score at three-to-one odds has exactly this value. The correspondence extends to other odds when we specify a way of setting them. The two experiments are distinct.

## Why forgetting time can leave a signal

Assume the wait is a classical random variable, equally distributed under either hypothesis and independent of the prepared input. There is no time register or coherent control of the waiting time. In equation (3) on page 5 of R43 the entire channel difference is a fixed map times the nonnegative scalar $f(t)^2$. Averaging the channels therefore replaces the scalar by its expectation. The same preparation and decision attain the optimum at every time. Revealing this independent timestamp would give no additional advantage for this binary decision with a fixed waiting distribution. **Choosing** the time can matter greatly.

For a general nonzero field $g$, put $R=\sqrt{g^2+1/4}$ and $p=(1+g/R)/2$. The spectral weights of the aligned input on the inner and outer energy pairs are exactly $p$ and $1-p$. In each invariant plane the initial mean energy is zero. For $v=+1$ its two levels are $g-R,g+R$ and $p(g-R)+(1-p)(g+R)=0$. The reflected plane gives the same weights on absolute energies. Thus a separate measurement of the energy band on identically prepared copies can in principle set the odds without fitting clock data.

By the angle addition identities,

$$f(t)=(1-p)\sin(2\pi(R+g)t)-p\sin(2\pi(R-g)t).$$

For a uniform time over a common period, or in the limit of a uniform time over $[0,L]$ as $L$ grows without bound, the two positive, distinct frequencies are orthogonal and each squared sine averages to one half. The optimal identification probability is

$$B(p)=\tfrac12\left(1+\frac{p^2+(1-p)^2}{2}\right).$$

The exclusion of zero field matters. At $g=0$ the two frequencies coincide and cancel. The answer then is $1/2$. The long observation limit and zero field limit do not commute.

## An exact link to the earlier clocks

Use the [R40 clock preparation](https://thantiklermcirony.github.io/bounded-observer/records/Inside-SharedMotion/Shared-motion.pdf) with the heavy pair weight **set to the measured inner-band probability**. Choose the three-qubit diagonal generator $`F_i=\sigma_i/4-\sigma_i\mathbf 1_{i\in\{1,7\}}`$ in the zero-based order of R42. Its triple coefficient vanishes. At halfway, the signs are negative precisely at 1 and 7. Direct contraction with the left clock target gives idle-sign amplitudes of modulus one. The two right amplitudes have moduli $p,1-p$. The left score is 1 and the right score is $(p^2+(1-p)^2)/2$. The mean is $B(p)$.

This transfers a **spectral probability** between two prepared experiments. It explains the shared quadratic expression and predicts how it varies across fields. It would be circular to set the odds by fitting the observed clock score. The comparison does not require the three-qubit clock and two-qubit probe to be the same physical system. A derivation of the common preparation by one autonomous mechanism remains open.

The R40 pairwise optimum is $`\max\{B(p),p^2\}`$, so the designated clock reaches that optimum only up to $p=(\sqrt7-1)/2$. At the shortest perfect R43 readout the field gives $p=3/4$ and hence $B=21/32$. At $p=0.9$ the fixed clock and the long-time identification score are both $0.705$, while another allowed clock reaches $0.81$. This prevents extending the identity to all optimal clocks.

## Many readers, same missing time

Consider $n$ fresh hidden systems of the same unknown binary type, each used once. Keep the field at resonance. Let the phase $`x=\pi t/(2t_*)`$ be uniform on $[0,\pi]$. For a fixed list of phases the common positive branch argument on page 11 bounds the remaining error from below by $\frac12\prod_j(1-\sin^6 x_j)$. Guessing shared on any double reversal attains that error without knowing the phases. This is valid for arbitrary accessible adaptive controls between complete uses with no intervention during any one use.

With independent uniform phases the optimum error is $\tfrac12(11/16)^n$. With one common uniform phase the error is

```math
\frac{1}{2\pi}\int_0^\pi(1-\sin^6 x)^n\,dx
=\frac12\sum_{k=0}^n(-1)^k\binom{n}{k}\binom{6k}{3k}4^{-3k}.
```

At eight uses the two optimal success rates are **97.5045%** for independent phases and **77.2080%** for one common phase. These are different from page 11 of the main paper, where a fixed total duration was divided among the uses. Here each use has a full random phase.

The common-phase error is asymptotic to $\Gamma(7/6)/(\pi n^{1/6})$. By reflection restrict the integral to $[0,\pi/2]$, then scale $x=u n^{-1/6}$. The integrand converges to $e^{-u^6}$ and is bounded by $e^{-(2u/\pi)^6}$ because $\sin x\ge2x/\pi$ there. Dominated convergence gives the coefficient. Independent timing gives exponential improvement, shared unknown timing only a power law. This is a prediction for the specified timing distributions. Neither distribution was derived from the microscopic model.

The [replay](timing.py) uses exact rational moments for the phase comparison, numerical spectral projectors and independent clock contractions at seven nonzero settings. The [Lean statements](Timing.lean) cover frequency decomposition, spectral weight algebra, the score expression, the crossover inequality and the resonant value. The measurement, asymptotic and channel arguments are written proofs.
