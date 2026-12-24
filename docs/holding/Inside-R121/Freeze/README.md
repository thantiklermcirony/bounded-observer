[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R121/Freeze/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Reading gravity from a clock that has stopped moving

**R121 · Late angular observations in an expanding homogeneous model**

[Calculation](../../../../papers/records-2026-12-25/Inside-R121/Freeze/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R121/Freeze/check.txt) · [Selected algebra in Lean](../../../../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean) · [Dependencies](../../../../papers/records-2026-12-25/Inside-R121/Freeze/Winding-log.txt)

The fields that mark expansion gravitate. In the specified model their contribution grows until the remaining displacement of the scalar clock becomes finite. A record then survives indefinitely without an externally triggered switch. The same process eventually prevents another slowly coupled system from doing appreciable work on that record.

The inverse question has a sharp answer.

* **One fixed winding.** An unknown launch phase can imitate a different gravitational coupling at every offset in the terminal record of the reduced model.
* **A controlled family of windings.** A single curvature of the frozen response gives the gravitational coupling. It tolerates bounded hidden kinetic energy initially correlated with the visible input. The unknown incident state, its launch phase and the hidden distribution drop out of that curvature.
* **Ideal scans with no hidden sector.** Even the instrument scales can be recovered together with an arbitrary compact-band mixed input. Unlimited precision and an unbounded list of initial preparations are used here.
* **Finite decision.** In a separate bounded test, one offset and one winding give disjoint probability ranges for couplings 0.8 and 0.4 throughout a late interval extending to infinity. An explicit launch bound is required.

These statements use the homogeneous model and its chosen quantization. They do not establish that nature contains this apparatus.

## 1. Dynamics and what is measured

Take a flat three-torus of unit coordinate volume with logarithmic volume $`u=\log(V/V_*)`$. Use $\hbar=1$ and the R120 compact-angle apparatus with a scalar coordinate $r$. Each of three periodic scalar markers with action density $-\epsilon(\partial Z^i)^2/2$ has the same integer winding $n\ge1$ along its own axis and zero homogeneous temporal momentum. These configurations solve the scalar equations. Their isotropic energy density is $3\epsilon n^2/(2a^2)$, with $a=V^{1/3}$. In the constraint multiplied by $2V$ they contribute $n^2D^2e^{2h u}$ where

```math
 h=2/3,\quad D=\sqrt{3\epsilon}\,V_*^{2/3},\quad
 C=\sqrt{2/(3\kappa)},\quad \alpha=C/h=\sqrt{3/(2\kappa)} .
```

Here $n$ always denotes **marker winding**. The pressure is minus one third of the marker energy density. The volume marker of R120 becomes $J=n^3/V$, hence $`u=\log(J_*/J)`$ in every sector. The angular meter stays in its first harmonic. Each trial has a fixed topological sector. Winding is varied between preparations at the same starting volume, never changed halfway through one trajectory.

On the expanding branch choose the R120 volume-time reduction

```math
 i\partial_u\Psi=C\sqrt{H+n^2D^2e^{2hu}}\,\Psi,\qquad
 H=-\partial_r^2+b^2-2\lambda^2\mathrm{sech}^2[\lambda(r-R)]\,\Pi+E .
```

Use $\lambda>0$, $b^2>2\lambda^2$, the projection $\Pi$ onto $(|00\rangle-|11\rangle)/\sqrt2$, and optional further nonnegative homogeneous kinetic operator $E$ acting on a separate factor. It commutes with the meter. It need not be statistically independent. This includes hidden free kinetic modes. A general potential or interacting fluid need not have this form. Section 6 also treats a quadratic constraint with specified scattering boundary conditions.

Initialize at $u=0$ with the same normalized positive-momentum incident scattering coefficients for every winding. This is a specified state on the initial slice. There is no assumed infinite free past. Use $p$ on a compact interval $`0<p_-<p_+`$ and exclude the localized mode. In a spectral coordinate of $E$ write
$$
 \omega^2=p^2+b^2+e,\quad
 m(p)=\frac{-i\lambda}{p-i\lambda},\quad
 g_e(p)=m(p) f_e(p),\quad
 \sum_e\int |f_e|^2dp=1 .
$$
The sum includes purification and multiplicity labels and stands also for a direct integral. Assume bounded $e$ on the preparation. Set $\eta(dp)=\sum_e |g_e(p)|^2dp$, $z=\int\eta$. In the Fourier convention $\mathcal F G(r)=\int e^{ipr}G(p)dp/\sqrt{2\pi}$ the double-flag probability is

```math
 P_n(u,R)=\sum_e\int H_\lambda(r-R)^2
 \left|\mathcal F[g_e\,e^{-i\phi_n(\omega,u)}] (r)\right|^2dr ,
 \quad H_\lambda(y)=\tfrac12(1+\tanh\lambda y).
```

This follows by combining a free channel and the wave $e^{ipr}(p+i\lambda\tanh[\lambda(r-R)])/(p-i\lambda)$ in the other. Substitution verifies its stationary equation. Both multiply by the same spectral phase because the load adds a scalar to the squared Hamiltonian. The labels always agree and one pair counts once. An offset scan can use a fixed well and repeated incident translations $f_e(p)\mapsto e^{ipR}f_e(p)$. These translations and angular readout are assumed accessible.

## 2. Finite future displacement and a permanent limit

Remove the common phase of the marker alone. With $L=nD$, define

```math
 F_L(\omega)=\alpha\!\left[
 \omega\mathrm{asinh}(\omega/L)-\frac{\omega^2}{\sqrt{L^2+\omega^2}+L}\right] .
```

Direct integration gives
$$
 \phi_n=C\int_0^u\left(\sqrt{\omega^2+L^2e^{2hs}}-Le^{hs}\right)ds
       =F_L(\omega)-F_{Le^{hu}}(\omega).
$$
Thus $F_L$ is the terminal phase. Its momentum derivative, the displacement acting in the filtered packet, is
$$
 d_L(p,e)=\alpha\frac p\omega\mathrm{asinh}(\omega/L).
$$
At finite $u$ use $d_L-d_{Le^{hu}}$. The elementary bound $\sqrt{a^2+y}-a\le y/(2a)$ for $a>0,y\ge0$ gives, uniformly in the offset and all later times,

```math
 \|[U(u',u)-I]\psi\|\le \frac{\alpha}{2L} e^{-hu}\|H\psi\|,
 \qquad u'\ge u,
```

after removal of the common phase. The same estimate holds at $u'=\infty$. It implies convergence of all bounded readouts for finite spectral support, and strong convergence for arbitrary fixed states by density. This is not convergence in operator norm on an unbounded energy space.

**What stays, and what it costs.** The asymptotic map is unitary. Reversal with the exact opposite phases recovers the input. There is no dissipative collapse or automatic protection from a new interaction. An ideal projective inspection of the angular labels at $u$ followed by another at $u'\ge u$ gives unconditional mismatch probability bounded by

```math
 \left[\frac{\alpha e^{-hu}}{2L}
       \big(\|H\psi(u)\|+\sqrt2\,\lambda^2\big)\right]^2 .
```

For each projector $P_j$, apply the estimate to $P_j\psi$, use $`\|[H,P_j]\|\le\lambda^2`$ from the two-by-two matrix, and sum the squared errors in the two orthogonal outcomes. This calculation treats the projections as ideal operations. It does not provide their physical implementation. A separate reader subject to the same freeze with bounded total squared energy can no longer rotate through a large angle after an arbitrarily late start. A permanent stored probability is weaker than unlimited future access.

**One load cannot calibrate itself.** For fixed $n$ the change $C\to C'$ can be absorbed by $f_e\mapsto f_e\exp[i(F_L^{C'}-F_L^C)]$ at every momentum. All terminal scans then agree for every $R$. The next results require the same incoming state across windings. A launch that tracks the chosen winding can defeat them.

## 3. A gravitational coefficient from the terminal records

Use $t=1/n$ and write $P(t,R)=P_n(\infty,R)$. The limit $t=0$ means increasing the winding. The scan density $M=-\partial_R P$ has mass $z=P(t,-\infty)$. It is the filtered packet position convolved with the law of $-U$, where $U$ has density $(H_\lambda^2)'$. Equivalently for $\chi(t,s)=\int e^{-isR}M(t,R)dR$,

```math
 \chi(t,s)=K(s)\sum_e\int g_e(q+s)\overline{g_e(q)}
 e^{-i[F_{D/t}(\omega_{q+s})-F_{D/t}(\omega_q)]}\,dq ,
\quad K(s)=(1+iy)\frac{\pi y}{\sinh(\pi y)},\quad y=s/(2\lambda).
```

The multiplier at zero is one. Substituting $v=H_\lambda(U)$ in the characteristic function gives $2\int_0^1 v^{1+iy}(1-v)^{-iy}dv$ and the displayed expression by the [beta integral](https://dlmf.nist.gov/5.12#E1) and [gamma reflection identity](https://dlmf.nist.gov/5.5#E3).

Exact late data determine the following quantity.
$$
 B=-\lim_{s\to0}\frac{\partial_t^2\chi(0,s)}{s^2},
 \qquad
 \boxed{2\kappa D^2 B=3\lambda^2(1-z).} \tag{1}
$$
Only $D/\lambda$ has to be supplied on the instrument side. An independent transverse gravity test of $\kappa$ could check this equality.

**Proof.** On bounded energies the terminal phase is analytic at $t=0$ and odd in $t$ after removing the common term. It starts as
$$
 F_{D/t}(\omega)=\alpha\left[\frac{t\omega^2}{2D}
                  -\frac{t^3\omega^4}{24D^3}+O(t^5)\right].
$$
In its difference the linear coefficient is $\alpha s(q+s/2)/D$, independent of $b,e$. The quadratic coefficient of the phase is zero. The second derivative of the exponential therefore gives the negative square of this linear coefficient. Continuity of translations in $L^2$ and bounded support give
$$
 B=\frac{\alpha^2}{D^2}\int p^2\eta(dp)
   =\frac{\alpha^2\lambda^2}{D^2}(1-z).
$$
The final identity uses $p^2|m|^2=\lambda^2(1-|m|^2)$ and input normalization. The cancellation is valid separately in every unobserved energy sector. Thus momentum-dependent hidden kinetic populations and their phases can be present, provided that the same preparation is used throughout.

**An estimator without Fourier inversion.** For finite mean squared position of the filtered input, take $V(t)=\int R^2 M(t,R)dR$. Then
$$
 V(t)=V(0)+A t+B t^2+O(t^3).
$$
Indeed in the packet norm the position operator becomes $i\partial_p+d_{D/t}$. The squared scan position additionally averages the subtraction of $U$. The displacement is $`\alpha p\,t/D+O(t^3)`$. Unknown initial phases enter the linear coefficient but cancel from $B$. Hence
$$
 B=\lim_{n\to\infty} n^2\big[3 V(1/n)-12 V(1/(2n))+9 V(1/(3n))\big].
$$
Systematic errors in these three moments can be amplified by $24n^2$. Finite time errors also need control before extrapolation. Comparing values at increasing windings and a single fixed late $u$ changes the ideal linear displacement by the factor $1-e^{-hu}$ and the corresponding second coefficient by its square.

**Explicit bias budget.** Let $\omega\le W$, $a_1=\alpha p_+/D$, $a_3=a_1W^2/(6D^2)$ and $Q$ the launch norm bound in Section 5. For the terminal displacement, $0\le \alpha p t/D-d_{D/t}\le a_3t^3$. Thus the position norms of both the exact and the linear-displacement model are at most $`Q+\sqrt z\,a_1t`$, and their difference is at most $`\sqrt z\,a_3t^3`$. Taking differences of squared norms bounds the three-load error, including individual absolute moment errors at most $\varepsilon$, by

```math
 |\widehat B-B|\le
 \frac{29}{3n}\left(Q+\sqrt z\,a_1/n\right)\sqrt z\,a_3
 +24 n^2\varepsilon .
```

This follows from $3+12/8+9/27=29/6$. If $z$ is exact and the right side is $E_B<\widehat B$, the relative coupling error $|\widehat\kappa/\kappa-1|$ is at most $E_B/\widehat B$. The budget needs a prior range for $\alpha$ and control of the second moment, including unobserved tails. Pointwise probability errors on a finite offset range alone do not supply that control.

### Synthetic inversion from angular probabilities

The [replay](../../../../papers/records-2026-12-25/Inside-R121/Freeze/check.py) uses $\lambda=D=30$, $b=60$ and true $\kappa=0.8$. Two packets with distinct chirps occupy disjoint bands and are associated with distinct unobserved kinetic energies. Fourier synthesis generates the angular probabilities. The inverse receives only offsets, winding labels, probability tables and the calibrated scale ratio. Finite differences of the survival function give binned probability masses. Their midpoint second moments give the estimator.

| Windings | Estimated coupling |
|---|---:|
| 8, 16, 24 | 0.835514 |
| 16, 32, 48 | 0.798123 |
| 32, 64, 96 | 0.794041 |
| 256, 512, 768 | 0.798694 |

The [transcript](../../../../papers/records-2026-12-25/Inside-R121/Freeze/check.txt) retains the nonmonotone errors. Using six windings 16 through 96 in multiples of 16 and a fifth-degree interpolant gives 0.80004 but multiplies a common absolute moment error bound by about 7.59 million before conversion to coupling. The table assumes exact synthetic probabilities. Increasing winding can reduce truncation bias while making the inverse much harder to measure.

## 4. How far the late data reach

**Ideal uniqueness.** Take $E=0$, $b>0$ and calibrated units for $R$. An arbitrary incident density operator of trace one supported in a compact positive momentum band is allowed. The exact reduced terminal probabilities for every $R$ and any unbounded subset of the positive integer windings determine $\kappa,D,b,\lambda$ **and the entire incident density operator**, up to equality as operators. The scales refer to the chosen units. A common nonzero spectator energy would be indistinguishable from a shift of $b^2$.

Here is the argument.

1. **Pass from integer labels to a function.** For fixed $s>0$ the integral for $\chi$ is analytic in $t$ near zero and real analytic on $t>0$. This follows by bounded spectral support, local holomorphic branches of the square root and inverse hyperbolic sine, and integrability of the packet products. Equality on an accumulating sequence $1/n$ therefore implies equality on the whole positive axis. The continuation to large $t$ is a uniqueness device. No preparation with fractional winding is assumed.

2. **Isolate two spectral coefficients.** Write $x=\log t$, $p=q+s$, $\delta=\omega_p-\omega_q$, $\xi=\alpha\delta$ and $B_0(\omega)=\omega\log(2\omega/D)-\omega$. Uniformly on the compact support,
$$
 F_{D/t}(\omega)=\alpha\left[\omega x+B_0(\omega)+De^{-x}
                -\frac{D^2}{4\omega}e^{-2x}+O(e^{-4x})\right].
$$
Let $\rho(p,q)=\sum_j f_j(p)\overline{f_j(q)}$ denote the density kernel, using purification labels only. Push the complex measure

```math
 K(s)m(p)\overline{m(q)}\,\rho(p,q)\,
 e^{-i\alpha[B_0(\omega_p)-B_0(\omega_q)]}dq
```

forward under $q\mapsto \xi$ and call the result $G_s$. The map is strictly increasing since $p/\omega_p>q/\omega_q$. Hence the following coefficient is single valued on the support.
$$
 A_s(\xi)=\frac{\xi D^2}{4\omega_p\omega_q}>0,\qquad
 \chi(e^x,s)=\widehat G_s(x)-i e^{-2x}\widehat{A_s G_s}(x)+O(e^{-4x}).
$$
Here $\widehat G_s(x)=\int e^{-ix\xi}dG_s(\xi)$.

For clarity, a finite complex measure of compact support with transform $O(e^{-ax})$ as $x\to+\infty$, for any $a>0$, vanishes. Multiply the transform by $(\sin x/x)^2$ to obtain an integrable function $J$. Its Fourier transform is continuous with compact support, since the multiplier is the transform of a convolution of two uniform densities. The integral $\int e^{-izx}J(x)dx$ extends analytically to $`0<\mathrm{Im}\,z<a`$, continuously up to the real axis. Reflection across any open interval of zero boundary values and the identity theorem force it to vanish. Fourier uniqueness gives $J=0$, and continuity fills the isolated zeros of the multiplier. Applying this fact first to the difference of two candidate leading measures and then to the second term after multiplication by $e^{2x}$ identifies both $G_s$ and $A_sG_s$. Their ratio identifies $A_s$ almost everywhere with respect to $|G_s|$.

3. **Calibrate from the energy relation.** Set $\zeta=\xi/s$. Eliminating $p,q$ using $\omega_p^2=p^2+b^2$ and its partner gives
$$
 \frac{\xi}{4A_s(\xi)}=\frac{\omega_p\omega_q}{D^2}
  =\frac{1-\zeta^2/\alpha^2}{4D^2}s^2
   +\frac{b^2}{D^2(1-\zeta^2/\alpha^2)}. \tag{2}
$$
A nonzero trace-class density operator is Hilbert–Schmidt with a nonzero square-integrable kernel. The diagonal is a null set and Hermitian symmetry gives positive two-dimensional measure on the ordered half $p>q$. The filters have no zeros. The coordinate change to $(s,\zeta)$ has nonzero Jacobian there, so the coefficient is known on a set of positive two-dimensional measure. For a positive-measure set of $\zeta$ values there are positive-measure sections in $s$. Equality of the affine functions of $s^2$ on such a section forces equal slopes and intercepts. The slope as a function of $\zeta^2$ fixes $D$ and $\alpha$, then the intercept fixes $b$. Equation (1) fixes $\lambda$ because $`0<z<1`$. With the scales known, pull $G_s$ back through the strictly increasing chart and divide by the known factors. This gives $\rho(p,q)$ on the ordered half, hence everywhere required for the operator. Purifications of a mixed input remain indistinguishable.

**A finite list of windings misses states.** Even with every offset and fixed known scales, $m_0$ windings do not suffice for all mixed states. Choose a small open rectangle of $(s,q)$ with $s>0$ and both momenta in the band interior. In the $q$ interval choose $m_0+1$ disjoint smooth nonzero bumps. Use their linear combination as the filtered kernel on the rectangle. At fixed $s$, integrating each bump against each winding phase in $\chi$ gives a smooth $m_0$ by $m_0+1$ matrix. On an interval of maximal rank, a nonzero smooth null vector follows by solving an invertible minor with one free column. This also works at rank zero by a constant vector. Multiply by a smooth bump compactly supported on that interval, undo the nonzero filters and reflect Hermitianly across the diagonal. The result is a nonzero smooth compactly supported Hermitian kernel with zero diagonal. Its double Fourier series on a containing box is absolutely summable by repeated integration by parts, so the operator is trace class with trace zero. Every prescribed scan derivative vanishes on this difference and the probabilities tend to zero at $R=+\infty$. The normalized positive and negative parts are two orthogonal states with identical data.

**Even unlimited labels do not guarantee a stable inverse.** Take two disjoint smooth normalized momentum packets $a,b_1$. The inputs $(a\pm e^{-ip\ell} b_1)/\sqrt2$ are orthogonal. Their scan differences come only from overlap of two filtered spatial packets separated by $\ell$. Their centered first position norms are bounded uniformly in integer winding because $d_{nD}$ is uniformly bounded on the support. Using $\ell\le |r|+|r-\ell|$, Cauchy–Schwarz and $H_\lambda^2\le1$ bounds the probability difference by a constant times $1/\ell$ uniformly in $R,n$. Thus arbitrary pure inputs cannot be uniformly recovered from small absolute errors in the probabilities. This obstruction concerns state recovery. Equation (1) targets a much smaller quantity.

## 5. A finite decision without a precisely timed inspection

Fix the following settings in the model's units.
$$
 \lambda=10^5,\quad b=2\lambda,\quad D=20\lambda,\quad n=1,
 \qquad 1.9\le q=p/\lambda\le2.1,\qquad 0\le e\le\lambda^2 .
$$
Assume a launch budget

```math
 Q=\left(\sum_e\|i\partial_p g_e\|^2\right)^{1/2}
       +\sqrt z\,\frac{\pi}{\sqrt{12}\lambda}\le \frac{20}{\lambda}.
```

The second term uses $\mathbb E U^2=\pi^2/(12\lambda^2)$ from $K$. A normalized real cosine on the specified band, zero at its endpoints and outside, is admissible with a fixed spectator. Its derivative norm is $5\pi/\lambda$, and $|m'|\le1/\lambda$. This budget limits launch uncertainty including hidden correlations. It excludes the arbitrary rephasing in Section 2.

For every $u\ge7$ through the terminal limit the displacement lies between
$$
 \frac{\alpha q}{20}\left(1-0.01-\frac{9.41}{6\cdot400}\right)
 \quad\text{and}\quad \frac{\alpha q}{20}.
$$
Use $`x-x^3/6\le\mathrm{asinh}\,x\le x`$ for $x\ge0$ and $e^{-14/3}<0.01$. For an interval $[l,r_1]$ enclosing that displacement, let $c=(l+r_1)/2$. The square root of the unnormalized scan second moment about $c$ is at most $Q+\sqrt z(r_1-l)/2$ by the triangle inequality in the position representation. On the wrong side of the threshold $R=0.16$, the distance from $c$ is at least $|c-0.16|$. The mass there is bounded by the squared ratio of these two quantities. Use $1/(1+2.1^2)\le z\le1/(1+1.9^2)<0.466^2$.

| Coupling | Displacement interval | Probability of a double flag at 0.16 |
|---:|---:|---:|
| 0.8 | [0.128, 0.144] | below 0.027 |
| 0.4 | [0.181, 0.204] | above 0.155 |

Both bounds tolerate another $10^{-5}$ absolute probability error. Choose 0.4 at **15 or more flags in 200 independent trials**, otherwise choose 0.8. The worst error on either hypothesis is below 0.0004 by exact binomial tails, also valid by stochastic domination if launch and inspection times vary within bounds. The comparison is between two prespecified couplings under a restricted preparation. The large scales, volume ratio at least $\exp(7)$, ideal angular measurements and independent repetitions are real assumptions. No observed cosmological data enter.

## 6. Check against the second-order constraint

The choice of quantization matters. Consider separately the quadratic mode equation
$$
 y''+\Omega^2y=0,\qquad \Omega=C\sqrt{\omega^2+L^2e^{2hu}}.
$$
Use the instantaneous flux basis $`(\sqrt\Omega\,y\pm i y'/\sqrt\Omega)/2`$. Prescribe a unit incident expanding wave at zero and no incoming contracting wave at the inspection endpoint, finite or infinite. Count reflected flux as no flag. A finite endpoint is a distinct scattering boundary prescription for each endpoint. The argument does not assign a unique physical inner product to quantum gravity.

With $`\theta=\int_0^u\Omega\,du`$ and $`Y=\sqrt\Omega\,y`$, differentiation yields
$$
 Y_{\theta\theta}+(1+\mathcal R)Y=0,\qquad
 \mathcal R=\frac{3\Omega'^2}{4\Omega^4}-\frac{\Omega''}{2\Omega^3}
  =\frac{h^2}{\Omega^2}\left(\frac54 x^2-x\right),\qquad
 x=\frac{L^2e^{2hu}}{\omega^2+L^2e^{2hu}} .
$$
The last polynomial has absolute value at most $1/4$ on $[0,1]$, so $\int|\mathcal R|d\theta\le h/(4CL)$. Changing to $(Y\pm iY_\theta)/2$ uses a shear $Y_\theta=y'/\sqrt\Omega+\Omega'Y/(2\Omega^2)$ whose deviation from the identity has norm at most $h/(2CL)$ at each end, zero at infinity. After removing the free factors $e^{\mp i\theta}$ the two-component generator is

```math
 \frac{-i\mathcal R}{2}
 \begin{pmatrix}1&e^{2i\theta}\\-e^{-2i\theta}&-1\end{pmatrix}
```

with operator norm $|\mathcal R|$. The integral equation, or its iterated series, bounds the phase-removed transfer matrix's distance from identity by $\exp[5h/(4CL)]-1$, with 5 replaced by 3 at infinity. This counts both endpoint shears.

The real equation preserves flux and complex conjugation. The transfer rows have the form $(a,\bar b_1),(b_1,\bar a)$ with $|a|^2-|b_1|^2=1$. Imposing no incoming wave at the right end gives transmission $T=1/\bar a$ after phase removal. Thus $|T-1|\le |a-1|$ and $|T|\le1$. For a normalized incident state the difference of any projected transmitted probability from its reduced value is bounded by $2(\exp[5h/(4CL)]-1)$. In Section 5 this is below $10^{-5}$ for both hypotheses.

### The gravitational coefficient survives transmission loss

At the infinite endpoint the bound above alone is too weak for a second derivative in $1/n$. A cancellation between energies is needed. Put $w=e^{hu}$, $w_0=1+h\theta/(CL)$, $v=\omega^2/(Lw)^2$. Then
$$
 \frac{d\theta}{dw}=\frac{CL}{h}\sqrt{1+v},\qquad
 0\le w_0-w\le\frac{\omega^2}{2L^2},\qquad
 \mathcal R=\left(\frac h{CLw}\right)^2\frac{1/4-v}{(1+v)^3}.
$$
The middle inequality follows by integration of $\sqrt{1+v}-1\le v/2$. Compare the residual generators for $\omega$ and the reference value zero **at the same $\theta$**. Their oscillations agree exactly. For large $L$ and bounded energies the difference of the residuals is bounded by a constant times $\omega^2/(L^4 w^3)$ by the mean value theorem. Integration gives $O(\omega^2/L^3)$ because $d\theta/dw=O(L)$. The initial shear $h(1+\omega^2/L^2)^{-3/2}/(2CL)$ differs by the same order and the final shear vanishes. Subtracting the two integral equations and using the preceding exponential norm bound gives
$$
 T_\omega=T_0+O(\omega^2/L^3),\qquad T_0\longrightarrow1.
$$
The reference mode is only a comparison function. It need not be a physical input.

The physical outgoing packet has multiplier $e^{-iF_L(\omega)}T_\omega$ after removal of the common marker phase. At fixed $s$, the product of transmission coefficients in its scan equals $|T_0|^2+O(t^3)$ uniformly on the support. Cauchy–Schwarz in the packet integral gives

```math
 z=\lim_{t\downarrow0}\chi_{\rm out}(t,0),\qquad
 z\,\frac{\chi_{\rm out}(t,s)}{\chi_{\rm out}(t,0)}=\chi(t,s)+O(t^3).
```

Consequently the quadratic coefficient in Section 3 can be read using these **normalized** scans at fixed $s$ before taking $s\to0$. The three-point combination extracts the coefficient and twice that coefficient gives the second derivative in (1). This conclusion requires no differentiation of the remainder. The stronger analytic continuation in Section 4 is claimed only for the reduced equation.

## 7. Replay and proof boundaries

Run these commands in this directory with Python and NumPy, and with the project's Lean and mathlib environment active.

```sh
python check.py
lean -DwarningAsError=true Winding.lean
```

The [numerical replay](../../../../papers/records-2026-12-25/Inside-R121/Freeze/check.txt) uses NumPy 2.3.5. It checks the finite inequalities and decision errors by rational arithmetic, compares the phase to quadrature, propagates actual packets, inverts synthetic angle scans and tests the algebra of (2) on 120 random coefficient charts. The second-order integration compares phase-removed transfer amplitudes at $w=8$ in the transformed basis with a doubled-step-count check. It omits the final instantaneous shear there. The infinite tail and analytic uniqueness arguments are mathematical estimates. The script does not attempt numerical continuation of noisy observations.

[Winding.lean](../../../../papers/records-2026-12-25/Inside-R121/Freeze/Winding.lean) checks nine algebraic statements including the finite-sum filter identity, the three-load cancellation, uniqueness of the coupling given (1), the energy identity behind (2), and a displacement bound. The continuum spectral arguments, measurement assumptions and physical identification of the model are outside these Lean declarations. No experiment is reported.
