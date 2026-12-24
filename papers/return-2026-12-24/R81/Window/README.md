# The bounded law as a sharp limit on reading a record

**Daniel John Murray · Bounded Observer programme · R81 · Local mathematical study**

[Guide](../README.md) · [Try the clocks](../Demo/index.html) · [What sequential work costs](../Depth/README.md) · [Lean](Window.lean) · [Report](Lean-log.txt) · [Checks](check.py) · [Results](results.txt)

Start a reversible device with its notebook blank. Ask for the finished answer at one time of someone else's choosing. Give that person a whole interval of possible times. **How good can the worst reading be?**

For a finite ladder of energies we can solve the problem exactly. The original bounded addition law appears when one optimizes the square root of the probability of being ready. A second version holds with arbitrary energy spacings and an unlimited wait before the reading, provided only a finite range of energies is occupied. It requires infinitely many frequencies for exact attainment over the whole future.

## 1. Choose the operational question

Set $\hbar=1$. A normalized launch $\psi$ evolves under a time-independent Hamiltonian $H$. A successful read has effect $0\le P\le I$ with $P\psi=0$. Ask once per fresh run. The guarantee is $\inf_{t\in I}\langle\psi(t)|P|\psi(t)\rangle$. This is the probability available at the worst single query. A continuous sequence of inspections can change the dynamics. No absorption, resetting, series of externally triggered gates or postselection is used.

Let $f(t)=\langle\psi|\exp(-itH)|\psi\rangle$. Since $P$ annihilates the launch, readiness is at most $1-|f(t)|^2$. There is an exact record implementation of the upper bound. Use a clock initially in $\psi$, put $Q=|\psi\rangle\langle\psi|$, and let $W$ be a supplied unitary writing the complete answer on a separate data space. Conjugate $H\otimes I$ by
$$
 D=Q\otimes I+(I-Q)\otimes W .
$$
On input $\psi\otimes\phi$ the ready component is $(I-Q)\psi(t)\otimes W\phi$. The other component is $f(t)\psi\otimes\phi$. Every intended data probability factors from readiness, even with an untouched partner. A degenerate data sector permits conserving gates. The cost here is that an entire $W$ can occur in **one** transition. Local operations or an independent lower bound on program depth impose [additional restrictions](../Depth/README.md).

## 2. Finite ladder theorem

Permit energies $E_0+j\Delta$, $0\le j\le n$, $\Delta>0$, with arbitrary weights and degeneracies. Use $n\ge1$ and the phase window
$$
 \theta=\Delta t\in[\theta_0,2\pi-\theta_0],\qquad
 0<\theta_0<\pi,\quad r=\sin(\theta_0/2),\quad c=\cos(\theta_0/2).
$$
Write $u_n$ for the square root of the largest guaranteed probability. Then

```math
 \boxed{u_n=\tanh(n\,\mathrm{artanh}\,r)
       =\frac{(1+r)^n-(1-r)^n}{(1+r)^n+(1-r)^n},\qquad
 u_{m+n}=\frac{u_m+u_n}{1+u_m u_n}.}
```

| Energy gaps $n$ | $u_n$ at $\theta_0=\pi/3$ | Guaranteed availability |
|---:|---:|---:|
| 1 | 1/2 | 25.0000% |
| 2 | 4/5 | 64.0000% |
| 4 | 40/41 | 95.1814% |
| 8 | 3280/3281 | 99.9391% |

These are optima for clocks redesigned at each size. The total energy width grows with $n$ at fixed spacing. No rule states that chaining independently built clocks gives this performance.

### Upper bound and the times at which to test it

Remove the mean of the two extreme allowed energies as a common phase. The real part of the resulting return amplitude is
$$
 g(x)=\sum_{j=0}^n p_j T_{|2j-n|}(x),\qquad x=\cos(\theta/2),
$$
where $p_j$ are spectral probabilities and $T_k(\cos v)=\cos(kv)$. Thus $g(1)=1$. On $[-c,c]$ any real polynomial of degree at most $n$ with this normalization has maximum absolute value at least $\delta=1/T_n(1/c)$.

Here is a finite proof. Interpolate $g(cz)$ at $z_k=\cos(k\pi/n)$ for $0\le k\le n$. The Lagrange weights evaluated at $z=1/c$ have alternating signs $(-1)^k$, because $1/c>1$ and the nodes are decreasing. Their absolute values sum to $T_n(1/c)$, by interpolating $T_n$ itself. Hence at least one of the **fixed** times
$$
 \theta_k=2\arccos(c\cos(k\pi/n))
$$
has $|f|\ge\delta$. Equality in the minimax problem forces $g(x)=T_n(x/c)/T_n(1/c)$. There can be no imaginary part of the centered amplitude at these $n+1$ points. That part is $\sin(\theta/2)$ times a polynomial in $x$ of degree at most $n-1$, so it vanishes identically. Fourier uniqueness now fixes all the probabilities $p_j$. The physical realization can still vary.

### Why the optimal polynomial is a physical return amplitude

A minimax polynomial need not have positive spectral weights. Here consider

```math
 M=\begin{pmatrix}1&r\\r&1\end{pmatrix},
 \qquad B(v)=\mathrm{diag}(e^{iv},e^{-iv})M .
```

The normalized trace of $B(v)^n$ is a sum over closed binary strings of length $n$. Each change of sign contributes a factor $r$. Each string contributes the phase $\exp(iv\sum s_j)$, where $s_j=\pm1$. The coefficients are positive and sum to one after division by $\mathrm{Tr}(M^n)$. Assign those coefficients to the corresponding energies with $v=\theta/2$. Equivalently prepare amplitudes equal to the square roots of those weights.

Since $\det B=c^2$ and $\mathrm{Tr} B=2\cos v$, the two-term matrix recurrence gives
$$
 \frac{\mathrm{Tr}(B(v)^n)}{\mathrm{Tr}(M^n)}
    =\frac{T_n(\cos v/c)}{T_n(1/c)} .
$$
This attains the upper bound. Set $`a=\mathrm{artanh}\,r`$. Then $\cosh a=1/c$ and $T_n(1/c)=\cosh(na)$. Thus $u_n^2=1-\delta^2=\tanh^2(na)$.

There is an interpretation using two counts. Give a string of $n$ potential flips weight $r^k$ for $k$ flips. The sum of weights for an even number is $[(1+r)^n+(1-r)^n]/2$. For an odd number it is $[(1+r)^n-(1-r)^n]/2$. Their ratio, odd divided by even, is $u_n$. Joining two strings multiplies the two parity tables, giving the bounded addition rule. This representation is a construction of spectral weights. It does not require physical spins to be flipping in the clock.

## 3. Remove the equally spaced spectrum

Permit **any** spectral probability measure supported in an interval of width $2\Omega$. The observer may ask at **any single time** $t\ge\tau>0$. Both endpoints of the spectral interval are allowed. Set $b=\Omega\tau>0$. The best guarantee over this enlarged class is

```math
 \boxed{P_*=\tanh^2 b.}
```

Thus the square root again composes by the bounded law when the dimensionless budgets $b$ add. Every finite closed system has worst-case availability zero over this infinite query window. Indeed a finite set of eigenphases returns arbitrarily close to alignment at arbitrarily late times, by pigeonholing successive integer multiples of the phases on a finite grid on the torus. If the resulting return differences stay bounded as the grid is refined, one difference is an exact period.

### A bound using only a finite list of reads

Center the spectrum and write $`g(t)=\int\cos(Et)\,d\mu(E)`$. Define $h(z)=g(\sqrt{z^2+\tau^2})$. The even cosine series makes $h$ entire with $h(i\tau)=1$. We have $|h(x+iy)|\le e^{\Omega |y|}$ since $|\Im\sqrt{z^2+\tau^2}|\le|\Im z|$, obtained by squaring and using $|z^2+\tau^2|\le|z|^2+\tau^2$.

Integrate $h(z)/[(z^2+\tau^2)\sin(\Omega z)]$ on expanding squares with half-side $(m+1/2)\pi/\Omega$, avoiding the two imaginary poles. On the vertical boundaries the sine modulus is $\cosh(\Omega y)$ and on the horizontal boundaries it is at least $|\sinh(\Omega y)|$. The integral vanishes in the limit by the quadratic denominator. The residues at $\pm i\tau$ sum to $-1/(\tau\sinh b)$. The remaining residues at the real grid give
$$
 1=\sum_{k=0}^\infty (-1)^k w_k g(t_k),\qquad
 t_k=\sqrt{\tau^2+(k\pi/\Omega)^2},\quad
 w_0=\frac{\sinh b}{b},\quad
 w_k=\frac{2b\sinh b}{b^2+k^2\pi^2}\ (k>0).
$$
The sum is absolutely convergent. The same argument for $h(z)=\cos(\Omega z)$ gives $\sum w_k=\cosh b$. Thus $\sup_{t\ge\tau}|f(t)|\ge1/\cosh b$, proving the upper bound.

For $K$ finite, let $S_K=\sum_{k=0}^K w_k$. The omitted terms use $|g|\le1$. Therefore at least one of the first $K+1$ times satisfies
$$
 \Pr(\mathrm{ready}\mid t_k)\le
 1-\left[\max\left(0,\frac{1-\cosh b+S_K}{S_K}\right)\right]^2.
$$
For $b=2$, **21 specified reads** on separate ensembles, the latest at about $`31.43\,\tau`$, force at least one true probability below 0.936726. The full future bound is about 0.929349. A valid experimental rejection would require lower confidence limits on all those probabilities, a reliable spectral cutoff and a calibrated blank state.

### Attainment and uniqueness of the energy measure

Take the finite extremizers with $\Delta=2\Omega/n$, $\theta_0=2b/n$ for large $n$. Their centered amplitudes are
$$
 f_n(t)=\frac{T_n(\cos(\Omega t/n)/\cos(b/n))}{T_n(1/\cos(b/n))}.
$$
For fixed $t$ they converge, by expanding the quotient at 1 and using the cosine or hyperbolic cosine formula, to

```math
 f_*(t)=\frac{\cos(\Omega\sqrt{t^2-\tau^2})}{\cosh b}.
```

All measures have common compact support, so a weakly convergent subsequence realizes this limit as a probability transform. Take the multiplication Hamiltonian $E$ on $L^2(\mu)$ with constant unit launch and use §1. This attains the bound. Every finite approximant still recurs. Interchanging the infinite-time and infinite-size limits would give the wrong answer.

A second realization samples a fair initial sign on a unit interval and flips it at Poisson rate $b$, conditioned on an even count. The energy is $\Omega$ times the integral of the sign. Indeed, summing over ordered flip positions gives the normalized trace of $\exp(bX-i\Omega t Z)$, with $X,Z$ the Pauli matrices. This follows by expanding in the off-diagonal $bX$ insertions between diagonal propagation intervals. Odd counts have zero trace, and the common Poisson factor cancels. Squaring the generator gives $(b^2-\Omega^2t^2)I$ and recovers $`f_*`$. In particular, the two endpoint atoms have combined probability $1/\cosh b$ from zero flips. The rest of the measure can spread continuously.

If the guarantee is optimal then the weights in the residue formula force $h(k\pi/\Omega)=(-1)^k/\cosh b$ at every integer. The difference $h(z)-\cos(\Omega z)/\cosh b$ divided by $\sin(\Omega z)$ is entire. It is bounded on the same expanding squares, hence everywhere, and odd. It vanishes by Liouville's theorem. The imaginary part of the centered amplitude must vanish at every $t_k$ too. Apply the same quotient argument to the entire even function

```math
 \int\frac{\sin(E\sqrt{z^2+\tau^2})}{\sqrt{z^2+\tau^2}}\,d\mu(E).
```

The integral form $`\sin(Ew)/w=\int_0^E\cos(sw)\,ds`$ gives the required growth bound. Thus the whole transform is fixed. The measure is unique, for example by equality of all moments on compact support. A measurement of its endpoint weight offers a separate check on an exact optimality claim.

## 4. Interpretation and precedents

This is an optimization result about **how reliably a closed device can expose an answer**. The bounded law is derived here without assuming a velocity addition rule or spatial curvature. It fixes a return spectrum at optimum. It does not select the operations written into $W$, a unique substrate or a physical reason that actual devices should optimize this objective. The time-reversal comparison in [Law](../Law/README.md) gives a different occurrence with different operational meaning.

The minimax shape has established precedents in the [Dolph–Chebyshev filter](https://maths.ucd.ie/~plynch/Publications/Dolph.pdf), [continuous line-source design](https://www.arlassociates.net/Jul1971ArraySumApertureEff.pdf) and [quantum fixed-point search](https://arxiv.org/abs/1409.3305). No priority claim is made. The calculations here use positive spectral weights and an autonomous readout. The [depth study](../Depth/README.md) asks which part of the optimum survives when the clock must actually sequence the operations.

[Lean](Window.lean) checks the finite normalized polynomial optimum and attainment via Mathlib's Chebyshev extremal theorem, the probability expression, composition and representative values. The reduction from dynamics, positivity construction, uniqueness arguments and entire-function proof are given in this paper. The [replay](results.txt) checks exact cyclic expansions, numerical extremal values, finite-grid bounds and convergence examples. It is not a physical experiment.
