# How much positive matter does a tidal source need?

[Two pulses](Pair.md) · [Local switches](Stores.md) · [Clock and work](Drive.md) · [Rational checks](Mass.py) · [Transcript](Mass.txt) · [Static profile in a quantum model](Recoil.md)

The two choices of sign move matter in opposite ways about a common reference. Where one choice subtracts density, there must already be something to remove. How much is enough, including the tension that turns the beams around?

**[P] Two classical realizations.** We construct both signed histories of the radial source in Drive and the finite-travel source in Pair. For the radial source there is a local mechanism even though the requested switch looks simultaneous across its whole volume. It needs a set of clocks prepared before the run. Every line transfers energy in pairs between stationary stores and timelike streams. A common positive reference pays for the return path, the support and a specified allowance for control hardware.

| Prescribed waveform | Necessary mass | Sufficient mass | Radius of apparatus |
|---|---:|---:|---:|
| Radial with six shell averages | $5q/d^2$ | $8.4q/d^2$ | $33d/32$ |
| Same waveform with a spherical reference | $13.5q/d^2$ | $21q/d^2$ | $33d/32$ |
| Axial with six shell averages | $1.26q/d^2$ | $1.65125q/d^2$ | $3d$ |

The two rows called radial have the same signed perturbation. The first reference may depend on direction. The second has a spherically symmetric **total** resting density. The smoothing radius $d$ differs between the axial and radial experiments. The lower bounds apply even without the stream mechanism. The upper bounds allow ideal switches, independent interpenetrating carriers and no fabrication limit.

There are two distinct consequences for gravity. Increasing the length and time scales together makes both the compactness and the linear metric disturbance arbitrarily small at fixed predicted joint phase. **The phase due to the other lab's resting mass need not become small.** It is a one-label phase and requires calibration. We calculate its size below.

The mass in this paper includes the stores' energy and the kinetic energy of all streams. The constructions run on flat space. They do not include work withdrawn by an outgoing quantum field, a quantum implementation of the distributed controls, or motion caused by gravity. Section 7 gives a locality obstruction to using a single centrally accessible quantum switch literally throughout the body.

## 1. Targets and units

Set $c=1$, $R=T/2$ and use an axial coordinate $x_1$. Let $b_j$ be the convolution of $j$ unit boxes on $[0,1]$. Put $s(t)=b_4(t/T)$, allowing an overall time translation. It has integral $T$. Direct differentiation of the cubic gives

```math
 \|s\|_\infty=2/3,\quad T\|s'\|_\infty=2/3,\quad
 T^2\|s''\|_\infty=2,\quad T^3\|s'''\|_\infty=3 .
```

The last derivative is taken almost everywhere. Let $W$ be the probability density of the sum of six independent, uniformly oriented displacements of length $d/6$. It is radial and vanishes outside radius $d$.

Write $f=f_{11}$, with the other source potentials zero. The signed stress changes are
$$
 (\delta\rho,\delta j,\delta p)=(f_{,11},-f_{,t1},f_{,tt})
   =(\delta T^{00},\delta T^{01},\delta T^{11}) .
$$
There are two signs $Z=\pm1$ and a positive strength $q$.

* For [Drive](Drive.md), $d=T/20$ and $f=Zq s(t)W(x)/2$.
* For the finite-travel example of [Pair, section 4](Pair.md), $d=T/200$ and $F=2d$. Average that formula for $f$ with $t$ replaced by $t-l-h$ and $x$ by $x-(l-h)e_1/2$, using independent uniform $l,h$ in $[0,F]$. This is one particular allowed radial smoothing of the axial instrument.

Use $u=d/T$ and $D_0=q/d^5$ for the density unit. With a stationary reference the two full densities are $\rho_0\pm\delta\rho_+$, where the subscript denotes the positive command. Their energy integrals coincide. Positivity requires $\rho_0\ge|\delta\rho_+|$ everywhere, hence also

```math
 M\ge\int|\delta\rho_+(t,x)|\,d^3x
```

at every time. Conservation of energy, momentum and angular momentum of the change follows by differentiation and spatial integration. The material mechanism must also conserve these quantities locally.

## 2. What the radial smoothing costs

Put $k=3/d$. A shell has uniform axial projection on $[-d/6,d/6]$. The marginal of $W$ on the axis is therefore $w(x)=k b_6(3+kx)$. The identity $`w(x)=2\pi\int_{|x|}^d rW(r)\,dr`$ gives

```math
 W(r)=\frac{k^3}{2\pi}\frac{-b_6'(3+z)}{z},\quad z=kr,\qquad
 G(r)=\max\{|W''(r)|,|W'(r)|/r\}.
```

Use continuous limits at zero. The two derivatives in $G$ are the radial and tangential Hessian eigenvalues. Thus $|\partial_1^2W|\le G$. These bounds, including all factors of $d$, suffice

```math
 d^3\sup W<4.3,\quad d^4\sup |W'|<11,\quad
 d^5\sup G<78,\qquad 40.5<d^2\int G\,d^3x<42 . \tag{1}
```

[Mass.py](Mass.py) proves the numerical inequalities by rational enclosure. On $j\le z\le j+1$, $j=0,1,2$, use $P(z)=-\sum_{i=0}^{3+j}(-1)^i{6\choose i}(3+z-i)^4/24$ and $w_0=P/z$. For the first interval cancel $z$ algebraically. On the others bound the polynomial numerators of $w_0,w_0',w_0'',w_0'/z$ in the Bernstein basis on each of 256 equal subintervals and use the left endpoints for positive denominators. Bernstein basis weights are nonnegative and sum to one. The integral bound sums $`18\int z^2\max(|w_0''|,|w_0'/z|)\,dz`$ using those upper bounds. For lower bounds use the distance of the Bernstein coefficient interval from zero and the right endpoint for each denominator.

**Necessary mass for the radial pair.** Project the density onto the axis at the peak. Then

```math
 M\ge(q/3)\int|w''|\,dx
 =\frac{3q}{d^2}\int_0^6|b_6''(y)|\,dy\ge\frac{5q}{d^2}.
```

Indeed $b_6'$ takes the values $0,5/12,-5/12,0$ at $0,2,4,6$. Its total variation is at least $5/3$.

A **spherical** stationary reference obeys a stronger constraint. At a fixed radius the largest absolute value of $\partial_1^2W$ over all angles equals $G(r)$, by taking either a radial or a tangential axis. Positivity for both signs at the peak requires $\rho_0(r)\ge qG(r)/3$. Integration using (1) gives $M>13.5q/d^2$.

**Necessary mass for the axial pair.** At $t=2T+F$ let $H(x)$ be the axial marginal of the positive potential. It is even since interchanging $l,h$ negates the shift and preserves the delay. Thus $\int|H''|\ge4|H'(d/2)|$. The shift has triangular density $`(d-|y|)_+/d^2`$. The derivative of its convolution with $w$ at $d/2$ is $-(1-3p)/d^2$, where

```math
 p=\Pr_w(X>d/2)=\{(3/2)^6-6(1/2)^6\}/720 .
```

This follows by integrating the two constant slopes of the triangle. Replacing the command by $2/3$ at that time makes an error at most $(F/T)^2$ in its value by the second derivative bound. Since $`\|w'\|_\infty\le9/d^2`$ from $b_6'(y)=b_5(y)-b_5(y-1)$, the lower bound including the delay correction is
$$
 M\ge\frac{2q}{d^2}\left[\frac23(1-3p)-9(F/T)^2\right]>1.26q/d^2 .
$$

## 3. Making the radial source with local transfers

At each transverse coordinate inside the disk of radius $d$, put a straight stream pair along the axis at speeds $\pm v$, $v=1/2$. Let $B$ be the reference energy density of **each** beam in the active ball, constant along any one line. Set
$$
 e_\pm=B+\frac12(\delta p/v^2\pm\delta j/v),\qquad
 m=m_0+\delta\rho-\delta p/v^2 .
$$
The moving energy, flux and pressure are respectively $e_++e_-$, $v(e_+-e_-)$ and $v^2(e_++e_-)$. A support cancels the reference pressure. Stationary stores carry density $m$.

**The transfer rule.** The above decomposition alone would not demonstrate causal transport. Start from the uniform beams and the resting stores. Give each active point a local timer and the sign, prepared in advance. Send energy at rate
$$
 r(t,x)=\tfrac12(\partial_t\delta p/v^2-\partial_t\delta\rho)
 =\frac{Zq}{4}\left[4s'''(t)W(x)-s'(t)\partial_1^2 W(x)\right]
$$
per unit volume into **each** beam. Negative rate collects both beams. This is a bounded function of the timer and fixed position, including finite steps at the knots. One may use a clock hand advancing at constant rate through a periodic pattern with an idle interval. No choice is sent across the body during the pulse.

The local evolution is
$$
 (\partial_t\pm v\partial_1)e_\pm=r,\qquad \partial_t m=-2r .
$$
At each transfer opposite momenta cancel. The proposed expressions for $e_\pm,m$ solve these equations because $\partial_t\delta j+\partial_1\delta p=0$ and $\partial_1\delta j=-\partial_t\delta\rho$. They have the correct initial data. Integration along each characteristic fixes the solution uniquely. Outside the ball the perturbations vanish, including on the outgoing characteristics. All stores return when $s$ and its first two derivatives vanish. This uses distributed scheduled conversion. A disturbance to one local command propagates in the beams. It cannot instantaneously correct the other commands.

**The supports.** At transverse distance $`y<d`$ let $L_y=\sqrt{d^2-y^2}$. Distribute independent lines uniformly in half-length from $L_y$ to $L_y+d/32$, splitting both the beam density and the transfer rate in these proportions. All lines cover the active part. Each carries stationary tension $2Bv^2=B/2$ and support density $B$, distributed in the same proportions. The elastic law in [Actuator, section 1](Actuator.md) works with both elastic constants equal to $B/4$ per unit transverse area before splitting. The two linearized support speeds are $1/\sqrt2$. Every end reflects only the steady beams. The pressure of the beams and the support stress cancel at each endpoint. Assign each end mass per area $Bd/32$ before the length average. The resulting reflector density is at most $B$ in either end layer. The overall support is inside radius $33d/32$.

**Simple spherical reference.** Take $B=D_0/4$ inside the transverse disk. Equations (1) and the pulse bounds give
$$
 |\delta\rho|\le26D_0,\qquad |\delta j|\le(11u/3)D_0,\qquad
 |\delta p|\le4.3u^2D_0.
$$
The largest beam change is at most $`2|\delta p|+|\delta j|<B`$. Give the stores energy density $m_0=(3q/8)G+(9q/(2T^2))W$. This exceeds the necessary bound $|\delta\rho|+4|\delta p|$ wherever the latter can be nonzero. Allocate another $qW/(8d^2)$ to fixed control hardware. The two reference beams, support and end masses together use at most $4B$ at each point. Add inert material to fill their allowance to exactly $4B$ throughout the outer ball. The **full** static reference is therefore
$$
 \boxed{\rho_0(x)=D_0\mathbf 1_{|x|<33d/32}
       +\frac{3q}{8}G(|x|)
       +\left(\frac{9q}{2T^2}+\frac{q}{8d^2}\right)W(x).} \tag{2}
$$
The total reference stress and flux vanish. The density is below $32D_0$ and the full density during either pulse is below $58D_0$. By (1) the mass is bounded in units of $q/d^2$ by
$$
 \frac{4\pi}{3}(33/32)^3+\frac38\cdot42+\frac92 u^2+\frac18<21 .
$$
All beams have positive density, each support has more energy than tension, and the resting stores have nonnegative energy. Consequently every timelike observer sees causal future energy flux, including where different components overlap. The derivation uses timelike carrier trajectories and a specific transfer law as well as that energy condition.

### A lighter reference without the spherical fill

At each transverse location take
$$
 B(y)=\frac98\left(\frac{q}{3T}\sup_{x_1}|\partial_1 W|+
                  \frac{2q}{T^2}\sup_{x_1}W\right),\qquad
 m_0=\frac98\left(\frac q3|\partial_1^2W|+\frac{4q}{T^2}W\right).
$$
Keep the hardware allowance and omit the inert filling. A useful integral bound follows by writing $`W=V*V`$ where $V$ averages three shells of radius $a=d/6$. Averaging the two-shell density $1/(8\pi a^2r)$ for $`0<r<2a`$ over the last shell gives $V=1/(8\pi a^3)$ up to radius $a$ and $(3a-r)/(16\pi r a^3)$ from $a$ to $3a$, zero beyond. Integrating $|V'|$ with the axial cosine gives $`\|\partial_1V\|_1=3/(4a)`$. Convolution then yields

```math
 \|\partial_1W\|_1\le9/(2d),\qquad \|\partial_1^2 W\|_1\le81/(4d^2).
```

The first derivative on each line is odd and vanishes at both ends. Its total variation is at least four times its absolute maximum. The variation of $W$ is at least twice its maximum. Thus $`\int B\,d^2x_\perp`$ is bounded by $(9q/(8d^3))(27u/16+9u^2/2)$. Including both ends, the streams and support use mass per transverse area $(6L_y+5d/32)B(y)$. The total in units $q/d^2$ is at most
$$
 (6+5/32)\frac98(27u/16+9u^2/2)+\frac98(27/4+4u^2)+1/8<8.4 .
$$

## 4. An axial source with one timer per line

For the axial experiment turn to the three stores of [Actuator](Actuator.md). Use active half-length $d$, ends at $\pm 2d$, $v=1/2$, flight time $F=2d$ and positive command scale $Q=q/(4d^2)$. The signed command at the centre of a line is $ZQ s(t)$. Use the following line quantities before smearing.

| Component | Reference energy |
|---|---:|
| Each beam per unit length | $B=3Q/(2T)$ |
| Support per unit length, tension $B/2$ | $B$ |
| Centre store | $3Q$ |
| Each outer store | $3Q/2$ |
| Each end reflector | $Bd$ |
| Control allowance at centre | $Q/2$ |

A central timer sets the outgoing flux on each side to $vB+ZQ s'(t)$. At each outer store keep the transmitted outward flux at $vB$ and subtract the same incident excess from the inward beam. Thus the centre receives the negative of its own change after $2F$. Equal energy transfers to the two streams conserve momentum at every switch. In the notation of Actuator the centre store change is $-2ZQ[s(t)+s(t-2F)]$ and each outer change is $2ZQ s(t-F)$. The reference levels suffice since $3>8/3$, $3/2>4/3$ and $vBT/Q=3/4>2/3$. The outer stores only react to arriving packets. This is the continuum counterpart of the reversible transport in [Stores](Stores.md). The command here has a different shape.

Average **the complete device**, including its stationary matter, over translations with density $W$. The integral of the line potential against a test function reduces by $u'=l+h$, $x_1=(l-h)/2$ to $2d^2$ times the uniform average of the command with those delays and shifts. This gives precisely the axial $f$ in section 1. Ignoring the line's stationary mass during the averaging would not establish positivity.

The reference has no net stress or flux. Its total energy at every time is

```math
 M=(6+1/2)Q+14Bd=1.65125\,q/d^2 .
```

The apparatus lies inside radius $3d$. Its entire density is bounded by $M\sup W<8D_0$. Each mobile density changes by at most $4Q/(3T)$ on length $2d$. Thus after averaging $|\delta j|\le(2/3)4.3u D_0<0.015D_0$ and the absolute stress bound is half that flux bound. These estimates remain valid for reflected signs.

## 5. Weak-field scaling with the strength held fixed

Import Einstein normalization $\mu=1/(32\pi G_{\rm N})$ in [Pair](Pair.md). Define $m_{\rm P}=\sqrt{\hbar/G_{\rm N}}$, $\ell_{\rm P}=\sqrt{\hbar G_{\rm N}}$. At fixed $R/T=1/2$ the chosen strength obeys
$$
 \Lambda=\frac{2G_{\rm N}q^2T}{\hbar R^5},\qquad
 \frac{q}{T^2}=\frac{\sqrt{\Lambda}}8 m_{\rm P}.
$$
Use $\Lambda=1/2$ radially and the axial calibration $0.45<\Lambda<0.53$ from [Reserve](Reserve.md). Under dilation $T\mapsto\lambda T$ take $q\mapsto\lambda^2 q$ with all shape ratios fixed. The material energy stays fixed, the density falls as $\lambda^{-3}$ and the ideal phase and occupation stay fixed. At the chosen strengths the spherical radial construction uses less than $748m_{\rm P}$ per lab and the axial one less than $6109m_{\rm P}$. These estimates do not make any small laboratory feasible.

For each lab let $D$ be its outer radius and $`\rho_*=58D_0`$ radially or $8D_0$ axially. The same $`\rho_*`$ bounds all stress components in magnitude and also $T$ times their first time derivatives. For the radial case use section 1. For the axial changes the total absolute time derivative of the line energy contributions, multiplied by $T$, is at most $(16/3+16u)Q$ by the store and beam formulas. Smearing gives the bound for all components.

For a ball of any radius $b$, the two labs together have $`M(B_b)\le (8\pi/3)\rho_*\min(b^3,D^3)`$. Therefore $`2G_{\rm N}M(B_b)/b\le(16\pi/3)G_{\rm N}\rho_*D^2`$. To check more than compactness, take the retarded linearized Einstein field in harmonic gauge with no incoming wave,

```math
 \bar h_{\mu\nu}(t,x)=4G_{\rm N}\int \frac{T_{\mu\nu}(t-|x-y|,y)}{|x-y|}\,d^3y .
```

This formula follows from the retarded kernel $\delta(t-r)/(4\pi r)$ for the flat wave operator and the coupling $16\pi G_{\rm N}$. Over either ball the integrals of $1/r$ and $1/r^2$ are at most $2\pi D^2$ and $4\pi D$ respectively, maximized at its centre by spherical layers. Trace reversal takes half-sums and half-differences of the 00 and 11 entries and preserves the 01 component. Thus for either lab pair, componentwise,

```math
 |h_{\mu\nu}|\le H=16\pi G_{\rm N}\rho_*D^2,\qquad
 T|\partial_\alpha h_{\mu\nu}|\le H(1+2T/D).
```

The numerical bounds are $H<4\cdot10^9\ell_{\rm P}/T$ and $T|\partial_\alpha h_{\mu\nu}|<5\cdot10^{11}\ell_{\rm P}/T$ for both cases. These are sufficient upper bounds in one gauge. They neither prove a nonlinear solution nor show that the material would stay on the assumed trajectories in its own field.

**What about the energy of the quantum clock?** The expensive radial example of [Drive, section 5](Drive.md) takes initial mean kinetic energy below $(5\cdot10^{63}+2)\hbar/T$ per clock. For $T/\ell_{\rm P}\ge10^{64}$ that mean fits inside even the $q/(8d^2)$ static hardware allowance above. This is only an energy comparison. The given clock has an unbounded spectrum. Its spatial distribution, stresses and exchange with the distributed stores are unspecified. It cannot be inserted into the static allowance merely on the basis of its mean.

## 6. A phase that survives the weak metric limit

For a separate calibration calculation include the static field of the **other** reference in the linear Einstein interaction $\int T^{\mu\nu}h_{\mu\nu}/2$. Its static stress and flux vanish, so $`h_{00}=h_{11}=2G_{\rm N}\int\rho_0(y)/|x-y|\,d^3y`$ in this convention. Time integrals of the signed flux and stress vanish. Write $W_e$ for $W$ with the axial shift average in the axial case. It is nonnegative with unit integral. Integrating twice by parts, the positive label acquires the following action divided by $\hbar$, with opposite sign for the other label,

```math
 \beta=\frac{G_{\rm N}q T}{2\hbar}\int W_e(x)\rho_0(y)
       \frac{3\cos^2\theta-1}{|x-y|^3}\,d^3x\,d^3y .
```

Here the profiles are placed at their actual distinct centres and $\theta$ is the angle to the separation axis, up to reversal. Both centres are held fixed in this calculation. Only the cross term with the other stationary body is included. No additional instantaneous potential should be added for the pair of **signed** drives already treated in Pair.

Put $a=D/R$. Every difference vector points within a cone with $|\sin\theta|\le 2a$ about the separation axis since its departure from the centre separation vector is at most $2D$. Thus
$$
 \frac{1-6a^2}{(1+2a)^3}\le
 \frac{\beta}{G_{\rm N}qTM/(\hbar R^3)}
 \le\frac{1}{(1-2a)^3}.
$$
The denominator in the middle is $`\sqrt\Lambda\,M/m_{\rm P}`$. For the reference (2) the other body is spherically symmetric, so the answer can even be obtained exactly. Newton's shell integral outside the source gives $M/r$ and averaging against the radial $W$ on the disjoint receiver gives $M/R$ again. Differentiation with respect to the separation yields $2M/R^3$. Hence $`\beta=\sqrt\Lambda\,M/m_{\rm P}`$ for the spherical radial example.

Even the conservative cone bounds give $\beta>60$ radians radially and $\beta>2200$ axially. These are **unwrapped coefficients of a local label**, before any phase correction. They are independent of the common scale and give no positive lower bound modulo $2\pi$. They contribute no two-label interaction. Local reference phases can compensate a known constant. Run-to-run uncertainty in that constant or entanglement with the moving reference is a separate possible source of error. A weak metric alone is therefore insufficient as a phase budget.

## 7. What a physical clock would still have to do

The radial mechanism realizes a distributed prescribed history. A single fully accessible central switch cannot set the exact current value of a remote density on demand at spacelike separation. For example, take a point in the support with $\partial_1^2 W\ne0$ and a time inside the pulse. If flipping the sign qubit at the centre immediately changed $Zq s(t)\partial_1^2W/2$ at that point, the central flip would fail to commute with the distant reading. A strictly local evolution requires them to commute for times shorter than the flight time. Preassigned signs and synchronized clocks avoid this contradiction. A quantum encoding can also restrict which changes are physically local. It would then need its own preparation and readout analysis.

This is why the simultaneous distributed timer construction and the single effective clock Hamiltonian of Drive are separate results. A demonstration that joins them must account for clock correlations, finite-speed back action, energy withdrawn by radiation and motion of the resting matter. In particular a source that returns **all** its energy to its initial value cannot also emit a positive net energy into empty space in an isolated run. The classical flat-background return proved here omits exactly that back action.

Run [Mass.py](Mass.py) with Python 3 for the shell, mass, metric, phase and clock-budget checks. The code uses rational arithmetic for the bounds and decimals only for display. The dynamical and locality arguments are analytic. [Transcript](Mass.txt).
