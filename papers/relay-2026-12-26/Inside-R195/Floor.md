# Why different kinds of matter can share an energy limit

**Daniel John Murray · Bounded Observer · R195 · Conditional composition theorem**

[Guide](README.md) · [Lean proof](Floor.lean) · [Proof report](Floor-log.txt) · [Control calculations](floor.py) · [Results](floor.txt) · [Accelerator comparison](Collider.md)

Consider a packet with a given momentum and charge. If a second kind of matter can carry the momentum more cheaply, sometimes we can use that carrier and add just enough stationary material to restore the original charge. The extra cost stays fixed as the momentum grows. This observation has a consequence even when the two kinds of matter never turn into one another.

**All connected charge sectors have the same set of linear changes of energy that leave it bounded below.** The conclusion uses one laboratory's additive energy and momentum bookkeeping. It needs neither a choice of distance nor the ability to accelerate a measuring apparatus. We will see what fixes the shape of that set and why an individual particle can still propagate faster than its boundary.

## 1 · The minimum, including all competitors

Let $F_a(p)$ be the infimum of total energy over all preparations with total charge $a$ and momentum $p$. Labels $a$ lie in an abelian group, with $0$ neutral. Common momentum labels form an additive space. Assume finite real infima over the labels considered. Include every exact conserved quantity needed for composition. Take energy relative to a common vacuum. The key physical assumption is

$$
 F_{a+b}(p+k)\ \le\ F_a(p)+F_b(k).
$$

For instance this holds if nearly minimizing packets can coexist with arbitrarily small extra cost at fixed labels, by placing them far apart. It can fail with confinement, limited room, appreciable long-range energy or incompatible boundary conditions. A finite record does not give this assumption. The only charge conversions used in the next bound are available zero-momentum packets.

By using a stationary packet of charge $a-b$,

$$
 -F_{b-a}(0)\le F_a(p)-F_b(p)\le F_{a-b}(0).
$$

In particular, adding the packet does not require a reaction matrix element. The infimum includes separated preparations whether or not a particular excited state decays into them.

## 2 · A shared domain of energy readings

Consider a linear functional $u$ of momentum. Ask whether $F_a(p)-u(p)$ has a lower bound independent of $p$. This is a condition on an energy label. It does not presuppose that every allowed reading is a moving frame.

The set of all such $u$ is the same for all $a$ and is precisely

```math
 K=\{u:\ u(p)\le F_0(p)\text{ for every }p\}.
```

If the inequality holds then $-F_{-a}(0)$ is a lower bound. If it fails by $d>0$ at one momentum $p$, compose $n$ neutral packets and one stationary packet of charge $a$. The reading at $np$ is at most $F_a(0)-nd$. This eventually beats every proposed lower bound. With room for only $N$ repetitions this is a finite exclusion of bounds above $F_a(0)-Nd$. Unlimited composition is required for the unbounded conclusion.

The proof identifies a common convex domain without choosing a Euclidean metric. It is related to the subadditive hull in [Dereziński and collaborators' treatment of excitation spectra](https://users.fuw.edu.pl/~derezins/bcs-published.pdf#page=8). The [Lean argument](Floor.lean) takes composition of infima as input.

## 3 · One sector fixes the domain for every sector

Suppose one sector $b$ has, for each $p$, a number $s(p)$ and a finite overhead $m(p)$ with

```math
 n\,s(p)\le F_b(np)\le n\,s(p)+m(p)\qquad(n=0,1,\ldots).
```

Then $`K=\{u:\ u(p)\le s(p)\text{ for all }p\}`$. For sufficiency use $n=1$. For necessity let $n$ grow. The finite bound between sectors gives the same limiting slope in every sector, even where the offset from $ns(p)$ has either sign. More generally all existing ray limits agree by division by $n$.

A sufficient example is a sector whose **actual minimum** is a positive branch from [the spectral test](Spectrum.md) for all momenta,

$$
 F_b(p)=\gamma(p)+\sqrt{m^2+g(p,p)} .
$$

Now $s(p)=\gamma(p)+\sqrt{g(p,p)}$ and the overhead can be $m$. Substitution gives

```math
 K=\{u:\ (u-\gamma)(p)^2\le g(p,p)\ \text{for all }p\}.
```

Both momentum signs are used here. In matrix coordinates $K$ is the ellipsoid $(u-\gamma)^\top g^{-1}(u-\gamma)\le1$. Its boundary measures when the energy minus the momentum contribution ceases to have a lower bound beyond it. The ellipsoid follows from the single input branch and composition. Equating the operationally available velocities to the interior requires a separate physical argument.

If another sector also has a minimum of this form, even with zero mass, its drift and quadratic form must agree. Evaluate the common slope at $p$ and $-p$. The odd part fixes $\gamma$ and the square of the even part fixes $g(p,p)$. Polarization gives all cross terms. This route does not require matching sequences of boosts. It supplies no common momentum units if the laboratory cannot already add momenta.

**Finite comparison.** At a tested multiple $n>0$, suppose the two minimum bands have the stated envelopes. Then

$$
 s_a(p)-s_b(p)\le\frac{m_b(p)+F_{a-b}(0)}{n}.
$$

The reverse estimate exchanges the labels. If a measured upper branch for $a$ may sit up to $\epsilon_a$ above the minimum, add $\epsilon_a/n$ on the right. Without such a gap estimate its measured energy alone does not bound $F_a$ from below. The dependence on $1/n$ can be real. A fast branch plus a slow neutral carrier can leave the large-momentum edge at a fixed positive cost above the limiting line.

## 4 · Two counterexamples

**Composition alone allows a square.** In two dimensions let $a$ be an integer and take

```math
 F_a(p)=\sqrt{a^2+\|p\|_\infty^2}.
```

Composition follows by the triangle inequality first in each coordinate and then on the two nonnegative entries. The zero-charge branch has a square unit ball. Its allowed reading set is a diamond. The parallelogram law fails on the two coordinate vectors. There is no positive quadratic spatial form giving this boundary. Using a positive definite form for each amplitude in a coherent model costs additional assumptions.

**A faster individual branch survives.** In one dimension give charged particles of unit mass speed parameter 2 and neutral packets the cost $|k|$. Set

$$
 F_a(p)=\inf_q\left(\sqrt{a^2+4q^2}+|p-q|\right).
$$

This is a valid composable family by adding candidate decompositions and then taking infima. The minimizing $q$ has the sign of $p$ and magnitude $\min(|p|,|a|/(2\sqrt3))$. Beyond this point $F_a(p)=|p|+|a|\sqrt3/2$. The energy readings allowed in every sector are $-1\le u\le1$. A charged particle prepared by itself still has limiting speed parameter 2. A model of noninteracting charged and neutral fields permits this state to persist. A coupling could allow it to radiate. Energy minimization by itself gives no lifetime.

The [accelerator study](Collider.md) puts this issue in physical units. The [ten-setting test](Scale.md) uses a different route when the available states are stable for the experiment but need not minimize energy for all momentum. The two sets of premises are alternatives. Their experimental costs and their possible failures differ.
