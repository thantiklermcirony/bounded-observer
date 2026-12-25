# Can a free quantum mirror return the pulse?

[Main study](README.md) · [Verification scope](Checks.md)

**R151 · One collision on a line · Written derivation [D]**

[Checks](quantum.py) · [Transcript](quantum.txt)

Conserving energy and momentum determines the momentum of a reflected pulse. It leaves the probability of reflection open. Here an exactly unitary exchange of channels realizes the ideal kinematics. A self-adjoint model with a contact interaction gives a different answer. It becomes nearly transparent to very soft pulses at a fixed interior velocity.

## 1. Kinematics and a unitary exchange

Take one wave coordinate $x$ and one mirror coordinate $X$, with conjugate momenta $p,P$. Set $\hbar=1$. Use a free mirror of mass $M>0$ and a wave with energy $h(p)=jp$ on positive momenta and $h(p)=Lp$ on negative momenta, with $`L<0<j`$. The free operator is $H_0=P^2/(2M)+h(p)$. These are supplied dispersion laws. Total momentum $K=p+P$ generates joint translations. The momentum $p$ at fixed $K$ is conjugate to $x-X$.

Take energy $E$ with $\varepsilon=E-K^2/(2M)>0$. Write

$$
a=j-K/M,\quad b=K/M-L,\quad
\alpha=\sqrt{a^2+2\varepsilon/M},\quad
\beta=\sqrt{b^2+2\varepsilon/M}.
$$

The free fibre energy $e_K(k)=h(k)+(K-k)^2/(2M)$ has exactly two roots at energy $E$,

$$
p=M(\alpha-a)>0,\qquad q=-M(\beta-b)<0 .
$$

Their relative velocities are $\alpha$ and $-\beta$. For incoming momentum $p$ the mirror velocity before the encounter is $V=(K-p)/M$. Thus the strictly open two-channel condition is $`0<p<2M(j-V)`$. The kick $Q=p-q$ solves

$$
(j-L)p=(V-L)Q+Q^2/(2M),\qquad
\alpha=j-V,\qquad \beta=V+Q/M-L.
$$

At the threshold a root reaches the cusp or another branch configuration can intervene. We restrict to the stated open region.

Use energy-normalized amplitudes $f_s(K,E)=\psi(k_s,K-k_s)/\sqrt{|v_s|}$, where $k_+=p,\ k_-=q$ and $v_+=\alpha,\ v_-=-\beta$. Their squared norms integrate with $`dK\,dE`$ since $|\partial_E k_s|=1/|v_s|$. Interchanging the two amplitudes on this region and doing nothing elsewhere defines a unitary operator commuting with $K,H_0$. In momentum variables, $`\psi_{\rm out}(q,K-q)=\sqrt{\beta/\alpha}\,\psi_{\rm in}(p,K-p)`$ for a right-going input. The Jacobian is essential. This gives an exact scattering **map**. It supplies no interaction time, localized generator or pointer.

## 2. A self-adjoint collision at contact

Use the form

```math
\mathfrak h[\Psi]=\|H_0^{1/2}\Psi\|^2+
g\int_{\mathbb R}|\Psi(x,x)|^2\,dx
```

for a fixed nonzero real coupling $g$. The one-dimensional trace estimate at fixed $x$ follows by integrating the derivative of $|\Psi(x,X)|^2$ from $X=-\infty$ to $x$. Integrating over $x$ and applying Cauchy–Schwarz gives a bound $`2\|\Psi\|\|\partial_X\Psi\|`$. It is at most $`\eta\|\partial_X\Psi\|^2+\|\Psi\|^2/\eta`$ for every $\eta>0$. By density the estimate extends to the free form domain. Choosing $\eta$ small makes the perturbation relatively form bounded with bound less than one. The closed semibounded form therefore defines a self-adjoint Hamiltonian. It commutes with joint translations and has no external switching. Only the interaction is spatially local. The kinetic multiplier contains $|p|$ and this is no derivation of microscopic causal locality. An attractive contact can bind. We calculate scattering of freely incident packets in the open region.

Use the Fourier convention with factor $1/\sqrt{2\pi}$ in each coordinate. At fixed $K$ the contact form is $`g|B\int\psi(k)\,dk|^2`$, with $B=1/\sqrt{2\pi}$. Its outgoing resolvent integral is

$$
m(E+i0)=B^2\int_{\mathbb R}\frac{dk}{E-e_K(k)+i0}
=A-i\Gamma,\qquad \Gamma=\tfrac12(1/\alpha+1/\beta),
$$

$$
A=\frac1{2\pi}\left[
\frac1\alpha\log\frac{\alpha-a}{\alpha+a}+
\frac1\beta\log\frac{\beta-b}{\beta+b}\right].
$$

Indeed each half has denominator $\varepsilon-ct-t^2/(2M)$ for $t>0$, with $c=a$ or $b$. For $r=\sqrt{c^2+2\varepsilon/M}$ the two poles are $M(r-c)$ and $-M(r+c)$. The real principal value is the endpoint difference of $\log|(t+M(r+c))/(t-M(r-c))|/r$. The positive pole gives imaginary part $-\pi/r$ before multiplication by $B^2$.

The scattering matrix on the two channels is

$$
d=(\alpha^{-1/2},\beta^{-1/2})^T,\qquad
\tau=(g^{-1}-A+i\Gamma)^{-1},\qquad S=I-i\tau dd^T.
$$

It is unitary since $d^Td=2\Gamma$. The orthogonal combination of the two channels is unchanged. The component along $d$ gets the phase $(g^{-1}-A-i\Gamma)/(g^{-1}-A+i\Gamma)$.

### Derivation on packets

For clarity, take a smooth incoming amplitude $f=(f_+,f_-)$ compactly supported inside the open region. Suppress $K$. Define $c(E)=\tau B d^T f(E)$ and $`C(t)=\int e^{-itE}c(E)\,dE`$. Add to the free incoming momentum packet the term

```math
B\int\frac{e^{-itE}c(E)}{E-e_K(k)+i0}\,dE
=-iB e^{-it e_K(k)}\int_{-\infty}^{t} C(u)e^{iu e_K(k)}\,du .
```

The identity follows by integrating the damped exponential representation of the denominator and taking the damping to zero. The contact value $`B\int\psi_t(k)\,dk`$ of the resulting packet has Fourier coefficient $B d^T f+m c=c/g$. This follows by taking the boundary value after integration against the smooth packet. The two simple roots stay separated and away from zero on the support, and the large-$`|k|`$ tail is integrable. Acting with $i\partial_t-e_K$ gives $B C(t)$, exactly the contact source. The correction and its time derivative have $O((1+k^2)^{-1})$ tails by integration by parts in $u$ or by applying the same construction to $-iE c(E)$. This proves the evolution equation in the form sense and identifies the packet by uniqueness.

At early times the correction tends to zero in norm. At late times replace the upper endpoint by infinity, obtaining $2\pi c(e_K(k))$ inside the last integral by Fourier inversion. For either discarded tail, on bounded $k$ use the integral of $|C|$ over that tail. For large $k$, integration by parts bounds it by $(|C(t)|+\int_{\rm tail}|C'|)/e_K(k)$. These bounds tend to zero in $L^2$ uniformly on the compact $K$ support because $C$ is rapidly decreasing. Converting the outgoing correction back to energy normalization gives exactly $-i\tau dd^T f$. This argument gives the scattering action on this region by density. It concerns a single collision and does not assume completeness for other energies. For general background see [Behrndt, Malamud and Neidhardt on finite-rank resolvent differences](https://arxiv.org/abs/0902.3568).

## 3. How often does the contact return a pulse?

For a right-going input the probability in the reflected channel at a given energy and total momentum is

$$
\mathcal R=\frac{1}{\alpha\beta[(g^{-1}-A)^2+\Gamma^2]}
\ \le\ \frac{4\alpha\beta}{(\alpha+\beta)^2}.
$$

Equality in the upper bound requires $g^{-1}=A$. Perfect reflection also requires $\alpha=\beta$, equivalent to $K/M=(j+L)/2$. Then $q=-p$. With $M=6,\ j=2,\ L=-1,\ K=3,\ \varepsilon=1$ one can tune $g$ to approximately $-1.500073$ for unit reflection at that point. A normalized packet cannot have support only on the required line in the two-dimensional momentum plane.

For fixed $K/M$ strictly between $L$ and $j$, let $\varepsilon$ tend to zero. Since $(\alpha-a)/(\alpha+a)=2\varepsilon/[M(\alpha+a)^2]$ and similarly for the other term,

```math
A=\frac{1/a+1/b}{2\pi}\log(\varepsilon/E_*)+O(1),
\qquad
\mathcal R\,\log^2(\varepsilon/E_*)\ \longrightarrow\
\frac{4\pi^2 ab}{(a+b)^2}
```

at any fixed nonzero $g$, with any fixed reference energy $`E_*>0`$. The asymptotics are uniform on compact interior velocity intervals. Softening the pulse reduces the kick **and** drives the reflected fraction to zero in this model.

### Two outward speeds sharing a mirror velocity

Give routes $C$ and $R$ separate copies of this interaction, with $`L<V_0<C<R`$. Allow independent tuning even as the pulse momenta go to zero. Suppose both packets approach $K/M=V_0$ and $\varepsilon=0$ from the open region. For each route the limiting lower bound on the miss probability is

$$
1-\mathcal R_j\ \ge\ \left(1-\frac{2(V_0-L)}{j-L}\right)^2+o(1).
$$

Writing $X=C-L,\ Y=R-L,\ w=V_0-L$, the maximum of the two absolute errors $|1-2w/X|, |1-2w/Y|$ is smallest at $w=XY/(X+Y)$. Indeed below that value the second signed expression is at least $(Y-X)/(Y+X)$ and above it the first is at most its negative. Hence

$$
\liminf\max_{j=C,R}(1-\mathcal R_j)
\ \ge\ \left(\frac{R-C}{R+C-2L}\right)^2.
$$

The same bound holds for integrated miss probabilities when the incoming normalized spectral distributions concentrate as specified. This follows by uniform continuity of the kinematic upper bound there and bounding all probabilities outside by one. The sharp minimax statement concerns the two **upper bounds** on reflection. It assumes independent scalar contact models for the routes. Devices with other couplings, repeated attempts or frequency-dependent internal memory need separate analysis.

### A different obstruction to combining the routes

Even without a contact model, two orthogonal incoming channels in the same $(K,E)$ fibre cannot both give the same pure outgoing mode while resetting everything else identically. If $U$ is unitary and $w$ is that output, $\sum_{i=1}^2|\langle w,U f_i\rangle|^2\le1$ for orthonormal $f_1,f_2$, by projection of $U^\dagger w$. At least one success probability is at most one half. This concerns one indistinguishable joint output. A record in the mirror, an auxiliary degree of freedom, or disjoint frequency or time modes can retain the distinction. A common speed alone does not imply a single output mode.

## 4. What a reflected packet can time

Prepare the right-going input as $f(K,E)=F(K,E)e^{-iKX_c+iEt_c}$ with $F$ real, smooth, normalized and compactly supported away from thresholds. The intended meeting event is $(X_c,t_c)$. This is a joint state preparation and can correlate the mirror and pulse. For the incoming free packet take $G=F,\ s=j$. For the outgoing reflected free packet take $G=S_{-+}F,\ s=L$ and divide by $`\|G\|_2`$ for conditional position statistics. For the ideal exchange use $G=F$ on return.

At time $t$ the free packet's mean squared departure of the wave position from $X_c+s(t-t_c)$ is exactly

```math
B_s^2=\frac{\|(\partial_K+s\partial_E)G\|_2^2}{\|G\|_2^2}.
```

In ordinary momenta the position operator is $i\partial_p$ at fixed mirror momentum $P$. On that branch $\partial_p K=1,\ \partial_p E=s$, and the normalization factor $\sqrt{|s-P/M|}$ is independent of $p$. Differentiating gives the claim. The probability outside half-width $d_x$ is at most $B_s^2/d_x^2$. For the incoming mirror the analogous root mean square distance from $X_c+V_0(t-t_c)$ is bounded by

```math
\left\|\left(\partial_K+V\partial_E-\frac{1}{2M(j-V)}\right)F\right\|_2+
|t-t_c|\,\|(V-V_0)F\|_2
```

by $i\partial_P$ at fixed $p$. Here $V=(K-p)/M$ on the input branch. These statements use asymptotic free packets. Near the collision the exact interacting state includes the contact correction.

If $S_{-+}=|S_{-+}|e^{i\theta}$, the reflected mean position offset is the conditional average of $-(\partial_K+L\partial_E)\theta$. Thus a constant phase causes no offset while an energy-dependent phase can change both the mean and width. For a straight point receiver at speed $u>L$, divide the mean offset and $B_L$ by $u-L$ for the shift and root mean squared width in the free crossing distribution. Indeed the reflected density translates rigidly at $L$ after free extrapolation, so the crossing distribution is its affine image, equivalently the positive relative flux through the worldline. This calculates free arrivals. It does not implement absorption, an internal clock, a pointer or the next emission.

### A simultaneous soft and distant limit

For a concrete scaling check take $V_0=0$, $K=\delta k$, $E=\delta e$, and $F=\delta^{-1}F_0(k,e)$ with a fixed smooth normalized profile compactly inside $`|k|<1,\ 1<e<2`$. Here $\delta$ tends to zero in fixed units. The momentum kick is $O(\delta)$ and both free pulse widths are $O(1/\delta)$, also for the conditional reflected packet of the fixed contact. For the latter, $|S_{-+}|$ is uniformly of order $1/|\log\delta|$ on the profile, with its scaled first derivatives bounded by the same order from the explicit formula. The incoming mirror bound is $O(1/\delta)+O(\delta |t-t_c|/M)$. Thus observation times $T=|t-t_c|$ with $\delta T\to\infty$ permit relative widths tending to zero.

One must also check the scattering tail in this joint limit. Set the meeting event to the origin by translation. The coefficient $c$ in section 2 and every fixed number of derivatives with respect to the scaled energy $e$ are $O(1/(\delta|\log\delta|))$. This follows by differentiating the displayed rational and logarithmic expressions on the fixed support, where $\varepsilon/\delta$ is bounded away from zero. The transform $C(u)$ and its time derivative are therefore bounded by constants times $(1+\delta|u|)^{-m}/|\log\delta|$ and $\delta(1+\delta|u|)^{-m}/|\log\delta|$ respectively for any fixed $m$, by integration by parts. The tail estimates of section 2 and $e_K(p)\ge\min(j,-L)|p|$ bound the discarded momentum amplitude by

$$
\frac{\text{constant}}{|\log\delta|}(1+\delta T)^{-m}
\min(\delta^{-1},|p|^{-1})
$$

for any fixed $m$, using one extra power in the transform bound. Its norm is $O((1+\delta T)^{-m}/|\log\delta|)$ since the squared minimum integrates to $4/\delta$ and the $K$ range has width $2\delta$. This is small even relative to the free reflected norm. The rare replies can be sharply timed on the scale of the journey while their **unconditional probability still tends to zero**. Selecting only the replies would miss the main failure.

## 5. Reproduction and scope

Run **python -B quantum.py** with Python 3 and assertions enabled. The script uses only the standard library. It checks 90 recoil, root Jacobian and principal value cases, 360 unitary matrices and probability bounds, 3,081 exact rational minimax comparisons and the tuned example. For the real integral it removes the pole symmetrically on the interval from zero to twice the positive root, maps the remaining infinite tail to a finite interval and applies Simpson quadrature. A separate width calculation uses normalized sine windows on $[-\delta,\delta]$ and $[\delta,2\delta]$, extended by zero. Their first derivatives are square-integrable and give $B_s^2=(\pi/\delta)^2(1/4+s^2)$ for the exchange map. The smooth examples in the asymptotic argument have stronger regularity.

The general scattering derivation and limits are written arguments. The numerical checks test formulas, with no simulation of an entire autonomous pulse sequence and no physical observations. The failure belongs to the specified model. It does not exclude other kinds of mirrors.
