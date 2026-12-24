[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R104/Marker/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two clocks can hide different densities. A third reading can expose them.

[R104](../README.md) · [Expansion law in R101](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Port/README.md) · [Reproduction](../../../../papers/observation-2026-12-24/Inside-R104/Marker/check.py) · [Numerical record](../../../../papers/observation-2026-12-24/Inside-R104/Marker/results.txt)

R103 Window asked how an observer inside an expanding system could know which density it had reached. Imagine two hands on a dial. Their relative speed tells you how much the cell has expanded. The material driving both hands also gravitates. Changing its energy together with the expansion law can leave **the entire drawing traced by the hands unchanged** while moving the actual density by more than half the peak density in our example.

There is a way to tell. If the common change of speed depends on the volume per unit of some substance, vary the amount of that substance in the Hamiltonian. The conjugate phase already measures this derivative in a single history. Its relative speed gives the missing pressure response. This works only when the material has that readable degree of freedom and the specified coupling.

## One expanding cell, three readings

Keep the spatially flat isotropic effective law from R101 before any extra ordering restriction. In a proper time chart,

```math
(\dot V/V)^2=24\pi G_{\rm N}\rho_c\,y(1-y)(1-cy)^2,\qquad
y=\rho/\rho_c,\qquad c=4q/(1+q)^2<1,\quad |q|<1.
```

Use a **different matter model** from the stiff packet in R103. In the same classical constraint $C=E-V\rho_c y_{\rm grav}(\theta)$ let

$$
E=F(v)E_0,\qquad E_0=P^2/(2V)+Q+\mu N,\qquad v=V/N,\qquad \rho=E/V.
$$

Here $F>0$ is an unknown smooth dimensionless material factor. It multiplies only the matter term. $P,Q,N>0$ are conserved momenta conjugate to the readings $\sigma,\tau,\chi$ respectively. The conversion $\mu>0$ and relative charge calibrations are specified. All three terms contribute to the constraint. Scaling $V,P,Q,N$ together scales $E$ with the cell and preserves $\rho$.

This model assumes a classical chart with readable displacements, including a phase conjugate to the material amount $N$. It does not supply a phase reference for a superselected number, a positive quantum clock, or a local field realization. Assume a marked start at the maximum density $y_b=1$ and a subsequent strictly expanding branch with decreasing density. A regular simple bounce permits the start to be recognized as a maximum of the speed ratio below in records spanning the turn. Identifying that turn with $y=1$ uses the law above.

Hamilton's equations give $\dot\tau=F$ and

$$
b=\frac{d\sigma}{d\tau}=\frac{P}{V},\qquad
a=\frac{d\chi}{d\tau}=\mu-\frac{E_0}{N}\frac{d\log F}{d\log v}.
$$

These are ratios of recorded increments. Multiplying the entire constraint by a positive lapse changes neither, since the extra term in the Hamiltonian vector field vanishes on $C=0$. Changing $F$ changes the material energy itself.

## What the first two hands cannot see

Let $\ell=\log(b_b/b)=\log(V/V_b)$ and $u=E_0/(V\rho_c)$. Thus $y=Fu$. With $\tau$ as the independent hand,

```math
\left(\frac{d\ell}{d\tau}\right)^2
=24\pi G_{\rm N}\rho_c\,u^2 B_c(y),\qquad
B_c(y)=\frac{1-y}{y}(1-cy)^2 .
```

**Exact ambiguity for one preparation.** Take two distinct values $c,\tilde c$ in $(-8,1)$. The function $B_c$ decreases from infinity to zero on $(0,1]$. Its derivative is $`-(1-cy)[1+c\,y(1-2y)]/y^2`$, strictly negative because $-1\le y(1-2y)\le1/8$. Define a rival material function along this branch by

$$
\tilde y=B_{\tilde c}^{-1}(B_c(y)),\qquad \tilde F(v)=\tilde y/u.
$$

With the same charges, peak density and low density normalization, the expansion per $\tau$ tick agrees everywhere. Hence $b(\tau)$ and the entire $\sigma(\tau)$ agree for matched origins, including the regular departing branch at the bounce. The gravitational momentum follows the corresponding branch of the constraint. Where $\dot V\ne0$, differentiating the constraint gives its remaining Hamilton equation. The two laws agree on $F$ at the turn and $\tilde F/F\to1$ if $y\to0$. The construction uses fixed charge ratios, so a second preparation need not share this ambiguity. No claim is made about invertibility for every negative $q$.

**The cost appears in pressure.** At fixed charges $p=-\partial E/\partial V$, hence $1+w=-d\log y/d\ell$ for $w=p/\rho$. Differentiation at the bounce gives

$$
1+\tilde w_b=(1+w_b)\frac{(1-c)^2}{(1-\tilde c)^2}.
$$

For $c=0$ and $w_b=0$, the indistinguishable two-hand rivals at $\tilde c=-3$ and $3/4$ require $\tilde w_b=-15/16$ and $15$ respectively. An independently justified pressure bound could exclude the second. Neither a bound nor stability of these fluids has been assumed.

## Recovering the density from inside

Write $r=b/b_b$, $A=a/\mu$, $\alpha=P b_b/(2\mu N)$, $\beta=Q/(\mu N)$ and $e=E_0/(\mu N)=\alpha r+\beta+1$. These are dimensionless. The known preparation ratios $\alpha,\beta$ and relative hand calibration are essential. Then

```math
1+w=\frac{2\alpha r+\beta+A}{e},\qquad
D(\ell)=\frac{F(v)}{F(v_b)}
=\exp\!\left(\int_0^\ell \frac{1-A}{e}\,d\ell'\right),\qquad
\boxed{y=D\,r\,\frac{e}{e_b}}.
```

The first identity is also Euler's relation for extensive energy, $E+pV=P\dot\sigma+Q\dot\tau+N\dot\chi$. The second integrates the measured material response. The last follows by dividing $\rho$ by its value at the turn. No value of $c$, gravity scale, absolute volume, or external timestamp enters the reconstruction. If $F$ is independently known to be constant then $A=1$, $D=1$ and the first two hands suffice.

## A test that avoids taking two derivatives

For each interval $I$ strictly after the turn form

```math
h=\frac{\sqrt{y(1-y)}}{D},\qquad
m_I=\frac{\int_I yh\,d\tau}{\int_I h\,d\tau},\qquad
s_I=\frac{\Delta_I\ell}{\int_I h\,d\tau}.
```

The expanding branch gives $s_I=K(1-cm_I)$ with $K=\sqrt{24\pi G_{\rm N}\rho_c}/F(v_b)$. Two ordered nonoverlapping intervals have $m_1>m_2$. Therefore

$$
\boxed{c=\frac{s_2-s_1}{s_2m_1-s_1m_2}},\qquad
s_2m_1-s_1m_2=K(m_1-m_2)>0.
$$

The solution is unique for all $`-1<q<1`$ since $q=(1-\sqrt{1-c})/(1+\sqrt{1-c})$. A third interval tests the same line. A common change of tick units scales the two $s$ values together and drops out. Small separation of the two means makes the estimate sensitive to error.

A direct finite tolerance test follows from $s_2-s_1=Kc(m_1-m_2)$. If the order is known, and each inferred $s_i$ has absolute error bounded by $\epsilon_i$, an observed difference larger in magnitude than $\epsilon_1+\epsilon_2$ determines the sign of $c$ and rules out zero within the model. Those tolerances need an independent bound on sampling, disturbance and calibration errors. The numerical residual below cannot supply one.

An extra arbitrary time-varying gain applied to all displayed increments **after** the Hamiltonian evolution would still evade the test. It leaves $b,a$ unchanged and alters the integration weights. This construction deliberately ties the registered increments to canonical motion.

## If the third phase is unavailable

There is a second test for a repeatable implementation. Prepare **two** histories with the same $N,V_b,E_{0,b}$ and common $\tau$ calibration, changing $P,Q$ so the known fractions $f_i=P_i^2/(2V_b E_{0,b})$ differ. Assume one material law $F(V/N)$ and common gravity across runs. Match the histories by the observed relative speed $r$ and set $h=1-r$ in this section. The matching needs no shared time origin.

$$
x_i=(1-h)(1-f_i h),\qquad y_i=D x_i,\qquad
M_i=\frac{(d\ell_i/d\tau_i)^2}{x_i},\qquad W=\frac{M_1-M_2}{x_2-x_1}.
$$

The unknown $D$ is the same at matched $h$. Set $n_i=1-y_i$. Subtract the two cubic polynomials $M_i=(K^2/D)n_i(1-c+c n_i)^2$. Since $n_1-n_2=D(x_2-x_1)$,

```math
W=K^2\!\left[(1-c)^2+2c(1-c)(n_1+n_2)+c^2(n_1^2+n_1n_2+n_2^2)\right].
```

**A finite falsifier for $q=0$** is a change in $W$ between any two matched expansion ratios beyond measurement error. Zero tail requires constant $W$ for every allowed material law. Equality at two points alone does not establish zero tail. More strongly, writing $W_0=\lim_{h\downarrow0}W(h)$,

$$
\lim_{h\downarrow0}\frac{W(h)-W_0}{2(M_1+M_2)}=\frac{c}{1-c}.
$$

Indeed $D\to1$ and both $n_i$ tend to zero from above, making the quadratic terms negligible against $n_1+n_2$. The common absolute calibration cancels. This identifies $c$ from two ideal histories without reading $\chi$. Near the turn the subtraction is ill conditioned. The [calculation](../../../../papers/observation-2026-12-24/Inside-R104/Marker/results.txt) uses exact model speeds in floating point and extrapolates $W_0$ by $2W(h/2)-W(h)$ for smooth simple turns. It uses $f_1=5/8$, $f_2=1/4$. Preparing two homogeneous universes with matched initial data is not an observational proposal for our universe.

**Four matched preparations avoid the limit.** At one common $`0<r<1`$ with four distinct $f_i$, interpolate the four measured pairs $(x_i,M_i)$ with a cubic or lower degree polynomial

$$
\sum_{j=0}^3 a_j x^j=(K^2/D)(1-Dx)(1-cDx)^2.
$$

Put $L=-a_1/a_0=D(1+2c)$ and $T=a_2/a_0=D^2(2c+c^2)$. Then

$$
J=\sqrt{L^2-3T}=D(1-c),\qquad D=\frac{L+2J}{3},\qquad c=\frac{L-J}{L+2J}.
$$

The sign follows from $c<1$. The unused coefficient must obey $a_3=-a_0 D^3 c^2$. A fifth preparation supplies a further check. This uses finitely many ideal instantaneous speeds. Estimating them from finite records still needs derivative control. The separate [exact rational example](../../../../papers/observation-2026-12-24/Inside-R104/Marker/check.py) uses $D=1+r(1-r)/2$ and chooses $r=1/2$, $D=9/8$, $K^2=2$ and $f_i=i/8$ for $i=1,\ldots,5$. It recovers all three example parameters and predicts the fifth value exactly. The four observations may be poorly conditioned if the $x_i$ cluster.

## How could the readings persist?

An ideal classical recorder for a finite set of internal times can be included in $E_0$. Give each pointer $R_j$ a conjugate $J_j$ and add $\sum_j J_j k_j(\tau)\Phi_j$ there, for $\Phi_j=\sigma$ or $\chi$. Each smooth nonnegative gate $k_j$ has unit area and finite support in the reference hand. The coupling is autonomous. With $R_j=J_j=0$ before its gate, $J_j$ stays zero, the original motion is unchanged and $dR_j/d\tau=k_j\Phi_j$. Its final reading is the gate average and remains fixed. For a half-width $\epsilon$ the deviation from a point reading is at most $\epsilon\sup|d\Phi_j/d\tau|$ over that gate.

This zero momentum preparation is an idealization. A nonzero $J_j$ shifts $P$ or $N$ by $-J_j$ across a unit gate and also acts on $Q$ via $`-J_j k'_j\Phi_j`$ per $\tau$ tick. Narrow gates can produce large transient forces. The coupling is a classical local chart construction without a global energy bound. A finite precision quantum memory, the reference for $\chi$ and its energy cost remain open. This calculation does not put the R103 packet into the new matter law.

## Reproduce the check

Run **python check.py** with Python 3.10 or later and no additional packages. These are synthetic histories. For the continuous single preparation checks set $P=N=V_b=\rho_c=24\pi G_{\rm N}=1$, $Q=0.3$, $\mu=0.2$ and $F=\exp[r(1-r)/2]$ with $r=V_b/V$. The material satisfies $1+w_b=1$. The code first inverts the two rival curves on 4,096 volumes, recomputing their expansion from the changed densities. After the paired preparation test it simulates the three phases using $s=\sqrt{\ell}$ to remove the integrable endpoint singularity. The decoder receives only equally spaced $\tau$ labels, two rounded phase readings per label and the preparation calibrations. It uses point samples, finite differences and trapezoid sums. The first and last windows fit the parameter. The middle window checks the predicted integrated expansion, sharing the same history and density reconstruction.

| Input $c$ | Estimate from 2,048 intervals | Relative error on middle window |
|---:|---:|---:|
| $-3$ | $-3.0000055$ | $2.23\times10^{-7}$ |
| $0$ | $0.0000044$ | $2.79\times10^{-7}$ |
| $0.75$ | $0.7500023$ | $1.44\times10^{-6}$ |

The [output](../../../../papers/observation-2026-12-24/Inside-R104/Marker/results.txt) includes coarser grids. The phase readout resolution is $10^{-10}$ in these units. These errors describe this simulation, excluding pointer disturbance, finite gate widths and physical noise. The exact claims above are analytic arguments within the stated model. No measurement of cosmic expansion or independent derivation of the material law is claimed.
