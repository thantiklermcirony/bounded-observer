# When the energy of the program gravitates

**Daniel John Murray · The Bounded Observer · R188 · Homogeneous completion of a programmed alternative**

[Guide](README.md) · [Finite clock](Autonomy.md) · [Two probes](Witness.md) · [Arithmetic](guard.py) · [Transcript](guard.txt)

The programmed apparatus in [Autonomy](Autonomy.md) is positive and finite. Can it still give the requested answer when its own clock, memory and interaction energies all enter the gravitational constraint? In one homogeneous family the answer is yes, even with a fixed nonzero ratio of the energy range to the background scale. We show how to distinguish the two prescriptions on **fresh probes** at the very same readout.

## 1. Start with one source

Use the current, density coordinate and flat constraint of [R186, sections 1–3](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R186/Main.md). Let $`x=(n_*/n)^{1/3}`$. Reserve $y_i$ for the three conserved source labels called $x_i$ in Autonomy. Treat the device as one composite internal mode, with matter operator

```math
 M(x)=\frac{N E_0}{x}\left(I+\frac{2}{A}E\right),\qquad
 A=\frac{2N}{\hbar}\sqrt{\frac{E_0}{\kappa n_*}},\qquad
 -\frac{\kappa n_*}{4Nx}p_x^2+M(x)=0 .
```

Here $E=H(y)+D$ is dimensionless. $H$ includes the positive offset, the projected clocks, all register terms and the control interactions. $D$ is zero or the energy of two additional probes. Use $0\le E\le RI$ and $A=64R$. One may set $N=1$ for the composite. A microscopic fluid with this internal Hilbert space is an input. One actual particle is not known to realize this continuum description. In each energy sector $\rho$ scales as $n^{4/3}$, so $p=\rho/3$ and the frozen derivative is $1/3$. This uses constant material coefficients in the density coordinate. The same scaling is assumed on **every** energy, including the large reference energy of the finite clock.

The comparison is over a density advance $T=3/2$. The spectral generator, dropping the common scalar $A$, is

$$
 f_A(E)=\sqrt{A^2+2AE}-A .
$$

The mean prescription gives generator $`f'_A(\langle E\rangle)E`$ up to a scalar per preparation. The mean is conserved. Both prescriptions include the apparatus. The spectral rule is also an exact forward solution of the constant-coefficient second-order equation with zero ordering term and positive root data. There are no switched junctions in $x$. Preparation, choice of branch and reading at a specified density are inputs. Conditional states here use the usual quantum probabilities with normalized sector amplitudes at preparation.

## 2. From a clock interval to a spectral estimate

Let $\Omega$ be the finite blank apparatus including its clock packets. The desired three-label phase is $g(y)=\exp(i\phi(\sum y_i))$ from [Rigidity](Rigidity.md). Let $H_c$ consist of the three free compressed clock translations and the **same** offset as $H$, acting trivially on the registers. The estimate in Autonomy with error budget $\delta$ gives, uniformly in the labels,

```math
 \|e^{-itH(y)}\Omega-g(y)e^{-itH_c}\Omega\|\le\delta
 \qquad (1\le t\le2).
```

The interval matters. An agreement at one time would be insufficient. Commuting probe energies can multiply both sides by $e^{-itD}$. The same estimate holds on source and probe superpositions by orthogonality of sectors.

For the mean prescription the effective time is $T/\sqrt{1+2\langle E\rangle/A}$, inside $[5/4,7/4]$. All components in one preparation share that time. The reference clock packet can depend on the preparation through the rate. The reference three-label operation still factors out. In particular a coherent label comparison within each run sees the intended phase to the stated vector tolerance. The two fresh probes remain a product under the reference mean evolution.

For the spectral rule the time is not a single scalar. The following estimate applies to any such finite device. Put $I=[5/4,7/4]$. For every integer $n\ge2$ and $R\ge192 n$,

```math
 \boxed{\displaystyle
 \|e^{-iT f_A(H+D)}\Omega-
       g(y)e^{-iT f_A(H_c+D)}\Omega\|
 \le\frac{R\delta}{2\pi}+512\,2^{-n}.}
```

The blank in this formula may include any fixed probe state. Both energy spectra must lie in $[0,R]$. The comparison keeps the **same** final free-clock state for all labels at a given probe energy. Its clock and probes may remain mutually entangled. This is a conclusion about the read interval. It does not assert that the backreacting clocks complete an exact cycle.

### Proof of the estimate

Let $F(v)=T f_A(Rv)/R$. Take the indicator of $[-1/2,3/2]$ and convolve with $n$ probability boxes each of width $1/n$ centered at zero. Call the result $\chi$. It is supported on $[-1,2]$, equals one on $[0,1]$, has integral 2 and satisfies $`\|\chi^{(r)}\|_1\le2(2n)^r`$ for $r\le n$. Each derivative of one box costs $2n$ in total variation.

On the energy range the following Fourier representation is exact,

```math
 e^{-iT f_A(E)}=\int_{\mathbb R} b(t)e^{-itE}\,dt,\qquad
 b(t)=\frac R{2\pi}\int \chi(v)e^{iR(tv-F(v))}\,dv .
```

It is scalar Fourier inversion applied to each eigenvalue. On $I$, $|b|\le R/\pi$. Outside $I$ put $d_t=\mathrm{dist}(t,I)$. On the complex disk of radius $1/2$ about any $v\in[-1,2]$,

$$
 |F'-3/2|\le(3/2)[(1-5/64)^{-1/2}-1]<1/12.
$$

Indeed $F'=(3/2)(1+v/32)^{-1/2}$ and the binomial series gives the bound. Thus $u=(t-F')^{-1}$ has modulus at most $6/(1+d_t)$ there. Cauchy estimates give $`\sum_{r\le n}4^{-r}\|u^{(r)}\|_\infty/r!\le12/(1+d_t)`$.

In the analogous weighted sum of $L^1$ derivative norms, multiplication by $u$ costs that same factor by the product rule. Differentiation with one fewer retained order costs at most $4n$. The initial sum for $\chi$ is at most $2e^{n/2}$. Integrating by parts $n$ times uses the operation $a\mapsto (ua)'$ at each step and a factor $R^{-1}$. Compact support removes boundary terms, or the calculation can use weak derivatives. Consequently

```math
 |b(t)|\le\frac R\pi\left(\frac{96 n}{R(1+d_t)}\right)^n,\qquad
 \int_{\mathbb R\setminus I}|b(t)|\,dt
 \le\frac{2R}{\pi(n-1)}\left(\frac{96n}{R}\right)^n\le256\,2^{-n}.
```

The final bound uses the maximum at $R=192n$. This also justifies ordinary absolute inversion. Apply the original $\delta$ comparison inside $I$ and the trivial difference 2 outside to get the result. The Fourier integral is a proof technique. No controlled time translations are added to the experiment.

**A readiness check.** Throughout $I$ the unprojected first clock in Autonomy lies inside its readiness arc. Projection and normalization cost at most $2\eta$ in vector norm, with $\eta\le\delta/(16B)$ there. Applying the same integral to the free clock and the square root of the failure effect bounds the reference failure amplitude by $`R(2\eta)/(2\pi)+256\,2^{-n}`$. Add the displayed comparison error for the actual clock. This possible test and reading the free clock energy need not commute. Use separate launches for the two measurements.

## 3. Sizes and what is held fixed

For desired vector accuracy $\epsilon\le1$ take $n=\lceil\log_2(4096/\epsilon)\rceil$ and the apparatus of Autonomy built at a smaller $\delta$. With its integer shift $C$ take $R=38 C$. Since $`6\pi C<R/2`$, this leaves space for the probes. Use $\delta\le\epsilon/(2R)$ and $R\ge\max(600,192n)$. The second restriction can always be met by enlarging the range. The first can be met by decreasing $\delta$ by factors of two until it holds. The resulting error is below $\epsilon$.

| Vector budget | Internal clock cutoff per sign | Range $R$ | Background $A$ |
|---|---:|---:|---:|
| $10^{-3}$ | 11,538,045,072,210 | 438,445,782,785,618 | 28,060,530,098,279,552 |
| $10^{-6}$ | 13,299,089,355,479 | 505,365,474,629,332 | 32,343,390,376,277,248 |

[The arithmetic](guard.txt) gives sufficient sizes from conservative estimates. No large device was simulated. Asymptotically $\delta=\epsilon^2$ suffices for small enough $\epsilon$ because $C=O(L\log L)$ with $L=\log(1/\delta)$. The source exposure of the underlying autonomous program stays $O(\log(1/\epsilon))$ in its own time units. The lower bound of Rigidity is for affine Hamiltonians. The reduced generator after the square root is no longer affine, so no lower bound for the gravitational prescription is inferred here.

The estimate does not take the background infinitely large **relative to** the clock. The free mean $3\pi C$ already contributes a fraction $6\pi/(64\cdot38)$ of the reference matter energy. In the finite blank state the expectation differs by at most $4B\eta$ in dimensionless energy before multiplying by $2/A$. The family does change the background scale and internal complexity with accuracy. Its arbitrary couplings and synchronization remain inputs.

## 4. The distinction survives outside the program

Append $D=d(n_1+n_2)$ with $d=+\sqrt{\pi A/T}$. The numbers above satisfy $`2d<R/2`$. Under the spectral rule the reference comparison state has the free energy $H_c$ in place of $H$. Read $H_c$ for the [two-probe witness](Witness.md). In the reference state its score exceeds 0.994. In the actual state it differs by at most $2\epsilon$ since the witness has norm at most one. Charge this $2\epsilon$ to the 0.03 total bias budget if applying that decision design. With $\epsilon=0.001$ the rest of the budget is 0.028. Both qubits are outside the program, and each read uses all bins. Under the mean rule the probes factorize exactly, even when $H_c$ does not commute with the internal program.

There are two different statements here. A measurement of the **full** apparatus energy $H$ in the witness paper gives its exact result without the program estimate. The calculation above instead permits a measurement of the **free clock sum** during the completed program, with a controlled error. A calibrated sum of clock energy readings suffices in the latter comparison. The free clock energy can be read separately from the program labels. The same unitary device can therefore imitate the original phase and still allow a conditional test of how its own matter energy gravitates.

The graph describes internal controls of one homogeneous system. No inference about spacelike signaling or a local metric outside the cell follows. The energy used to prepare and independently measure the probes, the physical realization of the large internal space and the compatibility of the constraint with local gravity are unresolved. The passive probe assumption is the next physical dependency.

**A calibration limit.** For the two sufficient sizes above, the single-probe phase near the low end of the spectrum is about 364 million and 390 million radians. If the entire 0.05-radian allowance is used for a repeatable time error alone, the corresponding relative errors are around $1.37\times10^{-10}$ and $1.28\times10^{-10}$. These limits apply to this readout and these large designs. [Two local readings](Blind.md) remove this precision requirement for a fixed offset in these two examples. Fluctuations between runs remain consequential.
