# What can a detector with a finite energy gap exclude?

**Daniel John Murray · Bounded Observer · R193 · Conditional resolution bounds**

[Relative rest](Rest.md) · [Detector field model](Apparatus.md) · [Numerical replay](threshold.py)

A real detector needs energy to register a change. What if two bodies have a little relative motion, but not enough to pay for the smallest available click? We can put an upper bound on how far apart the inferred geometries could still be. The procedure here uses repeated changes along the same direction. It trades more preparations for a simple error calculation.

## 1 · A quantitative contact test

Use the two massive free dispersions and common laboratory momentum of [the rest argument](Rest.md). Write $K_s=G_s^{-1}$ for the velocity form of sector $s$. Use dual calibrated coordinates for velocity and momentum, with the ordinary norm in those coordinates for errors. Define

```math
 F(q)=E_A(p_A+q)+E_B(p_B-q),\qquad
 M=G_A/m_A+G_B/m_B,\qquad L\ge\|M\|_{\rm op}.
```

Let $z=v_A-v_B$. The Hessian of each energy is bounded above by $G_s/m_s$. Integrating along the straight segment to $q$ gives

$$
 F(q)\le F(0)+z^\top q+\tfrac12 q^\top M q.
$$

The trial exchange $q=-M^{-1}z$ releases at least $z^\top M^{-1}z/2$. The simpler choice $q=-z/L$ in calibrated coordinates guarantees at least $`\|z\|^2/(2L)`$.

Let $F_+(q)$ be the energy after writing the bit. Suppose $F_+(q)-F(q)\le\delta$ at the trial exchange. A rest mass increase from $m_B$ to $m_B+\delta$ at unchanged $G_B$ satisfies this for all momenta since $\partial_m E=m/E\le1$. Include every additional preparation-dependent cost during contact in the upper bound. If the clicked channel has no available surplus greater than $\xi\ge0$, meaning $F(0)-\min_q F_+(q)\le\xi$, then

```math
 z^\top M^{-1}z\le 2(\delta+\xi),\qquad
 \|z\|\le\epsilon=\sqrt{2L(\delta+\xi)}. \tag{1}
```

The first bound requires access to the matrix trial and the second requires at least the scalar trial. Positive slack yields an on-shell solution when the clicked energy is continuous and grows to infinity along an available outgoing direction. A coupling that actually connects those modes is a separate requirement.

**Kinematic exclusion differs from a silent instrument.** If strict surplus always opens a permitted transition, a genuinely forbidden channel gives (1) with $\xi=0$. For a statistical test, certify that every surplus above $\xi$ produces a recorded hit with probability at least $`p_*`$ per attempt, conditional on the previous trials. Then $N$ misses on a violating setting have probability at most $`(1-p_*)^N`$. A union bound over $k$ settings gives $`k(1-p_*)^N`$ for any violating setting to be mistaken for an exclusion through all misses. For example $`p_*=0.001`$, $N=10,000$ and $k=12$ give a bound below 0.00055. No such measured efficiency is claimed. Arbitrarily weak coupling, poor overlap or an inaccessible recoil can defeat the inference.

## 2 · Repeating one command measures a quadratic form

From rest apply a matched command once, then in another preparation apply the same command twice. Assume each sector uses its own pure boost along a fixed direction and repeats it exactly. Denote the first velocities by $v,w$ and set

$$
 a=v^\top K_A v,\qquad b=w^\top K_B w,\qquad 0\le a,b<1.
$$

In each sector's own speed units the first speed is the hyperbolic tangent of its rapidity. The repeated velocities in laboratory units are therefore

$$
 v'=\frac{2v}{1+a},\qquad w'=\frac{2w}{1+b}.
$$

Require the two contact tests to yield $`\|v-w\|\le\epsilon_1`$ and $`\|v'-w'\|\le\epsilon_2`$. Incorporate preparation and repeatability errors in the velocity bounds. Subtract the repeated velocities after writing $w=v+(w-v)$. For $`u=\|v\|>0`$ this gives

$$
 |a-b|\le\frac{1+a}{u}\left(\epsilon_1+\frac{1+b}{2}\epsilon_2\right)
 \le \Delta=\frac{1+a}{u}(\epsilon_1+\epsilon_2).
$$

Thus in the exact zero-cost limit, equal velocities after both trials imply equality of the two inverse forms evaluated on $v$. Equal velocities after the first trial alone are compatible with different forms.

## 3 · Six lines and twelve preparations

Choose coordinates with $K_A=I$ and compute $L$ in the dual calibration. This uses the first sector as a ruler, leaving $K_B$ free. Prepare first velocities $v_j=u n_j$ at one common $`0<u<1`$. Use the six unit directions obtained by normalizing

$$
 (0,1,\pm\varphi),\quad(1,\pm\varphi,0),\quad
 (\pm\varphi,0,1),\qquad \varphi=(1+\sqrt5)/2 .
$$

For a symmetric three-by-three matrix $D$ put $y_j=n_j^\top D n_j$. The six projectors have unit squared norm and pairwise trace product $1/5$, so they are a basis. Their sum is $2I$. Pairing both sides with each projector proves

$$
 D=\tfrac14\sum_j y_j(5n_j n_j^\top-I).
$$

For a unit vector $x$, the six coefficients $(5(n_j^\top x)^2-1)/4$ have squared sum one. This follows by applying the same formula to $xx^\top$ and using the projector sum. Thus $`\|D\|_{\rm op}\le\sqrt6\max_j|y_j|`$.

Let $`h=\|K_B-I\|_{\rm op}`$, $\eta=\epsilon_1(2u+\epsilon_1)$, using uniform error bounds across the six lines. Replacing $w$ by $v$ in $b$ costs at most $`\eta\|K_B\|\le\eta(1+h)`$. Apply the reconstruction bound with $D=K_B-I$ and solve for $h$ to obtain

```math
 h\le\frac{\sqrt6(\Delta+\eta)}{u^2-\sqrt6\,\eta}
 \qquad\text{when }u^2>\sqrt6\,\eta. \tag{2}
```

The initially unknown $`\|K_B\|`$ drops out. The independently calibrated upper curvature bound $L$ in (1) is still needed. If $h<1$, the principal limiting speeds in these units lie between $1/\sqrt{1+h}$ and $1/\sqrt{1-h}$. The formulas need no small-angle approximation.

For $m_A=2,\ m_B=3,\ G_A=I,\ G_B\le(4/3)I$ take $L=17/18$. With $u=0.8$ and equal contact budgets the following are outward-rounded prospective bounds.

| Total energy allowance per contact | Velocity error upper bound | Inverse form error upper bound |
|---:|---:|---:|
| 0.0001 | 0.013744 | 0.32844 |
| 0.000001 | 0.001375 | 0.03025 |
| 0.00000001 | 0.000138 | 0.00301 |

At the middle allowance the principal speeds are constrained to approximately 0.9852 through 1.0155 in the reference calibration. The figures use unrounded inputs. The bounds are conditional on all twelve exclusions.

## 4 · The second command opens a real channel in the model

Use the local field interaction of [the recoil example](Apparatus.md), changing the clicked mass to $3+1/200$ while retaining $G_A=I$, $G_B=(4/3)I$, target mass 2 and blank detector mass 3. Keep mediator mass 3, small nonzero coupling and the same stability assumptions. All incident momenta lie on a single axis. Choose the two pure boosts so that each takes its own resting body to laboratory velocity $4/5$ on that axis.

**After one command** the velocities match. At fixed total momentum, the supporting energy plane of slope $4/5$ touches both incoming shells. Raising the detector mass raises this lower bound by $\sqrt{13}/1000>0.0036$. The bit is kinematically forbidden even before considering flux.

**After two commands** the velocities are $40/41$ and $40/37$. The energy and signed momentum pairs are $(82/9,80/9)$ and $(111/13,90/13)$. The scalar trial in (1) releases at least

$$
 \frac{(40/37-40/41)^2}{2(17/18)}>0.00588>1/200.
$$

In fact direct evaluation after increasing the mass gives a surplus above **0.00984** at the same trial exchange. Opposite transverse momenta can spend the surplus while retaining total momentum. Varying the longitudinal division slightly leaves strict slack, so the final shell has positive phase volume. The tree exchange amplitude is nonzero because the target retains its mass and the propagator is away from its pole. The faster detector exceeds the target's limiting speed in this second preparation. Emission cannot be ignored on that ground alone. At fixed total momentum $P$, the energy of an additional real mediator with the required target and detector is at least

$$
 tP+5\sqrt{1-t^2}+3\sqrt{1-3t^2/4}\qquad(t=19/20),
$$

by the supporting plane argument. This exceeds the incoming energy by more than 0.63. Adding a particle-antiparticle pair costs more in this bound. These checks are for the displayed free asymptotic channels, without a new sink or external drive.

There is also a quantitative lower bound on the leading outgoing phase integral. At total energy $E$ define $I$ by integrating $|\mathcal M|^2\delta(E-F_+(q))/(4E_A'E_B')$ over $d^3q$, omitting the incoming flux and overall normalization constants. Around the unique energy minimum the shell radius on every ray is at least $\sqrt{2\xi/L}$ if the available surplus is at least $\xi>0$. The radial derivative is positive and at most $L$ times the radius, since increasing the mass does not increase the global Hessian bound. On the shell $4E_A'E_B'\le E^2$ and the target momentum change has magnitude at most $2E$. Thus at tree order with cubic coefficient $g$,

$$
 I\ge\frac{4\pi g^4\sqrt{2\xi/L}}{L E^2(9+4E^2)^2}.
$$

For the second preparation $\xi=0.0098$ gives $I>3.9\times10^{-9}g^4$ in the chosen units. This is a lower bound on a defined integral. A click probability would also require the beam overlap, flux, coupling, normalization, backgrounds and read efficiency. The existence of a strict threshold does not supply that experimental calibration.

The two commands here are active preparations using candidate transformations. There is no claim that the unequal-speed interaction itself is invariant under the repeat. A physical identification of the commands as changes of observer would have to explain why repeating a change on a resting pair cannot make this new record possible.

## 5 · A bound for the shorter cyclic protocol

For the six preparations of [the exact test](Rest.md) there is a separate accuracy tradeoff. Use orthogonal reference velocities $u e_i$ in the first sector and write $c=\sqrt{1-u^2}$. Bound the discrepancy between sectors after each single command by $\epsilon_1$ and after each cyclic pair by $\epsilon_2$. Let $W$ have the second sector's three first velocities as columns.

For a pair use the notation $(a,b)$ of the exact test. The reference coefficients are $(c,1)$. The two-column basis in the second sector differs from the reference by norm at most $\sqrt2\epsilon_1$. Its smallest singular value is at least $u-\sqrt2\epsilon_1$. Subtract the two observed velocities, allowing the perturbed basis to act on the reference coefficients. This gives

```math
 \|(a,b)-(c,1)\|\le d=
 \frac{\epsilon_2+\sqrt{2(1+c^2)}\,\epsilon_1}{u-\sqrt2\,\epsilon_1}.
```

Assume $u>\sqrt3\epsilon_1$ and $`d<c`$. For the second command in the pair put $r=1/\gamma=(1+a-b)/b$. Subtract $c$ and use Cauchy–Schwarz on the coefficient errors. For the mixed Gram entry use $x=(r-a)/a=(1+a)(1-b)/(ab)$. Thus

```math
 |r-c|\le f=\frac{\sqrt{1+(1+c)^2}\,d}{1-d},\qquad
 |x|\le l=\frac{(1+c-d)d}{(c-d)(1-d)}.
```

The three pairs give every diagonal error of $W^\top K_B W-u^2I$ bounded by $f(2c+f)$ and every off-diagonal entry by $l$. Bound the operator norm by the largest absolute row sum. Subtract $W^\top W-u^2 I$ and apply the inverse basis twice. With $`s=\sqrt3\,\epsilon_1`$ this yields

```math
 \|K_B-I\|_{\rm op}\le \frac{f(2c+f)+2l+s(2u+s)}{(u-s)^2}.
```

For the same middle energy allowance in section 3 this gives an upper bound of 0.06104 using six preparations, compared with 0.03025 using twelve. These are sufficient tolerances. Neither bound establishes that its design is statistically optimal.
