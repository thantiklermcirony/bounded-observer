# A finite expansion meter for the paired test

**Daniel John Murray · The Bounded Observer · R233 · Mathematical draft**

[Guide](README.md) · [Certificate](expansion.py) · [Results](expansion.txt)

R232 needed a reading proportional to a power of the local expansion. A plain clock that runs at a density-dependent rate does not directly supply it. Here a proposed carrier also responds to the rate at which its own fluid expands. The two observables play different roles. Density decides when to record. Expansion sets the rate at which the internal states change.

**Conditional result.** A single local bank of **94 two-level registers** distinguishes a flat reference expansion from every expanding trial in either row below. The ideal probability that a specified trial passes all settings is at most $1/256$. The exact reference passes with certainty. All frequencies and phase ranges are bounded.

| Spatial curvature | Minimum dimensionless source $S$ | Excluded range of the quadratic coefficient |
|---|---|---|
| $K=0$ | $Y$ | $\lvert\beta\rvert\ge 1/16384$ |
| $\lvert K\rvert\le0.00135$ | $(1-2^{-16})Y$ | $1/4096\le \lvert\beta\rvert\le1$ |

The detector is a proposed response law. Its dependence on local expansion is an extra physical input. The model includes the metric and current variation of the coupling and works on an invariant balanced sector. It assumes mean sourcing, known response functions, product states, a continuous fluid and completed crossings. It does not establish material availability, a universal gravity law or uniform stability under population imbalance.

## 1 · Data and assumptions

Use $+---$, $c=\hbar=1$ and four-dimensional homogeneous isotropic metrics. A conserved number current has proper density $n$ and unit future velocity $U$. Set $`x=n/n_*=a^{-3}`$, $H=\dot a/a>0$, $\theta=\nabla_aU^a=3H$, $\dot x=-\theta x$ in material proper time. Define $`H_*^2=\kappa m n_*/3`$ as a common calibration. Write

```math
 h=\frac{\theta}{3H_*},\quad y=h^2,\quad z=y^{3/4},\quad
 Y=x+x^2/576,\quad z_0=Y^{3/4},\quad u=Kx^{2/3}.
```

Take a complete crossing from $x=1536$ to $x=1$, with $y$ positive and twice continuously differentiable. The reference uses $y=Y$, a flat Einstein solution with total source $`S=\kappa\rho/(3H_*^2)=Y`$. One realization has carrier energy density $`\rho_0=m n_*Y`$. A separate radiation component with density proportional to $x^{4/3}$ can replace the same term subtracted from the carrier density. The pressure contributions then cancel in the same way. Only the total energy and its lower bound enter this test.

Use the metric trial action $`F(R)=R+\beta R^2/H_*^2`$ with $`R/H_*^2=9xy'-12y-6u`$, primes denoting density derivatives. The time equation from R232 is

$$
 72\beta x^2y^{5/4} z''=(1+12\beta u)y-(S-u+6\beta u^2).
 \tag{1}
$$

Indeed $y^{5/4} z''=3yy''/4-3(y')^2/16$. We use only this necessary equation. The trial may choose different initial data and hidden energy, subject to the table. Instantaneous $H$ is a physical input to the coupling, not a previously reconstructed time series.

## 2 · What feels the recording interaction?

Let $J^a=\sqrt{|g|}nU^a$ be a vector density held fixed in the metric variation. Recover $n=\sqrt{g_{ab}J^aJ^b}/\sqrt{|g|}$ and $U^a=J^a/\sqrt{g_{bc}J^bJ^c}$. The use of a number-current density and a velocity potential follows the isentropic fluid formulation in [Brown](https://arxiv.org/abs/gr-qc/9304026). We add complex two-component internal variables $q_j$ with projectors $P_j$, $Z_j=P_j-I/2$, and $b_j=q_j^\dagger Z_jq_j$. Take the following mean-field action on a material patch.

```math
 \begin{aligned}
 I_m&=\int d^4x\,\left[J^a(\partial_a\ell+\mathcal A_a)-\sqrt{|g|}\,\mathcal F\right],\\
 \mathcal A_a&=\sum_j\frac i2(q_j^\dagger\partial_a q_j-\partial_a q_j^\dagger q_j),\\
 \mathcal F(n,\theta,q)&=\rho_0(n)+n\sum_j b_j\Delta_j(n,\theta).
 \end{aligned}
```

Here $j$ runs over all tags including rate settings. A signed splitting $\Delta_j$ interchanges level order when it changes sign. The projectors remain fixed through level crossings. Variation of $\ell$ gives $\partial_aJ^a=0$. Variation of $q_j^\dagger$ then gives $i\dot q_j=Z_j\Delta_j q_j$, conserving norm and $b_j$. We impose unit norm initially.

**Full metric variation.** Write $L_{ab}=g_{ab}-U_aU_b$. At fixed current, $\delta n=(n/2)L_{ab}\delta g^{ab}$ and

$$
 \delta\theta=\tfrac12\nabla_c(U^cU_aU_b\delta g^{ab})
 -\tfrac12 U^c\partial_c(g_{ab}\delta g^{ab}).
$$

Integrating by parts with compactly supported variations, $`T_{ab}=2\,\delta I_m/(\sqrt{|g|}\delta g^{ab})`$ is $(\rho+p)U_aU_b-pg_{ab}$ with

```math
 \begin{aligned}
 \rho&=\mathcal F-\theta\mathcal F_\theta
 =\rho_0+n\sum_j b_j(\Delta_j-\theta\partial_\theta\Delta_j),\\
 p&=n\mathcal F_n-\mathcal F+\dot{\mathcal F_\theta}+\theta\mathcal F_\theta
 =p_0+n\sum_j b_j(n\partial_n\Delta_j+\dot{\partial_\theta\Delta_j}).
 \end{aligned}
```

Subscripts here denote partial derivatives at fixed other arguments and $p_0=n\rho_0'-\rho_0$ with derivative taken in $n$. The pressure includes the change in the expansion sensitivity itself. The two formulas satisfy $\dot\rho+\theta(\rho+p)=0$ by $\dot n=-n\theta$ and $\dot b_j=0$.

**Reciprocal response.** Variation of $J^a$ yields

$$
 \partial_a\ell+\mathcal A_a=\mathcal F_n U_a
 -\frac1n L_a{}^c\partial_c\mathcal F_\theta .
$$

Hence expansion-dependent interactions can drive the flow. One may equivalently give $\mathcal F$ an independent argument $\Theta$ and add $\sqrt{|g|}\lambda(\Theta-\nabla_aU^a)$ to the action. Its variations give $\Theta=\theta$, $\lambda=\mathcal F_\Theta$. Integration by parts leaves a first-order constrained formulation.

Prepare every register with equal real amplitudes before the first crossing. Then $b_j=0$ throughout the patch and $q_j=\exp(-iZ_j\int\Delta_j d\tau)q_j^{\rm in}$. This also gives $\mathcal A_a=0$ since the initial vectors are constant and each phase gradient multiplies $b_j$. The stress, current equation and all derivatives of $\mathcal F_\theta$ reduce exactly to those of the original homogeneous fluid. Locally $\ell$ can be obtained by integrating $\partial_\tau\ell=\rho_0'(n)$. This constructs a lift of each original solution. On this sector there is no added evolution equation for the metric and no extra initial datum for $\Theta$.

This argument concerns the balanced solution and its variations within the balanced sector. When $b_j\ne0$ the pressure generally contains $\dot\theta$ and the flow equation contains gradients of $\theta$. The auxiliary multiplier alone proves no stability or well-posedness theorem for those perturbations. The analysis does not impose a separate classical metric for each quantum outcome.

## 3 · A bounded measurement of time

Specify a density integrand $G(x,h)$ for any register group. For integer $i$ its gap is

```math
 \Delta_i=\pi\,2^i\,\theta x\,G(x,h).
```

The relative phase acquired is $`-\pi 2^i\int G\,dx`$, where the integral runs in increasing order. This follows directly from number conservation. The instrument uses the density and the local divergence of the current velocity. It has no external stopwatch.

On any window $[a,a+l]$ use $v=(x-a)/l$ and the normalized weight $`w=2772\,v^5(1-v)^5/l`$ inside the window, zero outside. For the timing groups use

$$
 G=w\phi,\qquad
 t=\sqrt{Y/y},\qquad \phi=\frac{2Y}{Y+y}=\frac{2t^2}{1+t^2}\le t .
$$

Write $`V=\int w\phi\,dx`$. The bound follows from $t(t-1)^2\ge0$. Always $0\le V\le2$ and $V=1$ on the reference. Even an arbitrarily slow crossing cannot produce unbounded winding. The unsaturated timing integral $`M=\int wt\,dx`$ obeys $M\ge V$.

The two main windows are $[p,2p]$ with $p=2,512$. Three guard windows are $[3/2,2]$, $[4,6]$, $[384,512]$. If a guard has $V>1/2$ there is a point in that window where $y\le3Y$. This provides the missing control on rapid passages.

## 4 · The guard theorem

Put $b=|\beta|$, $`\sigma=\mathrm{sign}\,\beta`$. Let $P\ge1$ and $`0<Q\le1`$ satisfy $1+12\beta u\le P$ and $S-u+6\beta u^2\ge QY$. By (1) and $Y\ge x$,

$$
 \sigma z''\le\frac{Py-Qx}{72b x^2y^{5/4}}
 \le\frac{P^{5/4}}{90b(5Q)^{1/4}}x^{-9/4}
 \le C x^{-9/4},\qquad C=4096/24.
$$

The maximum in $y$ is at $5Qx/P$. The flat row permits $P=Q=1$. In the curved row $x^{1/3}<12$, hence $|u|/Y\le |K|$, $6u^2/Y\le72K^2$. Take $P=1+2.4b\le3.4$, $Q=0.998$. The final coefficient bound uses the respective lower cutoffs in the table.

**Negative sign.** Passing the first two guards places points at $\xi\in[3/2,2]$, $\eta\in[4,6]$ with $z\le(3Y(6))^{3/4}<9$. On the intervening interval $z''\ge -4C/9$. Subtracting the quadratic with this curvature bounds $z$ above by its endpoint chord plus $(4C/9)(\eta-\xi)^2/8$. In particular $z\le201<512$ throughout $[2,4]$.

**Positive sign.** Passing the last guard places a point $\eta\in[384,512]$ with $z(\eta)\le (3Y(512))^{3/4}<512$. Set $\xi=256$ and $`L=C\,256^{-9/4}`$. On $[\xi,1024]$, $z(x)-Lx^2/2$ is concave. The extension of its secant from $\xi$ to $\eta$ bounds it above to the right. Since $z(\xi)>0$,

$$
 z(x)\le\frac{x-\xi}{\eta-\xi}z(\eta)+\tfrac12 L(x-\xi)(x-\eta)
 \le6\cdot512+\tfrac12 L\cdot768\cdot640=3232<4096
$$

for $512\le x\le1024$. Neither proof used a prior bound on the expansion or its derivatives. The guards only need to succeed for the sign under test. All channels run in parallel.

## 5 · Signed expansion without aliasing

On each main window put $W=w x^2Y^{1/4}$ and define

```math
 A=\int W''z\,dx,\qquad A_0=\int W''z_0\,dx .
```

Use the following constants for the two windows.

| $p$ | Cutoff $Z$ | Unit $m_p$ | Timing tolerance $d_p$ |
|---:|---:|---:|---:|
| 2 | 512 | $1/6$ | $1/4096$ |
| 512 | 4096 | 100 | $1/8$ |

Here $Z$ is a positive scalar, distinct from the two-level operators $Z_j$. Let $\chi(s)=1$ for $s\le1$, zero for $s\ge2$, and $1-10r^3+15r^4-6r^5$ between them with $r=s-1$. The expansion group uses

```math
 G=\frac{W''(x)}{m_p}(z-z_0)\chi(z/Z),\qquad D_p=\int G\,dx .
```

The reference has $D_p=0$. For the relevant sign after the guards pass, $D_p=(A-A_0)/m_p$ exactly. Elsewhere the cutoff bounds the range even if the other sign of gravity drives a rapidly expanding trajectory. It is not necessary to unwrap an unbounded phase.

Integration by parts and $W=W'=0$ at the ends give

```math
 A_0=\int w\,\frac{3x^2}{16Y}(4Y/576-1)\,dx .
```

The integrand after dividing by $w$ is below $-1/3$ on the low interval and above 200 on the high interval, using monotonicity of $x^2/Y$ and $Y$. Thus $|D_p|<1$ implies $A\le -m_2$ in the negative test, or $A\ge m_{512}$ in the positive test, with the corresponding guards.

Multiply (1) by $W/(x^2 y^{5/4})$. For $s\ge0$, $\sqrt s(1-s^2)\le2(1-s)$ by factoring the difference as $(\sqrt s-1)^2(\sqrt s+1)(s+\sqrt s+2)$. Apply this at $`s=\sqrt{Q/P}\,t`$ and integrate twice by parts. Then

```math
 72\beta A\le2P^{5/4}Q^{-1/4}(1-\sqrt{Q/P}\,M)
 \le2P^{5/4}Q^{-1/4}(1-\sqrt{Q/P}\,V).
```

If $`|V-1|<d_p`$ and $|D_p|<1$ in the relevant window, and its guards have passed, this requires

```math
 36b m_p\le P^{5/4}Q^{-1/4}\,[1-\sqrt{Q/P}(1-d_p)].
```

In the flat row the right side is $d_p$, strictly below the left for both windows. In the curved row put $P=1+c b$, using $c=0.042$ on $[2,4]$ and $c=2.4$ on $[512,1024]$. These choices follow from $12|u|\le c$ there. Bounds on $P^{5/4}Q^{-1/4}$ are $R=1.06,5$ respectively. Since $\sqrt{Q/P}\ge2Q/(P+Q)$, the right side is at most

$$
 R\left[\frac{1-Q+cb}{1+Q}+d_p\right].
$$

Its slope is less than $36m_p$, and its value at $b=1/4096$ is strictly below $36m_p/4096$ in both cases. The [exact arithmetic](expansion.txt) checks the constants. Consequently every admissible trial has at least one guard deviation $|V-1|\ge1/2$, main timing deviation $|V-1|\ge d_p$ or signed deviation $|D_p|\ge1$.

## 6 · Finite range and cost

In unit window coordinates the polynomial density has absolute bounds $3,55,975$ for its value and first two derivatives. For $f=x^2Y^{1/4}$, $|f'|\le(5/2)f/x$, $|f''|\le(9/2)f/x^2$ by differentiation. Hence on a main window

```math
 |W''|\le 4500\,U_p/p,\qquad U_2=2,\quad U_{512}=8,
```

using $`Y(2p)^{1/4}<U_p`$. Also $`z_0<Z`$. While $\chi$ is nonzero, $z\le2Z$ and $|z-z_0|\le2Z$. Therefore $`|D_p|\le B_p=9000\,ZU_p/m_p`$, giving $`55\,296\,000`$ and $`2\,949\,120`$ respectively. These are conservative upper bounds for **all** crossings, including failed guards.

For any of the seven groups let $D$ be the absolute deviation from its reference reading. Choose rate settings $i=-k,\ldots,r$ according to the table. Use one qubit per setting.

| Group | Number of groups | $k$ | $r$ | Discrepancy threshold | Total qubits |
|---|---:|---:|---:|---:|---:|
| Guard timing | 3 | 0 | 4 | $1/2$ | 15 |
| Low timing | 1 | 0 | 15 | $1/4096$ | 16 |
| High timing | 1 | 0 | 6 | $1/8$ | 7 |
| Low expansion | 1 | 26 | 3 | 1 | 30 |
| High expansion | 1 | 22 | 3 | 1 | 26 |

Each $D$ obeys $D\le 2^k$. When $D$ reaches the designated threshold, put $s=\pi D/(2\cdot2^k)\in(0,\pi/2]$. Project each register onto its reference output. In the ideal product model the probability that the entire discrepant group passes is

$$
 \prod_{j=0}^{k+r}\cos^2(2^j s)
 =\left[\frac{\sin(2^{k+r+1}s)}{2^{k+r+1}\sin s}\right]^2
 \le \frac{1}{(2^{r+1}D)^2}\le \frac1{256}.
$$

This is angle doubling and $\sin s\ge2s/\pi$. Require all groups to pass. The bound holds for every trial because at least one group must cross threshold. The experiment is a comparison to a reference state, without a continuous estimate of $A$ encoded in a single shot.

With an absolute phase offset at most $10^{-3}$ radians per register, conditional product statistics and extra bit errors of marginal probability at most $10^{-5}$, the miss bound becomes $(1/16+30\cdot10^{-3}/2)^2+94\cdot10^{-5}=0.00694625$. This uses telescoping for the product of amplitudes and a union bound on bit flips. The false rejection bound is $94(10^{-6}/4+10^{-5})=0.0009635$. These allowances do not cover unbalanced populations, source feedback errors, relative calibration drift or loss of a register.

**Gap and energy scales.** In timing windows $h\phi\le\sqrt Y<100$, $x/l\le4$. In expansion windows $h\le128,512$ respectively on the support of the cutoff. Thus

```math
 \frac{|\Delta_i|}{H_*}\le
 \begin{cases}
  3\pi 2^{15}\cdot4\cdot3\cdot100 &\text{timing},\\
  6\pi 2^3\,h_{\max} B_p &\text{expansion}.
 \end{cases}
```

Both are below $2\cdot10^{12}$. The energy term in section 2 includes $\Delta_i-\theta\partial_\theta\Delta_i$. For timing, $|\theta\partial_\theta\phi|\le2\phi$. For expansion, $|\chi'|\le2$ and $\theta\partial_\theta z=3z/2$ give

$$
 |\theta\partial_\theta[(z-z_0)\chi(z/Z)]|\le15Z .
$$

The same gap ceilings multiplied by eight therefore bound the respective energy coefficients. At $`H_*/m\le10^{-18}`$, even summing their absolute half-shifts for all 94 tags gives less than $0.001m$ per carrier. This is a conditional scale check on a prescribed background. No bound on the pressure of arbitrary unbalanced configurations follows from it.

The count covers one bank on a homogeneous carrier medium. The calibration of $`n_*`$ and $`H_*`$, the precise response to $\theta$, preparation, coherence time, readout and any separate curvature instrument are additional resources. None is derived from boundedness here. Outside the assigned phase range an exact recurrence at $D=2^{k+1}$ defeats every setting. If the crossing does not finish there is no verdict.

## 7 · What is checked

[expansion.py](expansion.py) uses rational arithmetic for guard, inequality, register and scale bounds. It tests the lapse variation, pressure and conservation on a nonzero synthetic coupling $\Delta=n^2\theta^3$ and checks the trigonometric formula at 5,125 points. Two quadrature resolutions compare signed phase against the integration-by-parts target for a prescribed change $z-z_0=0.005x^2/p$. That curve checks the meter, without assuming it is a solution of either gravitational theory.

The field variation, guard comparison and signal construction above are analytical arguments. The calculations supply consistency checks. The key remaining physical question is whether a material system with a known microscopic action can implement these response functions with the necessary accuracy.

