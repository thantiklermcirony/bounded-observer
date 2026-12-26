# Two ways a mismatch in speed must show up

**Daniel John Murray · The Bounded Observer · R199 · Conditional result on exact spectral edges**

[Guide](README.md) · [Numerical checks](threshold.py) · [Results](threshold.txt)

If a charge can give some of its momentum to a cheaper wave, the minimum energy of the charged sector can bend. If a wave costs more than a charged pair, the neutral minimum can develop a corner. These signatures have different orders. The first can leave the velocity continuous while changing the curvature. The second can change the velocity itself.

**The result.** Under explicit conditions on the continuation of the minimum energies, the absence of both signatures bounds the entire directional radiation cost from above and below. The bounds are sharp. The radiation cost can initially have flat faces, corners or unequal forward and backward speeds. With unlimited range the assumptions force it to have the same drift and quadratic geometry as the massive branch.

The proof allows arbitrarily many unresolved waves. Its central physical assumption concerns *which energy is the lowest* up to a possible change of branch. A visible line, a large response or a successful clock does not guarantee that assumption. Section 6 constructs a smooth counterexample that changes course early.

## 1 · From soft packets to a bound at every momentum

Use a finite-dimensional real momentum space, with velocities in its dual. Write $F_j(p)$ for the infimum of the energy at total momentum $p$ and integer charge $j$. Take all infima finite, $F_0(0)=0$, and suppose nearly optimal packets can be combined at arbitrarily small extra energy in the same additive calibration,

$$
 F_{j+k}(p+q)\le F_j(p)+F_k(q).
$$

In physical language this requires availability of separated packets, including opposite charges. It may fail in a finite room, with confinement or with extra conserved labels. No matrix element or decay lifetime is specified.

Assume the following limit exists, is finite and is positive away from zero,

$$
 h(u)=\lim_{t\downarrow0}\frac{F_0(tu)}{t}.
$$

It is positively homogeneous by rescaling and subadditive by composition. In finite dimension it is continuous, as is seen by decomposing an increment over a signed basis. Splitting a momentum into $N$ pieces gives $F_0(u)\le N F_0(u/N)$, hence

$$
 F_j(p+u)-F_j(p)\le F_0(u)\le h(u).
$$

In particular every $F_j$ is continuous, with a two-sided increment bound using $h(u)$ and $h(-u)$. This argument first composes each finite number of packets and then takes a limit. It requires no physical state with infinitely many individually detectable photons.

Put $`K=\{v:v\cdot u\le h(u)\text{ for every }u\}`$. This compact convex set contains every derivative of every $F_j$. Its boundary need not be smooth. At any boundary velocity there is a nonzero direction $u$ of equality. Indeed, if all inequalities were strict on an auxiliary unit sphere, the minimum slack there would be positive and the velocity would be interior. The choice of sphere has no effect on the conclusion.

## 2 · The assumptions to test

Supply one massive law for both charges,

$$
 E(p)=d\cdot p+\sqrt{m^2+Q(p)^2},\qquad Q(p)=\sqrt{p^T A p},
 \qquad A=A^T>0,\quad m>0 .
$$

Assume $`|d\cdot n|<Q(n)`$ for $n\ne0$ for a positive massive cost growing on every ray. Define $v(p)=\nabla E(p)$. Take an energy scale $R>0$, so $`Q(p)<R`$ is the charged range. Use the following conditions.

1. **Charged branch.** Both $F_{+1}$ and $F_{-1}$ equal $E$ near zero. Along every ray with $`Q(p)<R`$ this equality continues while $v(p)$ is interior to $K$, up to the first possible boundary contact.
2. **Neutral branch.** In each direction $n\ne0$, $F_0(tn)=t h(n)$ for a low interval of positive $t$. This continues for $tQ(n)<2R$ while $t h(n)<2E(tn/2)$, up to the first possible pair contact.
3. **Regularity at contact.** At any first charged contact inside the range, $F_{+1}$ has a second-order Taylor expansion in momentum, with remainder little-oh of squared displacement. At any first neutral contact inside the range, $F_0(tn)$ is differentiable there in $t$.

Condition 1 implies $`d\in\mathrm{int}\, K`$. Indeed all velocities in a neighborhood of $d$ occur as derivatives near zero since the Hessian at zero is $A/m$. Along a fixed ray $v(tn)$ runs monotonically along the straight segment from $d$ toward $d+A n/Q(n)$, so there is no re-entry from outside $K$. The strict pair inequality in condition 2 likewise holds on an initial interval, which may be unbounded.

A sufficient replacement for the continuation clauses in 1 and 2 is **real analyticity of the actual floors along the indicated open ray intervals**, together with the exact low laws. The real analytic identity theorem applies within each interval. We never continue a determinant through a continuum. An analytic formula fitted to a peak or an analytic bare Hamiltonian by itself gives no such regularity of the infimum. An earlier rearrangement of the lowest states can violate the clauses.

## 3 · Excluding both contacts

**Charged sector.** Suppose $`p_*`$ is a first contact with $`Q(p_*)<R`$. Write $`S_*=\sqrt{m^2+Q(p_*)^2}`$, $`v_*=v(p_*)`$, and take $u\ne0$ with $`v_*\cdot u=h(u)`$. This supporting direction can be different from the direction of $`p_*`$. The Hessian

```math
 H=\frac{A}{S_*}-\frac{(Ap_*)(Ap_*)^T}{S_*^3}
```

is positive definite since $m>0$, by Cauchy–Schwarz in the $A$ form.

The Taylor coefficients of $F_{+1}$ at $`p_*`$ must equal those of $E$. To see this even at a corner of $K$, let $y$ range over a small open ball inside $K$, and put $`w=H^{-1}(y-v_*)`$. For small $s>0$,

```math
 v(p_*+sw)=(1-s)v_*+sy+o(s)
```

is interior. Convexity puts a ball of radius proportional to $s$ around the displayed segment point inside $K$, absorbing the remainder. The neighboring momenta lie in the charged range, and the straight velocity segments from $d$ stay interior. Thus the actual floor agrees with $E$ along all these incoming displacements. The linear and quadratic Taylor coefficients agree on an open set of $w$, hence everywhere by polynomial identity. Continuity gives equality at $`p_*`$ itself.

Now take an outgoing displacement $s u$. The Taylor expansion gives

```math
 F_{+1}(p_*+su)-F_{+1}(p_*)=s h(u)+\tfrac12 s^2 u^THu+o(s^2).
```

This exceeds the packet bound of section 1. A charged first contact inside the range is impossible under condition 3.

The size of the forced departure from the proposed law has an exact lower bound at a hypothetical contact even without condition 3. Put $`b=u^T A p_*/S_*`$, $c=u^T A u$. Rationalizing the square root gives for $s>0$

```math
 E(p_*+su)-F_{+1}(p_*+su)\ \ge\
 \frac{(c-b^2)s^2}{\sqrt{S_*^2+2S_* b s+c s^2}+S_*+b s}>0 .
```

**Neutral sector.** Put $q=Q(n)>0$ and $\ell=h(n)-d\cdot n>0$. If $\ell>q$, the first pair contact on this ray is

```math
 t_*=\frac{2m}{\sqrt{\ell^2-q^2}}.
```

Suppose $`t_* q<2R`$. The preceding charged result guarantees the two charged laws in the required neighborhood. Composition gives

$$
 F_0(tn)\le 2 E(tn/2)=t d\cdot n+\sqrt{4m^2+q^2 t^2}.
$$

At $`t_*`$ there is equality by continuity and condition 2. The left derivative is $h(n)$. The upper right derivative is at most $d\cdot n+q^2/\ell$, smaller by $(\ell^2-q^2)/\ell$. This violates differentiability. Equivalently the neutral deficit from the proposed line immediately above contact is at least

```math
 t h(n)-F_0(tn)\ \ge\
 \frac{(\ell^2-q^2)(t^2-t_*^2)}
 {\ell t+\sqrt{4m^2+q^2t^2}} .
```

The comparison uses just one allowed pair partition. Any cheaper competitor reinforces the upper bound, but a competitor already cheaper *below* contact could invalidate the continuation premise.

## 4 · Sharp finite comparison

Take $S=\sqrt{m^2+R^2}$. The absence of charged contact lets us evaluate $v(rn/q)\cdot n\le h(n)$ up to $r\uparrow R$. The neutral comparison gives $\ell\le q S/R$ by excluding a crossing before $t=2R/q$. Combining,

$$
 \boxed{\quad\frac{R}{S}\le\frac{h(n)-d\cdot n}{Q(n)}\le\frac{S}{R}\quad}
 \qquad(n\ne0).
$$

| $R/m$ | Lower ratio | Upper ratio |
|---:|---:|---:|
| 1 | 0.707107 | 1.414214 |
| 10 | 0.995037 | 1.004988 |
| 100 | 0.999950 | 1.000050 |

These bounds depend on a range of validity, not an experimental confidence level. With the hypotheses for arbitrarily large $R$, they force $h(n)=d\cdot n+Q(n)$ for every $n$. A second massive law satisfying the same conditions with the same neutral preparations then shares the drift by taking the odd part and the quadratic form by squaring the even part. The masses remain free. A round drawing becomes possible by linear calibration. Euclidean geometry for the neutral cost was never imposed.

**Finite readings with errors.** There is a weaker direct check without any continuation or smoothness. Take $Q(n)=1$, $`0<a\le r`$, $S_r=\sqrt{m^2+r^2}$. Suppose the charged floors at $rn,(r-a)n$ are within $\epsilon$ of $E$, including the opposite charge at $rn$, and $F_0(2rn)\ge2r h(n)-\delta$. Then

$$
 \frac{S_r-S_{r-a}-2\epsilon}{a}
 \le h(n)-d\cdot n\le
 \frac{S_r+\epsilon+\delta/2}{r}.
$$

The left inequality applies the soft packet bound to the difference of charged readings. The right uses the pair. An independent bound on $h(n)$ or on the departure of the neutral floor from its soft line is needed to test the right side. The uncertainties must include any discrepancy between a measured feature and the actual infimum. This version still assumes the packet composition law.

## 5 · A family that attains both endpoints

Allow any number of independent quanta with charges $+1,-1$ and cost $E$, and neutral waves with cost $h$. Take the spectral infimum over the whole gas at fixed charge and momentum. Assume the listed packets exhaust the cheaper alternatives. For $k\ge1$ charged quanta with summed momentum $p$, convexity and equal sharing give minimum

$$
 E_k(p)=k E(p/k)=d\cdot p+\sqrt{k^2m^2+Q(p)^2}.
$$

This increases with $k$. At nonzero charge the smallest allowed count is $|j|$. At zero charge it is either zero or at least two. All neutral waves with summed momentum $u$ cost at least $h(u)$, with equality available by collinear splitting. Thus for $j\ne0$ and for the neutral sector respectively,

```math
 F_j(P)=\inf_p\{E_{|j|}(p)+h(P-p)\},
 \qquad F_0(P)=\min\left(h(P),\inf_p\{E_2(p)+h(P-p)\}\right).
```

These gas formulas describe one example. The earlier proof uses only the specified local laws and upper bounds from packets.

Choose $d=0$, $h=\lambda Q$. In the minimization one may align $p$ with $P$ by the triangle inequality. For $\lambda<1$, writing $x=Q(P)$ and $`x_*=m\lambda/\sqrt{1-\lambda^2}`$ gives

```math
 F_1(P)=
 \begin{cases}
  \sqrt{m^2+x^2},&x\le x_*,\\
  \sqrt{m^2+x_*^2}+\lambda(x-x_*),&x>x_* .
 \end{cases}
```

The slope is continuous, the curvature drops to zero, and $F_0=h$ since a pair cannot beat the waves. Taking $\lambda=R/S$ puts the charged change exactly at $R$. For $\lambda>1$, $F_1=E$ everywhere, and $F_0=\min(\lambda x,\sqrt{4m^2+x^2})$ has its corner at $2m/\sqrt{\lambda^2-1}$. Taking $\lambda=S/R$ puts this corner exactly at $2R$. Thus both endpoints are possible on the stated open ranges.

## 6 · Why smooth edges and a strong response alone fail

**A smooth earlier bend.** In one dimension take $m=1$, $E(p)=\sqrt{1+4p^2}$ and $h(p)=|p|$. The nominal velocity reaches one at $`r_*=1/(2\sqrt3)`$. Choose $a=0.10$, $`b=0.25<r_*`$. With $r\ge0$, set

$$
 f(0)=1,\qquad f'(r)=(1-\sigma(r))E'(r)+\sigma(r).
$$

Here $\sigma$ rises smoothly from zero to one between $a$ and $b$ and is constant outside. For example take $\sigma=L(z)/(L(z)+L(1-z))$, $z=(r-a)/(b-a)$, with $L(z)=e^{-1/z}$ for positive $z$ and zero otherwise. Everywhere $0\le f'\le1$. The function is convex because $E''>0$ and $\sigma'(1-E')\ge0$ in the transition. Also $f(r)>r$ since $f(r)\ge1$ up to $b$ and the slope is one thereafter.

Use this as the single charged cost $f(|p|)$ and allow independent neutral packets at cost $|u|$. Then $F_0(P)=|P|$ and $F_j(P)=|j| f(|P|/|j|)$ for $j\ne0$. Indeed equal sharing minimizes each fixed particle count by convexity. The perspective $k f(|p|/k)$ increases with $k$ since $f(r)-r f'(r)>0$. Neutral waves cannot lower this cost by the derivative bound. Consequently the family composes, is smooth away from the neutral origin, and agrees exactly with both proposed low laws. The ratio $(h-d)/Q$ on the positive unit direction is only $1/2$. The charged floor bends before the predicted contact, contrary to condition 1. Arbitrarily many derivatives at the low settings miss this change.

**A continuous edge with zero inverse return.** Both the gas example and the earlier bend admit a version without any charged atom. Give each charged quantum an independent continuous excess energy $x\in[0,1]$ with measure $\alpha x^{\alpha-1}dx$, $0<\alpha<1$. Use multiplication by its packet cost plus $x$ on the corresponding square-integrable states. The lower edges are unchanged and $x=0$ has zero weight. At a low momentum where the single charged cost equals the floor, the normalized constant input in that channel has return

```math
 G(F_1+i\eta)=\int_0^1\frac{\alpha x^{\alpha-1}}{i\eta-x}\,dx .
```

The atom score $`-\eta\,\mathrm{Im}\,G`$ tends to zero by dominated convergence. Yet $`-\mathrm{Im}\,G\ge\eta^{\alpha-1}/2`$ for $0<\eta\le1$ by restricting to $[0,\eta]$. Hence $1/G\to0$. The neutral wave can still have a sharp low line. These are direct independent sectors. They do not implement the shared current of R198, and the example is no counterexample to that model's conditional conclusion. It rules out replacing the missing dynamics by just an edge response, unrestricted smoothness and packet composition.

## 7 · How this fits the physics

R195 compared large-momentum limits of composable sectors. R197 and R198 used analytic continuation of an interacting reduction and loss on a newly open shell. This route only needs continuation of the **lowest energy up to** potential contacts and then tests the orders of regularity there. It gives a finite two-sided bound even if the low radiation cost has no assumed quadratic form. A spectrum of sharp excited states need not probe those minima.

Subadditive envelopes for excitation spectra have prior treatment in [Dereziński and colleagues, section 2](https://users.fuw.edu.pl/~derezins/bcs-published.pdf#page=8). The charged curvature change has a physical analogue in the [finite-momentum Bose impurity calculation of Seetharam and colleagues](https://arxiv.org/abs/2101.00030) and [their extended treatment](https://arxiv.org/abs/2109.12260). Such a change can be a real feature of matter. There is no general experimental reason to assume it absent for every charge. The analytical comparison here concerns the two thresholds together under the stated hypotheses.

[The replay](threshold.py) checks the two endpoints, the pair deficit, first contacts whose supporting direction differs from the momentum including vertices of a weighted octahedral velocity set, smooth composable costs and a continuous edge. These are synthetic checks. No measured system has been shown here to satisfy the continuation and floor hypotheses. The next physical issue is whether the same dynamics that set the low charged current also prevent an earlier rearrangement of the lowest configurations.

