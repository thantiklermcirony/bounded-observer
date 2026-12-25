[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R130/Point/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# What a narrow load can measure

**Daniel John Murray · Bounded Observer R130 · Conditional theorem**

[Exact arithmetic](../../../../papers/signal-2026-12-25/Inside-R130/Point/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R130/Point/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R130/Point/Point.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R130/Point/Point-log.txt) · [Separate finite actuator](../Probe/README.md)

One spot can couple to infinitely many energies. In this cell a narrow load estimates the response to a point contact. A definite error remains at finite width. Even exact measurements at finitely many point settings admit a finite chain with the same readings. The infinite cell and that chain disagree when the experiment continues.

## 1. A uniform estimate at any fixed energy rank

Take $H=\partial_a^2/(4P)+V(a)$ on $[0,L]$ with $P>0$, Dirichlet walls and a bounded Hermitian matrix potential of finite dimension. Write $M\ge0$ for an upper bound on its largest eigenvalue. Use the scale measure $da$ and the R129 sign of energy, with clock value $q=-E$. Fix one unit internal direction $e$ and a point $`0<z<L`$. Let $B_h\ge0$ be a bounded profile of integral one supported within distance $h$ of $z$. Use the common form domain $H^1_0$ and set

```math
 \mu_s=(1-s)\delta_z+sB_h\,da,\quad 0\le s\le1,\qquad
 H_{t,s}[\phi]=-\frac{\|\phi'\|_2^2}{4P}+\int\phi^*V\phi\,da+
 t\int|e^*\phi(a)|^2\,d\mu_s(a).
```

The point perturbation has rank one **as a form**. The ordinary bump has infinite spatial rank. It shares the same integrated strength $t$. Integrating the derivative of $|\phi|^2$ from both walls and adding the two bounds gives $`\|\phi\|_\infty^2\le\|\phi\|_2\|\phi'\|_2`$. Thus both perturbations are infinitesimally form bounded against the kinetic term. After a large shift and sign reversal the form norm is equivalent to the Dirichlet Sobolev norm. The forms define self-adjoint operators bounded above, with compact resolvent by compact embedding.

Order energies from largest down, counting multiplicity. Write $E_\delta,E_b$ for the point and bump values at the **same rank**. If $|t|\le T$, $Q\ge0$ and the larger of the two energies is at least $-Q$, then

$$
 K=2PT+2\sqrt{P(M+Q)+(PT)^2},\qquad
 |E_b-E_\delta|\le 2T\sqrt{h K^3}.
$$

Indeed, on the span of the first ranks through the larger value, any unit vector has $`Y=\|\phi'\|_2`$ satisfying $-Q\le M-Y^2/(4P)+TY$, hence $Y\le K$. On the support the change in projected amplitude is at most $`\sqrt h\,Y`$ by Cauchy–Schwarz. Each amplitude has magnitude at most $\sqrt Y$. The difference of intensities costs at most $`2\sqrt h\,Y^{3/2}`$. Use the same subspace as a trial space for the other operator and apply the max–min principle. No spacing hypothesis enters this estimate. At a crossing it controls the ordered energies, with no claim about tracking one eigenvector.

## 2. Which transform exists?

Let $E$ now index the distinct energies of $H$. In an orthonormal eigenbasis set

```math
 A_E=\sum_j |e^*\phi_{E,j}(z)|^2,\qquad F(x)=\sum_E\frac{A_E}{x-E}.
```

For $c>M$ the squared dual norm of evaluation in the $c-H$ form norm is

$$
 \sum_E\frac{A_E}{c-E}\le\sup_{Y\ge0}\frac{Y}{c-M+Y^2/(4P)}
 =\sqrt{\frac{P}{c-M}}.
$$

The equality with the sum follows by expanding in the eigenbasis rescaled by $(c-E)^{-1/2}$, orthonormal and complete in this form norm. The series for $F$ converges absolutely and locally uniformly away from the coupled poles, as does its derivative. For $|x|\le Q$ and $R>\max(M,Q)$ the unobserved low tail has the explicit bound

$$
 0\le\sum_{E\le -R}\frac{A_E}{x-E}\le
 \frac{2R}{R-Q}\sqrt{\frac P{R-M}}.
$$

Compare each denominator with $R-E$ and use $c=R$. This estimate can be very expensive when $P$ is large.

At $x$ outside the unperturbed spectrum and $t>0$, a point-loaded line is equivalent to **$F(x)=1/t$**. Testing the weak equation against $\phi_{E,j}$ gives the coefficient $`t(e^*u(z))\overline{e^*\phi_{E,j}(z)}/(x-E)`$ of the loaded eigenvector $u$. The coefficient series converges in form norm by the preceding dual estimate. Evaluating it proves the equation, and using the same coefficients with the prefactor set to one constructs the converse. Uncoupled eigenvectors at unchanged energies require separate accounting. Between coupled poles $F$ strictly decreases. Above a known coupled starting level and before the next coupled pole the rising branch is unambiguous in the coupled subspace. A fixed unknown gain multiplies all residues in the response to the indicated setting.

If a bump reading is $r$ with error at most $\sigma$ and the width bound is $D$, put $d=\sigma+D$. For a verified branch with $[r-d,r+d]$ inside one unperturbed gap,

$$
 F(r+d)\le 1/t\le F(r-d).
$$

This requires correct line identification. A finite clock band alone supplies no such guarantee.

**An infinite tail is compulsory.** If $\sum A_E$ were finite, evaluation on the eigenbasis span would be bounded in $L^2$. Density in form norm would extend this inequality to all of $H^1_0$. Continuous triangular spikes along $e$ with height one at $z$ and shrinking support contradict it. Hence infinitely many distinct levels couple and the unweighted residues cannot be normalized as ordinary probe probabilities. An anchor $b$ away from the spectrum makes $\sum A_E/(b-E)^2$ finite. The R129 gap transformation therefore applies to the paired difference $F(x)-F(b)$, without a finite support conclusion.

**Any finite exact transcript in one gap has a finite rival.** Give the rival an endpoint probe with unknown gain. For $m$ distinct readings $x_j$ keep the known starting pole and choose $m$ other coupled poles $p_i$. The columns $`(1/(x_j-p_i))_j`$ are independent. A vanishing combination gives a numerator of degree below $m$ with $m$ zeros, so every residue vanishes. Truncate the true series far down, keeping the selected poles. The vector of discarded responses tends to zero. Solve in those fixed columns to absorb that vector into the retained residues. The corrections tend to zero, so all retained masses stay positive. Keep the starting mass fixed. If more than $m$ other columns remain, use a linear dependence among them and move their weights up to the first zero, deleting that term. Iterate. This leaves at most $m+1$ levels including the start, preserving the measured gap and all readings. Normalize their total into a common gain and orthogonalize the energy polynomials to obtain the endpoint chain. This also works for settings chosen from earlier readings. Equality throughout an open interval would instead force equality of meromorphic responses and all their poles. The finite rival is a different actuator model, without the original cell geometry.

## 3. The oscillatory R129 regime

The fixed-energy estimate in section 1 can be useless when $V$ grows like $P$. Here is a stronger bound for the actual matrix cell. Use $W\ge2^{20}$, $P=W^4$, $L=9W$, $V=2Pg$ with the R129 scalar ramp, nine gates and free end $0\le a\le2$. Put the probe wholly within that end. Suppose $0\le t\le T=10^{-4}$ and the unperturbed ordered energy has magnitude at most 1023. Then

$$
 0\le E_{t,s}-E_{0,s}\le 125t/W,\qquad
 |E_b-E_\delta|\le 900Pht/W.
$$

Here are the details. Within $|E|\le1024$, in each unperturbed slot's diagonal basis use $k=2P\sqrt{2g-E/P}$ componentwise, $`2P<k<6P`$, $`k_*=2P\sqrt2`$, and

```math
 F_\pm=\tfrac12\left(\sqrt{k/k_*}\phi\ \pm i\phi'/\sqrt{k k_*}\right).
```

The pair has unitary diagonal propagation and mixing coefficient $k'/(2k)$ by differentiation. A change of basis at a scalar join preserves the pair norm. On the common monotone ramp the integral of the absolute mixing is below $0.4$ by taking one quarter of the log ratio of $g-E/(2P)$ at its ends. On the nine gates it is at most $90/(4\cdot0.99P)$ by total variation of at most $10/P$ per gate. Indeed the R129 gate rises and falls once with height at most $140\pi/(64\sqrt2 P)$. Keep the background $k$ in the probe. The extra term in $\phi''$ is $`-4Pt\,ee^*\phi\,d\mu_s`$, costing at most $4Pt/k$ times the measure in pair norm. Across an atom this is an exact derivative jump with continuous value, and the inverse has the opposite jump. Thus both forward and reverse transfer have norm below two, since the combined integrated bound is below $1/2$ and $\exp(1/2)<2$.

Scale each eigenfunction at a wall to initial pair norm $\sqrt2$. The pair norm stays between $\sqrt2/2$ and $2\sqrt2$. Reconstruction gives $|\phi|\le5$ and $|\phi'|\le18P$ including one-sided derivatives. On the other free plateau of length $W-6$ the integrated squared norm is at least $0.45(W-6-1/k)/2>0.2W$ by integrating the two travelling terms, using $`k_*/k>0.45`$. After normalization the projected intensity is at most $125/W$ and its spatial Lipschitz constant is at most $900P/W$.

For clarity, these bounds apply through degeneracies. For fixed rank the energy is locally Lipschitz in either parameter by the same max–min argument as in section 1, bounding the change of the form on the winning subspace. A fixed finite trial space gives a uniform lower energy bound there. At a differentiability point take unit eigenvectors at nearby parameters. The kinetic bound gives a subsequence converging weakly in $H^1_0$ and uniformly to a unit eigenvector at the original parameter by the weak equation. Cross-test against this limit and subtract the two weak equations. Division by the parameter change and the overlap, tending to one, gives the derivative as the changed form per unit parameter on the limiting vector. Thus $|\partial_t E|\le125/W$ and $|\partial_s E|\le900Pht/W$ almost everywhere while in band. Monotonicity in $t$ and the first bound prevent exit. Integration proves both estimates.

This costs a factor $Ph$ relative to the natural scale $t/W$. A narrow fraction of the *room* can cover many oscillations. At $h=1/(20P)$ even the improved matrix bound still allows an error of $405t/L$. A stronger calculation is needed to show a useful measurement.

## 4. A resolved example at the same carrier frequency

Use the flat scalar cell $V=2P$ with the same walls and parameters. Omit gates, tags and other channels. Put

$$
 z=\frac1{2P},\quad h=\frac1{20P},\quad
 B_h(a)=\frac{\beta((a-z)/h)}h,\qquad
 \beta(v)=\frac{35}{32}(1-v^2)^3\quad (|v|\le1)
$$

and zero outside. The normalized profile has mean zero in $v$ and second moment $1/9$. Take $n$ nearest to $2\sqrt2 PL/\pi$. The unperturbed levels $E_j=2P-(j\pi/L)^2/(4P)$ give $|E_n|\le4/L$ by the half-step bound on $n$. Both adjacent spacings exceed $4/L$.

For $`0<t\le T`$, at that rank,

$$
 1.5t/L\le E_{t,s}-E_n\le2.1t/L,\qquad
 |E_b-E_\delta|\le0.0071t/L.
$$

Indeed $k=2P\sqrt{2-E/P}$ lies between $2.8P$ and $2.9P$ throughout the band. Normalize the scalar solution at the left wall by $y'(0)=k$. The exact equation is

```math
 y(a)=\sin(ka)-\frac{4Pt}k\int_{[0,a]}\sin(k(a-b))y(b)\,d\mu_s(b).
```

Since $4Pt/k\le1/7000$, the uniform deviation from $\sin(ka)$ is at most $1/6999$. Squared intensities differ by less than $0.0005$. Thus $0.499L<\int y^2<0.501L$ by integrating $\sin^2(ka)$. On the support $1.26\le ka\le1.595$, so $\sin(ka)\ge ka-(ka)^3/6>0.9$. The form derivative in $t$ now gives the first bound and prevents band exit. In the $s$ derivative the average of $\sin^2(ka)$ differs from its central value by at most $k^2h^2/9<0.0025$ by symmetry and Taylor's bound. Add two squared intensity errors and divide by the mass. This proves the width estimate.

Suppose the reading error is at most $0.001t/L$. The total error relative to the point line is at most $0.0081t/L$, less than $`0.55\%`$ of the minimum shift. Every intermediate energy between reading and point line is at least $1.49t/L$ above $E_n$. For $j\ne n$, $|E_j-E_n|\ge(2.8\pi/4)|j-n|/L$ by factoring the difference of squares. Distances from those other poles therefore exceed $2|j-n|/L$. Since $A_{E_j}\le2/L$ and $\sum_{j\ge1}1/j^2\le2$, we obtain

$$
 |F'|\le\frac{2L}{1.49^2 t^2}+2L,\qquad |tF(r)-1|<0.0074 .
$$

**The physical width leaves a resolvable bias.** For $t=T$ the [rational replay](../../../../papers/signal-2026-12-25/Inside-R130/Point/check.txt) encloses the shifts in units of $T/L$.

| Contact | Lower | Upper |
|---|---:|---:|
| Point | 1.9505 | 1.9522 |
| Bump | 1.9463 | 1.9480 |
| Point minus bump | 0.0025 | 0.0059 |

To verify the tighter numbers put $u=(E-E_n)L/T$, $k_n=n\pi/L$, $d=(k-k_n)L=-4PuT/(k+k_n)$, $\kappa=4PT/k$. At the right wall the exact equation gives

```math
 \frac{k}{k+k_n}u-\frac{\sin d-d}{\kappa}
 =\int\sin(ka-d)y(a)\,d\mu_s(a).
```

Here $|d|<0.00016$, $|k/P-2\sqrt2|<10^{-8}$ and $|k/(k+k_n)-1/2|<10^{-8}$ from the band bounds. Consequently $u/2$ differs from the average of $\sin^2(2\sqrt2 Pa)$ by at most

$$
 1/6999+|d|+|d|^3/(6\kappa)+(2.1+0.55)10^{-8}<0.00037.
$$

Twice that average equals $1-\cos(2\sqrt2)C$, with $C=1$ for the point and $`C=\int\beta(v)\cos(2\sqrt2 v/10)\,dv`$ for the bump. The replay bounds the two cosines by Taylor polynomials of degrees 20 and 4 with errors at most $8^{11}/22!$ and $0.08^3/6!$, using the fourth moment $1/33$. It never subtracts two floating point energies of order $P$.

## 5. Material cost and resolution

On a flat homogeneous line use $m=m_0+tB_h/(2P)$ with $m_0=1-E/(2P)$, dots denoting derivatives in $\log a$. The R129 density, pressure and derivative are

$$
 \rho=2Pm/a^4,\quad p=2P(m-\dot m)/(3a^4),\quad
 \frac{dp}{d\rho}=\frac{4m-5\dot m+\ddot m}{3(4m-\dot m)}.
$$

For the finite bump in section 4, $t/(2Ph)\le0.001$, $a/h\le11$ on the support and both ordinary derivatives of $\beta$ through order two have magnitude at most seven by differentiating the polynomial. Thus $m>0.99$, $|\dot m|\le0.077$, $|\ddot m|\le0.924$. These imply falling density, $`0<p<\rho`$ and $`0<dp/d\rho<1`$ throughout the open cell. The point and mixed forms are mathematical comparisons only.

Moving this narrow bump to an ordinary interior position is costly. In fact take **any** smooth positive addition supported in $[l,r]=[z-h,z+h]$ with $l>0$ and a constant positive baseline $m_0$. If pressure is nonincreasing then

$$
 t\le\frac{64Pm_0h^3}{z^2-h^2}.
$$

To see this, $p(a)\ge p(r)$ gives $m(a)-\dot m(a)\ge m_0(a/r)^4$. Integrate $(m/a)'=-(m-\dot m)/a^2$ from $l$ to $a$. Subtract the baseline and bound the integrand to get

$$
 m(a)-m_0\le m_0(a/l-1)(1-(l/r)^4)
 \le m_0\frac{2h}{l}\frac{8h}{r}.
$$

Integrate over width $2h$ and multiply by $2P$. At fixed positive $z$ and $h=1/(20P)$ this caps the strength at order $P^{-2}$. For $W=2^{20}$ and $z=4$ the cap is below $3.43\cdot10^{-52}$. The example avoids this particular obstruction by moving very close to the singular end. There $h$ is about $4.14\cdot10^{-26}$ and the assumed reading error at $T$ is about $1.06\cdot10^{-14}$ in cell units. The density scale is extreme. A microscopic material, a clock with that resolution and a method of tracking the same rank remain open. This is why the [finite end-region calculation](../Probe/README.md) takes a different route.

## Scope of verification

Run `python -B check.py` for the rational bounds and `lean -DwarningAsError=true Point.lean` in the project's Mathlib environment. The twelve Lean statements check the inequalities for the kinetic cutoff, intensity change, dual bound, tail, wave and support estimates, squared error, shift, width, transform and two pressure steps. The form theory, propagation, spectral arguments and material interpretation are analytic arguments above. All numbers describe the stated models.
