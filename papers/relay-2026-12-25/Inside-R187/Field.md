# One circuit leaves a phase and no record in the field

**Daniel John Murray · Bounded Observer · R187 · A propagating alternative**

[Guide](README.md) · [Count model](Prior.md) · [Numerical checks](field.py) · [Transcript](field.txt)

Can separated sources acquire the collective quadratic phase of the R186 count experiment through an ordinary field with finite propagation speed, then leave that field carrying no record of the sources?

**Yes.** A periodic elastic field does it in one sound circuit. The phase connecting two footprints starts only when a wave can reach one from the other. One field component already reproduces the full ideal count distribution. More components can reproduce the unitary with its prescribed sign. We give an energy cost, a minimum duration in a fixed coupling class and an exact correction for a massive wave.

Conditional oscillator displacements have established uses in collective spin dynamics, including [Milburn's ion model](https://arxiv.org/abs/quant-ph/9908037). A particularly close precedent is the [multimode transmission line of Schuetz and collaborators](https://arxiv.org/abs/1809.03794), including oscillator return, spin interactions and sensitivity to dispersion. We use a periodic strain action to ask what an observer can conclude from the specific R186 statistic. We make no priority claim.

## 1. A local action and an exact return

Let $x$ run around a ring of length $L$, with wave speed $c$, positive mass density $\rho$ and circuit time $T=L/c$. Each source has a conserved Pauli label $Z_i$ with eigenvalues $z_i=\pm1$. There is no data Hamiltonian during the gate. Let $f_i$ be nonnegative real profiles of integral one, with disjoint supports of lengths $\ell_i$ separated by positive gaps. Take square-integrable first derivatives. Fix real vectors $v_i$ in the space of elastic components and put

$$
 J(x)=\sum_i f_i(x)v_i Z_i .
$$

Use a single-valued periodic displacement $\phi$, coupling length $g$, dimensionless envelope $h$ and pinning frequency $\Omega\ge0$. The action and Hamiltonian are

```math
 \begin{aligned}
 S&=\frac{\rho}{2}\int dt\,dx\,
 \left(|\dot\phi|^2-c^2|\partial_x\phi-g h(t)J|^2-\Omega^2|\phi|^2\right),\\
 H&=\int dx\,\left(\frac{|\pi|^2}{2\rho}
 +\frac{\rho c^2}{2}|\partial_x\phi-g h(t)J|^2
 +\frac{\rho\Omega^2}{2}|\phi|^2\right),\qquad \pi=\rho\dot\phi .
 \end{aligned}                                                     \tag{1}
```

Because the supports do not overlap, the term in $J^2$ contains no direct interaction of different sources. Each footprint is treated as one extended register. The model assumes its conserved label is available throughout that footprint. Preparing the register and distributing the chosen schedule are resources. Causality below concerns the gaps between footprints.

First set $\Omega=0$ and $h=1$ during the interval. Work in a branch $z$ of the registers. Write $`\bar J=L^{-1}\int J\,dx`$. Define the periodic zero-mean displacement $A$ by $A'=g(J-\bar J)$. The Hamiltonian is the free string translated by $A$, plus

$$
 E_{\rm uniform}(z)=\frac{\rho c^2g^2}{2L}\left|\sum_i v_i z_i\right|^2 .
$$

Indeed the remaining uniform strain is orthogonal to every periodic displacement gradient. The shift is a tool for solving the dynamics. No apparatus applies that global displacement.

Quantize with the canonical field commutator and subtract the common free vacuum constant. In a real orthonormal Fourier basis each nonuniform coordinate is an oscillator of mass $\rho$ and frequency $\omega_n=2\pi nc/L$, $n\ge1$, including the sine and cosine modes. Since $A'$ is square integrable, $\sum_r\omega_r^2|A_r|^2$ is finite, hence also the displacement norm $\rho\sum_r\omega_r|A_r|^2/(2\hbar)$. The zero coordinate is free and untouched by the translation. At $T$ every nonuniform free oscillator returns. Consequently for **every** initial state the evolution factorizes,

$$
 U(T)=U_{\rm free}(T)\otimes
 \exp\left[-i\theta\left|\sum_i v_i Z_i\right|^2\right],
 \qquad \theta=\frac{\rho c g^2}{2\hbar}.                             \tag{2}
$$

The field follows its own free evolution with no additional source record. The uniform coordinate may still move. The result can be read at $T$ with the static Hamiltonian left on, or the force can be removed then. The proof uses the entire harmonic spectrum.

## 2. Where the interaction travels

The equation is $\ddot\phi-c^2\phi''+\Omega^2\phi=-c^2g h J'$. For the massless constant pulse the displacement relative to free evolution is

```math
 A(x)-\tfrac12[A(x+ct)+A(x-ct)]
 =-\frac{cg}{2}\int_0^t[J(x+cu)-J(x-cu)]\,du .
```

The apparent global dependence of $A$ cancels. This formula uses only the causal interval. For $\Omega>0$ the mass term is local as well. Iterating the massless retarded solution with additional source $-\Omega^2\phi$ preserves the same cone at each step. On a finite time interval the iterated integrals converge by the factorial bound for time ordering.

Factor the branch evolution into a scalar $e^{-i\Phi_t}$, a displacement and free evolution, in that order. With the constant massless pulse,

```math
 \Phi_t=\frac{tE_{\rm uniform}}{\hbar}
       +\frac{\rho}{2\hbar}\sum_r \omega_r |A_r|^2\sin(\omega_r t),
 \qquad
 \dot\Phi_t=\frac{\rho c^2g^2}{2\hbar}\int J(x)\cdot J(x+ct)\,dx .   \tag{3}
```

The first expression follows by multiplying the oscillator translations with amplitudes $\beta_r$ and $-\beta_r e^{-i\omega_r t}$, where $\beta_r=\sqrt{\rho\omega_r/(2\hbar)}A_r$. Their scalar factor is $\exp[-i|\beta_r|^2\sin(\omega_r t)]$. For the second expression differentiate and use Parseval on $A'=g(J-\bar J)$. The missing constant Fourier term comes from $E_{\rm uniform}$.

For two supports a distance $d$ apart on the ring, the mixed contribution to $\dot\Phi_t$ vanishes before $d/c$. Each direction contributes when a translated footprint meets the other. The **accumulated mixed phase is exactly constant** for $`|t-T|<d/c`$ with the force still on. For binary labels, the self contributions within that interval are common phases. Reading a little early can nevertheless leave a field record.

In an initial nonuniform vacuum the magnitude of the overlap of the field states from two branches is $e^{-\Gamma}$ with

$$
 \Gamma=\frac{\rho}{4\hbar}\sum_r\omega_r|\Delta A_r|^2
       |1-e^{-i\omega_r t}|^2
 \le \frac{|t-T|}{\hbar}\frac{\rho}{2}
                   \sum_r\omega_r^2|\Delta A_r|^2 .
$$

Use $|1-e^{-ix}|^2\le2|x|$. For a coherence differing only at one site, the displacement difference depends on that site alone. The displacement product carries no extra relative phase because each real mode has the same complex factor multiplying its two real shifts. Together with (3) this precludes signalling by changing a distant source before the first wave arrives. Equation (2) by itself would conceal the propagation time.

## 3. Which sign can an observer detect?

Write $S_Z=\sum_i Z_i$. One component with every $v_i=1$ gives $e^{-i\theta S_Z^2}$. The R186 quadratic reference uses $e^{+i\theta S_Z^2}$ with $\theta=1/N$. The initial plus product and the final $X$ measurement basis have real coefficients in the $Z$ basis. The two output states are complex conjugates. **Every ideal bit-string probability and every thinned count distribution coincide.** This statement also applies to conjugating an arbitrary diagonal phase on this same real input with these real measurements.

A calibrated transverse measurement distinguishes the signs in general. For $e^{+i\theta S_Z^2}$ on the plus product,

$$
 \langle Y_i Z_j\rangle=-\sin(4\theta)\cos(4\theta)^{N-2}
 \quad (i\ne j).
$$

Given the other signs with sum $s$, the two amplitudes at $i$ have relative phase $-4\theta s$. Average its sine times $z_j$ over the remaining independent fair signs. Conjugation reverses this answer. At $N=64,\theta=1/64$ the predictions are approximately $-0.05533$ and $+0.05533$. This tests the sign of the one-component construction. It cannot identify the mechanism uniquely.

To obtain the **positive** sign as an operator, use vectors with

$$
 v_i\cdot v_j=N\delta_{ij}-1 .
$$

For example take $\sqrt N(e_i-{\bf1}/N)$ in the $(N-1)$-dimensional subspace orthogonal to $\mathbf1$. Then $|\sum_i v_i Z_i|^2=N^2I-S_Z^2$. Equation (2) yields the required positive sign up to an irrelevant common phase. The result reproduces the quadratic reference. Higher powers of the total label in the full square root are outside this identity.

## 4. The launch energy

For an initially unstrained free field with zero mean gradient and independent registers the added mean energy immediately after turning on unit amplitude is

```math
 E_{\rm load}=\frac{\rho c^2g^2}{2}\sum_i |v_i|^2\int f_i^2\,dx ,
 \qquad
 \frac{E_{\rm load}T}{\hbar}\ge
 \theta L\sum_i\frac{|v_i|^2}{\ell_i}
 \ge\theta\left(\sum_i|v_i|\right)^2 .                               \tag{4}
```

The inequalities are Cauchy–Schwarz and $\sum_i\ell_i\le L$. The first equality counts the local quadratic loading term in (1). It is stored energy. In the lossless protocol the free field energy after complete return and removal of the coupling equals the initial one, so this energy need not be dissipated.

The one-component choice costs at least $\theta N^2$ in (4). For the positive sign impose the **unwrapped** off-diagonal condition $v_i\cdot v_j=-1$ for all $i\ne j$. Write $d_i=|v_i|^2$ and $u_i=(1+d_i)^{-1}$. Then

$$
 0\le\left|\sum_i u_i v_i\right|^2
 =\sum_i u_i-\left(\sum_i u_i\right)^2 .
$$

Thus $\sum u_i\le1$, and for $N\ge2$,

$$
 |v_i|=\sqrt{(1-u_i)/u_i}
 \ge\frac1{\sqrt{N-1}}\sum_{j\ne i}\sqrt{u_j/u_i} .
$$

Pairing reciprocal terms gives $\sum_i|v_i|\ge N\sqrt{N-1}$. The Gram matrix is a positive diagonal matrix minus a rank-one matrix, hence has rank at least $N-1$. The simplex choice attains both vector bounds. Nearly uniform, smoothly tapered profiles on nearly touching equal intervals approach equality in (4). The sharp launch-action infima for these two constructions at $N=64,\theta=1/64$ are therefore $64$ and $4032$.

This second price depends on matching unwrapped couplings. For binary signs there is also a modular option. The gate $e^{i(\pi/4)S_Z^2}$ is a product of local phases up to an overall phase, since each pair contributes $iZ_i Z_j$. A one-component pulse of strength $\pi/4-\theta$ followed by that product suffices for $0<\theta<\pi/4$. Neither (4) nor the rank bound is a universal lower bound on other interactions, encodings or pulse sequences.

## 5. What a small mass destroys and what it leaves possible

Let $\omega_n=\sqrt{(2\pi n/T)^2+\Omega^2}$ for $n\ge1$. In a real Fourier mode the forcing is proportional to the projection of $J'$ times $h(t)$. The final displacement is proportional to $`\int h(t)e^{i\omega_n t}\,dt`$. This follows by solving the forced oscillator from rest. Erasure for every register input requires this integral to vanish for every mode excited by a label difference. The spatial derivative never drives the uniform mode.

Assume at least one variable source excites every positive harmonic in some polarization. A normalized triangular profile $`(1-|x-x_i|/w)_+/w`$ with irrational $w/L$ works. Its Fourier coefficients are proportional to $\mathrm{sinc}^2(\pi n w/L)$ times a translation phase, with $`\mathrm{sinc}\, x=\sin x/x`$. This condition matters for all minimum-time statements below.

**A nonzero constant rectangular pulse has no exact positive return time when $\Omega>0$.** Otherwise the numbers $\tau\omega_n/(2\pi)$ are integers for all $n$. Their successive differences approach $\tau/T$ and must be eventually constant integers. The original sequence would be eventually affine. Its asymptote has zero intercept and the strictly positive mass correction never vanishes. The same obstruction applies whenever the frequency spacings converge but are not eventually constant. For a finite nearest-neighbor harmonic ring of $M\ge4$ sites with no pinning the first two positive harmonics already have irrational ratio $2\cos(\pi/M)$ if both are driven. Indeed that number solves a monic integer equation by the recursion for $z^n+z^{-n}$ with $z=e^{i\pi/M}$, and lies strictly between one and two. A finite lattice has its own propagation law.

**An exact shaped return still exists.** Define $I_0(z)=\sum_{j\ge0}(z^2/4)^j/(j!)^2$ and use

```math
 h(t)=I_0\!\left(\Omega\sqrt{t(T-t)}\right)\quad(0\le t\le T)
```

and zero outside. Its peak is $I_0(\Omega T/2)$ and its endpoint amplitudes are one. It requires synchronized shaping of the force and the corresponding quadratic term. For $b>0$ the identity

```math
 \int_{-b}^b I_0\!\left(\Omega\sqrt{b^2-v^2}\right)e^{izv}\,dv
 =2\frac{\sin(b\sqrt{z^2-\Omega^2})}{\sqrt{z^2-\Omega^2}}             \tag{5}
```

holds with removable values filled by continuity. To verify it, average $\exp(i z x_3+\Omega x_1)$ on a sphere of radius $b$. Integrating the azimuth gives the series $I_0$. Rotating a real Fourier vector first gives the spherical average $\sin(b|k|)/(b|k|)$. Continue one Cartesian component to $-i\Omega$ by its entire series. The sphere is only an integration identity. Setting $b=T/2$ gives zeros at every $\pm\omega_n$. All driven modes disentangle, though the free massive field generally evolves to a different state.

**Minimum duration and uniqueness.** For any real square-integrable pulse confined to an interval of length at most $T$, center that interval inside $[-T/2,T/2]$. Its Fourier transform $H(z)$ has magnitude at most $`\|h\|_1 e^{T|\mathrm{Im}\,z|/2}`$. If all modes close, divide by the right side of (5) for $b=T/2$. The quotient is entire because the denominator has precisely the required simple zeros.

On the circles $|z|=(2j+1)\pi/T$ for large $j$ the denominator has magnitude bounded below by a positive constant times $`e^{T|\mathrm{Im}\,z|/2}/|z|`$. Indeed choose the square root equal to $z+O(1/|z|)$ there. Away from a fixed horizontal strip use the hyperbolic sine of the imaginary part. Inside it the real part of the argument of the sine is within $O(1/|z|)$ of an odd multiple of $\pi/2$. Cauchy's coefficient bounds on this sequence of circles make the quotient at most linear. The slope is zero since $H$ tends to zero along the real axis while $z$ times the denominator stays bounded away from zero at these positive radii. Fourier uniqueness now makes the matched pulse the only shape up to scale and translation at duration $T$. Its support fills that duration. A shorter pulse must vanish. Missing harmonics, time-dependent spatial patterns or additional controls change this problem.

## 6. The massive phase can be compensated exactly

Closing all oscillator trajectories does not guarantee the correct phase. For the shaped pulse the exact phase in $e^{-i\Phi_T}$ is

```math
 \boxed{\Phi_T=\frac{\rho c^2g^2}{2\hbar}
 \int_0^T I_0(\Omega u)\int J(x)\cdot J(x+cu)\,dx\,du .}           \tag{6}
```

Here is a derivation. For a harmonic with $k=2\pi n/T$ in frequency units and $\omega^2=k^2+\Omega^2$, let $`R(v)=\int h(t)h(t+v)\,dt`$. In the coefficient of the squared spatial amplitude of $J$ the direct term and the oscillator response give

```math
 B_k=R(0)-k^2\int_0^T R(v)\frac{\sin(\omega v)}{\omega}\,dv .
```

The oscillator with interaction $-F(t)Q$ contributes the scalar phase $`+i\int_{t>s}F(t)F(s)\sin(\omega(t-s))\,dt\,ds/(2\rho\hbar\omega)`$ in the exponential. This follows by multiplying the infinitesimal translations, or using $[Q(t),Q(s)]=-i\hbar\sin(\omega(t-s))/(\rho\omega)$, a scalar. The two derivative couplings supply $k^2$ after extracting the prefactor in (6). Smoothness of the profiles gives absolute convergence by $\sum_r|\langle J',e_r\rangle|^2<\infty$ in an orthonormal basis.

For $0\le v\le T$ put $D(u,v)=I_0(\Omega\sqrt{u^2-v^2})$. Then $`R(v)=\int_v^T D(u,v)\,du`$. In fact the even extension of this last expression has Fourier transform $`\int_0^T 2\sin(u\sqrt{z^2-\Omega^2})/\sqrt{z^2-\Omega^2}\,du`$ by (5), the squared modulus of the pulse transform for real $z$. Define

```math
 Y(u)=\int_0^u D(u,v)\frac{\sin(\omega v)}{\omega}\,dv .
```

The series gives $D_{uu}-D_{vv}=\Omega^2 D$ and $D(u,u)=1$. Differentiate twice and integrate by parts in $v$. The boundary terms along $v=u$ cancel by $D_u+D_v=0$ there. The endpoint at zero gives

$$
 Y''+k^2Y=I_0(\Omega u),\qquad Y(0)=Y'(0)=0 .
$$

Consequently $`B_k=R(0)-k^2\int_0^T Y(u)\,du=Y'(T)=\int_0^T I_0(\Omega u)\cos(ku)\,du`$, using $kT=2\pi n$. This also covers the undriven uniform harmonic by continuity. Parseval proves (6).

For $`C_{ij}(r)=\int f_i(x)f_j(x+r)\,dx`$ define

```math
 M_{ij}=\frac c2\int_0^T I_0(\Omega u)
       [C_{ij}(cu)+C_{ji}(cu)]\,du .
```

Every $M_{ij}$ lies between 1 and $I_0(\Omega T)$ by nonnegativity and normalization. The phase equals $\theta\sum_{ij} M_{ij}(v_i\cdot v_j)Z_i Z_j$. For the positive target choose the Gram matrix with off-diagonals $-1/M_{ij}$ and diagonals $\sum_{j\ne i}1/M_{ij}$. Its quadratic form is $`\sum_{i<j}(b_i-b_j)^2/M_{ij}`$ on a real vector $b$. Thus it is positive semidefinite of rank $N-1$ and real vectors exist. The diagonal terms are common phases. The desired collective unitary follows exactly for any known $\Omega$. This requires calibrated spatial response and possibly many field components. The peak value of the local loading term grows as $I_0(\Omega T/2)^2$ at fixed couplings.

The [replay](field.txt) independently integrates selected forced modes, checks the spatial weights on three extended profiles, tests the compensated phases on every sign string and evaluates the two count signs. It illustrates the analytical identities. Loss, profile errors, unknown dispersion and dynamics of the control devices are outside the calculation. The mechanism supplies a causal alternative for one quadratic operation. It derives neither the full R186 dynamics nor a gravitational field law.
