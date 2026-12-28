# Put the clock's energy into the calculation

**Daniel John Murray · The Bounded Observer · R317 · Mathematical model for review**

[Guide](README.md) · [Full spectrum](Spectrum.md) · [Travelling waves](Waves.md) · [Finite spin alternative](Spin.md) · [Algebra](Coupled.lean) · [Numerical check](coupled.py) · [Output](coupled.txt)

We give each magnetic face three internal oscillations. They have periods and zero-point energies, and they can exchange energy with the field. We include them in the same Hamiltonian used to find both the wave speeds and the vacuum energy.

**Result.** Their motion recovers the harmonic mean that removes the polarization split of R316. Their fluctuations leave a calculable negative vacuum response to a varying clock rate. For every fixed positive clock frequency this rule fails the pure-clock test. It also fails the longitudinal and shear tests of R314. Treating the clocks as instantaneous overestimates the magnitude of the pure-clock effect.

## 1. One microscopic rule

Use a periodic cubic lattice of $L^3$ sites, $L>2$, unit step and $\hbar=1$. Put the vector potential on links, write $b$ for its oriented face curl and use the row space of the curl for the physical potential and conjugate electric momenta. This fixes harmonic flux to zero and removes gradients. Each vertex has a positive clock rate $N_v$ in coordinate time, three positive lengths $a_{iv}$ and volume $V_v=\prod_i a_{iv}$. For a link along direction $i$ or face normal to it define

$$
 p_v=\frac{1/V_v}{\sum_u 1/V_u},\quad
 \mu=\sum_v p_v N_v,\quad
 l=\frac{\bar a_i^2}{\prod_j\bar a_j}.
$$

The sums are over the vertices of that cell. Bars denote arithmetic means. The R314 rule multiplies each electric or magnetic square by $l\mu/2$. Keep the electric rule. Inverse-volume weights are available from one choice of reversible transfer. Neither that choice nor a cubic lattice follows from a finite memory premise.

For each face take a real orthogonal matrix $O$ with first column $s_v=\sqrt{p_v}$. Write

```math
 A=O^\top\mathrm{diag}(N_v)O=
 \begin{pmatrix}\mu &d^\top\\d&M\end{pmatrix}.
```

Give the three complementary directions canonical pairs $[Y_r,Z_t]=i\Omega\delta_{rt}$, with $\Omega>0$. Different faces commute. Use the following face Hamiltonian.

```math
 H_f=\frac12
  \begin{pmatrix}\sqrt l\,b\\Y\end{pmatrix}^{\!\top}
   A\begin{pmatrix}\sqrt l\,b\\Y\end{pmatrix}
   +\frac12 Z^\top M Z .
```

This energy is positive for positive rates. An orthogonal change of the three columns acts on both $Y$ and $Z$ and leaves the spectrum invariant. We consider static sources. For time-dependent frames a basis change can add a generator. At constant $N$ the cross term vanishes, and the extra modes have frequency $\Omega N$. There are nine per lattice site. At flat unit rates and lengths the energy per site is $e_L+9\Omega/2$ where $e_L$ is the photon contribution.

At fixed lengths the Hamiltonian is linear in the lapse, a sum over vertices of $N_v$ times positive squares. Placing the variables only on magnetic faces, the frequency scale and the assignment of lengths are physical inputs.

## 2. A clock that can actually be read

For a face spanning two layers with rates $a,b_0$, let $p$ be the total probability of the first layer. Within each layer choose a unit vector perpendicular to its part of $s$. These two internal modes have no linear coupling to the field. They retain frequencies $\Omega a$ and $\Omega b_0$ even when the third mode interacts. Their one-excitation states form a two-state clock. An equal superposition followed by a projection back onto that superposition gives probability

```math
 \cos^2\!\left(\Omega(a-b_0)t/2\right).
```

Selecting an initial phase, preparing the excitation, timing its interrogation and reading out the relative phase still require resources. The calculation of the energy of empty space uses the ground state, which by itself shows no moving hand.

The remaining mode has coefficient $\nu=(1-p)a+p b_0$, coupling of squared magnitude $`d_*^2=p(1-p)(a-b_0)^2`$ and $\mu=p a+(1-p)b_0$. Thus $`\mu\nu-d_*^2=ab_0`$. Solving its forced oscillator equation at frequency $\xi$ gives the magnetic multiplier

```math
 l\left[\mu-\frac{\Omega^2\nu d_*^2}{\Omega^2\nu^2-\xi^2}\right].
```

At zero frequency it reduces to $l/(p/a+(1-p)/b_0)$. In general minimizing the three $Y$ coordinates gives $l(\mu-d^\top M^{-1}d)=l/(\sum p_v/N_v)$ by the first entry of $A^{-1}$. This determines a static stiffness. Substituting it into a quantum energy calculation discards oscillator fluctuations.

For pure lapse variation the spanning faces acquire the harmonic mean. The [Bloch calculation](Waves.md) establishes the propagation result and shows where the slow-clock limit changes it.

## 3. Including all the modes

At first coordinate $j$ put $f_j=\sqrt2\cos(kj)$ with $k=2\pi/L$. Take

$$
 N=1+P f,\qquad a_i=1-q_i f,\qquad
 (q_1,q_2,q_3)=(x,y,z),\qquad S=x+y+z,\qquad g=\sin^2(k/2).
$$

Use the quadratic part of the energy per site in these four amplitudes, subtracting the corresponding quadratic part at uniform $f=1$. Write $\Delta E_{\rm old}$ for the unaugmented field and $\Delta E_{\rm full}$ for the coupled system. Keep the oscillator zero-point energies in both experiments. For reciprocal momenta $p$ define

$$
 \omega_p=\left(\sum_i4\sin^2(p_i/2)\right)^{1/2},
 \qquad e_L=\langle\omega\rangle_L,\qquad
 K_L(\Omega)=\left\langle\frac{\omega\Omega}{\omega+\Omega}\right\rangle_L .
$$

The average includes the zero summand and divides by $L^3$. Then

$$
 \boxed{\Delta E_{\rm full}-\Delta E_{\rm old}
   =-g\left[\Omega P S+\frac{P^2}{3}K_L(\Omega)\right].}
$$

**Direct term.** Write $c=(Y+i Z)/\sqrt{2\Omega}$. The free internal part is $`\Omega c^\dagger M c+\Omega\,\mathrm{tr}(M)/2`$. The number-preserving term annihilates the flat vacuum for every $M$. The trace equals $\sum_v N_v-\mu$. Expansion gives

$$
 \mu=1+P\bar f+P S\left(\overline{f^2}-\bar f^2\right)+O(3).
$$

The mean within-face variance is $g$ for each of the two spanning orientations and zero on the other. All variances vanish for a uniform profile. This gives $-g\Omega P S$. When $P=0$ the extra modes are independent of the lengths to all orders.

**Transition term.** The first variation of the cross term creates one photon and one internal excitation. It cannot interfere with the two-photon transition of the original field. The squared length of $d$ is $\sum p_v N_v^2-\mu^2$ by orthogonality, with quadratic part $P^2(\overline{f^2}-\bar f^2)$. A spatial amplitude alone creates no such transition. Excitations on different faces are orthogonal. The squared ground-to-first matrix element of a coordinate $Y_r$ is $\Omega/2$.

For one magnetic component at a fixed face the sum of squared photon matrix elements with an arbitrary scalar weight $u(\omega_p)$ is $\langle\omega u(\omega)\rangle_L/3$. For momentum $p$ each polarization contributes $\omega_p/(2L^3)$ times its squared projection onto that component after crossing with the unit momentum. The sum of those projections squared is $1-n_i^2$ with $n$ the unit sine momentum. Cubic symmetry replaces that factor by $2/3$ in the sum. Use $u(\omega)=1/(\omega+\Omega)$ in the second-order denominator. Summing the two spanning orientations gives $-gP^2 K_L/3$. Degeneracy of positive excited levels is harmless because the entire excited subspace is summed.

The physical flat ground state at fixed size is isolated. Equivalently one may differentiate the trace of the positive square root of the full frequency matrix. [Independent finite tests](Spectrum.md) use that second route, including frequencies coinciding with photon levels.

## 4. Checks before changing any parameters

The frequency bounds $0\le\omega\le\sqrt{12}$ give

```math
 0<\frac{\Omega}{\sqrt{12}+\Omega}\,e_L
 \le K_L(\Omega)<\min(e_L,\Omega).
```

Each positive summand is strictly increasing in $\Omega$. On taking the limit $L\to\infty$ use $e,K$ for the corresponding Brillouin-zone integrals. The original pure-lapse transition is $o(k^2)$ for the centred rule. For completeness, its two-photon polarization amplitude at momenta $p,k-p$ has norm bounded by a constant times $k^2/\max(\omega_p,\omega_{k-p})^2$. Without averaging, the amplitude in transverse frames is proportional to $1+n\cdot n'$ with $n,n'$ the unit sine momenta. Their unnormalized sum has magnitude at most $k$. Centred averages change the amplitude by $O(k^2)$. The second-order energy summand has the frequency factor $\omega_p\omega_{k-p}/(\omega_p+\omega_{k-p})$. Summing shells from the first nonzero grid scale gives $O(k^4(1+\log L))$. Zero-frequency pairs are omitted.

Thus the new pure-lapse coefficient divided by $k^2$ approaches $-K(\Omega)/12$. At $\Omega=1$ this is about $-0.05793$. The instantaneous harmonic replacement of R316 would give $-e/12$, about $-0.19897$. The static comparison with an Einstein term requires zero because the lapse-only curvature integral is a divergence on a periodic domain. The lapse-only result could approach zero by making $\Omega$ vanish with increasing size. That also moves the response time outwards. It changes the microscopic parameter and requires a new order-of-limits check for the photons.

For the remaining directions use the R314 analytic coefficients as inputs. In its notation $I$ is the common value $x=y=z$, and $h$ means $y=-z=h$ with $x=0$. The target is $\mathcal B[P(y+z)-yz]/2$. After division by $k^2$ the changes are

| Coefficient | Original, approximately | Added by clock | Target |
| --- | ---: | ---: | ---: |
| $P^2$ | 0 | $-K/12$ | 0 |
| $PI$ | 0.59690 | $-3\Omega/4$ | $\mathcal B$ |
| $I^2$ | −0.29845 | 0 | $-\mathcal B/2$ |
| $Px$ | 0.15709 | $-\Omega/4$ | 0 |
| $x^2$ | −0.15444 | 0 | 0 |
| $h^2$ | −0.14379 | 0 | $\mathcal B/2$ |

The exact original mixed coefficients are $e/4$ for $PI$ and $e/12-J/4$ for $Px$, where $J$ is the positive mean of $\cos^2(p_1/2)(4\sin^2(p_2/2)+4\sin^2(p_3/2))^2/\omega_p^5$. The difference $[Px]-[PI]/3=-J/4$ survives every choice of clock frequency. Choosing $\Omega$ about 0.62836 to cancel $Px$ would leave $PI$ near 0.12563 while $I^2$ still demands $\mathcal B$ near 0.59690. This is a diagnostic of failure. No choice of calibration of this form fixes the spatial terms.

**Energy convention.** Normal ordering the internal modes against their instantaneous uncoupled vacuum would erase the term $-g\Omega P S$. This changes a geometry-dependent energy while preserving the fixed-geometry excitation frequencies. It leaves the pure-lapse cost and the spatial failures. A physical principle for the total energy, including all sectors, is required before identifying any one such calculation with gravity.

## 5. Where the finite description stops

Only the zero- and one-excitation states of the internal triple enter the displayed vacuum correction. Compress each triple to their four-dimensional span, keeping the original operator products before projection. The ground matrix elements and all first-order images of the flat vacuum are unchanged. The compressed Hamiltonian reproduces its quadratic energy coefficient exactly. For this purpose even the total flat excitation sector can be capped at two, since the Hamiltonian is quadratic. That last cap is global and does not realize exact local canonical commutation relations in finite dimension.

Two qubits can therefore encode the relevant four internal levels per face for this vacuum test. That does not establish an exact finite description of a travelling field under arbitrary excitations. [Spin](Spin.md) studies what a genuinely two-level alternative can do, including a correlated second-order term that escapes the pure-lapse conclusion. We have supplied the lapse profiles, calibration and geometry. The model gives dynamical meaning to their readings, leaving their physical origin open.
