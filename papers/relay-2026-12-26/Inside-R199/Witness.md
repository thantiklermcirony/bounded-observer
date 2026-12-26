# Reading the right velocity can still give the wrong mass law

**Daniel John Murray · The Bounded Observer · R199 · Main physics · 26 December 2026**

[Guide](README.md) · [Soft field calculation](Recoil.md) · [Exact arithmetic](witness.py) · [Transcript](witness.txt) · [Lean](Witness.lean)

**Question.** Suppose the surrounding field records the motion of the very charge that creates it. Suppose also that the minimum energy per unit momentum approaches the radiation speed at large momentum. Do these two facts select the relativistic energy formula?

**Answer.** No. In a spinless charge and photon model, three pairs of opposite momenta suffice to exclude every member of the proposed massive square-root family. We allow an arbitrary rest parameter, a drift and a full positive spatial matrix. We need bounds on the quantum energies, without computing the states exactly. These are examples with deliberately chosen coupling and cutoff in model units. They are not predictions for a real electron or evidence against relativity.

[The soft field argument](Recoil.md) applies at almost every momentum inside the unit ball in the same model. The exclusion tests the energy law over a larger range. We make no claim about a ground vector or an angular readout at the high test momenta.

## 1 · One Hamiltonian

Use the massless spinless translation invariant Pauli–Fierz Hamiltonian. In radiation-calibrated units its energy at total momentum $P$ is the infimum of

```math
 H(P)=\frac{|P-P_f+G|^2}{2M}+H_f,\quad H_f=d\Gamma(r),\quad P_f=d\Gamma(k),\quad
 G=\sum_\epsilon\int \frac{g(r)}{\sqrt r}\epsilon\,(a_\epsilon(k)+a_\epsilon^\dagger(k))\,d^3k.
```

Here $r=|k|$, $u=k/r$, $\epsilon$ runs over two real orthonormal transverse polarizations, and $M>0$. The field operators $d\Gamma$ sum the indicated values over photons. Retain the full kinetic square with no normal-order subtraction. Use a bounded real radial form factor of compact support, for instance a constant below a cutoff as in [Hasler and Siebert](https://arxiv.org/pdf/2207.09559#page=5). The mass regulator in [Recoil](Recoil.md) is zero here. Denote the spectral infimum by $E(P)$ and the excitation by $X(P)=E(P)-E(0)$. Define

```math
 K=8\pi\int_0^\infty g(r)^2\,dr,\qquad J=8\pi\int_0^\infty r g(r)^2\,dr,\qquad d_0=\frac J{2M}.
```

The vacuum at zero momentum gives $0\le E(0)\le d_0$ since the two polarizations give $\langle |G|^2\rangle=J$. For the explicit cases choose $M=K=1$, $g(r)^2=1/(8\pi\Lambda)$ for $`0<r<\Lambda`$ and zero above. Then $J=\Lambda/2$. The coupling is large for a small cutoff. No expansion in the coupling is made.

## 2 · A bound without a one-photon truncation

Write $P=pn$ for $p\ge0$ and unit $n$. Choose a comparison velocity $v=bn$ with $`0<b<1`$. This is a free parameter in the estimate. It need not equal the actual group velocity. Put

```math
 H_b=\frac{\mathrm{atanh}\, b}{b},\quad C(b)=H_b-1,\quad
 s(b)=\frac{1-(1-b^2)H_b}{2},\quad
 s'(b)=\frac{(1+b^2)H_b-1}{2b}.
```

Define $D(p,b)=pb-Mb^2/2-Ks(b)$ and $p_b=Mb+Ks'(b)$. Then

$$
 D(p,b)-d_0\ \le X(pn)\ \le
 D(p,b)+\frac{(p-p_b)^2}{2M}+d_0 H_b . \tag{1}
$$

**Lower bound.** Write $V=P-P_f+G$. Splitting off $v\cdot V-Mb^2/2$ leaves the positive kinetic square $|V-Mv|^2/(2M)$. The remaining field form is $H_f-v\cdot P_f+v\cdot G$. Complete the square at each mode with frequency $r(1-u\cdot v)$. Its negative constant has magnitude

```math
 \int_0^\infty g(r)^2 dr\int_{S^2}\frac{|\Pi_u v|^2}{1-u\cdot v}\,d\Omega=Ks(b),\qquad \Pi_u=I-uu^T.
```

This lower estimate is a quadratic form inequality. The constant is finite even if the minimizing displacement has infinite photon number. The result follows first on a form core by the integrated square and then by closure. Subtract the upper bound on $E(0)$.

**Upper bound.** Take a normalized coherent state with amplitude

```math
 f_\epsilon(k)=-\frac{g(r)}{r^{3/2}}\frac{\epsilon\cdot v}{1-u\cdot v}\,\mathbf 1_{r>\delta}.
```

Send $\delta\downarrow0$ only after evaluating energies. The field part just completed tends to its lower bound. The mean of $P_f-G$ tends to $K s'(b)n$, either by insertion or differentiation of the angular integral. The variance here is the sum of the three component variances. Displacing a vacuum leaves only the one-photon part of the centered operator on that vacuum. Thus the variance of $P_f-G$ tends to

```math
 \sum_\epsilon\int\left|k f_\epsilon(k)-g(r)\epsilon/\sqrt r\right|^2d^3k
 =J\,[1+C(b)]=J H_b.
```

The cross term vanishes by transversality. The two contributions are the vector potential vacuum variance and the photon momentum variance. For the latter use

$$
 \int_{S^2}\frac{|\Pi_u v|^2}{(1-u\cdot v)^2}d\Omega=8\pi C(b).
$$

This proves (1) since $E(0)\ge0$. All integrals entering the energy, mean and variance converge at the lower end. The argument uses a sequence of trial vectors and allows arbitrarily many photons. It never identifies the trial vector with the true ground state.

**Large momentum.** Taking $b\uparrow1$ only in the lower bound gives $X(pn)\ge p-(M+K)/2-d_0$. A single normalized photon packet concentrated near $pn$ outside the support of $g$ has energy tending to $p+d_0$ in this fiber. The particle momentum fluctuation tends to zero and the coupled modes are in vacuum. Consequently $X(pn)/p\to1$. This is a property of the spectral infimum. It can involve momentum mainly in the radiation. It says nothing by itself about a stable charged particle at high momentum.

## 3 · A finite obstruction to the square-root law

Test $X_{\rm fit}(P)=d\cdot P+\sqrt{m^2+P^T A P}-m$ with $m\ge0$ and positive $A$. For each radius use both signs of $n$. Averaging cancels $d$. A uniform error at the individual momenta is also an upper bound on the error of the mean. The proposed mean $x_p$ therefore obeys

$$
 q p^2=x_p^2+2m x_p,\qquad q=n^TA n,\qquad x_p\ge0.
$$

Any upper or nonnegative lower bound on $x_p$ gives a linear inequality in the two unknowns $q,m$. Consider three radii $p_1,p_2,p_3$, with upper bounds $a,c$ at the ends and a lower bound $l>0$ in the middle after allowing for the proposed fit error. A necessary condition is

$$
 \frac{l^2+2ml}{p_2^2}\le
 \min\left(\frac{a^2+2ma}{p_1^2},\frac{c^2+2mc}{p_3^2}\right).
$$

### Test A · Moderate momenta

Take $J=0.0001$. These one-sided bounds from (1) apply in either direction.

| Momentum magnitude | Comparison speed | Bound on the true excitation |
|---:|---:|---:|
| 0.510 | 0.3 | at most 0.07750 |
| 1.075 | 0.6 | at least 0.33462 |
| 1.580 | 0.8 | at most 0.69127 |

Allow an absolute error **0.0002** in each excitation. Thus $a=0.07770$, $l=0.33442$, $c=0.69147$. The first comparison forces $m>3.935$ and the second forces $m<3.822$. There is no fit.

[The arithmetic](witness.py) uses 40 positive terms of $H_b=\sum_{j\ge0} b^{2j}/(2j+1)$ and bounds the omitted tail by $b^{80}/[81(1-b^2)]$. All interval endpoints here are rational. [Witness.test](Witness.lean) takes the certified scalar moment intervals and the variational inequalities with error as inputs, and checks the contradiction. The operator inequalities and series bound are paper arguments.

### Test B · Larger tolerance

Take $J=0.01$. At $p=1$ use an even simpler trial displacement $-z g(r)\epsilon\cdot n/r^{3/2}$ above a vanishing infrared cutoff, with $z=3/5$. By parity its mean field momentum is zero and its mean $-G$ is $2Kzn/3$. Its field energy is $Kz^2/3$ and the variance of $P_f-G$ is $J(1+z^2/3)$. Hence

$$
 X(n)\le (1-2z/3)^2/2+z^2/3+0.005(1+z^2/3)=0.3056.
$$

The large-momentum lower and packet upper estimates give $X(4n)\ge2.995$ and $X(24n)\le24.005$. With uniform excitation error **0.02**, these require both $m>1.600$ and $m<1.557$. [Witness.wide](Witness.lean) checks the elimination. The same bounds hold if $J$ is smaller and the cutoff remains below 24. If absolute energies rather than excitations have independent bounded errors, allow for the rest measurement as well. Two absolute errors of size $\epsilon/2$ give an excitation error at most $\epsilon$.

These are exclusions of a parametric family in a specified Hamiltonian. They do not place experimental lower bounds on deviations in nature. The Hamiltonian has nonrelativistic bare matter, a fixed radiation geometry, a cutoff and no pair creation. Its failure as a candidate universal law gives a specific test for the next proposed dynamics.

## 4 · Working backward to the missing input

In the **classical field version** replace the oscillators by complex amplitudes. The same square completion has zero variance cost. For every $p$ the maximizing speed is determined by $p=Mb+Ks'(b)$. This is strictly increasing from zero to infinity for $K>0$. At this momentum the displaced field with the infrared limit attains the infimum in the energy sense. Equivalently one can approach it by the cut off fields above. Its energy and the charge velocity satisfy

$$
 E_{\rm cl}=D(p,b)=Mb^2/2+K C(b),\qquad \frac{d E_{\rm cl}}{dp}=b,\qquad b s'(b)-s(b)=C(b).
$$

For a flat cutoff the angular exponent measured in the soft cloud is $B=8\pi g(0)^2 C(b)$. Then the field energy is exactly $\Lambda B$. A nonflat radial profile needs a separate calibration through $K$. This gives a link between motion, the recorded angular distribution and field energy, within this field model. The minimum-energy calculation and its velocity dependence have precedents in [Spohn's Abraham model, equations 3.10–3.17](https://www.maphysto.dk/oldpages/events/SummerMP2000/notes/Spohn.pdf#page=40), which includes a different bare kinetic term and a rest field energy. The quantum bounds above retain the variance a classical calculation omits.

At low speed the fitted rest inertia would be $m=M+2K/3$. With this inertia the relativistic kinetic energy as a function of speed would have fourth-order coefficient $3m/8$, strictly larger than the actual $K/5$. Their difference is $3M/8+K/20$. The angular response and limiting speed do not fix the full velocity dependence.

**What would repair it?** Allow a general closed convex radial bare kinetic energy $T$, with $T(0)=0$, and write $`T^*(v)=\sup_P(v\cdot P-T(P))`$. Maximizing first over mechanical momentum, then over field amplitudes, gives the exact classical dual energy $`E_{\rm cl}^*(v)=T^*(v)+Ks(|v|)`$ inside the velocity ball. The desired massive excitation has dual $m(1-\sqrt{1-b^2})$. Hence the only possible bare dual on this ball is

```math
 T^*(v)=m(1-\sqrt{1-b^2})-Ks(b). \tag{2}
```

A convex choice exists **if and only if $m\ge2K/3$**. Necessity follows from the second derivative at zero. For sufficiency the radial second derivative of $s$ is

$$
 s''(b)=C'(b)/b=\sum_{j\ge0}\frac{2(j+1)}{2j+3} b^{2j}.
$$

The radial second derivative of $1-\sqrt{1-b^2}$ is $(1-b^2)^{-3/2}$. Its constant coefficient is one and every later coefficient is at least $3/2$ by the binomial recurrence. Thus the second derivative of (2) is nonnegative term by term. The first derivative starts at zero, giving tangential convexity too. Extend continuously to the boundary and by infinity outside. For $m>0$ the gradient diverges at the boundary. Take the conjugate as $T$. At each target momentum choose the maximizing velocity and the corresponding bare momentum $`\nabla T^*(v)`$ and field momentum contribution $\nabla_v(Ks)$. They add to the target momentum, and both square completion and convex duality are saturated in the energy limit. This verifies sufficiency for the actual infimum, beyond a formal equality of convex envelopes.

Equation (2) is a reverse design, with the desired final law supplied. It determines the compensation on the accessible ball and leaves the physical reason for that compensation open. Deriving it from one dynamics, with quantum fluctuations and pair creation included, would be a different result.
