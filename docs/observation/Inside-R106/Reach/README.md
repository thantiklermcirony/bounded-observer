[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R106/Reach/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How much of the instrument can one observer reach?

[R106](../README.md) · [Replay](../../../../papers/observation-2026-12-24/Inside-R106/Reach/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R106/Reach/results.txt)

**There are two different tasks.** Collecting independent contributions from the entire R105 cell before its reading deadline fails an exact causal bound. Detecting the instrument's action on a local field can succeed in classical linear response. The second task needs no view across one wavelength. It still has a serious quantum energy problem if a weak, spatially confined coherent packet must itself carry a reliable bit.

We use the expanding, spatially flat Einstein solution of R105, $6\pi G_{\rm N}=1$, on a cubic torus of unit coordinate periods. All signal bounds assume front speed at most one in that metric. For the Fixed test Maxwell channel this is its actual characteristic speed. The prescribed optical field in Material is slower at fixed controls. No result here establishes hyperbolicity of every coupled matter perturbation, defines a light cone for the rival bounce, or promotes a homogeneous quantum state to a local field theory.

## 1. A sharp causal bound including the sources

Let $V=a^3$ be cell volume, $p<0$ its canonical momentum, $W=-Vp$, $L=-1/p=e^x/2$ and $\tau$ proper time. The scalar kinetic momentum is $P_{\rm kin}=V\dot s/2$. Write $M,K\ge0$ for the possibly changing rest and radiation coefficients. Their powers of volume are fixed by the material model. The copy coupling is a momentum shift. On the constrained trajectory

$$
W^2=P_{\rm kin}^2+MV+K V^{2/3},\quad
\rho=L^{-2},\qquad
f_m=MV/W^2,\quad f_r=K V^{2/3}/W^2 .
$$

The two apparatus fractions sum to at most one. Hamilton's equations give $\dot V=2W$ and $\dot p=\rho+p_{\rm pressure}=(2-f_m-2 f_r/3)/L^2$. Introduce $u=(2-f_m-2 f_r/3)^{-1}$. Then

$$
\frac12\le u\le1,\quad
\frac{d\tau}{dx}=Lu,\qquad
\frac{d\log a}{dx}=\frac{2u}{3},\qquad
\frac{d\log W}{dx}=2u-1 .
$$

For an event at $x_f$ and an earlier slice at $x_i$, put $D=x_f-x_i$. The comoving light radius is $\int d\tau/a$. Its physical radius **on the earlier slice** in the covering space is

```math
R_i=L_i\int_0^D u(t)\exp\left[\int_0^t(1-2u(r)/3)\,dr\right]dt
\ \le\ L_i B(D),
```

where $t=x-x_i$ and the exact envelope is

```math
B(D)=
\begin{cases}
3(e^{D/3}-1), & 0\le D\le 3\log(3/2),\\
e^{2D/3}-3/4,&D\ge3\log(3/2).
\end{cases}
```

**Proof.** Both pieces match in value and derivative. With $B(0)=0$ this function solves

```math
B'=\max_{1/2\le v\le1}\{v+(1-2v/3)B\}.
```

Differentiate the exponential in the integral multiplied by $B(D-t)$. The result is at most minus the integrand. Integration proves the bound. Equality requires $u=1$ for the final $3\log(3/2)$ units or the entire interval if shorter, and $u=1/2$ earlier. These are dust and stiff matter respectively. The bound is sharp over the allowed pressure range, with smooth transitions approximating the switch. The particular apparatus need not saturate it.

The backward cone cuts the initial slice in a ball, with possible periodic identifications. Thus the accessible fraction and the proper matter energy contained in that fraction satisfy

$$
f_{\rm reach}\le\min\left(1,\frac{4\pi L_i^2 B(D)^3}{3W_i}\right),\qquad
E_{\rm reach}\le\frac{4\pi}3 L_i B(D)^3 .
$$

These bounds use the actual homogeneous density. They refer to the energy on a specified slice, with no claim about an energy conserved over time. Wrapping can only lower the ball volume. The farthest point on a unit cubic torus is at coordinate distance $\sqrt3/2$. Complete access therefore requires

$$
E_{\rm cell}=V_i/L_i^2\le(2/\sqrt3)^3 L_i B(D)^3 .
$$

A moving receiver, relays and previously shared randomness cannot bring a fresh causal influence to the final event from outside its past cone. This statement assumes local causal dynamics and no input-dependent information sent before the stated slice.

## 2. The large-charge limit and the small-cell alternative

The classical R105 trajectory used here has $\dot s=2P_{\rm kin}/V$, $M=1+F_1$ and $K=q^{1/3}(1+F_{2/3})$. At exact calibration with equal populations the nonnegative profiles are

$$
F_j(s)=A_j[r_j f(s+h)+2f(s)+f(s-h)/r_j]/2,\qquad
r_j=e^{jh},\quad A_j=\frac{2\pi}{(r_j+1/r_j)\cosh(h)^j-2}.
$$

Here $h=\log2$, $w=0.05$, and $f$ is the unit-area profile in section 3. The last interaction near $s=1$ writes the two probe outcomes by a scalar momentum shift. The readout window ends at $x=1.25$. These are model choices.

Take the last reading deadline $x_f=1.25$. As in R105 start the classical trajectory at $x=s=-1$ with positive kinetic charge $q$. Then $W_i\ge q$ throughout. Also $|ds/dx|=2u|P_{\rm kin}|/W\le1$ because $1/u\ge 1+(P_{\rm kin}/W)^2$. Thus $s=0$ occurs no earlier than $x=0$ if reached at all. Both $L_i B^3$ and $L_i^2 B^3$ decrease with $x_i$ at fixed deadline, directly from the two formulas for $B$.

| Earliest $x_i$ | Physical radius ceiling | Energy in causal ball, at most | Fraction ceiling at $q=2^{36}$ | Maximum cell energy for complete access |
|---:|---:|---:|---:|---:|
| $-1$ | 0.68641 | 40.039 | $1.072\times10^{-10}$ | 14.717 |
| $0$ | 0.77549 | 7.815 | $5.686\times10^{-11}$ | 2.873 |
| $\log 2$ | 0.61189 | 0.960 | $1.397\times10^{-11}$ | 0.353 |
| $1$ | 0.35435 | 0.101 | $1.996\times10^{-12}$ | 0.038 |

The physical radius column is for that exact starting mark. The decreasing energy and fraction bounds also apply to later starts. In particular at the central mark the fraction vanishes as $1/q$ even though the cell's pulse phases remain finite. This price is hidden by the homogeneous truncation. Complete collection of independent data generated at $x=0$ requires at least

$$
x_f\ge \tfrac32\log\left[\tfrac{\sqrt3}2(4q)^{1/3}+\tfrac34\right]
$$

for the two large charges, giving $12.9542$ at $2^{36}$ and $17.1129$ at $2^{48}$. No such retention time was proved in R105. The obstruction concerns the deadline. If expansion continues indefinitely with the same bounds on $u$, the integrand in section 1 exceeds or equals $e^{t/3}/2$, and the whole finite torus eventually enters the cone.

**Shrinking the cell does not preserve the same instrument.** The central equal-population rest pulse alone costs

$$
M(0)=1+e^{\zeta_1}A_1\frac4{3w}>148,\qquad
A_1=2\pi/1.125,\quad w=0.05,\quad|\zeta_1|\le0.01 .
$$

Even ignoring all other sources this exceeds 7.815, the entire ball budget. This contradiction for complete access survives arbitrarily reducing $q$ while keeping the pulse energy, positive sources, start, normalization and deadline. Cutting a homogeneous subregion of fraction $f$ while preserving densities scales $V,P_{\rm kin},M$ by $f$ and $K$ by $f^{4/3}$. The dust current and its phase-space action also scale by $f$. Restoring one unit of register action with the original energy law inside that fraction increases its required density by $1/f$. Such concentration changes the model.

**A stronger conditional test for a local replacement.** Stay on the classical large-charge trajectory of Fixed with exact calibration. On $|s|\le0.05$ its bounds $1\le W/q<1.001$, $1\le d\log V/ds<1.003$ imply $0\le x-s\le0.003(s+1)$ by integration from $-1$. Hence the whole pulse lies in $-0.05\le x\le0.0532$. Also $L<0.528$ and $u\le[1+1/(1.003)^2]^{-1}<0.502$. The proper duration is below 0.02736. Section 1 bounds all the matter energy in the causal ball at each instant by 8.612. Suppose a replacement uses nonnegative diagonal branch energies, equal populations and the same interval, with its mean energy never exceeding this whole ball budget. Set $\hbar=1$. The relative phase from these energies satisfies

$$
|\Delta\theta|\le\int (E_0+E_1)d\tau
\le 2(8.612)(0.02736)<0.472 .
$$

By comparison, the intended central relative rest phase is $`A_1\int f(s)V/P_{\rm kin}\,ds`$ for the nonnegative normalized pulse $f$. The bounds above put it between 2.65 and 2.96 radians, below $\pi$. Modulo $2\pi$ cannot remove the gap. This excludes a direct positive-energy replacement with that budget and timing. It leaves other control schemes, longer operation, locally different geometry and energy supplied in advance open.

**What one bit means.** The same classical selector at every point can repeat the same reading. No collection is required in that case. A contrasting quantum example is a spatially uniform single excitation carrying either of two orthogonal internal labels. Assume a factorization into the accessible region and its complement, each with a vacuum. Tracing out the complement gives $(1-f)|0\rangle\langle0|+f|j\rangle\langle j|$ for label $j$ and fraction $f$. The optimal equal-prior success is $(1+f)/2$, since only the non-vacuum part conveys the label. This is an example of an encoding assumption. R105's reduced register has no specified spatial encoding. Its 0.995 bound cannot be converted to either local success or local failure by this example alone.

## 3. A local signal that needs no trip across the cell

For clarity the large-charge estimates used here and above can be checked without a simulation. Write $v=V/q$, $y=W/q$, $p_s=P_{\rm kin}/q$ and $b=K/q^{1/3}$. Take $q=2^{36}$. At $s=x=-1$ the constraint gives $`1<y<1.00001`$ by substitution with $v=e^{-1}y/2$ and $p_s=1$. Up to a first exit from $1\le y<1.001$, $`0.18<v<1.3`$ on $-1\le s\le0.8$, the profile bounds $M,b<600$ give

$$
p_s=\sqrt{y^2-(Mv+bv^{2/3})/q}\in(0.999,1.001),\qquad
0\le\frac{dy}{ds}=\frac{Mv+(2/3)bv^{2/3}}{2q p_s}<10^{-7}.
$$

Also $1\le d\log v/ds=y/p_s<1.003$. Integrating for at most 1.8 scalar units keeps both upper bounds strict. Monotonicity prevents a lower exit. This is the Fixed trajectory estimate.

A different question asks whether switching took place **here**. Use the weak, additional Maxwell field of Fixed at $q=2^{36}$, $Q=q^{1/3}=4096$, $k=6\pi$. Use the middle pulse alone and $-0.06\le s\le0.06$, with exact calibration and the homogeneous equal-population background. This channel has zero background of its own, so to first order in its amplitude its stress and force on the controller vanish. Its transverse equation in conformal time is

$$
(ZA')'+k^2 ZA=0,\qquad Z=(1+F)^{-1},\qquad
F=A_{2/3} f(s),\quad A_{2/3}=10.96503314\ldots .
$$

Here $f(s)=4\cos^4(\pi s/(2w))/(3w)$ on $[-w,w]$ and zero elsewhere. The coefficient is $2\pi/[(r+1/r)\cosh(\log2)^{2/3}-2]$ for $r=2^{2/3}$. For $v=V/q$, $p_s=P_{\rm kin}/q$,

```math
Q\,d\eta/ds=v^{2/3}/(2p_s).
```

The Fixed bounds give $`0.29<Q\,d\eta/ds<0.34`$ throughout this short interval. In detail $`e^s/2\le v\le1.00001\,e^s e^{0.003(s+1)}/2`$ and $`0.999<p_s<1.001`$. The conformal range is less than $R=0.041/Q$. Between $s=-0.6$ and $-0.06$ the same calculation gives a lower derivative bound $0.20$, hence a preparation range exceeding $0.108/Q>2R$. A central instruction can reach pre-positioned actuators throughout the required preparation ball by a metric-speed signal. This assumes an available command channel and prepared scalar triggers. It does not construct the actuators or their supplies.

Start with $A=1$, $A'=-ik$. At exit write $A=\alpha+\beta$ and $A'=-ik(\alpha-\beta)$. Conservation of the signed wave current gives $|\alpha|^2-|\beta|^2=1$. For completeness, put $B=ZA'/(-ik)$. The generator on $(A,B)$ is $-ik$ times the matrix with zero diagonal and off-diagonal entries $1/Z,Z$. Its maximum row sum in absolute value is $k(1+F)$. The integrated norm is bounded by $d=(k/Q)0.34(0.12+A_{2/3})$. The first term for $\beta$ is $-ik\int(1/Z-Z)d\eta/2$. Since $1/Z-Z\ge F$, the ordered exponential remainder gives

```math
|\beta|\ge \frac{k}{2Q}\,0.29 A_{2/3}-(e^d-1-d)>0.0071 .
```

**One event suffices for the classical field comparison.** Use circular initial data in a real field, taking the real part of $A(\eta)(\mathbf e_1+i\mathbf e_2)e^{ikz}$ for the vector potential. At exit the transverse electric and magnetic fields are represented by complex coefficients $ik(\alpha-\beta)e^{ikz}$ and $k(\alpha+\beta)e^{ikz}$ in the same basis, with a common redshift and amplitude. Directly in a comoving orthonormal frame form

$$
\mathcal I=\frac{\sqrt{(|\mathbf E|^2-|\mathbf B|^2)^2+4(\mathbf E\cdot\mathbf B)^2}}
{|\mathbf E|^2+|\mathbf B|^2}
=\frac{2|\beta|\sqrt{1+|\beta|^2}}{1+2|\beta|^2}>0.014 .
$$

Position, gain and carrier phase cancel. A passive channel on this background gives zero. For $\mathbf Y=\mathbf E+i\mathbf B$ the reading is $|\widehat{\mathbf Y}\cdot\widehat{\mathbf Y}|$, where the hat denotes normalization in Hermitian norm and the dot is bilinear. Relative vector error $\epsilon<1$ moves the normalized vector by at most $2\epsilon$, hence changes the reading by at most $4\epsilon$. A threshold of 0.007 separates the two ideal cases at $\epsilon=0.001$. The calculation needs access to both fields in the same comoving frame and a known initial polarization. It concerns this additional channel, not a recovery of two memory bits.

## 4. Compact initial data and the energy needed to satisfy Gauss's laws

The wavelength is $1/3$ in cell coordinates. The observing radius is about $10^{-5}$. It might appear necessary to prepare a whole wavelength. In fact prepare the circular data only in the ball of radius $R$ above, and complete them to constraint-compatible data vanishing outside $S=2R$. Since $Z=1$ initially, the two constraints are $\nabla\cdot\mathbf E=\nabla\cdot\mathbf B=0$. In conformal variables the principal part propagates at unit speed. Uniqueness in the backward cone gives exactly the same central exit fields as the extended plane wave. Since the propagation range is below $0.0408/Q$, a comoving receiving ball of radius $0.0002/Q$ still fits inside the guaranteed region. The localized solution is broadband. No low wave number approximation is being applied to all its Fourier components.

Here is a sharp energy calculation for this preparation problem. Use the Euclidean coordinate ball on the given flat slice. At fixed scale factor the ratio of proper energies equals that of the conformal quadratic energies. For either vector $\mathbf b$ in the prescribed interior let $g(\mathbf n)=\mathbf n\cdot\mathbf b(R\mathbf n)$, with zero mean by Gauss's law. In the shell $`R<r<S`$ minimize $\int|\mathbf b|^2$ among divergence-free fields with radial component $g$ at $R$ and zero at $S$.

The minimizer is $\nabla U$, with $U$ harmonic and the stated radial derivatives. Every admissible difference has zero divergence and zero normal component at both boundaries, hence is orthogonal to $\nabla U$ by integration by parts. For the degree-$`l`$ spherical harmonic projection $g_l$, $l\ge1$, the two radial powers $r^l,r^{-l-1}$ give $U_l(R)=-R b_l g_l$ with

$$
b_l=\frac{1/l+(S/R)^{2l+1}/(l+1)}{(S/R)^{2l+1}-1}.
$$

Integrating by parts again gives the **exact minimum shell norm squared** $R^3\sum_{l\ge1} b_l\int|g_l|^2d\Omega$. Tangential jumps are allowed for these finite-energy initial data. The matched normal components ensure the constraints distributionally. Smooth approximations can start with slightly more interior radius and slightly smaller exterior radius, then convolve with a small radial mollifier. In the inner ball the single spatial mode is multiplied by a common factor tending to one. Rescale to restore its amplitude. The strict causal margin is preserved.

For $S/R=2$, $b_l$ decreases from $b_1=5/7$. For either circular field the magnitude $b_0$ is constant inside, and integration in azimuth gives $\int|g|^2d\Omega=4\pi b_0^2/3$. Its degree-one component is $\mathbf n\cdot\overline{\mathbf b}$, with the bar the ball average. Indeed integrate $\nabla\cdot(x_i\mathbf b)$ over the ball. The average has magnitude $`b_0\,3(\sin z-z\cos z)/z^3`$ at $z=kR$, at least $b_0(1-z^2/10)$ here by averaging $\cos(kx_3)\ge1-k^2x_3^2/2$. Summing both field contributions gives

$$
1+\frac57(1-z^2/10)^2
\le\frac{E_{\rm minimum}}{E_{\rm interior}}
\le\frac{12}{7}.
$$

The two ends differ by less than $6\times10^{-9}$. For a sharper independent check let $c(z)=3(\sin z-z\cos z)/z^3$. Rotate axes so the unit-amplitude normal data are $n_1\cos(zn_3)+n_2\sin(zn_3)$. The only nonzero projections of degrees one and two are $c n_1$ and $-5c' n_2 n_3$. This follows by differentiating the angular mean $c=3\langle n_1^2\cos(zn_3)\rangle$ and using $\langle n_2^2 n_3^2\rangle=1/15$. Their fractions of the normal norm squared are $c^2$ and $5(c')^2$. All higher coefficients cost less per norm than $b_2=67/186$. Bounding the Taylor series by $1-z^2/10\le c\le1-z^2/10+z^4/280$ and $-c'\ge z/5-z^3/70$ gives the minimum energy ratio **1.7142857117647** to the displayed accuracy. The replay uses rational upper and lower bounds.

This includes the field energy needed to close the flux outside the observing ball. No work cost for an external current, apparatus or receiver is included.

For prescribed $Z$ and a finite packet, the conformal Hamiltonian is $\int(|\mathbf D|^2/Z+Z|\mathbf B|^2)d^3x/2$ in conformal fields. Its explicit derivative has magnitude at most $|(\log Z)'|$ times the Hamiltonian. Hence even through this switch the energy amplification is bounded by $(1+A_{2/3}\max f)^2$. Scaling the initial classical amplitude down suppresses the stress and control source quadratically throughout the pulse. This is a test-field result. The ratio itself gives no lower bound on detectable field amplitude and no proof of a nonlinear localized Einstein solution.

## 5. Why a weak classical packet need not make a reliable quantum bit

Consider the separate task of distinguishing a known coherent displacement from vacuum with equal priors. Use $\hbar=1$, the free transverse Maxwell quantization at launch, zero harmonic flux and a common background. Require only that the **classical displacement** is supported inside $S$. Vacuum fluctuations are not confined there. The compact divergence-free displacement has zero spatial mean by integration of $\nabla\cdot(x_i\mathbf b)$ across its support.

Let $e_{\mathbf n}$ be half the squared Fourier norms of its conformal electric and magnetic data summed at index $\mathbf n$. Then $E_\eta=\sum e_{\mathbf n}$ is energy above vacuum in conformal units and the mean excitation number is $\overline N=\sum_{\mathbf n\ne0} e_{\mathbf n}/(2\pi|\mathbf n|)$. These total formulas follow from the free oscillator modes, with opposite spatial indices paired for real data. Proper energy is $E_\tau=E_\eta/a_i$.

The support volume fraction is $f_S=4\pi S^3/3$. Cauchy–Schwarz gives $e_{\mathbf n}\le f_S E_\eta$ for every Fourier coefficient. The shell $`\|\mathbf n\|_\infty=j`$ contains $24j^2+2$ lattice points. Summing the first $J$ shells explicitly and bounding all higher ones by their maximum inverse frequency gives

$$
\frac{\overline N}{E_\eta}
\le\frac{f_S[12J(J+1)+2(1+\log J)]+1/(J+1)}{2\pi}
<1.111 S
$$

at $J=10739$ for this packet. This inequality is conservative. No optimal localization constant is claimed.

The squared overlap with vacuum is $e^{-\overline N}$. Diagonalizing the two-state density difference gives optimal equal-prior success $(1+\sqrt{1-e^{-\overline N}})/2$, even allowing a global measurement. See the [coherent-state discrimination example](https://arxiv.org/pdf/1609.01968#page=4). Reaching 0.995 for **this presence test** requires $\overline N\ge-\log(4\cdot0.005\cdot0.995)$. At launch $a_i<0.8Q$ and $\rho_i<5$ from the bounds in section 3. It follows that

$$
E_\tau>53,\qquad E_{\rm background}(S)
<5(4\pi/3)(0.8QS)^3<0.006 .
$$

Such a coherent bit would greatly exceed the undisturbed background energy within the proposed support. It cannot at once have this reliability, localization and a small local energy budget. This comparison is for the same subsequent channel acting on both inputs. It does **not** bound discrimination between two channels that can act differently even on vacuum. Nor is it a bound on every encoding, prior preparation or quantum detector. It identifies what the classical construction still owes a localized quantum observer.

## Replay

Run **python check.py** with Python 3 and the standard library. The [output](../../../../papers/observation-2026-12-24/Inside-R106/Reach/results.txt) includes the analytic envelope, 6,144 piecewise-constant controls, integration of the loaded geometry and test wave at two resolutions, the field invariant at 100 carrier phases, and the two energy bounds. For the central pulse alone the integrated opposite amplitude is about 0.008007 and the local invariant about 0.016013. The comparison uses the R105 profiles as a specified physical example and supplies no cosmological measurements.
