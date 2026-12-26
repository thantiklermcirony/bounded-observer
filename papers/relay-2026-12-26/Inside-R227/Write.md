# A memory that writes while its energy gravitates

**Daniel John Murray · The Bounded Observer · R227 · Analytical draft for independent review**

[Guide](README.md) · [Internal rate and stress trace](Trace.md) · [Passive comparison](Passive.md) · [Calculation](memory.py) · [Interactive](index.html)

Here is an exact failure of passive reconstruction with a working record. Two proposed universes have different proper times between the same labelled events. They give identical particle counts, identical internal quantum evolution and the same high-probability stored answer. A sound reading in the material can distinguish them.

This is a homogeneous continuum model with finite-dimensional internal states and classical gravity. What the bit records is specified below. It is neither a localized laboratory nor a quantization of spacetime.

## 1 · Use the same energy twice

Take four spacetime dimensions, signature $(+---)$, zero cosmological constant and spatially flat homogeneous and isotropic geometry on a patch or a flat three-torus. This is a chosen exact family of solutions. The earlier local scale identity needs no flat spatial geometry. Write
$$
 g=a(\eta)^2(d\eta^2-d\mathbf x^2),\qquad
 U=a^{-1}\partial_\eta,\qquad n=a^{-3}.
$$
The coordinates have unit comoving number density, so the common particle record is $d^3\mathbf x$ and proper time is $`d\tau=a\,d\eta`$. We use dimensionless model units and $\hbar=1$. Prime denotes conformal time derivative.

Give each cell a finite internal Hamiltonian
$$
 H(n)=A+n^{1/3}B,\qquad A,B>0,
$$
where the two positive Hermitian matrices need not commute. One can use tagged subpopulations with fixed fractions, each with its own block. Denote the averages over internal density matrices and tags by $m=\langle A\rangle$, $b=\langle B\rangle$. Assume a single comoving fluid with one conserved total number, fixed tag fractions and this mean-field energy. Its dynamics and stress follow [Trace](Trace.md),
$$
 iQ'=[aA+B,Q],\quad E=a m+b,\quad
 \rho=E/a^4,\quad P=b/(3a^4).
$$
In particular $`0<P<\rho/3`$. The state motion gives $a m'+b'=0$ from the commutator, so $E'=a'm$. The spatial pressure gradient and acceleration both vanish. There is no need for a time-dependent external drive.

Put $\nu^2=\kappa/3>0$. The expanding Einstein equations reduce to
$$
 a'=\nu\sqrt{E},\qquad a''=\nu^2m/2 . \tag{1}
$$
Indeed $G_{\eta\eta}=3(a'/a)^2$, while the spatial equation reads $a'^2-2aa''=\kappa a^4P$. Differentiating the first equation using $E'=a'm$ gives the second and the spatial equation. The mean energy supplying the change in geometry includes all the spins about to be used. Positivity gives smooth continuation for every $a\ge a_0>0$. The speed in (1) is bounded above and below by positive constants times $\sqrt{1+a}$ on this interval. Neither proper nor conformal future time ends at a finite upper value of $a$.

## 2 · Two clocks despite full knowledge of the internal evolution

For any constant $c$ with $a+c>0$ and $B-cA>0$ for every block, set
$$
 \boxed{\quad \tilde a=a+c,\qquad \tilde A=A,\qquad
                 \tilde B=B-cA .\quad} \tag{2}
$$
Use the same coordinates, conformal time, comoving count, tag fractions, $\kappa$ and initial internal states. Then
$$
 \tilde a\tilde A+\tilde B=aA+B,\quad
 \tilde E=E,\quad \tilde m=m,\quad \tilde b=b-cm .
$$
Every internal evolution equation is identical, including the dependence on the evolving state. Both equations (1) hold in the second description. Consequently all recorded internal histories and even their conformal generators agree. Nevertheless the proper intervals differ by $`c\,\Delta\eta`$ and the ratio of the lapse functions varies. The energy density and pressure assigned to each event are different. This is a comparison with **unknown material coefficients**. If $B$ and $A$ are independently calibrated and fixed, (2) is no longer an allowed refit.

The shift arises from the exceptional list $`\{1,0\}`$ in [Passive](Passive.md). It is also dimension-specific as a symmetry of these gravitational equations. In $d$ spatial dimensions the analogous generator is $aA+B$ for the energy term $n^{1/d}B$. With unit comoving count and zero spatial curvature and cosmological term, the gravitational constraint is $a^{d-3}a'^2=2\kappa E/[d(d-1)]$. The same shift leaving $E$ and $a'$ fixed survives for $d=3$. For $d\ne3$ it fails at nonzero expansion, even allowing a different constant coupling on a varying interval. This concerns this transformation only. The five-dimensional inversion in [R226](Dimension.md) used different records and a pressureless source.

For comparison, [Camara dS, Lima and Sotkov](https://arxiv.org/abs/1502.06497) study cosmological scale factor inversion in conformal time. The comparison here is an additive change with an explicit refit of a noncommuting internal Hamiltonian. No priority claim is made.

## 3 · Give the matter something to remember

Use three equally weighted tags with internal two-level pointer states. Denote Pauli matrices by $X,Y,Z$ and the $Z=+1$ state by $|0\rangle$. The first tag also carries a constant binary label $j=0$ or $1$. Its block is diagonal in this label. One can equivalently use a quantum control with projectors onto the two label values and prepare a basis state. The remaining tags have $j=1$. Use

```math
 A=\tfrac32 I+Z,\qquad
 B_j=\tfrac{11}{2}I-4Z+j\,g_* X,\qquad
 g_*=\tfrac14,\qquad \nu=\tfrac1{2000}.
```

All tags start at $a=1$. The first pointer starts in $|0\rangle$ independently of the input. The other two polarizations start along positive $X$ and positive $Z$ respectively. Their common internal rotation preserves their orthogonality, making generator reconstruction possible given a common readout basis and ensemble access. Their full energies have already been counted. For $c=1/4$ all shifted matrices are positive since
$$
 \tfrac{11}{2}-\tfrac38 >
 \sqrt{(4+\tfrac14)^2+(\tfrac14)^2}.
$$

**Write task.** Transfer the label into the initially common pointer. In either description, a single final $Z$-basis inspection of the pointer alone, at any event labelled $a\ge10$ in the first solution, reports the initial label with probability at least $1-961/102400>0.99$ under the stated evolution. The claim is uniform over the reading time, with no intervening disturbance. The label is a prepared input. This is a conditional copy of a classical bit into another degree of freedom. It does not sense an unknown external field, clone a general quantum state or include a costless sequence of projective measurements.

For $j=0$ the pointer never leaves $|0\rangle$. For $j=1$ the non-scalar conformal Hamiltonian is

```math
 h=(a-4)Z+g_*X .
```

As the material expands, the lower energy direction changes from close to $|0\rangle$ to close to $|1\rangle$. Both $A$ and $B_1$ contribute to the source throughout. The next bound controls departures from perfect following without prescribing the expansion by hand.

## 4 · Uniform error bound

Put $`\Omega=\sqrt{(a-4)^2+g_*^2}`$, $`\theta=\mathrm{atan2}(g_*,a-4)`$ and $v=a'$. The eigenbasis is a rotation about $Y$ by $\theta$. In that basis, after removing the two dynamical phases, upper and lower amplitudes $c_+,c_-$ are coupled by terms of magnitude $|\theta'|/2$ with phases $`\exp(\pm 2i\int\Omega\,d\eta)`$. This follows by differentiating the rotation $\exp(-i\theta Y/2)$ and the phase factors. Hence $|c_\pm|\le1$, $|c_\pm'|\le|\theta'|/2$ and

```math
 R_*=\frac{|\theta'|}{4\Omega}=\frac{g_* v}{4\Omega^3}.
```

Integrating the equation for $c_+$ by parts once against the oscillating phase bounds its change in amplitude up to any final time by

```math
 R_*(1)+R_*(a)+\int_1^a |dR_*|+
                 \tfrac12\int_1^a R_*\,|d\theta|.
```

Here the arguments of $`R_*`$ refer to $a$, which is strictly increasing. No assumption that the state-independent and state-dependent parts of the speed separate is used.

Since $1/2\le m\le5/2$, $`1<b<9.6`$ and $E\ge1$, (1) gives

```math
 v(4)\le \tfrac92\nu,\qquad
 0<dv/da=\nu m/(2\sqrt E)\le\tfrac54\nu .
```

Up to $a=4$, $`R_*`$ increases. Beyond 4, the total positive variation is at most

```math
 \frac{g_*}{4}\sup(dv/da)\int_0^\infty (u^2+g_*^2)^{-3/2}\,du
 =\frac{\sup(dv/da)}{4g_*}.
```

Indeed the derivative of the inverse power contributes only negatively there. Put

```math
 B_*=\frac{(9/2)\nu}{4g_*^2}+\frac{(5/4)\nu}{4g_*}.
```

The first three terms in the integration-by-parts bound sum to at most $`2B_*`$ by writing total variation as increases plus decreases. The last term is at most $`\pi B_*/2`$ since $0<\theta<\pi$ is decreasing and $`R_*\le B_*`$.

The initial upper admixture is at most $`g_*/6`$ and the final overlap of the lower state with the wrong pointer at $a\ge10$ is at most $`g_*/12`$. These follow from $\sin(\arctan t/2)\le t/2$ for $t\ge0$. A triangle inequality and $\pi<22/7$ give

```math
 P_{\rm wrong}\le
 \left[g_*/6+g_*/12+(2+11/7)B_*\right]^2
 =\frac{961}{102400}.
```

The internal generator and the state curve are identical after the shift, so the same bound holds at identical labelled events. This protection relies on indefinite expansion, isolation and the form of the coupling. It says nothing about thermal noise or a finite device subject to arbitrary disturbance.

## 5 · The material can tell its clocks apart

At fixed internal state the characteristic speed from [Trace §4](Trace.md) is

```math
 u=c_s^2=\frac{4 b}{3(3 E+b)},\qquad 0<u<1/3.
```

The speed is measured relative to the limiting signal speed, so no absolute unit is needed. The same formula can also be obtained from $P=n^{4/3}b/3$ and $\rho=nm+n^{4/3}b$. The instantaneous derivative holds the internal state fixed. In the second fit replace $b$ by $b-cm$ at unchanged $E$. Thus
$$
 u-\tilde u=\frac{4 E c m}{(3 E+b)(3 E+b-cm)} .
$$
It has the sign of $c$ and never vanishes at finite $a$ when $c\ne0$. At a known state the two predictions cannot both match if twice the absolute error in squared speed is smaller than the displayed absolute separation, with other inputs fixed. In late expansion the separation decays, so a robust memory need not be a good late-time ruler.

There is a stronger test when **none of the material constants is calibrated**. Assume the two-term law in this section, a common known internal frame and at least one nonconstant observable entry $w$ of the conformal generator. Then $w=\alpha a+\beta$ with unknown nonzero $\alpha$. Data along the history determine $w',w''$. Equations (1) give
$$
 \frac{2aa''}{a'^2}=\frac{a m}{E}
 =\frac{4-12u}{4-3u}.
$$
Thus at a single event with a sound reading
$$
 \boxed{\quad \beta=w-\frac{w'^2}{2w''}
                       \frac{4-12u}{4-3u}.\quad} \tag{3}
$$
Here $a''>0$ ensures $w''\ne0$. This fixes the intercept. The ratio $(w_2-\beta)/(w_1-\beta)$ is the scale ratio $a_2/a_1$. Other measured entries and other events must give consistent answers. The calibrated shape of conformal time in the homogeneous chart is needed. Its origin and a common multiplicative choice of coordinate units do not matter. This argument uses the flat, zero cosmological term, single-fluid Einstein equations and the exponent $1/3$. For a more general route without those gravitational assumptions, measure the generator response to compression in [Passive §5](Passive.md).

Alternatively test the scalar curvature implied by the motion. With these signs $R=-6a''/a^3$ and the material trace is $m/a^3$. Equation (1) gives precisely $R=-\kappa m/a^3$. The same $A$ which supplies the state-dependent trace determines $Y-3L=a A^\circ$ in the internal comparison. This is the link between the clock test and the gravitational source, conditional on this physical model.

## 6 · What was checked

[The calculation](memory.py) uses independent exact rational checks for the probability bound and sound identities. For the dynamics it takes $a$ as the monotone variable and freezes $aA+B$ at each midpoint. Its expectation at that midpoint is conserved by the resulting unitary rotation, allowing a common self-consistent conformal time step. Both reference polarizations and the pointer enter the step. Two resolutions are compared at ten sample values. The displayed trajectory is numerical. The uniform probability guarantee comes from section 4.

In the input-one run at $a=10$, the model gives about $0.99947$ probability of reading one and squared sound speeds about $0.18757$ and $0.18338$ for the two clocks. The difference is internal to the proposed models. There are no observed laboratory values here. Actually resolving a small acoustic disturbance in this gravitating medium, including dissipation, state tomography, finite wavelength and the energy of inspection, is an additional problem.
