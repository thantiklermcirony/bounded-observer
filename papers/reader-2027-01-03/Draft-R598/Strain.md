# How much squeezing can protect a local record?

**R598 · Energy, unknown placement and admissible launch data**

[Estimate code](strain.py) · [Arithmetic](strain.txt) · [Wave enclosures](broad.txt) · [Lean lemmas](ReaderStrain.lean) · [Previous model](../Draft-R597/Spatial.md)

A launch state designed around one known location can suppress one disturbance very cheaply. Suppressing disturbances wherever the record might be put has a different energy cost. A conjugate momentum test measures that difference without assuming a preferred vacuum, independent modes or a Gaussian wavefunction.

We also found a problem with taking the earlier Gaussian launch literally. Even an extremely weak Gaussian strain has a tail that reverses material orientation. In the exact static compression law a tiny probability near zero local volume can give an infinite mean energy. Section 5 gives an explicit finite-energy repair at launch.

## 1. Cost in the material frame

Use the six central histories, $N=10^6 r$ slices, $l=n/(1000r)$, $r$ a positive integer, $`\Omega=320\,000\,000`$ and $h=1/(\Omega N)$ of [R597](../Draft-R597/Band.md). At launch the two real polarizations of each retained longitudinal frequency are canonical sine and cosine pairs $[R_{l\tau},P_{l'\tau'}]=ih\delta_{ll'}\delta_{\tau\tau'}$. The [material law](../Draft-R595/Material.md) and [acoustic action](../Draft-R597/Sound.md) at unit initial density, zero velocity and mean coefficient $1/16$ give
$$
 \mu=69/64,\quad K=9/32,\quad c_s=\sqrt{K/\mu}=\sqrt{6/23},\quad \omega_l=c_s l .
$$
For a band $J$ of positive frequencies, measure the following launch cost per unit coordinate volume,
$$
 E_J=\sum_{l\in J,\tau}
 \frac12\left(\frac{\langle P_{l\tau}^2\rangle}{\mu}
            +K l^2\langle R_{l\tau}^2\rangle\right),\qquad
 B=\sum_{l\in J}\omega_l,\qquad t=E_J/(hB).
$$
The cost is the positive **unforced acoustic** quadratic energy including zero-point motion. Two oscillators per frequency give $t\ge1$. This is a chosen preparation budget. We do not identify it with total constrained gravitational energy, the energy of forcing a level pattern, or work charged to a decoder. The isotropic covariance $h I/2$ costs
$$
 t_{\rm iso}=\frac{\sum_l(\mu^{-1}+K l^2)}{2B}.
$$

The band must be present in the quadratic response. Allow additional modes, arbitrary entanglement among modes and other environmental fields and any common finite-cost reader preparation. Require the same reduced state of the reader's acoustic modes across all six launches. The environment is initially independent of the internal register and its placement. No environmental degrees of freedom are measured. Take one active site or the fixed [five-site encoding](../Draft-R597/Five.md), with one basis string for each logical level. The same argument works conditional on a common, known spectator string under the corresponding phase model. It does not cover arbitrary logical encodings or feedback during the write.

## 2. Result

Let $\Delta$ be the difference of two logical offsets. The table gives a lower bound $`D_*`$ on a suppression parameter. The associated upper bound on the magnitude of the environment overlap is

```math
  \exp(-D_*\Delta^2)\quad\text{for Gaussian states},\qquad
  (1+2D_*\Delta^2)^{-1/2}\quad\text{for arbitrary states}.
```

| Present band | Allowed energy $t$ | One site $`D_*`$ | Five sites $`D_*`$ |
|---|---:|---:|---:|
| $[6,12)$ | 1 | 172,000 | 2,240,000 |
| $[6,12)$ | up to 2.70 | 33,000 | 430,000 |
| $[4,32)$ | 1 | 538,000 | 1,710,000 |
| $[4,32)$ | up to 6.05 | 44,000 | 140,000 |

The two larger budgets include the corresponding isotropic packets. Each row uses its own total cost and probe. A lower bound can weaken when the band widens because the declared energy budget also grows. If both budgets apply one may use either result for a stationary state. Do not add the two estimates, which use overlapping modes. At $t=1$ the reader band is forced into its unique pure acoustic ground state. Its reduced state then factors from the other fields. The exponential estimate applies in that case even if the other fields are non-Gaussian, since their additional overlap has modulus at most one.

* For a translation-invariant acoustic state these bounds apply at **every** placement of the specified pattern.
* For a general fixed state there is a placement satisfying the row simultaneously for all six labels and all level pairs. At least half the placements obey the row with $`D_*/2`$. These sets can depend on the pattern and band.
* For placement chosen uniformly and independently of the signal and initial environment, the **mean of the absolute overlaps** obeys the arbitrary-state bound with the full $`D_*`$. A decision bound obtained by summing absolute entries against the same upper envelope for all six labels therefore survives this randomization even if the receiver knows the placement. The proof below uses an envelope common to the six labels at each placement. Averaging six separate label-specific estimates would not give this conclusion.

For example take the nominal 31-level weights, the fixed five-site encoding and six equally likely labels. At $t\le2.70$ in $[6,12)$ the [receiver calculation](frame.txt) bounds success by **55.1237%** even for arbitrary environmental states with uniform independent placement. For a stationary Gaussian spatial packet the bound is **31.7890%** at every placement. These are upper bounds on the best decision under the stated access rules. The actual odds could be lower.

## 3. A momentum test which works for all six preparations

Let $F_l=1$ for one site. For five use the sum of the signed phases of the offsets $0,50,100,150,200$. The amplitude at frequency $l$ relative to one point is
$$
 |F_l|=\left|1+2\cos u+2\cos(2u)\right|,\qquad u=\pi(l-10)/10 .
$$
Set $W_l=\sin(\pi l/1000)/(\pi l/1000)$. Translating the pattern by $s$ grid steps rotates the direction of its two real source components by $2\pi ns/N$.

In the quadratic model the relative unitary for two levels, up to scalar phase, is

```math
 U_{j,s}=\exp\left(i\frac{\sqrt2\,\Delta}{hN}G_{j,s}\right).
```

Here $j$ denotes the gas label. The generator contracts the response rows with the corresponding translated source components. Orient the two real reader displacement coordinates along the response to cosine and sine sources respectively, changing the momentum coordinates by the same orthogonal map. A cosine source tests the sine displacement, with a common sign convention as in the [reverse calculation](../Draft-R597/Reverse.md). The reader displacement part of $G_{j,s}$ on $J$ is then

```math
 \sum_{l\in J} W_l |F_l| a_{jl}\, n_l(s)\cdot R_l ,
```

where $n_l(s)$ is the rotated unit vector of the source and $a_{jl}$ is the positive displacement response. At a zero of $F_l$ take any unit vector and rotate it in the same way. All other terms in $G_{j,s}$ commute with the following conjugate probe $V_s$,

```math
 V_s=\sum_{l\in J} n_l(s)\cdot P_l/\sqrt\mu,\qquad
 T_s=\sum_{l\in J} \sqrt K\,l\, n_l(s)\cdot R_l .
```

Consequently

```math
 [T_s,V_s]=ih B,\qquad
 [G_{j,s},V_s]=ih A_j,\quad
 A_j=\sum_{l\in J} W_l |F_l| a_{jl}/\sqrt\mu\ge A_* .
```

The same test holds with a separate homogeneous environment factor because it commutes with this probe. For example, a nonlinear homogeneous controlled unitary can replace the homogeneous displacement in the product channel. For the Gaussian estimate below use a Gaussian spatial factor independent of any such nonlinear homogeneous environment. The elementary commutator estimate for arbitrary states requires no such factorization within the environment.

Write $q_s=2\mathrm{Var}(V_s)/h$ and $p_s=2\mathrm{Var}(T_s)/h$. Uncertainty gives $p_s q_s\ge B^2$. Across the $N$ possible translations, distinct frequencies here are orthogonal on the grid, and the two real directions at each frequency have average product matrix $I/2$. In particular all these frequencies are strictly below the grid folding frequency. Applying this identity to the centered operators gives
$$
 \overline{p_s+q_s}\le 2 E_J/h=2Bt.
$$
Cauchy–Schwarz implies $`\bar p\,\bar q\ge B^2`$, so
$$
 \bar q\le B(t+\sqrt{t^2-1})\le B S .
$$
Use $S=1$ at the ground energy and $5.21,12.10$ at the two larger budgets. The [finite averaging proof](ReaderStrain.lean) also gives the result from $2S\le S^2(p_s/B)+q_s/B$.

Define $y_s=q_s/(BS)$ and

```math
 D_*=\frac{\Omega A_*^2}{2NBS}
```

or round this number down. For a linear generator in a Gaussian packet, use $`\mathrm{Var}(G_{j,s})\mathrm{Var}(V_s)\ge h^2 A_*^2/4`$ in its characteristic function. This gives the bound $`\exp(-D_*\Delta^2/y_s)`$. For arbitrary states let $w=|\langle U_{j,s}\rangle|$. The commutator of $V_s$ with the relative unitary is a scalar multiple of that unitary. Subtract the means in the two terms of its expectation and apply Cauchy–Schwarz. This gives

```math
 \frac{\sqrt2\,|\Delta| A_*}{N}w
 \le 2\sqrt{\mathrm{Var}(V_s)}\sqrt{1-w^2},
 \qquad
 w\le\sqrt{\frac{y_s}{y_s+2D_*\Delta^2}}.
```

This works for mixed states as well, by taking a purification. Finite quadratic cost puts the state in the form domain of the probe, and the Weyl translation shifts it by a scalar.

Now $\bar y\le1$ independently of the label. The placement and median statements follow immediately. For $`b=2D_*\Delta^2>0`$ the last envelope $`w_s^*=\sqrt{y_s/(y_s+b)}`$ is common to all labels and obeys $`(1+b)^2(w_s^*)^2\le b y_s+1`$. Subtracting after clearing denominators gives $b(y_s-1)^2\ge0$. Average and apply Cauchy–Schwarz to obtain $`\overline{w_s^*}\le(1+b)^{-1/2}`$. For $\Delta=0$ the result is automatic.

## 4. Arithmetic and the exception at a known location

The [response table](broad.txt) gives common lower bounds $0.75,0.96,1.13$ on the three successive width-two subintervals from 6 to 12. Use $W_l\ge1-(3.142 l/1000)^2/6$. Each interval of width 0.01 contains exactly $10r$ modes when the left endpoint is included and the right excluded. For the five sites in this band the signed amplitude is nonnegative and decreases with $|u|$ up to $2\pi/5$. Round down its minimum in each bin using cosine Taylor bounds. For the wider band take the smallest certified response across labels in each interval. Use the absolute amplitude at the folded bin midpoint with an allowance for the slope at most six in the angle $u$, the uncertainty in $\pi$ and the cosine remainders. The mean frequency in $[a,b)$ is $(a+b)/2-1/(2000r)$. An upper integral sum for $\sum l^2$ bounds the isotropic cost. The [script](strain.py) checks the arithmetic with fractions.

There is a reason to distinguish a uniformly available reader from an apparatus tuned to one prescribed site. Suppose both a location and a single response direction are specified. At each frequency put $X_l=\sqrt{\mu\omega_l}R_l$ and $Y_l=P_l/\sqrt{\mu\omega_l}$. These are canonical and the energy is the sum of $\omega_l(X_l^2+Y_l^2)/2$ over real components. Choose any unit real linear combination $Z$ of all the $X,Y$, including the normalized reader part of a selected response. Complete it and its canonical orthogonal partner to an orthogonal symplectic basis. This is possible by extending the associated unit vector in the complex mode space to a unitary basis.

Starting at the acoustic ground state, reduce the variance of $Z$ by the factor $f=1/(30000r)$ and raise its partner variance by $1/f$. The change in cost is
$$
 \frac h4\bar\omega (f+f^{-1}-2),
$$
where $\bar\omega$ is the weighted mean of the frequencies $\omega_l$ in the chosen unit vector. Its partner has identical weights per oscillator. For $[6,12)$ use $\bar\omega\le 12 c_s$ to get total $t<2.67$, still inside the declared budget. Thus one selected **reader quadrature** can be squeezed by an increasing factor at bounded relative cost. This construction does not suppress all six generators simultaneously or remove the contribution of other fields. It shows why a hidden assumption of one independently bounded squeeze parameter per oscillator would be too strong.

## 5. A finite packet in the material domain

The energy estimate by itself says nothing about whether the Gaussian wavefunction fits the exact domain of a material map. At launch in a flat axial metric let $s(z)=\partial_z R(z)$ now denote strain in the material label coordinate $z$. At zero velocity the density ratio is $D=1/(1+s)$, requiring $1+s>0$. Any centered, nondegenerate Gaussian strain at one point has a positive probability of $s\le-1$. Even the expectation taken only over $s>-1$ of the static potential $`(D-3/8)_+^2`$ diverges. Its integrand is comparable to $(1+s)^{-2}$ close to the singular point and the Gaussian density there is positive. This is a failure of direct substitution into the exact static law. It does not imply that the earlier quadratic model has infinite energy.

Here is a finite-size repair. Take $r=1$, all positive modes $`0<l<500`$ on that torus, the other fields independent and the reader in the isotropic pure Gaussian. These modes are used to test launch strain only. We have no dynamical response certification out to 500. The normalized basis is $\sqrt 2$ times each real sine and cosine, and
$$
 \sigma^2=\langle s(z)^2\rangle=h\sum_{l>0}l^2,
 \qquad E_{\rm iso}=\tfrac h2\sum_{l>0}(\mu^{-1}+K l^2).
$$
The RMS strain is $0.01141087$, and the quadratic cost is about $1.83\cdot10^{-5}$ per unit volume. The acoustic minimum is about $2.00\cdot10^{-7}$. At fixed cell density neither the minimum cost nor the isotropic strain remains bounded as more and more continuum modes are added. For a cutoff $L$ the leading scalings are $c_sL^2/(2000\Omega)$ for minimum cost and $L^3/(3000\Omega)$ for isotropic strain variance. For illustration, a one-percent RMS budget on this particular launch passes $`0<l<457`$ and fails $`0<l<458`$. These are conditional cutoffs. The model does not derive a microscopic length from them.

Let $H=\sup_z |s(z)|$. Multiply the Gaussian wavefunction by a real factor $\chi(H)$ equal to one up to $0.15$, linear down to zero at $0.20$ and zero thereafter. Normalize the resulting vector. This operation preserves translation invariance and parity of the packet in displacement coordinates. It gives strictly positive local volume and finite compression energy. It is a mathematical preparation, with no physical circuit assumed for producing it.

To check its cost, use angular coordinate $\theta=z/1000$ and degree $n=499999$. For a trigonometric polynomial of degree $n$ bounded by $H$ on the real axis the bound in the complex plane is $H e^{n|\Im\theta|}$. Multiply by $e^{in\theta}$ in the upper half plane and apply the maximum modulus principle to the resulting polynomial in $e^{i\theta}$ on the unit disk. Use the opposite sign in the lower half plane. The Cauchy derivative bound at radius $1/n$ is $enH$. Therefore one of $128n$ equally spaced samples has magnitude at least $(1-\pi e/128)H$. A union bound over Gaussian tails yields
$$
 p=\Pr(H>0.15)\le 256n\exp\left[-\frac{0.15^2(1-\pi e/128)^2}{2\sigma^2}\right]<10^{-24}.
$$
The omitted norm of the original vector is at most $\sqrt p$. Orthogonal projection onto the normalized new vector is the best fit along its ray. The pure-state trace distance is therefore less than $10^{-12}$. Any fixed subsequent quantum channel common to the original and modified inputs preserves this upper bound on distinguishability. That observation alone does not compare a nonlinear evolution with a quadratic evolution.

The supremum of the linear strain functionals is Lipschitz in the displacement coordinates. Restricted to a band $J$, its gradient norm is bounded almost everywhere by $\sqrt{2\sum_{l\in J}l^2}$. The form-domain product rule for kinetic energy and the triangle inequality give

```math
 \sqrt{E_{J,{\rm new}}}\le
 \frac{\sqrt{E_{J,{\rm old}}}+
 h\sqrt{p\sum_{l\in J} l^2/(\mu\,0.05^2)}}{\sqrt{1-p}} .
```

The second term in the numerator is below $10^{-18}$ even for the whole launch. For both bands of the table and the full launch, $E_{J,{\rm old}}>10^{-12}$. The relative cost increases by less than $10^{-9}$. The modified state still satisfies the two larger budgets of section 2. Its statistics need not be Gaussian. The trace-distance bound also allows direct comparison with the isotropic packet for any fixed quadratic-channel measurement.

### Static nonlinearity check

At rest on the retained support, $5/6\le D\le5/4$. Even at $a=1/8$, the numerator $4aD(D-c)+2aD^2$ of the squared sound speed, $c=3/8$, stays below the rest mass $999/1024$. The denominator is at least this mass. Thus the slightly compressed part of this support also obeys the fixed-composition subluminal inequality.

Take $a=1/16$ for the energy comparison. Symmetrizing $a[(1+s)^{-1}-c]^2$ in $s$ and subtracting its constant and quadratic terms leaves exactly
$$
 a s^4\left[\frac{5/4}{1-s^2}+\frac{3-s^2}{(1-s^2)^2}\right].
$$
This follows by clearing denominators, as checked in [Lean](ReaderStrain.lean). On the retained support its mean is below $1.5\cdot10^{-8}$ using $\langle s^4\rangle_{\rm new}\le3\sigma^4/(1-p)$. The linear pressure perturbation $-Ks$ has original RMS $0.00321$. The exact static pressure is $2a[(1+s)^{-3}-c(1+s)^{-2}]$. Half its absolute second derivative is bounded by $a(12(5/4)^5-6c(5/4)^4)$, so the retained RMS remainder after the linear term is below $0.00045$.

These last estimates concern the compression part of the initial material law. They do not solve simultaneous quantum velocity and density ordering, the full nonlinear gravitational constraints, finite-time preservation of this support, or the microscopic origin of a common launch state. The uncertainty proof, finite placement sums and static checks identify which assumptions can already be varied without silently promising any of those stronger results.
