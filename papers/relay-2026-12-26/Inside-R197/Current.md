# Can charge conservation force matter and radiation to share a speed?

**Daniel John Murray · The Bounded Observer · R197 · Conditional current theorem**

[Guide](README.md) · [Calculation](current.py) · [Results](current.txt)

A moving charged clock can emit radiation. Radiation can also make a particle and its antiparticle. If one current supplies both processes, can its waves cancel just where they would reveal a speed difference?

For the three-dimensional, spinless channel class below, **a nonzero conserved charge prevents systematic cancellation in both directions**. The answer needs neither an energy-minimizing clock nor an independent adjustment of its frequency. In particular a degree-five Hermitian current can hide four selected radiation momenta above the pair threshold. It cannot hide five.

The result concerns exact spectral lines and explicitly specified transitions. It does not follow from the word “charge” or from boundedness. In ordinary massless gauge theories even a slowly moving charge can fail to have a normalized sharp state. Section 6 checks this issue.

## 1 · Two physical requirements

Use one gapless transverse field with two polarizations, a linear drift and a positive definite squared speed form. Subtract **its** drift by changing the energy origin at each momentum and put **its** form into identity coordinates by an invertible linear transformation. Thus $\omega(k)=|k|$. We use Euclidean notation only in these calibrated coordinates, including for transverse polarization. There is no assumption that matter has the same calibration.

Take charged matter and its antiparticle with the same dispersion

$$
 E(p)=d\cdot p+W(p),\qquad W(p)=\sqrt{m^2+p^T A p},\qquad
 m>0,\quad A=A^T>0,\quad d^T A^{-1}d<1 .
$$

The last condition ensures positive energy in these coordinates. Here are the two channel inputs. Each uses the elementary rule that a square-integrable component $y$ satisfying $D y=F$ cannot have $F$ continuous and nonzero on a regular zero of $D$. In a local normal coordinate $u=D$ this would require integrating $1/u^2$ through zero.

* **Matter.** A sharp moving line at $p$ has a component or projected transition satisfying the field equation of section 2 on small momentum annuli. Its source is the transverse part of a regular conserved current with nonzero charge.
* **Radiation.** A sharp line at $k=tn$ has some nonzero transverse amplitude. In the sector containing outgoing matter and antimatter its source is the same current evaluated with one leg crossed to negative frequency, as specified in section 3. We require the **effective** source in that equation to have the stated form. Arbitrary interactions in the outgoing sector might change it.

One realization uses Hamiltonian blocks with a finite input space and continuum complement. The continuum projection of an eigenvector obeys exactly this division rule. A common current in both blocks is an additional physical relation. In particular, there is no general theorem here that all interacting local theories admit a polynomial effective vertex.

Comparing vacuum Cherenkov emission and photon decay is well established, for example in the [accelerator analysis by Hohensee and colleagues](https://arxiv.org/abs/0904.2031). R174 obtained a classical common cone from an additional balance premise. Here the question is what two kinds of sharp line and a shared current imply about the geometry, including how many specific tests a specially arranged interaction can evade.

## 2 · What the long waves require

Put $v=\nabla E(p)$. Let the normalized transition density and current be $\rho(k),j(k)$, continuous at zero, with $\rho(0)=Q\ne0$. Require charge conservation,

$$
 k\cdot j(k)=[E(p)-E(p-k)]\rho(k).
$$

Divide by $r$ for $k=ru$ and take $r$ to zero in every direction $u$. This fixes the full vector $j(0)=Qv$. It fixes the transverse limit because the vector is continuous from **all** directions.

Let $\Pi_u=I-uu^T$ for unit $u$. Suppose the projected radiation component satisfies

```math
 [E(p)-E(p-k)-|k|]\,y(k)=f(k)\Pi_u j(k)
```

with $y$ square integrable on each sufficiently small closed annulus, and $f$ continuous and nonzero there. For a direct channel this is an eigenvector equation with a choice of normalization. Another sufficient construction uses a normalized branch $\Psi_p$, a mode removal operator $a_\lambda(k)$ and the exact field equation $[a_\lambda(k),H]=|k|a_\lambda(k)+f(k)J_\lambda(k)$. Between $\Psi_p$ and $\Psi_{p-k}$ this gives the displayed identity with $y_\lambda=\langle\Psi_{p-k},a_\lambda(k)\Psi_p\rangle$. The branch must exist in a neighborhood and the commutator and matrix elements must be defined. Finite free radiation energy gives the required annular bound by Cauchy–Schwarz. No assumption on the number of arbitrarily soft quanta is needed for this step.

**Conclusion.** $|v|\le1$. Indeed the denominator divided by $r$ tends in angular $C^1$ to $u\cdot v-1$. For $|v|>1$ the limiting zero is a regular circle. The implicit function theorem gives regular zeros at each sufficiently small positive radius. Near them the projected current has limiting magnitude $|Q|\sqrt{|v|^2-1}>0$. The division rule contradicts the annular bound. Continuity of $j$ at zero alone supplies a uniform lower bound near the chosen patch, even if it lacks derivatives there.

For a single direction $n$ define $h^2=n^T A n$, $d_n=d\cdot n$ and $\ell=1-d_n$. At $p=Pn$, $P>0$,

$$
 \frac{h^2 P}{\sqrt{m^2+h^2P^2}}\le \ell,\qquad
 h^2-\ell^2\le\frac{m^2}{P^2}.
$$

The first inequality uses just the component of $v$ along $n$ and implies $\ell>0$. To see the second, square the first and rearrange to get $h^2-\ell^2\le(\ell^2/h^2)m^2/P^2$. If $h^2\le\ell^2$ the conclusion is immediate.

There is a classical version for a uniformly translating localized source with integrable charge and current. Continuity gives the same zero-frequency limit. The transverse vector potential satisfies $(|k|^2-(k\cdot v)^2)A_T=\Pi_u j(k)$ in a unit-speed Maxwell field. Finite magnetic energy requires square integrability of $A_T$ on annuli. The same regular angular zero excludes a supercritical steady pattern with nonzero net charge. A wave packet which dissipates and changes its shape is outside this claim.

## 3 · The reverse process uses a stronger input

Use signed energy-momentum legs $x=(x_0,\mathbf x)$ and $y=(y_0,\mathbf y)$ on the matter surface, with $\epsilon_x=x_0-d\cdot\mathbf x=\pm W(\mathbf x)$ and likewise for $y$. Let $J=(J^0,\mathbf J)$ be polynomial of total degree at most $N\ge1$ in the two legs after external normalization factors are removed. Require the one-particle continuity identity and charge law on positive-frequency legs,

$$
 (x_0-y_0)J^0(x,y)=(\mathbf x-\mathbf y)\cdot\mathbf J(x,y),
 \qquad J^0(x,x)=2Q\epsilon_x .
$$

The normalized matrix element uses the denominator $2\sqrt{\epsilon_x\epsilon_y}$ there. Section 2 gives on the diagonal

$$
 \mathbf J(x,x)=2Q(\epsilon_x d+A\mathbf x).
$$

This identity extends to the whole complex mass surface as a polynomial identity. Reduce the difference modulo $\epsilon_x^2-m^2-\mathbf x^TA\mathbf x$ to $B(\mathbf x)+\epsilon_x C(\mathbf x)$. If the remainder vanishes on the positive sheet, squaring gives $B^2=(m^2+\mathbf x^TA\mathbf x)C^2$. The nondegenerate quadratic has no repeated factor and is not a square in the rational function field. Thus both coefficients vanish componentwise. A real open patch of the positive sheet already suffices.

**Crossed source premise.** At $k=tn$ let $w$ be a nonzero complex polarization vector transverse to $n$. For spatial momentum $p$ of the particle, set $x=(E(p),p)$ and $y=(-E(k-p),p-k)$. The outgoing pair component must solve

```math
 [t-E(p)-E(k-p)]\,Y(p)=g(t,p)\, w^T\mathbf J(x,y).
```

Use square-integrable $Y$ and a scalar factor $g$ continuous and nonzero near the four real test points below. External normalization factors can go in $g$. The transpose represents a complex linear polarization combination. This requirement concerns the exact source, including any additional channels that feed the same pair. It cannot be inferred from an isolated term in a perturbation expansion.

An example of a shared conserved polynomial current is

$$
 J^0=Q(\epsilon_x+\epsilon_y),\qquad
 \mathbf J=Q[(\epsilon_x+\epsilon_y)d+A(\mathbf x+\mathbf y)] .
$$

The identity follows by subtracting the squared dispersion laws. Both the normalization of the density and the relative weight of the current are important.

## 4 · Four points per momentum

Fix $n$, assume $\ell>0$ and suppose $\Delta=\ell^2-h^2>0$. By strict convexity the least pair cost is attained at $p=tn/2$ and equals $td_n+2\sqrt{m^2+t^2h^2/4}$. Thus the pair continuum surrounds the proposed radiation line precisely for $t>2m/\sqrt{\Delta}$. At equality the minimum is critical and the argument below makes no exclusion.

Take orthonormal transverse basis vectors $u_1,u_2$ and put $e_i=A^{-1}u_i$. Then $n^T A e_i=0$. For each $i$ use

$$
 s_i^2=\frac{\Delta t^2/4-m^2}{e_i^T A e_i},\qquad
 \mathbf x=\tfrac12 tn+s e_i,\qquad \mathbf y=-\tfrac12 tn+s e_i,
$$

```math
 x_0=t/2+s\,d\cdot e_i,\qquad y_0=-t/2+s\,d\cdot e_i,
 \qquad s=\pm s_i .
```

These legs obey $\epsilon_x=\ell t/2$, $\epsilon_y=-\ell t/2$ and $x-y=(t,tn)$. All four real points are regular since the derivative of the pair cost along the split $s$ is nonzero. Therefore $w$ must annihilate every one of these currents by the division rule.

Write $F_i(t,s)$ for the two transverse components of $\mathbf J$ in this parametrization. Form the matrix with columns

$$
 D_i(t)=\frac{F_i(t,s_i)-F_i(t,-s_i)}{2s_i}.
$$

Only odd powers of $s$ survive the difference. After division only even powers remain. Substitution of $s_i^2$ makes each entry a polynomial in $t$ of degree at most $N-1$. A sharp radiation line above the threshold requires $\det D(t)=0$, even if the polarization changes at every momentum.

At $t=0$ the two signed legs coincide, $\epsilon_x=\epsilon_y=0$ and $s_i^2=-m^2/(e_i^TA e_i)$. The continued diagonal identity gives $\mathbf J=2Q s_i u_i$. Hence

$$
 D(0)=2Q I_2,\qquad \det D(0)=4Q^2\ne0 .
$$

These complex values are evaluations of polynomials. No physical state at imaginary momentum is postulated. The determinant has degree at most $2(N-1)$, so at most $2(N-1)$ distinct positive momenta above threshold can support such a sharp line. If $J(y,x)=\overline{J(x,y)}$ on real signed legs, replacing $t$ by $-t$ interchanges the legs at fixed $s$. Thus $D(-t)=\overline{D(t)}$ on the above-threshold real intervals and as a polynomial relation on the real line. Zeros come in opposite pairs. **At most $N-1$ exceptional positive momenta remain for a Hermitian current.**

For a nonpolynomial variant it suffices that the odd differences extend holomorphically to a connected domain containing zero and an open interval above threshold, with the continued diagonal relation there at zero. The identity theorem excludes a full interval of exceptional momenta. This variant gives no finite count and requires genuine analytic continuation across the relevant region. Physical thresholds can obstruct continuation.

**Why the exception count matters.** Here is an attaining family for odd $N=2L+1$. Start with the displayed linear vertex. Fix the test direction and choose two disjoint sets of $L$ positive momenta each above threshold. Write $k=\mathbf x-\mathbf y$, $z=n\cdot k$ and

$$
 h_i(z)=\prod_{\tau\ {\rm in\ set}\ i}(1-z^2/\tau^2),\qquad
 b_i=z u_i-(u_i\cdot k)n .
$$

Keep $J^0$ unchanged and add to the spatial current

```math
 \sum_i \frac{h_i(z)-1}{z^2}\, b_i (b_i\cdot\mathbf J).
```

The quotient is polynomial. The added terms are transverse to $k$, Hermitian under interchange and vanish at zero transfer. They preserve charge and conservation. For $k=tn$ the $`i`$th transverse component is multiplied by $h_i(t)$. At any chosen root one polarization decouples from the entire pair channel. In a model with no other channels and bare energy $t$ in that polarization, it remains an eigenstate. This shows sharpness of the count within the channel assumptions. If a visible transition to the pair is separately required even at exceptional momenta, this particular example no longer meets that requirement.

## 5 · A finite bound, then a common geometry

Suppose a charged line passes the section 2 test at $Pn$. Suppose also that sharp radiation lines satisfying section 3 occur at $N$ distinct $t\ge T>0$ in that direction for a Hermitian vertex. Use $2N-1$ in the general polynomial case. If $\Delta>4m^2/T^2$ every one lies strictly above the pair threshold, exceeding the count. Therefore

$$
 -4m^2/T^2\ \le\ h^2-(1-d_n)^2\ \le\ m^2/P^2.
$$

Repeat at $-n$. Subtract and average the bounds to get

$$
 |d_n|\le\frac{m^2/P^2+4m^2/T^2}{4},\qquad
 -4m^2/T^2\le h^2-1-d_n^2\le m^2/P^2 .
$$

At $P=100m$ and $T=200m$ these give $|d_n|\le0.00005$ and $|h^2-1-d_n^2|\le0.0001$ in radiation units. “Finite” here counts momenta. A finite-duration peak alone cannot certify the exact lines used as premises.

For unbounded tests, $d_n=0$ and $h^2=1$. In three dimensions the three coordinate rays and the three normalized pair sums, each with both signs, determine all entries by polarization. Returning to the original coordinates gives identical linear drifts and positive quadratic forms. This aligns sectors through a common radiation field. It does not pick its absolute speed, charge value, masses or number of particle species.

## 6 · Does the input describe a possible clock?

**Infrared obstruction.** With a moving subcritical branch $0<|v|<1$ and $|f(ru)|$ comparable to $r^{-1/2}$, choose an angular patch on which the transverse current stays nonzero. The denominator in section 2 has size comparable to $r$. In three dimensions the squared norm contains a logarithmic divergence $\int_0^\epsilon dr/r$. This destroys a normalizable single-radiation-component construction even at equal speeds. In an exact many-body projection it excludes finite expected soft particle number. Infinite expected number alone does not contradict normalization or finite energy. For genuine absence results and the different role of a dressed representation see [Hasler and Herbst on charged nonrelativistic QED](https://arxiv.org/abs/math-ph/0702096) and [Hasler and Siebert on infrared renormalization](https://arxiv.org/abs/2207.09559). A pole, a dressed state and a long-lived experimental track cannot simply be substituted for each other.

**A nonempty regular class.** One can realize both channel tests in a direct sum of translation-invariant blocks. Take $A=I,d=0$, the linear current above, and use a soft factor $|k|^{1/2}\exp(-|k|^2)$ in the matter channel, with the positive-leg normalization. Use a smooth, everywhere positive, rapidly decreasing form factor in the pair channel. The free complement energy $K$ is $E(p-k)+|k|$ for the moving matter, or $E(p)+E(k-p)$ for the radiation. At each fixed nonzero test momentum let $`E_*`$ denote the target line, and let $V$ map the input amplitudes to the corresponding source. Both complements satisfy $`K\ge E_*`$. For the matter channel the only equality is at the origin of emitted momentum, where the radial norm now integrates as $`\int_0^\epsilon r\,dr`$. The pair channel has a strict gap. In either block $`(K-E_*)^{-1}V`$ is square integrable. Choose the bare input matrix

```math
 e=E_* I+V^\dagger(K-E_*)^{-1}V .
```

Then $`(w,-(K-E_*)^{-1}Vw)`$ is an eigenvector of the block with diagonal entries $e,K$ and off-diagonal entries $V^\dagger,V$. Completing the square gives the full block lower bound $`E_*`$. This is a constructed momentum-dependent counterterm. A direct sum of such sectors shares the algebraic current but does not establish a single spatially local interacting field theory, or show how a material laboratory realizes the branches.

**Neutral matter.** For a neutral object $Q=0$ the charge argument can fail. A possible different source would be a transverse traceless field coupled to the flux of the conserved total momentum. If the charge in each momentum column tends to $p_j$ and the same continuity and regularity assumptions hold, the current at zero is $v_i p_j$. In three dimensions the transverse traceless projection of the symmetrized tensor has squared norm $|\Pi_u v|^2|\Pi_u p|^2/2$. This follows by subtracting half the transverse trace in the two-dimensional plane. For nonzero $p$ one can choose a patch of the supercritical circle where both factors are positive. The same angular obstruction applies **if** the actual radiation equation has this source with nonzero soft factor. See [Moore and Nelson on gravitational Cherenkov radiation](https://arxiv.org/abs/hep-ph/0106220) for the established physical mechanism. Conservation does not derive such a field, its coupling, or a gravitational field equation.

[The replay](current.py) checks the angular poles, the transverse tensor identity, anisotropic signed-shell calculations including the complex diagonal, the degree-five exception example, finite speed bounds and the infrared powers. The continuum and polynomial arguments are analytical.

## 7 · A finite-resolution test in the reverse direction

Can one reject a speed discrepancy using measurements at positive width, even when the two polarizations mix? The following test uses a two-dimensional radiation input and a **free pair continuum** coupled to it. Unlike section 4 it requires calibrated strength away from the exact energy surface. It can be conservative.

At each of $N$ distinct $t_j$ in a fixed direction, suppose a proposed speed discrepancy puts the whole energy interval $[t_j-L_j,t_j+L_j]$ strictly above the minimum pair energy, with $L_j>0$. Use a Hermitian vertex of degree at most $N$. For each setting write $t=t_j,L=L_j$ and use the two polarizations as the input basis. Let $G$ be the $2\times2$ matrix of the full resolvent projected on that input at $z=t+i\eta$, $\eta>0$. The score matrix is $`R=-\eta\,\mathrm{Im}\,G`$, with the operator imaginary part. The measured premise is $R\ge p_j I$ **for every coherent polarization**, $`0<p_j\le1`$. Two diagonal intensities alone do not certify this matrix inequality.

Write $K(p)=E(p)+E(tn-p)$ and $V$ for the map into the pair continuum with measure $d^3p$. On the interval take

```math
 (Vw)(p)=\frac{g(t,p)}{2\sqrt{W(p)W(tn-p)}}\,
 w^T F(t,p),\qquad |g|\ge g_*>0 ,
```

where $F$ contains the two transverse components of the section 3 vertex at the actual two outgoing legs. This fixes the normalization of $`g_*`$ and the momentum measure. Assume finite couplings, with any required cutoff outside the tested interval. There may be other independent continua, whose contributions add positive matrices. Arbitrary scattering between these continua is outside this calculation.

### 7.1 · Controlling all angles from a finite reading

For $K(p)=t+\delta$, $|\delta|\le L$, define

$$
 a=t A^{1/2}n,\quad H=\ell t+\delta,\quad S=\sqrt{H^2-|a|^2},
 \quad r=\sqrt{S^2/4-m^2},\quad
 B=I+(H/S-1)\frac{aa^T}{|a|^2}.
$$

All these levels have $H>0$ and $S>2m$. Parametrize by a direction $u$ on the unit sphere,

$$
 A^{1/2}p=a/2+rBu,\qquad W(p),W(tn-p)=H/2\ \pm\ (r/S)a\cdot u .
$$

Squaring verifies the two energies. Conversely, subtract their squares to solve for their difference in terms of $A^{1/2}p-a/2$, then add their squares to obtain this ellipsoid. Its volume Jacobian is

```math
 d^3p=\frac{r W(p)W(tn-p)}{S\sqrt{\det A}}\,d\delta\,d\Omega .
```

Indeed the radial-angular determinant before applying $A^{-1/2}$ is $(H/S)r^2[r'+r(\log(H/S))'(\widehat a\cdot u)^2]$ where the prime means differentiation in $\delta$. Substituting $r'=H/(4r)$ gives the formula.

All components of the signed legs are affine in $u$. Thus $w^T F$ on this sphere is a polynomial of degree at most $N$. For any such restriction $f$,

```math
 |f(u)|^2\le \frac{(N+1)^2}{4\pi}\int |f|^2\,d\Omega .
```

To see this, the sum of squared absolute values of an orthonormal basis is constant by rotation invariance and integrates to the dimension. Reducing powers of the third coordinate to degrees zero and one on the sphere gives dimension at most $(N+1)^2$. Apply Cauchy–Schwarz to the basis expansion.

Define $D(t,\delta)$ by the odd differences of section 4 with $s_i=r/\sqrt{b_i}$, $b_i=e_i^TA e_i$, and signed energies $`x_0=(t+\delta)/2+s\,d\cdot e_i`$, $`y_0=-(t+\delta)/2+s\,d\cdot e_i`$. These are points on the displayed sphere. At fixed $t$ the entries of $D(t,\delta)$ are polynomials of degree at most $N-1$ in $\delta$. In particular $D(t,0)=D(t)$. The two-point difference bound in each column gives

```math
 \|D(t,\delta)^T w\|^2\le
 \frac{(b_1+b_2)(N+1)^2}{4\pi r^2}
 \int |w^T F|^2\,d\Omega .
```

Let $\nu_w$ be the pair coupling measure, obtained by integrating $|(Vw)(p)|^2$ over momenta whose energies are in the specified set. Combining the Jacobian and angular estimate,

```math
 \frac{d\nu_w}{d\delta}\ge C\|D(t,\delta)^T w\|^2,\qquad
 C=\frac{\pi g_*^2 r(-L)^3}{S(L)\sqrt{\det A}(N+1)^2(b_1+b_2)} .
```

### 7.2 · From angular data to the zero-transfer charge

In the notation $G^{-1}/\eta=Y+iM$ with Hermitian $Y,M$, elimination of the complement gives

$$
 M\ge I+V^\dagger[(K-t)^2+\eta^2]^{-1}V,\qquad
 R^{-1}=M+Y M^{-1}Y\ge M .
$$

The second identity follows by taking the imaginary part of the inverse and then inverting. No simultaneous diagonalization is required. Thus for unit $w$ the integrated pair term is at most $1/p_j-1$. A polynomial $f$ of degree at most $N-1$ satisfies

```math
 |f(0)|^2\le\frac{N^2}{2L}\int_{-L}^L |f(\delta)|^2\,d\delta .
```

Use normalized Legendre polynomials and Cauchy–Schwarz. The squared basis sum at zero is bounded by $\sum_{k=0}^{N-1}(2k+1)/(2L)$ since odd Legendre polynomials vanish at zero and the even values have magnitude $\binom{2l}{l}/4^l\le1$ for $k=2l$. Apply this to each component of $D(t,\delta)^Tw$. Bounding the resolvent denominator by $L^2+\eta^2$ on the interval gives

```math
 |\det D(t_j)|\le\|D(t_j)\|^2\le
 B_j=\frac{N^2(L_j^2+\eta_j^2)}{2L_j C_j}(1/p_j-1).
```

By Hermiticity, the real part of the determinant is a polynomial of degree at most $N-1$ in $t^2$. Interpolate at zero. The necessary **finite test** is

$$
 4Q^2\le\sum_{j=1}^N
 \left|\prod_{i\ne j}\frac{t_i^2}{t_i^2-t_j^2}\right| B_j .
$$

Use conservative bounds on all inputs. Closely spaced settings can greatly amplify uncertainty. A violation rejects the joint assumptions about the two dispersions, current, coupling and response. It cannot say which assumption failed. The test only addresses the reverse process. Section 2's forward direction still uses exact regular branches or a separate steady-source model.

For $N=1$, $`Q=m=g_*=1`$, $d=0$, $A=I/4$, $t=4$, and $L=\eta=0.01$, this gives $C>0.629594$ and the **smaller** score eigenvalue is at most **0.003956**. For the displayed minimal vertex and $g=1$ throughout the interval, angular integration gives the scalar density $4\pi(1/4)r^3/(3S\sqrt{\det A})$ times the polarization identity. Integrating just this patch gives the stronger numerical ceiling near 0.000930 for that vertex. These numbers belong to the model. They are not measured photon intensities.

[The calculation](current.py) also checks the anisotropic Jacobian, the response identity for noncommuting matrices, and the integrated inequality and interpolation at five settings, four deliberately exceptional.
