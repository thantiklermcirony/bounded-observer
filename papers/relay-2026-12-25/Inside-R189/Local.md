# Two closed energy transfers can communicate through curvature

**Daniel John Murray · The Bounded Observer · R189 · A local comparison**

[Guide](README.md) · [Exact arithmetic](local.py)

Give two laboratories equal total energy in the two alternatives of each experiment. Move energy around **inside** each laboratory. Can gravity communicate which alternative was chosen? In a specified linearized quantum field the answer is yes. An energy monopole comparison misses the effect. A tidal comparison sees it. A single rotation turns the interaction off at **all frequencies**, keeping each individual laboratory's vacuum noise fixed.

| Configuration | Prediction in the model below |
|---|---:|
| Both axes along the separation | Two-pointer score above 0.99977 |
| Second axis perpendicular | Within 0.00267 of $-1/\sqrt{2}$ |
| Squared direction cosine $1/3$ | Connected score exactly zero |
| No causal contact during the ideal pulses | Directed responses exactly zero |

The first three rows include two finite clocks and autonomous readout. There is no direct inter-laboratory term in the Hamiltonian. The field has infinitely many modes. **This is a competing mechanism for a high score of the R188 type.** The probes are degenerate here and explicitly coupled to curvature. R188's isolated, additive, nondegenerate probes and its homogeneous density clock describe a different experiment. The calculation supplies neither the R188 square root nor evidence that nature selects it. It gives a way to tell a spatial effect from a comparison which only knows total energies.

## 1. What a closed redistribution can source

Use $c=\hbar=1$, Minkowski spacetime and the quantized vacuum field of linearized Einstein gravity as inputs. The distance $d$ and direction $e$ between fixed centres are supplied. Within a ball of radius $`a<d/2`$, let $q$ be a nonnegative, radial, normalized compact profile. Translate it to each centre. For a unit axis $n$, put $D=Q z f(t)q(\mathbf x)$, with branch $z=\pm1$ and $\partial_n=n\cdot\nabla$. The signed change from a common baseline is

$$
 \Delta T^{00}=\partial_n^2D,\qquad
 \Delta T^{0i}=-n_i\partial_t\partial_nD,\qquad
 \Delta T^{ij}=n_i n_j\partial_t^2D.
$$

Both conservation equations $\partial_\mu\Delta T^{\mu\nu}=0$ hold identically. By parts, the change in total energy, momentum and energy dipole is zero at each time, and

```math
 \int x_i x_j\Delta T^{00}\,d^3x=2Q z f(t)n_i n_j .
```

There is a general reason to check the dipole. For an isolated symmetric conserved stress the time derivative of this dipole equals the total momentum. Equal initial dipoles and momenta leave no varying difference in dipole. Omitting the recoil or the reservoir can manufacture a lower multipole.

These signed changes do not require negative total density. For smooth enough profiles a common static dust density bounding $`|\Delta T^{00}|+2|\Delta T^{0i}|_{\rm vector}+\|\Delta T^{ij}\|_{\rm op}`$ pointwise suffices for the dominant energy condition. Contract with any two future causal vectors and bound each spatial part by its time component. One radial envelope works for both orientations. This is a conserved continuum source to linear order. A constitutive material equation, stability under its own gravity and a mechanism that realizes this prescribed redistribution remain separate questions.

Integration by parts in the linear coupling $\frac12\int h_{\mu\nu}\Delta T^{\mu\nu}$ gives $-\int D R_{0n0n}$, with $R_{0n0n}=\partial_t\partial_n h_{0n}-(\partial_n^2h_{00}+\partial_t^2h_{nn})/2$. Thus the effective detector couples to a *local curvature*. We use its free-field interaction representation below. In the covariant conserved-source comparison the extra contact terms have no cross support between the balls. To check this, write $\alpha_i=n_i\cdot\mathbf k$. The conserved-source numerator, up to the common normalization, is

```math
 N(u)=(u\,n_A\cdot n_B-\alpha_A\alpha_B)^2
 - (u-\alpha_A^2)(u-\alpha_B^2)/2 .
```

This follows by contracting the two stresses and subtracting half their trace product. At $u=|\mathbf k|^2$ it is the transverse traceless contraction times $|\mathbf k|^4$. Dividing $N(\omega^2)-N(|\mathbf k|^2)$ by $\omega^2-|\mathbf k|^2$ leaves a polynomial, hence a contact distribution. The transverse traceless projector by itself is spatially nonlocal.
 One-body shifts from a static background must be calibrated. For a slow aligned source the Newtonian cross energy is $-GQ^2z_Az_B f_A f_B\partial_d^4(1/d)=-24GQ^2z_Az_B f_A f_B/d^5$. The corresponding force scales as $d^{-6}$. The next calculation keeps the travel time.

## 2. An exact causal and angular kernel

Normalize the transverse traceless (TT) action as $\int[(\dot h_{ij})^2-(\nabla h_{ij})^2]/(64\pi G)$. Set

```math
 F_i=Q\int q_i(\mathbf x) R_{0n_i0n_i}(\mathbf x)\,d^3x
     =a(g_i)+a^\dagger(g_i),\qquad
 R_{0n0n}=-\ddot h^{TT}_{nn}/2.
```

Use free evolution for $F_i(t)$. On a plane wave of frequency $\omega=|\mathbf k|$, the TT projector contracted with four copies of $n$ is $(1-(\hat k\cdot n)^2)^2/2$. Thus for $n_A=n_B=e$, the retarded commutator $i[F_A(t),F_B(s)]$ at $u=t-s>0$ follows by applying

$$
 4\pi GQ^2(\partial_e^2-\partial_u^2)^2
 \quad\text{to}\quad
 \frac{\delta(u-r)}{4\pi r}.
$$

Indeed the mode normalization contributes $32\pi G$, two curvature insertions give $\omega^4/4$, and the projector supplies the factor $1/2$ and angular polynomial. On the axis the spatial derivatives are ordinary radial derivatives. Away from coincidence the point kernel is exactly

$$
 G Q^2\left[
 \frac{24}{d^5}\delta(u-d)+\frac{24}{d^4}\delta'(u-d)
              +\frac{8}{d^3}\delta''(u-d)\right].
$$

For the finite profiles, average this formula with $u$ replaced by $u-v$, where $v$ is the sum of two independent axial coordinates drawn from $q$. To check this rule, average $\delta(u-r)/r$ over a spherical shell of radius $`b<d`$. Substituting $r^2=d^2+b^2-2db\cos\theta$ gives the uniform distribution on $[d-b,d+b]$ divided by $d$. This equals the time shift by one coordinate of the shell. Apply the result twice, then differentiate. No effect arrives before $u=d-2a$.

**Angular zero.** Keep $n_A=e$ and set $\mu=e\cdot n_B$. Multiply the entire cross kernel by

$$
 P_2(\mu)=\frac{3\mu^2-1}{2}.
$$

This result also holds for the positive-frequency two-point function at each frequency. After contracting the A indices and integrating over wave directions, the remaining rank-two tensor is trace free and invariant under rotations about $e$. Hence it is proportional to $ee^{\mathsf T}-I/3$. Divide the contraction by its aligned value, or directly use this tensor form where the aligned coefficient vanishes. The individual spectra remain unchanged by rotation.

At $\mu^2=1/3$, the one-particle spaces spanned by **all** free time translates of $g_A$ and $g_B$ are orthogonal. They reduce the free evolution. The vacuum Fock space factors over those spaces and their complement. The two local Hamiltonians below therefore act on separate factors even with finite clocks. Independent launches give exactly independent pointer outcomes. This proves the zero for the connected score, formed by subtracting the product of means in each correlation. It does not require a slow pulse or a small coupling. A nonspherical form factor, off-axis A, additional interactions, a nonvacuum correlated input or a tensor background can break the null.

## 3. The measured response and radiation

First give the two pulses fixed offsets. Prepare $|+x\rangle_A|+x\rangle_B$ and vacuum, with interaction $\sum_i Z_i f_i(t)F_i(t)$. Define

```math
 K_{A\leftarrow B}=\int_{t>s} f_A(t)f_B(s)i[F_A(t),F_B(s)]\,dt\,ds,\qquad
 \alpha_i=-i\int f_i(t)e^{i\omega t}g_i\,dt,\quad N_i=\|\alpha_i\|^2 .
```

In each pair of signs the commutator is a scalar. Time-ordering the displacement operators therefore gives, up to a common phase,

$$
 e^{iz_A z_B(K_{A\leftarrow B}+K_{B\leftarrow A})/2}
 |z_A\alpha_A+z_B\alpha_B\rangle .
$$

The overlap of the field states matters for causality. With the inner product conjugate linear in the first slot, $`2\,\mathrm{Im}\langle\alpha_B,\alpha_A\rangle=K_{A\leftarrow B}-K_{B\leftarrow A}`$. Thus the A coherence conditional on $z_B$ is multiplied by $\exp(2iz_B K_{A\leftarrow B}-2N_A)$. In particular

$$
 \langle Y_A Z_B\rangle=-e^{-2N_A}\sin(2K_{A\leftarrow B}),\qquad
 S=-\tfrac12(\langle Y_AZ_B\rangle+\langle Z_AY_B\rangle).
$$

The reverse term uses the reverse kernel. Spacelike separated pulses give zero in this score even though the vacuum has spatial correlations. A deterministic mean field driven solely by the two branch means has no branch-dependent source here and gives zero after local calibration. With trusted measurements of one two-qubit state, every separable mixture obeys $|S|\le1/2$ by the two-component Bloch-vector Cauchy inequality. Measurement choices must have no influence on the state being tested. The finite devices below approximate those measurements with an explicit error. Arbitrary setting-dependent apparatuses need separate controls.

The angular average of the contracted TT projector is $4/15$. Using the measure $d^3k/[(2\pi)^3 2\omega]$ gives

```math
 N_i=\frac{8GQ^2}{15\pi}\int_0^\infty \omega^5
 |\widetilde q(\omega)|^2 |\widetilde f_i(\omega)|^2\,d\omega .
```

Here tildes use ordinary integrals without normalization. Take $f_i(t)=f(t+y_i)$, $f(t)=b((t-2)/T)$, $b(v)=[4v(1-v)]^3$ on $[0,1]$ and zero outside. Write $I_j=\int|b^{(j)}|^2$ for $0\le j\le3$. Parseval and Cauchy give

$$
 N_i\le\frac{8GQ^2\sqrt{I_2I_3}}{15T^4},\qquad
 \langle\alpha_i|\mathcal H_F|\alpha_i\rangle
 \le\frac{8GQ^2 I_3}{15T^5},
$$

where $\mathcal H_F=d\Gamma(\omega)$ is free field energy. For a two-source branch use at most four times the single-source bound by the triangle inequality. Nonzero compact pulses have nonzero radiation in this ideal model since their Fourier transforms cannot vanish throughout the interval near zero where $\widetilde q$ is nonzero. This construction gives no exact return of the field to vacuum.

## 4. A uniform estimate with uncertain clock offsets

From now on measure lengths and times in units of the separation, $d=1$. Take $T=32$, $a=1/8$ and $|y_i|\le\delta=1/16$. Choose $GQ^2=\pi/(96 I_0 T)$. For $`C(s)=\int f(t)f(t-s)\,dt`$ the aligned directed response is exactly

```math
 K_{A\leftarrow B}=24GQ^2\,\mathbb E
 [C(s)-C'(s)+C''(s)/3],\qquad
 s=1+y_A-y_B+v .
```

The minus sign comes from differentiating the pulse at the earlier time. More explicitly $`\int f_A(t) f_B'(t-1-v)\,dt=-C'(s)`$. The only average in this formula is over the spatial profiles. We bound **every** clock offset. In the static approximation $C(0)=T I_0$, giving $\pi/4$. The finite-speed correction has a useful cancellation. Since $C$ is even, $C''(0)=-I_1/T$ and $|C^{(4)}(s)|\le I_2/T^3$ by parts, the leading relative correction is

$$
 \frac{I_1}{T^2 I_0}\left[\frac16-\frac{(s-1)^2}{2}\right].
$$

For $|s-1|\le3/8$ the bracket lies between zero and $1/6$. Taylor's theorem with $m=11/8$ gives

$$
 \left|4K_{A\leftarrow B}/\pi-1\right|\le
 \eta=\frac{I_1}{6T^2 I_0}+
 \frac{I_2}{T^4 I_0}(m^4/24+m^3/6+m^2/6)<0.003127 .
$$

The same holds in reverse. The single-source bound gives $N_i<3.390\times10^{-6}$. The aligned score is at least $1-2N_i-(\pi\eta/2)^2/2>0.99998$. For the perpendicular case the absolute error from $-1/\sqrt2$ is bounded by $2N_i+\pi\eta/4$. More generally, the curve is within $2N_i+|P_2(\mu)|\pi\eta/2$ of $\sin(\pi P_2(\mu)/2)$. At fixed target phase, increasing $T$ and taking $GQ^2$ proportional to $1/T$ makes the relative response error $O(T^{-2})$ and the radiation occupation bound $O(T^{-5})$.

[The calculator](local.py) also integrates the polynomial autocorrelation against the exact projected profile moments for the choice in section 6. With coincident launch offsets it gives $4K_{A\leftarrow B}/\pi=1.00255396946\ldots$. The bound above does not interpolate between sampled offsets.

## 5. Internal preparation and pointers

In each laboratory introduce an **internal** circular clock coordinate $y$ of period $P=48$, with comparison translation $p=-i\partial_y$. Its initial normalized packet is $\delta^{-1/2}\cos(\pi y/(2\delta))$ on $[-\delta,\delta]$ and zero elsewhere. Prepare both spin and pointer in $|0\rangle$. The two laboratories launch independently with the stated synchronization tolerance. At site $i$ use the following fixed terms in the Schrödinger Hamiltonian.

- Multiply $\pi Y/4$ on the spin by the unit-area profile $b(y-1/2)/\int b$. It prepares $|+x\rangle$.
- Multiply $Z_i F_i$ by $f(y)$.
- Multiply $(\pi/2)P_-^{M_i}\otimes X_{\rm pointer}$ by $b(y-T-5/2)/\int b$, with $P_-^{M_i}=(I-M_i)/2$ and the local setting $M_i=Y$ or $Z$. It writes the sign onto the pointer in the computational basis.

Write $B$ for the sum of these terms over both laboratories. The comparison Hamiltonian is $\mathcal H_\infty=\mathcal H_F+p_A+p_B+B$. Its transport equation along $y_i(t)=y_i(0)+t$ gives the preceding pulse problem for each initial offset. The gate gaps exceed $2\delta$. Both preparations finish before either source starts. Both copies start after both sources finish. Discarding clocks averages over their initial offset densities. The pointer signs can be compared at any time in $[T+4,T+5]$ without selecting runs. The sum of the gate norms is below 8 and the integrated norm of their coordinate derivatives at each site is below 12 since $\int b=16/35$.

The comparison translation is unbounded below. The following finite replacement supplies an autonomous positive Hamiltonian. Prepared packets carry the timing resource. There is no clock driving the apparatus from outside after launch. A common preparation epoch, degenerate spin and pointer registers, nearly synchronized launches and the ability to read the resulting records in a time interval are inputs. A stationary initial state of a time-independent Hamiltonian would have stationary unconditioned statistics. This experiment uses coherence across energy sectors and has no cyclic reset requirement.

In particular, the pointer sign need not commute with the complete Hamiltonian during copying. We make no claim of an exactly energy-invariant readout in the sense of the R189 record theorem. Rotation also changes the coupling operator. The comparison changes more than a scalar phase on each block of a single conserved energy.

## 6. Finite clocks and exact energy conservation

Choose $q$ to be the convolution of four normalized uniform balls of radius $a/4$. The single ball transform is $3(\sin w-w\cos w)/w^3$ with $w=\omega a/4$, so $|\widetilde q|\le\min(1,(L/\omega)^8)$ for $L=12/a=96$. The radial integral in section 3 with the time transform omitted then gives

```math
 \|g_i\|^2\le \frac{8GQ^2L^6}{15\pi}(1/6+1/10)\le K^2,\quad
 \|g_i/\sqrt\omega\|^2\le \frac{8GQ^2L^5}{15\pi}(1/5+1/11)\le J^2
```

with $K=10309$ and $J=1099$. Let $\Pi$ keep the Fourier indices $|m|\le M$ of each clock. Use the normalized projection of the initial state. On the projected space take

$$
 \mathcal H_M=\Pi\mathcal H_\infty\Pi+
             (4\pi M/P+4J^2+9)I .
$$

Each field term is infinitesimally bounded relative to $\mathcal H_F$ by the creation and annihilation estimates. This defines a self-adjoint Hamiltonian. In a normalized state the two interaction expectations sum to at least $-4J\sqrt{\langle\mathcal H_F\rangle}$. Completing the square proves positivity including the clock and gate terms. The entire energy distribution of this Hamiltonian is conserved exactly. Oscillator excitations are paid for inside the dynamics. No finite cutoff of the propagating field was made.

**Error estimate.** Put $`t_*=T+5`$, $`U=2Kt_*`$ and let $\mathcal N$ count field excitations. For the ideal transported state $\psi(t)$ throughout $`0\le t\le t_*`$, each initial-coordinate derivative has norm after applying $(\mathcal N+1)^{1/2}$ at most

$$
 D=4\left[(\pi/(2\delta)+12)(1+U)+4KU(1+U)+2K(U^2+2)\right] .
$$

Here are details for this conservative bound. Resolve the spin state into its four signs between preparation and copying. Each coherent amplitude has norm at most $U$, and its offset derivative has norm at most $2K$ from the total variation of $f$. In the scalar time-ordered phase integral the derivative is bounded by $2KU$, using the product of the integrated source norm and its integrated derivative norm. The derivative of a coherent ket is $(a^\dagger(\alpha')-\mathrm{Re}\langle\alpha,\alpha'\rangle)|\alpha\rangle$. The weighted norm of its creation term is at most $`\|\alpha'\|\sqrt{U^4+4U^2+2}`$ by the first two moments of coherent occupation. The scalar phase and normalization terms together cost at most $4KU(1+U)$. The packet derivative has ordinary norm $\pi/(2\delta)$ and the two gates cost at most 12. Sum by triangle over four signs. The same bounds apply to partial pulses and gate intervals.

Parseval in the two coordinates bounds the weighted norm outside $\Pi$ by $r=\sqrt2 P D/[2\pi(M+1)]$. The free terms commute with the projection. Since $`\|B\phi\|\le(4K+8)\|(\mathcal N+1)^{1/2}\phi\|`$, the projected ideal trajectory has residual at most $(4K+8)r$ in the projected Schrödinger equation, omitting the common scalar shift. Integrating this residual and allowing $r$ each for the initial normalization and final discarded tail gives a uniform vector error

```math
 \epsilon\le[2+(4K+8)t_*]r .
```

The sufficient cutoff $`M=26\,367\,502\,593\,514\,935\,114\,662\,400\,000`$ gives $\epsilon<10^{-4}$. This enormous bound proves existence only. Any fixed pointer product changes by at most $2\epsilon$, and so does the average score over the two choices. The finite clock does leak outside the intended intervals. The norm estimate includes that leakage. The angular factorization argument in section 2 is exact for every cutoff and is independent of this estimate.

## 7. What would discriminate the mechanisms?

1. Vary $d$ and the angle with identical energy accounting. A rule depending only on the conserved lab totals has no orientation dependence of its own. Here the pulse duration, delay, smearing and $P_2$ factor are fixed before looking at outcomes. The delayed response, angular zero and reversal of sign together are stronger checks than one large score.
2. Account for other tensor interactions, supports and common fields. A direct coupling can imitate the curve. For a bounded perturbing Hamiltonian with integrated norm $j$, the raw score at fixed readout changes by at most $2j$ by unitary comparison. This bound does not calibrate actual stray fields. Preparing a correlated field or allowing setting-dependent disturbances can also invalidate a separability inference.
3. Distinguish three levels of accounting. The signed continuum redistribution is exactly conserved on the prescribed flat background. The effective detector, field, controls and pointers have exactly conserved total Hamiltonian energy. **We have not derived the detector Hamiltonian from a universal gravitational coupling to the complete stress of those controls and supports.** In particular the large clock energy, recoil, material response, nonlinear gravity, and causal propagation within each extended detector still require a self-consistent matter realization. Treating each ball as a single collective mode only controls causal propagation between the balls. The calculation cannot establish that the required accuracy survives those changes.

For orientation in the literature see [Belenchia and colleagues on the quadrupole and radiation](https://arxiv.org/abs/1807.07015), [Perche, Ragula and Martín-Martínez on gravitational detector couplings](https://arxiv.org/abs/2210.14921) and [local mediation in linearised gravity](https://arxiv.org/abs/2202.03368). These provide context. The finite-clock bounds above are calculations in this particular model. No experimental observation or priority claim is made.
