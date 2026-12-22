[All studies](../../ORDER.md) · [Original source](../../collection/Scattering/Equilibrium.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can equilibrium select the missing phase?

**A finite-ring selection theorem for a specified spectrum**

[Guide](README.md) · [Inverse problem and assumptions](Inverse.md) · [Numerical check](../../collection/Scattering/count.py) · [Results](../../collection/Scattering/count.txt)

## The question

The [clock comparison](Inverse.md) uses two interactions that agree in every fixed-momentum internal experiment. Both pass the same two-particle consistency tests. Is there a global requirement that eliminates the difference?

**Yes, for a precise counting rule.** In the polarized elastic spectrum below, require a finite thermal sum for every positive inverse temperature, allowing all particle numbers. Exactly the reference phase survives among the analytic modifications considered. The result uses the full family of possible states. No precision measurement of a zero is needed.

This is conditional. A finite observer need not live in a world with equilibrium at arbitrarily high temperature. Particle number, additional species, new high-energy physics and the regime of validity of state counting matter. The theorem does not assume that a Bethe–Yang approximation for two particles is exact at arbitrarily high density in a quantum field theory.

## 1. Specify the entire model being tested

Take a circle of fixed circumference $L>0$ and mass $m>0$. Put every particle in the same highest-weight internal state, so every pair is in channel 0 of the [two-body calculation](Inverse.md). Work in units $\hbar=c=k_B=1$. Let the two-body amplitude on this state be $-e^{i\Phi(x)}$, where $x$ is the physical rapidity difference. Use the continuous odd phase with $\Phi(0)=0$. Equivalently the minus sign at zero is fixed, which fixes the counting convention.

For $N$ particles count exactly one state for each strictly increasing tuple $I_i\in\mathbb Z+(N-1)/2$. Take their rapidities and energies to satisfy

$$
 Lm\sinh t_i+\sum_{j=1}^N\Phi(t_i-t_j)=2\pi I_i,\qquad
 E=\sum_i m\cosh t_i .
$$

The offset in the integers absorbs the $N-1$ minus signs in the periodicity equation. Define $Z_L(\beta)=1+\sum_{N\ge1}\sum_I e^{-\beta E(I)}$. These equations **define the spectrum for this theorem**. For their standard use at large volume see [Gromov, Kazakov and Vieira, Eqs. 5–7](https://arxiv.org/pdf/0812.5091#page=8). Related work on [CDD factors and a limiting temperature](https://arxiv.org/abs/2106.11999) discusses kernels, thermodynamic equations and singularities. The argument below is a direct count in the specified polarized sector. We make no priority claim.

The reference from [Source.md](Source.md) is

```math
 \Phi_0(x)=4\int_0^\infty \frac{\sin(xq)}{q(e^{\pi q}+1)}\,dq .
```

It increases from $-\pi$ to $\pi$. To check, write $g(q)=1/(e^{\pi q}+1)$. For $x\ne0$, integration twice gives $`\Phi'_0(x)=4\int_0^\infty g''(q)(1-\cos(xq))\,dq/x^2>0`$ since $g''(q)>0$ for $q>0$. The limit at positive infinity follows by subtracting $g(0)e^{-q}$ inside the integral. The remainder divided by $q$ is integrable and its sine transform tends to zero, while the first term gives $4g(0)\arctan x\to\pi$.

Allow multipliers $F(x)$ obeying the [analytic ratio assumptions and sum rule](Inverse.md) with $F(0)=1$ and $F(-x)=1/F(x)$. A continuous real-axis argument $\psi$ with $\psi(0)=0$ is odd. Every nonconstant allowed multiplier has **strictly positive** $\psi'$ at every real point by the positive integral. Therefore $\Phi=\Phi_0+\psi$ is increasing, and for a nonconstant multiplier it eventually exceeds $\pi$ by a fixed amount. No integrability of $\psi'$ at infinity is needed.

## 2. The threshold

**Theorem.** For a smooth odd nondecreasing phase in the stated model, the following conditions are equivalent.

1. $Z_L(\beta)$ is finite for every $\beta>0$.
2. $\sup_{x>0}\Phi(x)\le\pi$.

To see that every tuple is legitimate within the model, minimize the function

```math
 Lm\sum_i\cosh t_i+\sum_{i<j}\int_0^{t_i-t_j}\Phi(s)\,ds
 -2\pi\sum_i I_i t_i .
```

The pair terms are nonnegative and convex. The mass term ensures coercivity and strict convexity. The unique minimizer solves the equations. Subtracting two equations orders the rapidities strictly as the integers. For reflection-symmetric integers uniqueness also gives $t_i=-t_{N+1-i}$.

### Below or at the threshold

Write $J_i=i-(N+1)/2$ and $q_i=I_i-J_i$. The $q_i$ are nondecreasing integers. For the last $k$ entries, internal phase terms cancel in pairs, and each of the $k(N-k)$ remaining terms is at most $\pi$. This equals the total budget $2\pi\sum_{\rm last\ k} J_i=\pi k(N-k)$. Hence

$$
 2\pi\sum_{\rm last\ k} q_i\le Lm\sum_{\rm last\ k}\sinh t_i .
$$

Use this on the positive $q_i$ tail, and the reflected inequality on the negative head. The two sets do not overlap. Thus $2\pi\sum_i |q_i|\le LE$. Also $E\ge m N$. Average the two energy bounds. For fixed $N$, the positive and negative entries specify two ordinary integer partitions, with zeros filling any unused places. Allowing **all** pairs of partitions is an upper bound. Consequently

$$
 Z_L(\beta)\le
 \frac{1}{1-e^{-\beta m/2}}\prod_{k=1}^\infty(1-e^{-\pi\beta k/L})^{-2}<\infty .
$$

Even the logarithm of this bound grows at most linearly in $L$ at fixed $\beta$. Expand the log product and use $1/(e^x-1)\le1/x$ to bound its logarithm by $\pi L/(3\beta)$.

### Above the threshold

Choose $a>1$ and $R_0>0$ such that $\Phi(t)\ge a\pi$ for $t\ge R_0$. Choose an integer $J$ with $`c=1+2/J<a`$. For even $N$, on the positive half label the entries by $l=1,\ldots,N/2$. Take independent bits $`\epsilon_b\in\{0,1\}`$ and set

$$
 I_l^+=l-\tfrac12+\sum_{b=1}^{\lfloor l/J\rfloor}\epsilon_b .
$$

Reflect the integers to make the full tuple. This supplies $2^{\lfloor N/(2J)\rfloor}$ different states. On the positive half $I_l^+\le c(l-1/2)$. We now bound their largest rapidity $M$ independently of $N$.

Multiply the quantization equations by $t_i$ and sum. The right side is at most $`2\pi c\sum_i J_i t_i=\pi c\sum_{i<j}(t_j-t_i)`$. The mass term is nonnegative. On the left, for $s\ge0$ use $s\Phi(s)\ge a\pi(s-R_0)$. This gives

```math
 \sum_{i<j}(t_j-t_i)\le\frac{aR_0}{2(a-c)}N(N-1).
```

In the equation for $M$, at most $c(N-1)/a$ entries can be at distance at least $R_0$ from $M$. Thus at least $fN$ entries lie within $R_0$ of each extreme, with $f=1-c/a>0$. For $M>R_0$, symmetry and the triangle inequality give

```math
 \sum_{i<j}|t_i-t_j|\ge\frac N2\sum_i|t_i|\ge fN^2(M-R_0).
```

The first inequality follows by averaging $t_i-t_j$ over $j$ at fixed $i$, using $\sum_j t_j=0$. Hence $`M\le M_* =R_0+aR_0/[2f(a-c)]`$. Every selected state costs at most $`Nm\cosh M_*`$. For any $`0<\beta<\log 2/(2Jm\cosh M_*)`$, the selected terms alone make $Z_L(\beta)$ diverge. This proves the theorem.

## 3. Consequence and concrete test

The reference saturates the threshold. **Any nonconstant multiplier in the stipulated analytic class crosses it.** Thus the requirement singles out the reference with the chosen zero-gap sign. The same excess that the [single-momentum integral](Inverse.md) detects forces additional states in the counting model. This combines a local inverse result and a global selection condition.

For the illustrative multiplier from the clock calculation, $b=\sinh\pi$ and $\psi(x)=8\arctan(\sinh x/b)$. Choose $J=2$. Already $M<\mathrm{arsinh}(3b)$, because otherwise each of the $N/2$ negative entries contributes more than $3\pi$ to the top equation, while $2\pi I_{\max}<3\pi N/2$. This proves divergence for $T/m>4\sqrt{1+9b^2}/\log 2\approx200.019$. This loose sufficient bound is **not** a prediction of a transition temperature. The [numerical check](../../collection/Scattering/count.txt) solves all 510 selected tuples at $N=4,8,\ldots,32$ for each phase, plus 100 additional reference tuples. The proof covers arbitrarily large $N$.

## 4. How much transfers to a physical theory?

* A failure in a true subset of the states would suffice to rule out a finite total sum. Passing in one sector cannot prove stability of all the others.
* Fixed-$`L`$ Bethe–Yang levels are an approximation in the field theory. The lower bound still gives a thermodynamic obstruction if, **at every fixed density** $\nu=N/L$, the selected tuples survive with log count reduced by $o(N)$ and energy increased by at most $o(N)$ uniformly on this subset as $L\to\infty$. The limiting log partition function per length would be bounded below by $`\nu[\log 2/(2J)-\beta m\cosh M_*]`$ for every $\nu$. Taking $\nu$ large then excludes a finite thermal pressure at sufficiently small $\beta$. This transfer premise needs independent control. [Thermodynamic counting conventions](https://arxiv.org/abs/1606.02951)
* An actual maximum particle number, changes of degrees of freedom, a limiting temperature, inelastic scattering or different admissible states can change the conclusion. For example, cap $N$ at any finite value in the explicit modified example. Since $|\Phi|\le5\pi$, the quantization equations imply $2\pi\sum_i |I_i|\le LE+5\pi N(N-1)$. At each allowed $N$ the thermal sum is bounded by a constant times a product of $N$ convergent geometric sums. **Both** phases then pass for every positive temperature. A finite laboratory does not mandate access to arbitrarily large densities. No all-temperature condition has been derived from bounded observation.
* The selected scalar is that of a known integrable field theory with the other physical inputs already specified. Selecting it within this class does not select that class as nature's law.
