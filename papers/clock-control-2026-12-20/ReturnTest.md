# What does the return of a two-state clock prove?

[Illustrated guide](Did-the-Clock-Run.pdf) · [Which tensor](TensorChoice.md) · [Separate switches](LiveTest.md) · [Proofs](ReturnTest.lean) · [Calculation](ReturnTest.py) · [Results](ReturnTest.txt)

A clock can come back to its starting position because it never moved. Give the clock two possible histories. In one it runs freely. In the other, the second position activates the interaction under study. Interfere the histories after one free period, keeping a fixed phase reference.

**[P] Conditional result.** In the model below, zero probability in the dark output is equivalent to the coupling annihilating the initial environment state. One fixed duration and one outcome probability suffice. The switch is itself a quantum system. It may be strongly disturbed and we never prescribe its path. The proof works for a continuous energy spectrum. A small probability already forces substantial motion halfway through the run. It cannot by itself bound the total strength at unresolved energies.

The two-state clock and a two-state tag are finite. The environment need not be. The assumptions include quantum evolution, calibration, preparation, a time standard for the final read and the form of the interaction. None follows here from bounded observation alone. Exact silence is a theoretical condition on a probability. Finite trials cannot establish that it holds exactly.

## 1. Two energy moments that the live interaction cannot change at preparation

Set $\hbar=1$. Let $X$ exchange the two clock states. Write $P=|1\rangle\langle1|$ and $K=\omega(1-X)/2$ with $\omega>0$. The normalized environment vector $\Omega$ satisfies $F\Omega=0$. This includes a stationary pure state with its energy subtracted. A separate tag starts in the equal superposition of two arms, with time-independent generators
$$
 H_0=K+F,\qquad H_1=K+F+P\otimes B,\qquad
 \psi=|0\rangle\Omega,\quad \chi=|1\rangle\Omega .
$$
Tensor identities are implicit. Use self-adjoint, lower-bounded generators with the displayed action on both vectors, including a well-defined $B\Omega$. The energy origin, branch offsets and any subtraction from $B$ must be known. At the free period $T=2\pi/\omega$ the free branch returns exactly. Measuring the tag in its initial basis and the orthogonal output gives dark probability

```math
 p=\tfrac14\|e^{-iT H_1}\psi-\psi\|^2
 =\tfrac12(1-\mathrm{Re}\langle\psi,e^{-iT H_1}\psi\rangle)
 =\mathbb E_\nu\sin^2(\pi x)
```

for the spectral probability law $\nu$ of $x=H_1/\omega$ in $\psi$. No read or reset of the clock is made inside this run. A common timing error $\delta$ changes $\sqrt p$ by at most $\omega|\delta|/\sqrt2$ by the triangle inequality and the two initial generator norms.

Since $x\psi=(\psi-\chi)/2$,
$$
 \mathbb E x=\mathbb E x^2=1/2,\qquad
 \mathbb E q=0,\qquad q(x)=x(x-1).
$$
If $p=0$, $x$ is integer almost surely. On these integers $q\ge0$, so only 0 and 1 can have weight. In fact each carries one half. A second application of the generator gives
$$
 q(H_1/\omega)\psi=-|1\rangle B\Omega/(2\omega).
$$
This vector must vanish. Conversely $B\Omega=0$ leaves the two initial clock vectors in an invariant subspace with precisely the free action. This proves
$$
 \boxed{p=0\quad\Longleftrightarrow\quad B\Omega=0.} \tag{1}
$$
There is no assumption that the active branch has a nonnegative spectrum relative to the free vacuum. The polynomial handles negative integers as well. The centring $B\mapsto B-\langle B\rangle_\Omega$ must be implemented if (1) is to test variance. Without centring it tests the full second moment.

**What could fool a weaker test?** Put $`B=\sqrt3\,\omega I`$. The clock gap is $2\omega$. The entire state returns up to phase $e^{-i\pi(1+\sqrt3)}$. Visibility has modulus one, but $p$ exceeds 0.83. This uncentred example shows why phase calibration matters for the general equivalence. A branch offset chosen after the experiment could hide the discrepancy. An unmonitored support that contributes $-B$ could instead make the actual coupling vanish. Equation (1) always tests the total port.

## 2. From one probability to a field constraint

Now supply exactly the positive massless spectral measure, rotation covariance and causal mean commutator of [TensorChoice, sections 1 and 2](TensorChoice.md). Spatial geometry, the cone and three spatial dimensions enter **here**. Choose a smooth compact radial profile $W$ of integral one, a unit vector $a$ and $\ell>0$. Calibrate $B$ as a nonzero multiple of the centred field at one time smeared with

```math
 IW+\ell\,\mathrm{sym}(a,\nabla W),\qquad
 \mathrm{sym}(a,v)=(av^t+va^t)/2.
```

Absorb the coupling in the field units. Spatial smoothness and polynomial growth of the cone measure make the equal-time vacuum vector well defined. Indeed a normalized nonnegative time mollifier has uniformly bounded transform tending pointwise to one. Dominated convergence gives the vacuum norm limit. The existence of a self-adjoint coupling with this action is an extra operator assumption.

With $`b(k)=I+i\ell\,\mathrm{sym}(a,k)`$, the norm squared in (1) is

```math
 \int |\widehat W(k)|^2 b(k)^\dagger\,dS(k)\, b(k).
```

The causal derivative argument of TensorChoice makes the measure absolutely continuous off the origin. An atom at zero was excluded. Along each ray the filter has only isolated zeros. Zero probability therefore removes the column $b$ almost everywhere by positivity. Rotating to the six signed coordinate axes and taking sums and differences removes the entire trace and all longitudinal columns. The range lies in the two-dimensional transverse traceless (TT) plane. Conversely any such range gives (1). No TT projection was installed in the switch.

This recovers exactly the polarization premise used to obtain the polynomial family in TensorChoice. A zero field and many nonzero TT laws all pass. One still needs positive gain and control of the frequency dependence, for instance the additional hypothesis in [Sweep](Sweep.md). The apparatus here is a spatially extended unit. [Fixture](Fixture.md) constructs classical stresses and [LiveTest](LiveTest.md) treats local switches under a stronger field model. Neither equates the clock interaction above with a complete conserved quantum material stress.

## 3. A finite miss forces the clock to move

For every real $x$,
$$
 |q(x)|\le q(x)+|\sin(\pi x)|,\qquad
 (1-2x)\cos(\pi x)\ge 1-4|q(x)|.
$$
For the first inequality only $`0<x<1`$ needs work. Use $\sin(\pi x)\ge 2\min(x,1-x)$. For the second put $u=|1-2x|$. The left side is $u\sin(\pi u/2)$. On $[0,1]$ and $[1,2]$ bound the sine below by $u$ and $2-u$ respectively. For $u\ge2$ use $-1$. Each bound suffices for $1-|u^2-1|$.

After integration and Cauchy–Schwarz,
$$
 \mathbb E|q|\le\sqrt p,\qquad
 \mathrm{Re}\langle\chi,e^{-iH_1T/2}\psi\rangle\ge1-4\sqrt p .
$$
The second identity used $\chi=(1-2x)\psi$. Thus $`\mu(t)=\|P e^{-iH_1 t}\psi\|^2`$ obeys $`\mu(T/2)\ge(1-4\sqrt p)_+^2`$. If $P$ preserves the generator domain with the stated commutator, $`|\dot\mu|\le\|[K,P]\|=\omega/2`$. A triangle under this curve fits inside the period. Its base is $4\mu(T/2)/\omega$. Hence

```math
 m=\int_0^T\mu(t)\,dt\ge 2(1-4\sqrt p)_+^4/\omega .
```

For $p\le10^{-4}$ the midpoint occupation is at least 0.9216. No simultaneous observation of the clock and the interference is needed.

## 4. How much can hide?

**An arbitrary environment.** For any test vector $\eta$ for which $|1\rangle\eta$ is in the generator domain with the indicated block action,

```math
 |\langle\eta,B\Omega\rangle|^2
 \le 4\sqrt p\left(\|(F+B)\eta\|^2+\tfrac12\omega^2\|\eta\|^2\right).
```

Apply Cauchy–Schwarz to the form of $q$ between that vector and $\psi$, using the absolute form on both diagonals. On $\psi$ the form is at most $\sqrt p$. On the other diagonal use $|q|\le q+1/2$ and compute the $q$ form from the two blocks. This makes the extra energy cost of testing a given direction explicit.

**A free boson band with no bound on the higher frequencies.** Suppose instead $F=d\Gamma(r)$, $\Omega$ is its vacuum, and $B=\Phi(g)=a^\dagger(g)+a(g)$ with $g,g/\sqrt r$ square integrable. These assumptions give the usual infinitesimal relative bound by the free energy. Take $`I=\{0<r\le\omega/3\}`$ and $`G_I=\|g\|_I`$. For the active branch let $\alpha$ be its final vector of annihilation means. Integrating the linear Heisenberg equation gives

```math
 \alpha(k)=-i e^{-irT}g(k)\int_0^T e^{irt}\mu(t)\,dt,\qquad
 \sqrt{N_I}\le T G_I ,
```

where $N_I$ is the final expected band occupation. For the number inequality take the norm of the same equation on the initial vector before taking the mean. The incoming annihilator kills the vacuum and the evolved projector has norm one. Both identities can be obtained by first smearing in finite frequency intervals away from zero and taking the norm limit. The oscillator equation is used for the **field**. The clock can have arbitrary backreaction.

Rotate the integral by $e^{-irT/2}$. Its real part is at least $m/2$ across $I$. On the other hand the probability of any band excitation is at most $4p$ by projection away from the free return. For a unit mode $h$ in the band write the mean as the inner product of $a^\dagger(h)$ applied to the final state with the final state. The first vector is orthogonal to the band vacuum and has squared norm at most $1+N_I$. Maximizing over $h$ gives

```math
 m^2G_I^2/4\le\|\alpha\|_I^2\le4p(1+T^2G_I^2).
```

Thus $p\le10^{-4}$ implies **$`G_I<0.0241\,\omega`$**. One can use $m\omega\ge1.69$ and $(T\omega)^2<40$. This bound needs neither a separate switch check nor an upper bound on the unmeasured spectral tail. It applies only to this calibrated on/off model.

For the entire norm $`G=\|g\|>0`$, if $`\|rg\|`$ is finite, insert the normalized one-particle vector $g/G$ into the arbitrary-environment inequality. The vacuum, one- and two-particle outputs are orthogonal, giving

```math
 (1-12\sqrt p)G^2\le4\sqrt p\left(\|rg\|^2/G^2+\omega^2/2\right).
```

This gives a useful total bound only with independent control of the frequency scale and $12\sqrt p<1$.

**A counterexample to uniform inference.** Even two environment levels suffice. Put $F=\Delta|e\rangle\langle e|$, $\Omega=|g_0\rangle$ its ground state and $B=gX_{\rm env}$ with $g>0$. In the interaction picture let $u,v$ be the two clock vectors in the ground and excited sectors. With $P(t)=e^{iKt}Pe^{-iKt}$,
$$
 i\dot v=g e^{i\Delta t}P(t)u,\qquad
 i\dot u=g e^{-i\Delta t}P(t)v .
$$
Integrate the first by parts. The initial endpoint vanishes. Use $`\|\dot P\|=\omega/2`$, $`\|\dot u\|\le g`$ and the second equation to obtain

```math
 \sup_{[0,T]}\|v\|\le g[1+T(\omega/2+g)]/\Delta,\qquad
 4p\le(1+g^2T^2)\sup_{[0,T]}\|v\|^2 .
```

In units $\omega=1$ choose $\Delta=g^4$. The dark probability tends to zero as the instantaneous variance $g^2$ tends to infinity. At $g=16$, direct four-state propagation gives $p$ about 0.00003765 at variance 256. A probability very close to zero and an exact zero have different force. This example concerns general environments, outside the cone restriction of section 2.

## 5. Verification and context

[ReturnTest.lean](ReturnTest.lean) checks the pointwise bounds, the integral argument for a probability measure, almost-sure spectral support, the midpoint estimate and numerical implications here and in [LiveTest](LiveTest.md). The operator reduction, field dynamics and detector assumptions are written arguments. [ReturnTest.py](ReturnTest.py) uses direct matrix evolution and exact rational margins. [Recorded checks](ReturnTest.txt) are model calculations.

Interferometric access to characteristic functions is established, for example [Dorner and colleagues](https://arxiv.org/abs/1301.7021) and [Mazzola, De Chiara and Paternostro](https://arxiv.org/abs/1301.7030). For energy moments and orthogonalization see [Levitin and Toffoli](https://arxiv.org/abs/0905.3417). For finite clocks controlling other systems see [Woods, Silva and Oppenheim](https://arxiv.org/abs/1607.04591). The specific inference tested here uses the prepared block structure to fix two moments and the phase of a full return. No priority or experimental confirmation is claimed.
