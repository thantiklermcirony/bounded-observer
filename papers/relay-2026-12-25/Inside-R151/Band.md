# A mirror that returns a whole band

**R151 · Quantum construction and obstruction [D]**

[Main study](README.md) · [Contact example](Quantum.md) · [Numerics](band.py) · [Replay](band.txt)

Do nearly perfect returns by a *single time-independent Hamiltonian* force the four gains to agree? Here is a counterexample in a broad class of interactions. The same construction works for a relativistic and a nonrelativistic body, after engineering the coupling to the corresponding dispersion. We can control return probability while changing what the gain test says.

## 1. The bare system and the choice of coupling

Use the [two-body variables](Quantum.md), with total momentum $K$, signed pulse momentum $k$, wave energy $h(k)=\max(Rk,Lk)$ and body dispersion $F$. Take $`L<0<R`$. At fixed $K$, subtract $F(K)$ from the total free energy. The relative energy

$$
e_K(k)=h(k)+F(K-k)-F(K)
$$

is zero at the origin. Assume $F$ real analytic and convex on the line, and use an open range of $K$ where $`L<F'(K)<R`$. Each half-line maps monotonically to positive energy, with magnitude of the derivative bounded away from zero on compact sets of allowed $K$. This applies to both $F(P)=\sqrt{1+P^2}$ and $F(P)=1+P^2/2$ for $L=-1,R=1$ near $K=0.4$. Write $k_s(t)$ for the two roots at excess energy $t>0$ and $J_s=|dk_s/dt|$.

In the two-channel representation multiply the momentum amplitude at each root by $\sqrt{J_s}$. The norm now uses $dt$ on each channel. Select an interval $(a,a+B)$ with $a,B>0$ and use a single column

```math
\rho(t)=\frac{2}{\pi B}\sqrt{\frac{a+B-t}{t-a}}\ \mathbf{1}_{(a,a+B)}(t),\qquad
v(t)=\sqrt{\rho(t)/2}\binom11 .
```

The square root formula is evaluated only inside the interval. The integral of $\rho$ is one. In each fibre add the operator $V=\lambda |v\rangle\langle v|$ with $\lambda=B/2$. Outside the allowed momenta one may set $V=0$. This is **one bounded positive, time-independent perturbation** of the free Hamiltonian, with norm $B/2$. It commutes with total momentum. Free energy is conserved between asymptotic channels. It need not be separately conserved during the collision. The transformed form factor in ordinary momenta is $\hat v_K(k_s(t))=v_s(t)/\sqrt{J_s(t)}$. The interaction therefore depends on the free dynamics. It is separable in relative momentum and need not be local in space.

## 2. Exact exchange without an external switch

With the outgoing convention, the scalar resolvent integral and channel matrix are

```math
m(z)=\int_0^\infty \frac{v(t)^\dagger v(t)}{z-t}\,dt,\qquad
S(t)=I-\frac{2\pi i\,v(t)v(t)^\dagger}{\lambda^{-1}-m(t+i0)} .
```

For context see [rank-one spectral shift theory](https://arxiv.org/abs/math/9601206) and [finite-rank scattering](https://arxiv.org/abs/0902.3568). Directly, for a smooth free packet $f$ compactly supported inside the band let $c(t)=v(t)^\dagger f(t)/(\lambda^{-1}-m(t+i0))$. The generalized incoming solution adds to the free packet at spectral position $u$ the term

```math
v(u)\int\frac{e^{-itT}c(t)}{t-u+i0}\,dt
=-i\,v(u)e^{-iuT}\int_{-\infty}^{T}\widehat c(s)e^{ius}\,ds,
\quad\widehat c(s)=\int e^{-its}c(t)\,dt .
```

Projecting along the form factor gives the Fourier coefficient $v^\dagger f+m c=c/\lambda$. Differentiating with respect to time $T$ thus yields exactly the perturbed Schrödinger equation. The norm of the discarded early or late tail is bounded by $`\|v\|`$ times the corresponding integral of $|\widehat c|$. These go to zero by rapid decay. The late correction is $-2\pi i v c$ after free propagation is removed. This proves the matrix on such packets, and by density on the open band. The derivation extends to smooth form factors away from thresholds on intervals of nonzero density. No completeness claim for the rest of the spectrum is needed.

Integrate using $t=a+B\sin^2\theta$ to obtain

$$
m(z)=\frac2B\left(1-\sqrt{1-\frac{B}{z-a}}\right).
$$

The root tends to one at infinity. On the upper boundary of the band $\Re m=2/B=\lambda^{-1}$ and $\Im m=-\pi\rho$. Thus the symmetric channel has eigenvalue $-1$ and the antisymmetric channel has eigenvalue $1$. The result is the **negative channel swap**. Every normalized incoming packet supported there returns with probability one. The constant sign adds no energy-dependent phase delay in this convention. The reflected spectrum changes according to energy and momentum conservation. It need not give back the same pulse shape in ordinary momentum.

A finite list of reflections can use a common band containing all its positive excess energies. In particular, for the strict secant experiments the total momentum lies strictly between the two body momenta. Convexity puts $F'(K)$ inside the chosen interval and the two channels are open. Apply the construction also to the convex quadratic rival. On the positive momenta $1/4,1,5/4,3/2$ its secant gains for $F=1+P^2/10$ and $L=-1,R=1$ fail the four-point test, with comparison $39151/39215$, as the [replay](check.py) verifies. Unit return probability therefore cannot be the missing explanation for the product law.

## 3. The price of finite spatial support

Fix one allowed $K$. Now require a nonzero square-integrable form factor compactly supported in **relative position**. In momentum its Fourier transform is entire, by the integral over a bounded interval. Its squared modulus on the real line is real analytic. The spectral density

$$
\rho(t)=\sum_s J_s(t)|\hat v_K(k_s(t))|^2
$$

is real analytic on $t>0$ and extends real analytically from the right through zero. This follows from the analytic implicit function theorem applied separately to the two half-lines. At zero it has a finite-order leading term with positive coefficient, since the form factor is nonzero and both Jacobians are positive there.

**Exact reflection on an open band is impossible for this rank-one model with a constant real coupling and compact relative support.** Indeed let $u_+,u_-$ denote the two squared channel amplitudes. The miss probability is

$$
\frac{(\lambda^{-1}-\Re m)^2+\pi^2(u_+-u_-)^2}
{(\lambda^{-1}-\Re m)^2+\pi^2(u_++u_-)^2}.
$$

Perfect reflection wherever the density is nonzero forces $\Re m$ constant there. The principal value $\Re m$ is real analytic on the connected positive half-line. To see this, split off a small interval around any interior point and subtract $\rho(t)$ in the singular integral. The quotient is analytic across the removable diagonal, the subtracted term gives a log ratio with nonzero endpoint distances, and the tail is analytic by separation and integrability. Near zero the same subtraction on $[0,b]$ gives

$$
\Re m(t+i0)=\rho(t)\log t+\text{a function analytic at zero}.
$$

The nonzero finite-order logarithmic term precludes a constant. By real analytic continuation constancy on any open subinterval is impossible. For almost-everywhere perfect returns on a band the same argument works by continuity away from isolated zeros. This excludes only this specified interaction class. A local hard wall or a detector with additional internal channels is a different problem.

## 4. Arbitrarily good returns with finite but growing support

Fix compact sets of allowed total momenta and a closed energy interval **strictly inside** the working band. First multiply the ideal column by a smooth cutoff between zero and one, equal to one on a neighbourhood of that interval and vanishing near both endpoints. The change in the principal value is bounded by the discarded mass divided by the distance to its support, uniformly on the chosen interval. That mass tends to zero. The imaginary part and both on-shell components remain unchanged. Thus the return probability tends uniformly to one.

For any fixed cutoff the ordinary momentum form factor is smooth and compactly supported away from the cusp, with uniform derivative estimates on the chosen compact momenta. Its inverse Fourier transform in relative position is rapidly decreasing. Multiply it by a smooth spatial window equal to one on $[-T/2,T/2]$ and zero outside $[-T,T]$. As $T$ grows the momentum form factor converges in every Schwartz seminorm for a fixed scaled window. In particular the density converges in $L^1$ by the unitary change of variables and in $C^1$ locally at the tested energies. Split the principal value as above. The local difference is bounded by the derivative error times the length after symmetric subtraction, the distant difference by the $L^1$ error divided by separation. Hence the channel matrix converges uniformly where the ideal density is bounded below. Choose the two cutoffs successively for any desired positive miss tolerance.

This construction has finite reach in the separation of the two particles. It does not establish locality in their common translation coordinate, a causal front for the Hamiltonian, a stable detector, or the energy cost of building the coupling. Each Hamiltonian uses a fixed window for all incoming pulses in the selected interval.

## 5. A numerical check with a simpler window

[band.py](band.py) also tries a direct spatial window $\cos^2(\pi x/(2T))$ on $[-T,T]$ on the unsmoothed form factor. It convolves in relative momentum, includes both Jacobians and evaluates the principal value by subtracting the density at the test energy. At $K=0.4$, $a=0.25$, $B=1$ the five interior energies are $a$ plus 0.2, 0.35, 0.5, 0.65 and 0.8. From half-width 16 to 128 the largest sampled miss falls from 42.29% to 1.85% on the square-root branch and from 43.08% to 1.88% on the quadratic branch. The estimates change by less than $10^{-6}$ on the stated refinement. These five-point checks neither certify integration error nor establish uniform convergence for that specific window. The existence proof used two smooth cutoffs. [Numerical output](band.txt)
