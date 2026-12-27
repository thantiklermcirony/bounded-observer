# Can two waves pass through each other without delay?

**Daniel John Murray · The Bounded Observer · R241 · Conditional quantum test**

[Guide](README.md) · [Common-speed alternative](Determinant.md) · [Independent calculation](quantum.py) · [Transcript](quantum.txt)

Two classical waves can cross, keep their shapes and leave no record of an encounter in their arrival times. Does a single quantum from each wave do the same?

For the R240 trace response, **the waves keep their schedules but the quanta can exchange their signal labels**. The same coupling that the classical light cone requires produces the exchange. With a specified analytic bound, any chance of exchange within the tested range forces a positive low-energy forward phase slope. This rules out the entire trace family under the matching assumptions below.

One change saves the original pair. Give each signal its own square root and let them share the tension. A second pair rotated by 45 degrees then acquires a positive delay in the model. Exact zero delay at both settings would contradict the assumptions. This branch fixes preferred signal directions. The [common-speed alternative](Determinant.md) gives up zero delay at the outset.

## 1 · What has to survive the reduction

Start from the same restricted four-dimensional matter action with signature $+---$,

```math
 \mathcal L=-a\,{\rm tr}\,M/2-bV(C),\qquad M_{ij}=-\partial X^i\cdot\partial X^j,\quad
 b=\sqrt{\det M},\qquad C_{ij}=\partial\psi_i\cdot\partial\psi_j .
```

The two $X^i$ are transverse material labels. The two $\psi_i$ are signal fields in a locally calibrated basis. We allow the full symmetric matrix $C$ but assume no direct mixed gradient contractions with the labels. Take $V(0)=T>0$, $DV(0)=-I/2$ using the trace pairing. Below, $x=C_{11}$, $y=C_{22}$ and $w=C_{12}$.

Make a **separate quantum hypothesis**. Freeze the geometry to a flat axial sheet and freeze the transverse material. Require an autonomous two-dimensional scattering theory of the longitudinal signals, with the same leading renormalized local action. Work per unit integrated material weight, $`\int b\,dA=1`$. For constant weight $B$ instead, canonical normalization sends $`\psi\mapsto\sqrt B\,\psi`$ and $V(C)\mapsto B V(C/B)$, so $T$ scales by $B$ and the quartic couplings below by $1/B$. We set $\hbar=c=1$. In the reduced theory $\psi$ is dimensionless, $T$ and the invariant energy squared $s$ have units of mass squared, and the quartic couplings have units of inverse mass squared.

We use the oscillator sector of local lifts of the fields, without winding or zero-mode momentum. A classical reduction need not be a closed quantum sector. Virtual rod, transverse, gravitational or detector modes may change the matching, the low-energy expansion or even the availability of scattering states. A finite expanding diamond supplies no asymptotic scattering matrix by itself. The results below test this additional requirement on a candidate law.

## 2 · What a fixed pair calibrates

Let $u=t-z$, $v=t+z$ and prepare $\psi_1=F(u)$ and $\psi_2=G(v)$ of arbitrary small slopes and curvatures. Thus $x=y=0$, $w=2F'G'$. Writing $P=DV$, the reduced equations are

$$
 \partial_u(G' P e_2)+\partial_v(F' P e_1)=0 .
$$

At fixed nonzero slopes vary $F''$ and $G''$ independently. This forces both columns of $dP/dw$ to vanish on that line. Therefore $P=-I/2$ and $V=T$ along the calibrated line. At the origin the Hessian has a zero row and column for $w$. A twice continuously differentiable law has

```math
 V=T-\tfrac12(x+y)-\tfrac18(g_1x^2+2g_{12}xy+g_2y^2)
       +o(\|C\|^2),\qquad
 G_*=\begin{pmatrix}g_1&g_{12}\\g_{12}&g_2\end{pmatrix}.
```

Independent local control of the slopes is part of this preparation. A single transmitted waveform would give less information.

Now return briefly to the material in four dimensions. At a longitudinal preparation take a null wave covector $k$ with transverse spatial part $p\ne0$ and $\Gamma_i=\partial\psi_i\cdot k$. Vary the signal gradients by $v_i k$, giving $H=\delta C=v\Gamma^{\mathsf T}+\Gamma v^{\mathsf T}$. In principal material axes, let $U_i$ be label variations divided by their gradient lengths. The second variation on the null covector, divided by $b$, is

```math
 V |p|^2 |U|^2-2(p\cdot U)\,DV[H]-D^2V[H,H] .
```

Indeed $`\delta b=b\,p\cdot U`$, $\delta^2b=-b|p|^2|U|^2$ with this choice of orientation, and $\delta^2C=0$. The canonical material term vanishes on null $k$. Nonnegativity for all $U$ gives $-D^2V[H,H]\ge DV[H]^2/V$. Use a purely transverse spatial direction of $k$ on small equal-strength opposite waves, so both $\Gamma_i$ are nonzero and comparable. Vary $v_i$ to prescribe $r_i=v_i\Gamma_i$, then take the zero-strength limit with $H$ bounded. Since the $w$ derivatives drop out,

```math
 \boxed{G_*-\mathbf 1\mathbf 1^{\mathsf T}/T\succeq0},\qquad
 \mathbf 1=(1,1)^{\mathsf T}.
```

For a trace law $V(C)=V_0(x+y)$, all three coefficients are $g=-4V_0''(0)\ge1/T$. This conclusion uses the classical cone test alone, without any demand for optimum capacity. The selected trace square root has $g=1/T$.

## 3 · Quanta in a line and on a ring

For comparison allow the quartic term of the reduced Lagrangian to be

```math
 \mathcal L_4=(g_1 x^2+2g_{12}xy+g_2 y^2)/8-h\,\det C/2.
```

The fixed-pair calibration imposes $h=0$. The determinant square root $`-T\sqrt{1-{\rm tr}\,C/T+\det C/T^2}`$ has $g_1=g_2=g_{12}=h=1/T$ and changes that calibration.

Label a two-particle state by the species of the right mover followed by that of the left mover. Their positive energies are $k,p$, with $s=4kp$. Outgoing momenta in these ordered slots are unchanged by energy and momentum conservation. In the four-point vertex take all momenta incoming, reversing the signs of outgoing legs. For the trace case, contracting the four derivatives in all permutations gives

$$
 \mathcal M_{ab\to cd}=\frac{g s^2}{4}
 (\delta_{ab}\delta_{cd}+\delta_{ad}\delta_{bc}) .
$$

The third contraction pairs parallel null momenta and vanishes. With the comparison term included, the relevant entries are

$$
 \mathcal M_{12\to12}=h s^2/2,\qquad
 \mathcal M_{12\to21}=(g_{12}-h)s^2/4,\qquad
 \mathcal M_{ii\to ii}=g_i s^2/2 .
$$

Use relativistic one-particle normalization $2k(2\pi)\delta(k-k')$. The two conservation delta functions supply a factor $1/2$ in the ordered momenta. Dividing by $4kp$ then gives the scattering matrix correction $i\mathcal M/(2s)$. For the trace law,

$$
 S_{12\to12}=1+o(s),\qquad S_{12\to21}=i g s/8+o(s).
$$

Momentum stays in the same slots. A detector that resolves which species came out in each slot sees a different state. Independent sign symmetries of the two fields are respected. The probability of this exchange starts at $g^2s^2/64$. These are leading low-energy results, with the explicit hypothesis that the quartic coefficients match the exact leading amplitudes. The classical background excites neither of the two exchanged outgoing modes. The linear equations for the background do not measure the pair transition.

### Independent finite-volume derivation

Place the signals on a ring of length $\ell$ with a finite oscillator cutoff. Use the lowest nonzero mode $k=p=2\pi/\ell$. The free sector with energy $2k$ above vacuum and momentum zero has one right and one left quantum. The two states odd in both species are $12,21$. To first order in the quartic interaction the Legendre transform gives $`H_4=-\int dz\,\mathcal L_4(\dot\psi=\pi_\psi)`$, as the first-order shift in velocity cancels. Normal order and take the connected matrix elements.

Expand each Gram factor as $2(R_i L_j+L_i R_j)$, with $R_i=\partial_u\psi_i$ and $L_i=\partial_v\psi_i$. A derivative on a right oscillator contributes $\mp i\sqrt{k/(2\ell)}$ for annihilation or creation, respectively, and similarly for a left oscillator. Counting the contractions gives

```math
 (H_4)_{\{12,21\}}=-\frac{s}{4\ell}
 \begin{pmatrix}2h&g_{12}-h\\g_{12}-h&2h\end{pmatrix}.
```

The connected splitting is $`s\,|g_{12}-h|/(2\ell)`$. Multiplication by $-i\ell/2$, the free interval between encounters times $-i$, gives the same first-order scattering correction. This check does not assume a continuum ultraviolet completion. It is a degenerate first-order calculation, with vacuum and single-particle contributions removed. The [script](quantum.py) compares ordered oscillator contractions with independent covariant vertices for all sixteen species assignments, five couplings and three momentum pairs. The lowest equal modes are needed only for the isolated-sector interpretation.

## 4 · Why a zero delay is restrictive

Let $f=S_{12\to12}$ and $A=S_{12\to21}$. State three additional tests precisely.

1. The forward element is holomorphic and bounded in modulus by one in the upper half of a disk $`|s|<R`$ centered at zero. We first give the formula for $R=\infty$ and then prove the finite version. This complex contractivity assumption is stronger than real-axis unitarity. Related massless scattering bounds use analytic disk maps in [Elias Miró and collaborators, appendix B](https://arxiv.org/pdf/1906.08098).
2. On the positive real boundary unitarity gives $|f|^2+|A|^2\le1$, with any remaining probability in other outgoing states.
3. The forward expansion $f(s)=1+i\xi s+o(s)$ holds also along the positive imaginary axis with the same real $\xi$. Leading matching gives $\xi=h/4$. No convergence of the entire expansion at massless threshold is required.

For $R=\infty$ and $y_0>0$ the bounded harmonic function $`1-\mathrm{Re}\,f`$ has the Poisson representation

```math
 \frac{1-\mathrm{Re}\, f(iy_0)}{y_0}
 =\frac1\pi\int_{\mathbb R}
 \frac{1-\mathrm{Re}\, f(t)}{t^2+y_0^2}\,dt .
```

For instance, map the half-plane to the disk with $iy_0$ at the center and take the bounded radial limit of the mean-value formula. The discarded point at infinity has measure zero. The integrand is nonnegative. As $y_0$ decreases to zero, monotone convergence and $`2(1-\mathrm{Re}\, f)=1-|f|^2+|1-f|^2`$ give

```math
 \boxed{\xi=\frac1\pi\int_{\mathbb R}
 \frac{1-\mathrm{Re}\, f(t)}{t^2}\,dt
 \ \ge\ \frac1{2\pi}\int_0^\infty \frac{|A(t)|^2}{t^2}\,dt } .
```

The estimate needs no equality of the positive and negative cuts. If exchange has probability at least $P_0$ over a measured band $[s_0,s_1]$ above zero, the slope must exceed or equal $P_0(1/s_0-1/s_1)/(2\pi)$. A detector can therefore compare a finite energy band with an independent low-energy phase measurement.

### A finite low-energy domain suffices

For finite $R$, the map $w=-1/s-s/R^2$ sends the upper half-disk conformally onto the upper half-plane. Its imaginary part is $`\mathrm{Im}\,s\,(|s|^{-2}-R^{-2})`$. The two inverse roots have product $R^2$, so exactly one lies inside the disk for nonreal $w$, and it lies above the real axis for $`\mathrm{Im}\,w>0`$. At $s=iy_0$ write $w=iY$ with $Y=1/y_0-y_0/R^2$. Let $`U(w)=1-\mathrm{Re}\, f(s(w))`$. The Poisson formula at $iY$ gives

```math
 \xi=\lim_{Y\to\infty}Y U(iY)
 =\lim_{Y\to\infty}\frac1\pi\int_{\mathbb R}\frac{Y^2 U(t)}{t^2+Y^2}\,dt
 =\frac1\pi\int_{\mathbb R}U(t)\,dt .
```

The first equality uses $Yy_0\to1$. Retain only the part of the boundary corresponding to $`0<s<R`$ and use $dw/ds=1/s^2-1/R^2$. It follows that

$$
 \boxed{\xi\ge \frac1{2\pi}\int_0^R
 |A(s)|^2\left(\frac1{s^2}-\frac1{R^2}\right)ds} .
$$

For $`s_1<R`$ the finite-band lower bound above is reduced by $P_0(s_1-s_0)/(2\pi R^2)$. No extrapolation of the scattering rule to arbitrarily high energies is required.

In either domain, if $\xi=0$, the Poisson identity forces $f=1$ almost everywhere on the boundary and identically inside. Unitarity on the physical interval then excludes every other final state from that input, including inelastic ones, up to measure-zero exceptions. This conclusion holds separately for $21$ given the same tests.

**Contradiction for the trace family.** It has $h=0$ and $g_{12}=g\ge1/T$. Its nonzero leading swap is impossible under these hypotheses. This excludes successively weaker trace performance targets too. It does not invalidate the classical characteristic calculation.

A countercheck illustrates the role of complex frequencies. In units $T=1$, the two-state real-axis matrix $\exp(i s P/8)$ with $P$ the swap has exactly unitary mixing and zero forward slope. Its forward element at $s=iy_0$ is $\cosh(y_0/8)>1$ for every $y_0>0$. This example fails contractivity even locally. No claim is made that it solves full crossing symmetry. A real-frequency measurement alone cannot certify the complex bound.

### The delay has a classical reading

For a weak right wave $F(u)e_1$ and weak left wave $G(v)e_2$, the leading interaction from the determinant term is $2h(F')^2(G')^2$. Varying the full quartic action first and substituting the profiles gives

```math
 \partial_u\partial_v\,\delta\psi_1=-h F''(u)G'(v)^2 .
```

With retarded data, the outgoing waveform is shifted by $`\Delta u=h\int G'^2\,dv`$ at leading order. The integral is the free pulse energy. The forward phase $4kp\xi$ predicts the same delay $4p\xi$ for the right packet at fixed left energy $p$, when a smooth group-delay expansion is available. These are different tests of the same quartic coefficient.

## 5 · A fixed pair uniquely divides the tension at full capacity

Return to the exact fixed pair, so $h=0$. The quantum test gives $g_{12}=0$. The classical matrix inequality of section 2 then implies

$$
 g_1,g_2>0,\qquad
 \frac1{g_1}+\frac1{g_2}\le T .
$$

Indeed the determinant condition is $(g_1-1/T)(g_2-1/T)\ge1/T^2$ with nonnegative diagonal entries. The reciprocal form presents a tension budget. At this point the species can receive unequal shares.

### The vacuum is not the high-load experiment

At nonzero $w$ on the original calibration line write $`G_*(w)`$ for $-4$ times the Hessian in $x,y$, so $`G_*(0)=G_*`$. Calibration kills the $w$ row and column of the full Hessian there. It does **not** require $`G_*(w)`$ to stay constant. We need to transfer a bound at large $|w|$ back to zero.

Test equal-strength opposite null waves with either choice of relative sign. For slopes of magnitude $K$, the time load is $E=2K^2=|w|$. Demand strict axial spatial negativity for all $`0<E<L`$ with $`0<L\le T`$. On the signal polarizations the principal matrix for a unit axial spatial covector is

```math
 -I+\frac{|w|}2 D\,G_*(w)\,D,\qquad D={\rm diag}(\pm1,\pm1),
```

where the signs are the spatial derivative signs. Indeed $\delta x_i$ for $x_i=C_{ii}$ is twice the corresponding signed slope times the variation, up to a common sign. The vacuum-normalized first derivative is constant on the line. Thus $`G_*(w)\prec2I/|w|`$ there.

Use one additional family of **cone tests**, without asking for undistorted propagation in these extra settings. For arbitrarily small $\delta>0$ take longitudinal gradient data with

```math
 C=\begin{pmatrix}c\delta&w\\w&-\delta\end{pmatrix},\qquad c>0 .
```

Start with $c=1$. Require the tests uniformly in availability on each compact subinterval of $`-L<w<L`$, allowing the maximum permitted $\delta$ to shrink near the ends. These are realizable local data because the determinant is negative. At each matrix choose a null probe with $\Gamma$ parallel to $e_1$. To see this, its longitudinal part in the signal gradient basis has squared length $\Gamma^{\mathsf T}C^{-1}\Gamma>0$ since $`(C^{-1})_{11}=\delta/(c\delta^2+w^2)`$. Add a transverse spatial part of the requisite length. Choosing the signal polarization parallel to $e_2$ now varies only $w$ in the null test of section 2. Hence

$$
 \partial_w^2(V^2)\le0 .
$$

Put $d=(c,-1)^{\mathsf T}$. The following functions of $w$ are convex and have the displayed pointwise limit from the calibrated Taylor expansion,

```math
 \frac{[T-(c-1)\delta/2]^2-V(c\delta,-\delta,w)^2}{\delta^2}
 \ \longrightarrow\ \frac T4\,d^{\mathsf T} G_*(w)d .
```

Here $V$ takes arguments $(x,y,w)$. Pass to the limit in the convexity inequality on each compact subinterval. No fourth derivative is needed. For $c=1$, the limit of $`d^{\mathsf T}G_*(w)d`$ is bounded above in the sense of a limit superior by $4/L$ at **both** ends. Interpolation bounds every interior value by $4/L$. At zero the quantum result cancels the off-diagonal term. The reciprocal budget gives the other side by the arithmetic-harmonic mean inequality. We obtain

$$
 \boxed{\frac4T\le g_1+g_2\le\frac4L} .
$$

At $L=T$ equality requires $g_1=g_2=2/T$. If the cone tests also cover $c$ in an open interval about one, the convex function $`d^{\mathsf T}G_*(w)d`$ is bounded above by $2(1+c^2)/T$ and attains that bound at zero. It is therefore constant. Matching the quadratic polynomial in $c$ gives

```math
 \boxed{G_*(w)=2I/T\quad(-T<w<T)} .
```

This fixes the linearized response along the entire calibrated line. It leaves the nonlinear function away from the line to be determined.

### A rotation distinguishes the repairs

Let the right and left species vectors be $a=(\cos\phi,\sin\phi)$ and $b=(-\sin\phi,\cos\phi)$. At leading order the only interacting slots in the original basis are $11$ and $22$. Projecting back onto the incident state gives

$$
 \xi(\phi)=\tfrac14\sum_i g_i a_i^2 b_i^2
 =\frac{g_1+g_2}{16}\sin^2(2\phi),\qquad
 \boxed{\frac{\sin^2(2\phi)}{T}\le4\xi(\phi)\le\frac{\sin^2(2\phi)}{L}} .
$$

The lower inequality uses only the reciprocal budget. The upper one uses both signs of the capacity test and the extra cone test. The swapped projection onto $b\otimes a$ has the same leading interacting coefficient. This test requires coherent control of the local species directions. At 45 degrees the forward delay per unit target energy is **at least $1/T$**. Thus two exact zero-delay calibrations separated by any angle other than a multiple of 90 degrees already conflict with this set of tests. The conclusion needs neither equal tension shares nor the full range of capacities.

At equal optimal shares the leading delay per target energy is $\sin^2(2\phi)/T$. The determinant comparison gives $1/T$ for every orthogonal orientation. The trace law gives zero for all of them and fails the quantum test. All are model predictions.

## 6 · The nonlinear repair and an extra hypothesis

The endpoints of the delay band are attainable at the level of the tests used here. For $L\le D_0\le T$, let $\tau=D_0/2$ and choose

$$
 V_{\rm split}=T-D_0+\tau\sqrt{1-x/\tau}+\tau\sqrt{1-y/\tau} .
$$

Then $g_1=g_2=2/D_0$ and $g_{12}=0$. On the calibrated line $V=T$ and $DV=-I/2$, so the prepared classical signal equations and stress agree with the original model, including the original background geometry when the other sectors are unchanged. The extra constant tension term preserves the light-cone inequality. Each root is a one-signal version of the classical response. More explicitly, for a single root put $h_i=\sqrt{1-C_{ii}/\tau}$. Its principal form is

```math
 b\,k^2\left(\tau h_i|U|^2+v_i^2/h_i\right)+
 b\tau h_i\left[(p_1U_2-p_2U_1)^2+
 \left(p\cdot U+\frac{\Gamma_i v_i}{\tau h_i^2}\right)^2\right].
```

Here the covector is arbitrary and the label polarizations are shared by both terms. On null covectors this is nonnegative. For timelike covectors the total is positive. For longitudinal signals on a purely spatial unit covector, write $r=k_z^2$, so $|p|^2=1-r$ and $\Gamma_i^2=Z_i r$ with $Z_i=(\partial_z\psi_i)^2$. The pure rod terms of this root give $-b\tau h_i r |U|^2$. For $r>0$ maximizing over $U$ bounds the full root form above by

$$
 -\frac{b}{h_i}\left(1-\frac{Z_i}{\tau h_i^2}\right)v_i^2 .
$$

At $r=0$ the signal term is $-b v_i^2/h_i$. Thus strict spatial negativity follows for $(\partial_t\psi_i)^2<\tau$ for both species, with the canonical material term providing strict rod stiffness. The constant tension adds $b(T-D_0)(k^2+|p|^2)|U|^2$ and preserves these signs. The balanced experiment has $(\partial_t\psi_i)^2=E/2$. This suffices for $`E<L`$.

At full capacity on the balanced crossing, set $\rho=E/T$. For signal $i$ travelling with sign $\sigma_i=\pm1$, the axial characteristic equation at unit wave number is

$$
 c_{\rm wave}^2-1+\rho(c_{\rm wave}-\sigma_i)^2=0 .
$$

One root is $\sigma_i$ and the other is $-\sigma_i(1-\rho)/(1+\rho)$. At half load the slower squared speed is **$1/9$**. In the trace square root it is **$1/3$**, from the coupled signal determinant proportional to $(c_{\rm wave}^2-1)[(1+\rho)c_{\rm wave}^2-(1-\rho)]$. This distinction already follows from the Hessian result in section 5. At generic transverse null directions where both $\Gamma_i$ are nonzero the two squares of each split root impose three independent conditions on four polarizations. Only one independent light-speed mode remains. The trace square root has two. Keeping that extra mode as an axiom would also exclude this repair.

For a compatible example of reduced two-body scattering data, assign phase $\exp(i s/(4\tau))$ to each equal-species collision and unit transmission to opposite species, with no other amplitudes. The diagonal entries are contractive in the upper half-plane, unitary on the real axis and obey $f(-s)=\overline{f(s)}$ there. The linear terms match. The one-species phase has a precedent in [Dubovsky and Gorbenko, section 2.2, equation 7](https://arxiv.org/pdf/1511.01908). This is a consistency example for the reduced tests. It does not quantize the coupled four-dimensional material or establish uniqueness of a scattering matrix.

### A surviving nonlinear ambiguity

For $D_0=T$, take the positive branch near the calibrated data,

$$
 \widetilde V=\sqrt{V_{\rm split}^2-\epsilon(x-y)^4/T^2},\qquad \epsilon>0 .
$$

The correction is invisible to every Hessian measurement on $x=y$, even at nonzero $w$. The square of the split response is affine plus a positive multiple of the geometric mean of two positive affine functions. Its concavity follows by differentiating $\sqrt{AB}$ twice along a line, giving $-(BA'-AB')^2/[4(AB)^{3/2}]$. Subtracting the convex fourth power preserves concavity, hence the material null test. The undistorted fixed pair, balanced axial bound and leading four-point measurements survive. The first mixed correction has eight fields. Agreement with the four-point coefficient alone cannot test that correction.

### What would force separability

Add the following stronger hypotheses.

* The first-gradient function $V(C)$ is real analytic on a connected open domain containing the vacuum and the calibration range. Its Taylor coefficients are renormalized in the same convention as the reduced signals.
* At the first mixed Taylor term of degree $n$ in $C$, the connected $2\to 2n-2$ amplitude has the usual simultaneous low-momentum matching to that local contact. In particular, the regular term of order momentum to the power $2n$ is obtained by evaluating the contact on free chiral legs at fixed positive momentum fractions. There are distinct asymptotic states resolving the outgoing species and particle counts. This assumption concerns physical channels with incoming particles of different species in either order.

The second hypothesis is stronger than knowing a two-particle phase. At the first mixed term, lower pure vertices cannot form a connected mixed tree without a mixed vertex. Attaching any nonquadratic pure vertex to that first contact increases the leg count. In a regular soft expansion each loop in two dimensions adds two momentum powers beyond the external leg count, and extra derivatives also raise the order. This power counting alone cannot dismiss singular collinear denominators, dressing, or other gapless modes. The matching hypothesis excludes such changes to the stated leading coefficient. See [the collinear issue in Dubovsky and Gorbenko, section 2.1](https://arxiv.org/pdf/1511.01908).

To prove the conditional implication, suppose a first mixed homogeneous polynomial of degree $n$ exists after removing the pure powers $x^n,y^n$. Substitute the on-shell chiral variables

$$
 x=4R_1 L_1,\qquad y=4R_2 L_2,\qquad
 w=2(R_1L_2+R_2L_1).
$$

This substitution is injective on polynomials. Its image in matrix space contains the open set of mixed-sign matrices, by factoring any such matrix into the symmetrized product of two real vectors. Equivalently, the monomial $x^a y^b w^d$, $a+b+d=n$, contains a unique highest difference of the powers of $R_1,L_1$ at the pair of exponents $(a+d,a)$. These pairs distinguish the monomials, giving triangular elimination.

Some nonzero resulting term must contain $n$ right and $n$ left legs with both species present. It cannot be a pure species term because every original mixed monomial contains both. Choose one right and one left incoming leg of different species. Such a pair always exists, since otherwise all right and all left labels would coincide. The remaining $n-1$ right and $n-1$ left legs can independently partition the respective incoming positive momenta. In all-incoming conventions their momenta have the opposite sign. The vertex for these specified species and chiralities equals its monomial coefficient times the nonzero product of signed momenta and multiplicity factorials, up to a common phase. No other chiral monomial has that species count.

This is a direct physical channel, without using crossing to equate different matrix elements. For $n=2$ the mixed transition left after calibration is the swap. For $n>2$ there are different outgoing particle counts from the incident pair. A nonzero regular coefficient gives a nonzero amplitude on an open set of fractions. Section 4 forbids it under the stated unitarity and analytic assumptions. This contradiction eliminates every mixed coefficient. Analyticity now gives separability near zero, with the corresponding derivative identities throughout the connected analytic domain. A smooth term flat to all orders would evade a Taylor argument.

### Fixing the two remaining functions

On a product neighborhood where the tests below are available write $V=V_1(x)+V_2(y)$ with $V_i(0)=\tau=T/2$, $V_i'(0)=-1/2$. Require $V_i>0$, $V_i'<0$ over the desired intervals. The equal additive constants choose a convention. At full capacity section 5 gives $V_i''(0)=-1/(4\tau)$.

Test the material null form with $x_i=C_{ii}$ varied, the other diagonal entry zero, and a nonzero off-diagonal entry so the two longitudinal gradients are independent. These are extra preparations. One can choose $\Gamma$ with both components nonzero since the timelike cone in the longitudinal plane is open. The diagonal changes are independent and the off-diagonal variation is irrelevant by separability. Nonnegativity after eliminating the labels is

```math
 \sum_j[-V_j''(x_j)]\,z_j^2\ge
 \frac{(\sum_j V_j'(x_j)z_j)^2}{\sum_j V_j(x_j)}
```

for all diagonal changes $z_j$. Each $V_j''<0$ follows by testing one change alone. Maximizing the quotient gives $\sum_j V_j'^2/(-V_j'')\le\sum_j V_j$. The vacuum channel uses exactly $\tau$ on each side. Thus

$$
 V_i'^2+V_i V_i''\le0 .
$$

Finally test the biased balanced preparations with time derivative vector $\sqrt{E/2}(1,1)$ and axial derivative vector $\sqrt{Z/2}(1,-1)$, so $x=y=(E-Z)/2$. Require strict axial spatial negativity for all $`E<T`$ with $Z\ge0$ at each tested bias $x<\tau$. Taking $E$ up to $T$ at fixed bias gives $2(\tau-x)V_i''\ge V_i'$. For each function put $D=V_i+2(\tau-x)V_i'$. Then $D'\ge0$ and $(V_iD)'\le0$, both $D$ and $V_iD$ vanish at zero, and $V_i$ is positive. Therefore $D=0$ throughout the connected interval containing zero. Integration yields

$$
 \boxed{V(C)=\tau\sqrt{1-x/\tau}+\tau\sqrt{1-y/\tau},\qquad \tau=T/2}.
$$

The conclusion applies on the tested product domain with the stated continuation. It uses the extra quantum matching and biased classical tests. Without those, the nonlinear ambiguity remains.

## 7 · What is established here

* The chiral exchange and finite-ring splitting are independent first-order calculations. The impossibility result additionally requires a contractive analytic forward amplitude on an upper half-disk and leading matching in the autonomous reduced sector.
* The fixed-pair rotation bound requires fewer inputs than full nonlinear selection. It can be challenged by timing, low-energy scattering and calibrated high-load wave speeds.
* The original trace and split laws share a classical gravitational preparation. Their perturbations differ. Whether a physically coupled apparatus admits precisely the assumed reduction and matching is open.

The [replay](quantum.txt) checks finite calculations. Analyticity of a physical scattering matrix, the infinite family of soft limits and measurements on nature are outside its scope.
