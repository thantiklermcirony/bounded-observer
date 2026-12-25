# Can an open particle–hole channel stay invisible?

**R155 · Independent written result · [Calculation](rate.py) · [Transcript](rate.txt)**

Yes, if every available instrument respects a charge that forbids the transition. Even a nonzero interaction can support an exactly stable wave inside a continuum. There is also a converse with an operational price. A finite menu of independently available conversion vertices can reveal a crossing in finite time, with a gap comparison and an exact weak-transfer coefficient.

## 1. Specify the instrument

In one dimension let $A k+B$ be a $d$-component Hermitian pencil with $`\|A\|\le1`$. Fill its $r$ negative bands and leave $d-r$ positive bands empty, with fixed signs over the momenta used. Write $v_n(k)$ for occupied and $u_m(k)$ for empty normalized eigenvectors, with energies $E_n^-(k),E_m^+(k)$. A wave of momentum and energy $Q>0$ can leave a hole at $k$ and particle at $k+Q$. Relative to the wave its energy cost is

$$
D_{mn}(k)=E_m^+(k+Q)-E_n^-(k)-Q.
$$

Use an interval $I$ of hole momenta with measure $dk/(2\pi)$. A finite ring can instead use spacing $\delta$ and weight $\delta/(2\pi)$ per point. Write $L$ for the length of $I$, or $\delta$ times the number of grid points. Truncate to one wave or one pair. For each setting $a$ use the time-independent Hamiltonian relative to $Q$,

```math
H_a=\begin{pmatrix}0&\lambda w_a^\dagger\\
\lambda w_a&D\end{pmatrix},
\qquad (w_a)_{mn}(k)=u_m(k+Q)^\dagger M_a v_n(k).
```

Here $D$ acts by multiplication. The matrix element is that of a Fourier component of a local bilinear. The momentum cutoff and sector restriction are additional model choices. Each block has fixed total momentum. Taking a direct sum or integral gives a translation-invariant model. The settings may label separate runs with an unchanged setting register. The initial state is the bare wave. Read the unconditional probability $P_a(T)$ of any pair at time $T$.

This is a bounded version of a discrete level coupled to a continuum, following [Friedrichs](https://doi.org/10.1002/cpa.3160010404) and the [one-excitation spectral treatment by Facchi, Ligabò and Lonigro](https://arxiv.org/abs/1910.05957). The estimates below follow directly from unitary evolution.

Assume the available $M_a$ form a Hilbert–Schmidt orthonormal Hermitian basis, with $d^2$ settings. The basis also spans all complex matrices over the complex numbers. Parseval applied to $uv^\dagger$ gives

```math
\sum_a |u^\dagger M_a v|^2=1,\quad
\|w_a\|^2\le c^2=\frac{L}{2\pi},\quad
\sum_a\|w_a\|^2=r(d-r)c^2.
```

The individual bound uses that projecting a matrix onto a block cannot increase its Hilbert–Schmidt norm. This removes matrix-element zeros **across the menu**. Access to this menu is a physical assumption. A single wave coupled to a coherent linear combination can have cancellations.

## 2. Finite time, including a finite ring

Suppose $|\lambda|cT\le1$. If one ordered pair of bands has $`D_{mn}(k_*)=0`$ at least $1/(2T)$ inside $I$, then

$$
\boxed{\displaystyle\sum_a P_a(T)\ \ge\
\left(\frac{19}{24}\right)^2\frac{\lambda^2 T}{2\pi}.}
$$

On the ring take $\delta=1/(2T)$ and an allowed $Q$. The root may lie between grid points. The proof also works for finer spacings dividing $1/T$ exactly. Multiple disjoint root neighborhoods add. A strict threshold below the wave supplies a root when the same continuous band pair rises above it within the available range.

**Proof.** Each ordered energy is 1-Lipschitz by the Hermitian min–max principle. Thus $|D_{mn}|\le1/T$ throughout an interval of length $1/T$ about the root, containing at least two grid points for the displayed spacing. With wave amplitude $b_a(s)$, the pair amplitude at $T$ is exactly

```math
-i\lambda w_a e^{-iDT}\int_0^T e^{iDs}b_a(s)\,ds .
```

The pair norm at $s$ is at most $|\lambda|cs$ since $|b_a|\le1$. The wave equation then gives $|b_a(s)-1|\le\lambda^2 c^2s^2/2$. For $|D|T\le1$ the integral with $b_a=1$ has magnitude at least $23T/24$ by the sine bound. Restoring $b_a$ costs at most $\lambda^2 c^2T^3/6\le T/6$. Square, sum over settings and integrate the indicated band pair over that interval. The estimate uses no asymptotic rate assumption.

**Gapped comparison.** If all $|D_{mn}|\ge\Gamma>0$ in the instrument, then at every time

$$
\sum_a P_a(T)\le
\frac{4\lambda^2 r(d-r)c^2}{\Gamma^2}.
$$

Indeed $`\|H_a\psi(T)\|=|\lambda|\|w_a\|`$ because the unitary evolution commutes with its Hamiltonian. Removing the interaction costs at most the same norm. The free part has norm at least $\Gamma\sqrt{P_a(T)}$. Therefore sufficiently large finite $T$ followed by sufficiently small nonzero $|\lambda|$ separates a crossing from a specified gap. No positive lower bound on the gap means no uniform duration here. The displayed sums are sums of probabilities across runs. Random uniform settings give their average. Arbitrarily weak coupling can require arbitrarily many repetitions to resolve a difference.

## 3. The sharp small-signal coefficient

On the continuum suppose finitely many interior roots, each simple with a continuously differentiable dispersion nearby, and no endpoint roots. Along $T\to\infty$ with $0<|\lambda|=T^{-3/2}$ in these units,

```math
\lim \frac{\sum_a P_a(T)}{\lambda^2T}
=\sum_{m,n,k_*}\frac{1}{|D_{mn}'(k_*)|}.
```

Replacing $b_a$ by 1 costs at most $|\lambda|^3c^3T^3/6$ in pair norm, negligible compared with $|\lambda|\sqrt T$. After summing over settings the squared leading term divided by $\lambda^2T$ integrates the kernel $`T\,\mathrm{sinc}^2(DT/2)/(2\pi)`$ in $dk$, where $\mathrm{sinc}(x)=\sin(x)/x$. This kernel has unit integral in $D$ by Parseval and vanishing mass away from zero. Change variables at each root. The same argument for one setting weights each root by the squared matrix element when continuous there. This is a controlled joint limit. It says nothing about complete loss at fixed coupling and infinite time.

## 4. What charge can hide exactly

Take two species with pencil

```math
I\otimes(k\sigma_z+\sigma_x)+b\,\tau_z\otimes I,\qquad
Q=3/4,\quad b=3/4.
```

The lowest crossed pair has energy $\sqrt{1+(k+Q)^2}+\sqrt{1+k^2}-2b$. Its minimum is $`\sqrt{4+Q^2}-2b<Q`$. It crosses $Q$ at $k=0,-3/4$ with slopes of magnitude $3/5$. Every species-preserving vertex misses both roots. In fact if the shift is a multiple of a conserved species charge, all neutral preparations and operations in a fixed charge sector see only a common phase from it. No experiment confined to that sector distinguishes the shift. This is exactly why conserved shifts need separate treatment.

Allowing species exchange changes the answer. The summed continuum coefficient is $10/3$. For $M=\tau_x\otimes I/2$ alone the spin overlap squared before the factor $1/4$ is $1/10$ at both roots, giving coefficient $1/12$.

The [finite calculation](rate.py) uses the 16 Pauli products divided by two, $I=[-1,1/4]$, spacing $1/64$, $T=32$, $\lambda=1/16$. Removing the shift gives a gap $\sqrt{4+Q^2}-Q$. The single-root lower bound is 0.01247 and the gapped upper bound 0.00655. Numerical autonomous evolution gives the following sums.

| Shift | Eight preserving settings | Eight changing settings | All |
|---|---:|---:|---:|
| 0 | 0.001291 | 0.001291 | 0.002583 |
| 3/4 | 0.001291 | 0.417589 | 0.418881 |

The script uses a degree-24 exponential Taylor step of length $1/2$. With Hamiltonian norm below 4.5 the accumulated step remainder in exact arithmetic is below $10^{-13}$ by the unitary integral remainder and telescoping. The numerical check also monitors norm drift.

## 5. Nonzero interaction with an exactly stable dressed wave

Even without a species restriction, a particular conversion vertex can have a zero at resonance. For background see [Longhi's single-level example](https://arxiv.org/abs/quant-ph/0612152). Here is a direct construction for the present pencil. Take one crossing with detunings of both signs. Choose a unit pair vector $z$ with $\langle z,Dz\rangle=0$ by weighting two packets on opposite sides. Set $w=Dz$. The interaction is nonzero. Yet the vector $(1,-\lambda z)$ is an exact zero eigenvector of $H$ relative to the bare wave energy, embedded in the continuum. Starting with this dressed state gives no decay. Starting with the bare wave, the stationary weight $Z=1/(1+\lambda^2)$ implies at every time, for $|\lambda|\le1$,

$$
P(T)\le1-(2Z-1)^2=4Z(1-Z).
$$

This follows by bounding the survival amplitude from below by the stationary contribution minus the rest. This tuned form factor lies outside the constant complete menu. Bare transient signals can still be observed. The construction rules out inferring instability merely from an open channel and a nonzero autonomous coupling.
