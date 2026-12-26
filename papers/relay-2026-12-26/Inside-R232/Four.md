# Four readings of a gravitating clock

**Daniel John Murray · The Bounded Observer · R232 · Mathematical research draft**

[Overview](README.md) · [Quantum readout](Readout.md) · [Exact counterexample and stronger test](Limits.md) · [Interactive calculation](index.html) · [Formal checks](Checks.md)

## 1 · The question

An observer can count events while a material sample thins out. Could another gravitational law give that sample the same four counts, if we let it choose the curvature of space, the initial expansion, every unobserved derivative and a supply of extra matter?

Here is a case in which it cannot. The reference is a flat expanding Einstein solution. Each alternative uses a quadratic scalar-curvature correction. We bound its coefficient away from zero in units of the experiment. A single set of four timing windows separates the two signs of the correction. We then replace ideal times by a finite register.

**Theorem.** Within the homogeneous model in §2, take a full expanding crossing of $I=[31/32,4125/2]$. Write $Y=x+x^2/576$ and $`y=(H/H_*)^2`$. On each of the four closed windows $[31j/32,33j/32]$ with $j=1,10,100,2000$, take any continuous nonnegative weight $w_j$ of integral one. Define

```math
 M_j=\int w_j(x)\sqrt{Y(x)/y(x)}\,dx .
```

The reference has all $M_j=1$. For **every** trial history satisfying

```math
 1/40\le|\beta|\le1,\qquad |K|\le1/256,\qquad
 \kappa\rho_{\rm trial}/(3H_*^2)\ge 9Y/10-1/12,
```

at least one $|M_j-1|>1/32$. The trial source includes the recorder. The lower bound is the only restriction imposed on its total energy in this necessary-condition test. It allows arbitrary nonnegative extra energy on top of the same recorder, with room for some negative offset or calibration change. Clocks use the same response function and material calibration in both descriptions.

The proof does not assume any common derivative bound or any agreement between trial and reference before a window. The [finite readout theorem](Readout.md) adds a particular weight, ideal coherent quantum tags and a measurement rule. Its probability bounds are conditional on those extra assumptions.

## 2 · What is held fixed

Use $c=\hbar=1$, signature $+---$, an FLRW geometry with scale factor $a$ and a homogeneous comoving material current. Normalize $a=1$ at number density $`n_*`$. Proper time is $\tau$, $H=\dot a/a>0$, $`x=n/n_*=a^{-3}`$ and $\dot x=-3Hx$. The variable $x$ decreases during the experiment. Windows are quoted in increasing order of density. No external time series or observation of an edge of the universe enters the gate definition.

Choose mass unit $m$ and $`H_*^2=\kappa m n_*/3`$. This is a fixed rate scale, generally different from the actual Hubble rate at $x=1$. Set the mean proper energy per carrier to $m(1+x/576)$. Then

```math
 \rho_r=m n_* Y,\qquad p_r=n\partial_n\rho_r-\rho_r=m n_*x^2/576,\qquad
 dp_r/d\rho_r=2x/(576+2x).
```

The conservation equation holds identically. Flat Einstein gravity with this material alone gives $y=Y$, a regular reference solution by integrating $`\dot x=-3H_* x\sqrt Y`$. The coefficient 576 and the window locations are **design choices**. They put the transition between the linear and quadratic density terms inside the experiment. This is a family of theoretical universes. We have no evidence for cosmic material with these particular constants.

For the competitor put $u=K x^{2/3}$, the spatial curvature contribution to $H^2+k/a^2$ divided by $`H_*^2`$. Allow either sign. Take the metric action with $`F(R)=R+\beta R^2/H_*^2`$. Here $\beta$ is dimensionless. We impose its field equation throughout $I$, with at least $C^2$ positive $y$. A theory interpreted merely as a truncated expansion valid only for tiny $`|\beta R|/H_*^2`$ need not describe this entire regime. We make no stability or viability claim for the trial actions.

The metric equation used here is $`F_R\,\mathrm{Ric}_{ab}-Fg_{ab}/2+(g_{ab}\Box-\nabla_a\nabla_b)F_R=\kappa T_{ab}`$. For background see [De Felice and Tsujikawa, section 2](https://arxiv.org/abs/1002.4928). Compare curvature and signature conventions before translating coefficients. With $R=-6(\dot H+2H^2+k/a^2)$ the time component is

```math
 3(H^2+k/a^2)+\frac{\beta}{H_*^2}
 \left[6R(H^2+k/a^2)+R^2/2+6H\dot R\right]=\kappa\rho_{\rm trial}.
```

## 3 · Eliminate the unknown initial data

Primes now mean differentiation with respect to $x$. Let $`r=R/H_*^2=9xy'-12y-6u`$, so $xr'=9x^2y''-3xy'-4u$. The square-curvature term divided by $`3H_*^4`$ becomes

$$
 \frac{6r(y+u)+r^2/2-18xy r'}3
 =12uy-6u^2+\frac{27}2 x^2(y')^2-54x^2yy'' .
$$

An exponent cancels the squared derivative. Set $z=y^{3/4}$. Then $y^{5/4}z''=3yy''/4-3(y')^2/16$. The trial equation requires

$$
 y+u+\beta(12uy-6u^2-72x^2y^{5/4}z'')\ge 9Y/10-1/12. \tag{1}
$$

On $I$ one has $|u|\le 2/3$, $|u|/x\le1/250$, $6u^2/x\le1/800$. In particular $9Y/10-1/12-|u|-6u^2\ge 4x/5$. Writing $b=|\beta|$ and $`\sigma=\mathrm{sign}\,\beta`$ gives

```math
 \sigma z'' \le \frac{(1+8b)y-4x/5}{72b x^2 y^{5/4}}
 \le \frac{(1+8b)^{5/4}}{90b\,4^{1/4}}x^{-9/4}
 \le \frac5{12} x^{-9/4}. \tag{2}
```

The first maximum is at $y=4x/(1+8b)$. The logarithmic derivative of the coefficient in $b$ has the sign of $2b-1$, so it suffices to bound the two endpoints. [Exact checks](certificate.py) use fourth powers.

Set $f=(4/3)x^{-1/4}$. Its second derivative is exactly the last bound. Hence $z+f$ must be convex for negative $\beta$ and $f-z$ must be convex for positive $\beta$. This restricts **three separated values at a time**, even when the expansion between them is unknown. The Einstein reference has

$$
 (Y^{3/4})''=\frac3{16}Y^{-5/4}(4Y/576-1).
$$

Its change of sign explains the two tests. A sample that always behaved like pure dust would lose that feature.

## 4 · Four averages instead of four exact events

Assume all readings stay within $1/32$ of unity. By continuity and positivity each average equals the integrand's ratio at **some** $x_j$ in its own window. Thus

$$
 31/32\le M_j\le33/32,\qquad
 z(x_j)^4 M_j^6=Y(x_j)^3,\qquad f(x_j)^4 x_j=(4/3)^4 .
$$

These facts give the following outward enclosures. All decimals in the table denote exact rationals.

| Mark | Lower $z$ | Upper $z$ | Lower $f$ | Upper $f$ |
|---:|---:|---:|---:|---:|
| 1 | 0.9335 | 1.0748 | 1.3231 | 1.3440 |
| 10 | 5.3094 | 6.1163 | 0.7440 | 0.7558 |
| 100 | 33.1319 | 38.4018 | 0.4184 | 0.4250 |
| 2000 | 841.9332 | 1005.0297 | 0.1978 | 0.2010 |

A convex function below a straight line at both endpoints cannot rise above that line between them.

* For marks 1, 10, 100 use $z+f$ and the line $0.38x+2.06$. The outside points lie below it and the middle point lies strictly above it for every allowed choice.
* For marks 10, 100, 2000 use $f-z$ and the line $-0.407x$. The same contradiction holds.

This proves the theorem. [Lean](Record.lean) checks the projection algebra, enclosures, convexity argument and separating lines, taking as inputs the gate identities and the corresponding second derivative condition. [The independent rational calculation](certificate.txt) bounds the actual middle-point excess over each chord by **at least 0.08751 and 1.88289** respectively. These excesses are in transformed coordinates. They are distinct from the timing tolerance of 3.125%.

## 5 · Why this goes beyond matching a curve

A direct substitution of $y=Y$ tests one history. Inequality (2) applies to **every** admissible trial history. An adversary may move a rapid excursion between windows, change the amount of hidden matter or alter a higher derivative of the metric. The two convexity requirements still follow. The trial may even choose a different effective sample location inside every window.

The converse would be false. A history passing these inequalities might fail the spatial equation, stress conservation or the rest of the data. The [small-coupling counterexample](Limits.md) solves the full homogeneous equations and shows why an inference of unique gravity from these clocks alone fails.
