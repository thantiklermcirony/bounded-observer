# A gravitating three-state memory can read a sign of curvature

**R63 · Daniel John Murray · Conditional research note**  
[Programme guide](../README.md) · [Try the comparison](../Demo/index.html) · [Proof steps in Lean](Memory.lean) · [Log](Lean-log.txt) · [Interval calculation](check.py) · [Transcript](results.txt)

Start three experiments with the same spatial geometry, expansion, total stress and blank memory. Change only how two fields move together in their space of possible values. After the volume has doubled, a single fixed measurement of the memory distinguishes three specified laws with probability above **99.999% in each case** in the model below. The memory has mass, exerts pressure, changes the expansion and stops recording without an external clock.

The distinction depends on symmetry. A bias in the reader can make the *flat* law leave exactly the same final state as either curved law. Direct the bias along a third axis, preserving interchange of the two measured directions, and the ambiguity goes away in the tested family. A small residual bias has an explicit error budget.

These probabilities are predictions conditional on chosen laws, units, preparations, phase gain and a measurement. They give no probability that any one law describes nature. In particular the curvature is that of an **internal two-field surface**. The spatial metric in every trial is intrinsically flat.

## 1. The experiment and what was put in by hand

Use dimensionless units with $c=8\pi G=1$, signature $(-+++)$ and zero cosmological constant. Use classical Einstein evolution with spatially homogeneous stress and a quantum state sourcing the metric through **expectation values**. This last choice is a physical assumption. We retain only homogeneous degrees of freedom of the reader. We assume an ideal final measurement, with the same calibration in all trials. A derivation of the measuring electronics, of quantized gravity or of inhomogeneous material stability would require further work.

Space is a three-torus with comoving material coordinates and metric
$$
 ds^2=-dt^2+a^2 dx^2+b^2 dy^2+c_s^2 dz^2 .
$$
Put $V=abc_s$, $u=\log(a/b)$ and $r=\log(c_s/\sqrt{ab})$. The initial scale factors equal one. The stretches are measured relative to marked material labels. Rescaling coordinates without rescaling these reference lengths would change the experiment. The three scale factors can differ.

### The fields being tested

Take a wave map with positive target metric
$$
 d\sigma^2+f(\sigma)^2 d\chi^2+d\beta^2+d\gamma^2 ,
 \qquad (\chi,\beta,\gamma)=k(x,y,z),\qquad \sigma=\sigma(t).
$$
Use angle periods $2\pi$. The common spatial period $32\pi$ works for every $k=1,1/2,1/4,1/8,1/16$ used in the numerical examples. For a continuous family $k\downarrow0$ one may vary the period as $2\pi/k$. This changes the size of the whole universe in the family. The per-cell cost below excludes that extra volume. The $\chi$ circle in the negative case implements a quotient, so the claim is local in the target geometry.

| Curvature $K=-f''/f$ | $f$ | Local geometry |
|---|---|---|
| $-1$ | $\cosh \sigma$ | Hyperbolic, the unit UHL specialization |
| $0$ | $1$ | Flat |
| $+1$ | $\cos \sigma$ | Spherical, near the equator |

The negative row uses exactly the two-dimensional [R61 metric](../../R61/UHL.md). The two free reference windings provide a comparison in the same spacetime. We assume them and their equal normalization. One-axis bounded addition alone does not supply these fields, a spatial torus or a field equation.

### The material and its memory

Set $`F=(2-V)_+^3`$, $L=1/16$, $M=15/16$ and
$$
 Q=3u^2/4+r^2,\qquad
 T=d_x(3u/4-r/2)+d_z r .
$$
The two coefficients describe a preferred stretch along $x$ or $z$. For example $3u/4-r/2=\log(a/\sqrt{bc_s})$. Use a diagonal three-level Hamiltonian. Its eigenvalues are the **energy per unit initial volume** below times the initial cell volume $v_c$,
$$
 E_j=E+j L F u,\qquad
 E=M+F[L(1+Q)+(V-1)^2T],\qquad j=-1,0,1 .
 \tag{1}
$$
Prepare the pure state $\sum_j |j\rangle/\sqrt3$ with aligned phases. The populations remain constant because the Hamiltonian stays diagonal. The expected energy per initial volume is $E$. This same Hamiltonian gives both the phase response and the stress. Differentiating at fixed quantum state, the mean density and principal pressures are

```math
 \rho=E/V,\qquad p_i=-\frac1V\,\partial_{\log a_i} E,\quad (a_1,a_2,a_3)=(a,b,c_s).
```

Indeed the work of changing one length is $`-p_i V\,d\log a_i`$ per initial volume. Thus $dE/dt=-V\sum_i p_i\dot a_i/a_i$. The state contributes no extra term since its instantaneous generator commutes with the energy observable. This is an elastic constitutive model with no external time-dependent drive. $M$ remains after the switch. The homogeneous pressures obey momentum conservation, since they are spatially constant with no momentum flux.

The common terms in (1) are essential. The term odd in $j$ has zero expectation in the chosen state. Its **stress fluctuations** still matter for the interpretation in §6. This is a mean-field model of a uniform medium, or of identical cells restricted to a common homogeneous state. It is not a localized isolated atom in empty space.

## 2. One coupled evolution

Dots denote proper time derivatives. Use $d\tau=dt/V$ and primes below for $\tau$ derivatives, with $g_f=df/d\sigma$. Define
$$
 W=\dot V,\quad U=u',\quad H=r',\quad P=\sigma',\qquad
 (X,Y,Z)=V^2(a^{-2},b^{-2},c_s^{-2}).
$$
In particular $Y=Xe^{2u}$ and $Z=Xe^{u-2r}$. The spatial trace-reversed equations are

```math
 R^i{}_i=\dot h_i+\frac{\dot V}V h_i=
 \frac{k^2}{V^2}(X f^2,Y,Z)_i+p_i+\frac12(\rho-\sum_j p_j),
 \qquad h_i=\dot a_i/a_i ,
```

without summing $i$. The winding fields solve their divergence equations because there is no spatial variation of the coefficients. The $\sigma$ equation is $(V\dot\sigma)^{\cdot}=-k^2 V f g_f/a^2$. The mixed Einstein equations vanish. Summing and differencing the spatial equations gives

```math
\begin{aligned}
 V'&=VW,&t'&=V,& u'&=U,&r'&=H,\\
 W'&= k^2(X f^2+Y+Z)+\tfrac32 V(E+VE_V),\\
 U'&= k^2(X f^2-Y)-2VE_u,\\
 H'&= k^2[Z-(X f^2+Y)/2]-\tfrac32 VE_r,\\
 X'&=X(4W/3-U+2H/3),\\
 P'&=-k^2X f g_f,& f'&=g_fP,& g_f'&=-K f P .
\end{aligned} \tag{2}
```

The time-time constraint is
$$
 W^2=\tfrac34 U^2+H^2+3VE+
       \tfrac32[P^2+k^2(Xf^2+Y+Z)] . \tag{3}
$$
It follows by multiplying $`\sum_{i<j}h_i h_j=\rho_{\rm total}`$ by $3V^2$. Differentiation using (2) makes the derivative of its residual identically zero. The [formal algebra](Memory.lean) verifies this cancellation including all three derivatives of $E$.

Initially $\sigma=0,\ g_f=0,\ f=X=Y=Z=V=1$, $U=H=u=r=0$, $P=k=\epsilon$ with $0<\epsilon\le1$ and $W=\sqrt{3+6\epsilon^2}$. All momenta, densities and pressures seen by gravity match between the three experiments. The matter density of the reader is one at launch. At $\epsilon=1$ it accounts for one third of the total density. The hidden biases have zero value and first derivatives in the initial energy contribution. They cannot be found by measuring initial stress alone. Unlike [the remote launch](../../R62/Launch.md), we make no claim of a shared nonzero early time interval.

## 3. Why the sign survives a moving, gravitating reader

Take $|d_x|,|d_z|\le 0.15$. We first bound the full trajectory, including the biased runs used to challenge the detector.

**Positive energy and finite evolution.** Write $s=V-1$ for $1\le V\le2$. Weighted Cauchy gives $|T|\le0.26\sqrt Q$ and $|u|\le2\sqrt{Q/3}$. Completing the square in $\sqrt Q$ bounds $E$ below by $M-(0.26)^2/(4L)>0.66$. Hence (3) keeps $W>0$ and

```math
 \left\|\frac{d}{d\log V}(\sqrt3\,u/2,r)\right\|\le1,\qquad
 \sqrt Q\le\log V<0.7,\qquad
 |\sigma|\le\sqrt{2/3}\log V<0.57 .
```

This keeps $f$ positive. With $s^2(1-s)^3\le0.03456$ and $1+Q+j u\ge2/3$, even the individual energies $E_j$ exceed $0.93$. The logarithmic directional expansion fractions $h_i V/W$ lie between $-1/3$ and $1$ by the same shear bound. For example the first equals $1/3+U/(2W)-H/(3W)$ and the deviation has magnitude at most $2/3$. Thus $1\le X,Y,Z\le 2^{8/3}$. All the right sides for $W,U,H,P$ stay bounded in volume time, and

```math
 \tau_*=\int_1^2\frac{dV}{VW}\le
 \frac{2(1-1/\sqrt2)}{\sqrt{3(0.93)}}<0.4 .
```

These estimates give continuation through the doubling event and continuous dependence on the parameters. After doubling the material behaves as homogeneous dust. Positive expansion persists by (3), so the coupling stays off. The same bounded-volume argument works on any later finite volume interval using the smooth target representation. Only a short continuation past doubling is needed for the read.

**Pressure check.** On this trajectory each level separately satisfies $|p_{ij}|< E_j/V$, where $p_{ij}$ is the pressure of level $j$ along axis $i$. The volume part of the logarithmic derivative of $L F(1+Q+ju)$ has magnitude at most $3L(1+0.49+0.81)<0.432$ since $V(2-V)^2\le1$. The volume part of the bias is bounded by
$`(6/16+4\cdot27/256)\,0.26\cdot0.7<0.146`$ using $s^2(1-s)^2\le1/16$ and $s(1-s)^3\le27/256$. Each shape derivative has magnitude at most $L(2\cdot0.7+1)+0.03456\cdot0.26<0.16$, because each axis increment has unit length in the norm defining $\sqrt Q$. Adding these bounds suffices. This checks an energy inequality along the solution. It gives no wave speed or stability result for a continuum of disturbed cells.

**The symmetry test.** Now set $d_x=0$, allowing the full range of $d_z$. Subtract the two measured directions in (2) and use $Y=Xe^{2u}$. This gives the exact scalar equation
$$
 u''+A(\tau)u=k^2 X(f^2-1),\qquad
 A=k^2\frac{Y-X}{u}+3LVF . \tag{4}
$$
The quotient is defined by continuity at zero. It lies between twice the smaller and twice the larger of $X,Y$, by the mean value theorem. Consequently $0\le A<14$.

Fix the coefficients along an actual solution. The forward kernel $G(\tau,\xi)$ of (4) starts with value zero and unit derivative at $\xi$. Until a first subsequent zero it is concave and bounded by $h=\tau-\xi$. Integrating the equation twice gives

```math
 G(\tau,\xi)\ge h-14h^3/6>0\qquad(0<h\le0.4).
```

This excludes such a zero. The source $f^2-1$ is $\sinh^2\sigma$, zero or $-\sin^2\sigma$ in the three trials. Since $P(0)=\epsilon>0$, each nonzero source has its strict sign just after release and cannot reverse sign. Integrating against $G$ proves

```math
 \boxed{\mathrm{sgn}\,u=\mathrm{sgn}\,I=-K,\qquad
 I=\int_0^{t_*}F(V(t))\,u(t)\,dt} \tag{5}
```

for $`0<t\le t_*`$ in the assertion about $u$, where $`V(t_*)=2`$. The proof does not require either of the other two stresses to vanish. A known material bias axis can be assigned to $z$ and the matched fields placed in its transverse plane. An unknown general anisotropy need not allow that choice.

## 4. What the memory stores and what a wrong calibration can do

For effective action unit $\hbar_{\rm eff}$ the relative phase per level is $\phi=\Omega I$, with $\Omega=L v_c/\hbar_{\rm eff}$. After doubling, every level has the same energy and pressure. The relative phases freeze. Up to a common phase the final state is
$$
 |\psi\rangle=3^{-1/2}\sum_{j=-1}^1 e^{-ij\phi}|j\rangle .
$$
Measure in the common orthonormal basis $|b_l\rangle=3^{-1/2}\sum_j e^{2\pi i j l/3}|j\rangle$, $l=-1,0,1$. The Born probability of label $l$ is
$$
 p_l=\left[\frac{1+2\cos(\phi+2\pi l/3)}3\right]^2 . \tag{6}
$$
A relabeling $j\mapsto-j$ gives the conjugate amplitude convention in the exhibit. The apparatus needs coherent preparation and access to this Fourier basis. The Hamiltonian no longer distinguishes the levels at readout, so this basis is compatible with final energy conservation. The measurement itself is idealized. A diagonal mixture with the same populations has exactly the same mean gravity and gives $1/3$ for every output.

**One fixed design for all three rows.** At $\epsilon=1$ we chose $`\Omega=5\,454\,000`$ to map the calculated curved responses close to $\pm2\pi/3$. This is design using the alternatives. It is not a fitted observation of nature. One cell initially has energy $`v_c=87\,264\,000\,\hbar_{\rm eff}`$ in these time units. For example choose $N$ identical comoving cells with $v_c=(32\pi)^3/N$ and the corresponding $`\hbar_{\rm eff}=v_c/87\,264\,000`$ in dimensionless units. This specifies the physical scale in the model. No numerical SI sensitivity or feasibility is implied.

| $K$ at zero bias | Proper time to double | $\log(a/b)$ at doubling | Accumulated $10^7 I$ | Correct label, lower bound |
|---|---:|---:|---:|---:|
| $-1$ | 0.27574303 | +0.000205634 | +3.835880859 | 0.999996 |
| $0$ | 0.27582710 | 0 | 0 | 1 |
| $+1$ | 0.27591176 | −0.000206998 | −3.844377909 | 0.999996 |

The time, stretch and integral columns are rounded. The exact flat row follows from symmetry. The [enclosures](results.txt) establish two additional statements at the same gain. They cover simultaneous parameter intervals, without a probability distribution over material biases.

* For $d_x=0$ and **every** $|d_z|\le0.15$, the absolute phase error $|\phi+2\pi K/3|$ is below $1/400$ and $p_K>0.99999$.
* For **every** $|d_x|\le0.001$ and $|d_z|\le0.15$, the error is below $3/125$ and $p_K>0.9996$.

The [Lean bounds](Memory.lean) use $\cos x\ge1-x^2/2$ to turn a verified phase budget into a probability. If the combined phase and measurement calibration error is larger, the table has to be recomputed. Doubling the gain can even exchange the two curved labels because phase wraps.

**Counterexample with identical blank data.** Keep $d_z=0$. In a flat trial at $d_x=-0.15$ the accumulated $10^7 I$ exceeds $3.9878$. At $d_x=+0.15$ it is below $-3.9878$. These values straddle both unbiased curved outputs and the flat output is zero at $d_x=0$. Continuous dependence supplies an intermediate bias giving **exactly** the same integral as each curved case. Either match holds at every gain for fixed classical loading. The initial metric, expansion, energy and stress still agree. The final relative state agrees as well. The full metric histories need not agree. A separate measurement of the bias, the elapsed time, or a second preparation could expose the difference. This is why the material symmetry must be independently established.

## 5. A fourth-power cost from inside the same experiment

Fix the material coefficients with $d_x=0$. Use $k=P(0)=\epsilon$ and hold the normalized initial loading fixed. Smooth dependence on the initial data in (2), using $V$ as the independent variable up to two, gives an expansion about $\epsilon=0$. At zero the solution has $u=0$. Write $X_0,V_0,\tau_0$ for background quantities. Since the force on $P$ is $O(\epsilon^3)$, $\sigma=\epsilon\tau+O(\epsilon^3)$. The geometric coefficients change by $O(\epsilon^2)$ because the sign of $\epsilon$ can be reversed with that of $\sigma$ and all gravitational sources unchanged. Therefore
$$
 k^2 X(f^2-1)=-K\epsilon^4 X_0 \tau^2+O(\epsilon^6).
$$
The kernel in (4) changes by $O(\epsilon^2)$ by its linear integral equation. The doubling time changes by $O(\epsilon^2)$ since $V'>0$. Integrating (4) and the phase gives

```math
 I_K=-K\,C\,\epsilon^4+O(\epsilon^6),\quad
 C=\int_0^{\tau_{*,0}} V_0 F(V_0)
  \int_0^\tau G_0(\tau,\xi)X_0(\xi)\xi^2\,d\xi\,d\tau>0 .
```

Here $G_0$ uses the zero-strength coefficients. The same $C$ applies to both signs at any fixed shared $d_z$. The numerical rows near zero illustrate this limit. They do not establish the expansion by extrapolation.

At fixed gain all three final states coalesce. For a fixed success advantage with one cell, $\Omega$ must grow at least as fast as $\epsilon^{-4}$, since the norms of the pure-state differences are at most the phase differences. Conversely $\Omega=2\pi/(3 C\epsilon^4)$ makes the phase errors $O(\epsilon^2)$, giving failure $O(\epsilon^4)$. This assumes calibration of $C$. It costs initial energy $16\Omega\hbar_{\rm eff}$ per cell. The result concerns a family of homogeneous preparations with adjustable cell volume or physical scale. At fixed action unit a single-winding torus grows only as $\epsilon^{-3}$ in initial volume, too slowly for one such cell. One can instead use period $2\pi m/\epsilon$ with an integer winding count at least of order $\epsilon^{-1/3}$ per axis and choose the cell count or the physical scale consistently. There is no unlimited gain in a fixed finite lab. It is consistent with the [separate clock bounds](../Cost/README.md), which use a different generator and experiment.

## 6. A pressure that cannot be perfectly quiet

The mechanism has a sharp limitation even before one tries to quantize gravity. In $N$ cells let $J=\sum_i j_i$ be the generator of the common relative phase and $\bar\Pi$ the average pressure operator along $x$ minus that along $y$. Varying (1) at launch gives
$$
 \bar\Pi(0)=-2L J/N .
$$
The other terms cancel. The state in this paper has $\langle\bar\Pi\rangle=0$, with standard deviation $2L\sqrt{2/(3N)}$ for a product of independent coherent cells. Calling the expectation zero says nothing about the response of a metric to those fluctuations.

More generally take a common pure preparation, or a purification, and write $p_j$ for the distribution of total $J$. With two possible integrated phases separated by $\Delta\phi$, the squared overlap obeys
$$
 1-\left|\sum_j p_j e^{-ij\Delta\phi}\right|^2
 =\sum_{j,l}p_jp_l[1-\cos((j-l)\Delta\phi)]
 \le (\Delta\phi)^2\mathrm{Var}(J).
$$
For equal priors the optimal binary advantage above one half is at most half the square root of this expression by the two-state calculation in [Cost §2](../Cost/README.md). Thus any binary success $p>1/2$ requires
$$
 \boxed{\quad \mathrm{sd}[\bar\Pi(0)]\ge
 \frac{2L(2p-1)}{N|\Delta\phi|}.\quad} \tag{7}
$$
This applies when the same linear phase generator carries all the information to the accessible cells. The background phases are those of the actual mean-loaded trials. The exact expression for launch pressure holds even for correlated cells. For fixed $J$ the phase is global and the entire register is blind. Entangling cells to cancel the *total* fluctuating stress exactly will also cancel this signal. With only a diagonal mixture one can have variance and still have no readable phase.

This explains a cost of replacing the metric source by its mean. It does **not** give a stochastic metric equation or establish that the reader inevitably disturbs its own read by a particular amount. A concrete next test is to let the scale difference itself be a dynamical quantum variable and trace it out after writing. Does the register retain the sign, or does the metric retain which-level information that destroys the coherence?

## 7. How the numerical statements are certified

Run the [Python calculation](check.py) with python-flint 0.9.0 and assertions enabled. It divides (2) by $VW$ to use $V$ as time, includes the phase integral and elapsed proper time, and uses $Y/X=e^{2u}$ and $Z/X=e^{u-2r}$. It encloses the solution with Arb balls at 176-bit precision. On each step of length $h$ an enlarged state box $B$ is checked to contain the initial enclosure plus $[0,h]$ times the full vector field on $B$ and the step domain, strictly in the interior. This prevents a first exit. All divisions use positive denominators there.

The coefficient recurrence is $`(m+1)y_{m+1}=[z^m]\,b(V+z,y(z))`$ for the volume-time right side $b$. Orders zero through fourteen are evaluated at the initial balls and the order-fifteen coefficient is recomputed over the whole box as a Taylor remainder enclosure. At the endpoint the formula uses the smooth left polynomial for $F$. The code checks the Einstein constraint, $XYZ=V^4$ and $g_f^2+K(f^2-1)=0$ after every step. Interval inputs are used simultaneously for the two uniform bounds, with the entire bias interval also checked for the flat comparison. Printed midpoints are illustrative. Assertions use the enclosures. The [eleven formal statements](Memory.lean) check parts of the analytic argument, including conservation algebra, the phase-to-probability implication, intermediate value implication and fixed-sector obstruction. The ODE enclosure and the continuum proof are outside Lean.

## Context and scope

For related homogeneous scalar gradients in anisotropic cosmology see [Thorsrud, *Bianchi models with a free massless scalar field*](https://arxiv.org/abs/1905.11456). For self-consistent classical–quantum evolution in homogeneous gravity see [*Semiclassical geometrodynamics of homogeneous cosmology*](https://doi.org/10.1103/PhysRevD.109.044063). For the isotropic, density-dependent part of a relativistic material action see [Brown, *Action functionals for relativistic perfect fluids*](https://arxiv.org/abs/gr-qc/9304026). The elastic reader (1), bias trials and comparison reported here are constructed models. These sources do not validate this detector or imply that the UHL row is selected. We make no priority claim.
