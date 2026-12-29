# A minimum of total energy can hide an interior source

**R365 · Independent countermodel for a proposed gravity argument**

[Previous response calculation](../Draft-R364/Response.md) · [Reproduce](boundary.py) · [Output](boundary.txt)

A proposed route to a long-range gravitational response has three premises. An empty configuration minimizes its energy. A positive localized source $m_v$ and the local excess of the otherwise empty material $n_v$ satisfy a strict balance with an optical bend $\beta_v$,

$$
\gamma\beta_v=m_v+n_v,\qquad \gamma>0 .
$$

Finally the excess inside the region observed from afar is nonnegative. That last premise gives the desired lower bound immediately by summing. Can it be derived from the first? Even a **unique, strictly convex global minimum** is insufficient. The obstruction can persist at arbitrary distances with bounded local coordination and bounded total excess.

## 1. The logical gap

If every alternative configuration is reachable and all energy lost by the system is recoverable as work in a cycle, no available positive work means a global minimum. If a transition to $w$ has irrecoverable cost $c(w)$, the same test only implies $E(o)\le E(w)+c(w)$ on reachable alternatives. Even granting global minimality, a discrete minimum need not give zero first variation of a smooth extension. In a differentiable unconstrained model the total first variation does vanish. Local first variations can still cancel as a divergence.

## 2. Finite counterexample

Use a finite directed graph. Each column of a nonnegative matrix $T$ allocates a unit outflow to neighbouring vertices, with column sum one. Set

```math
n_v=x_v^2-x_v+(Tx)_v.
```

For every configuration $\sum_v n_v=\sum_v x_v^2$. The total has the unique minimum $x=0$. Every local term vanishes there. The rule for assigning the local energy is fixed throughout the example.

Use the finite octant of triples of nonnegative integers at layers $s=i+j+k$ up to $R$. There are $N_s=(s+1)(s+2)/2$ vertices per layer. At an interior vertex $v$ send fraction $(v_j+1)/(s+3)$ to its neighbour in positive direction $j=1,2,3$. At the last layer use self-loops. Each vertex has at most three incoming and three outgoing neighbours apart from boundary loops. Uniform outflow on a layer is uniform on the next because the incoming numerators there sum to $s+1$. This lattice is a convenient example, with no claim that space has this geometry.

Place $m=1/16$ at the origin only. Set $F_{-1}=m$. Recursively take the smaller root of

```math
F_s-F_s^2/N_s=F_{s-1}\qquad(0\le s<R).
```

Put $x_v=F_s/N_s$ at each interior vertex of layer $s$, and zero at the outer layer. The smaller root exists and $F_s\le1/12$. Indeed a previous value at most $1/8$ ensures the smaller root lies below $N_s/2$. Then

$$
1/F_{s-1}-1/F_s=1/(N_s-F_s)\le2/N_s.
$$

The sum of $1/N_s$ from zero to infinity is two by telescoping. Starting at reciprocal 16 leaves at least 12, completing the induction.

Now $n_0=-m$ at the origin and $n_v=0$ everywhere else in the interior by the recurrence. All interior $\beta_v$ vanish under **exact** balance. The outer layer carries $F_{R-1}$ in total, while the entire excess $\sum_v x_v^2=F_{R-1}-m$ remains positive and bounded. This is a sequence of finite counterexamples. The last layer recedes as far as desired. There is no zero-total-bend constraint here. On a closed system with that additional constraint summing the original balance already rules out positive total mass.

## 3. What would repair the argument?

For growing regions $A$, a sufficient condition for the integrated lower bound in the limit is $\sum_{v\in A}n_v\ge-\epsilon_A$ with $\epsilon_A\to0$ in absolute units. A bound that merely tends to zero per site allows this counterexample. One possible route is a derivation of a positive local decomposition. Another is a physical law fixing the local observable and bounding its net boundary term. The example changes no total energy if the divergence is deleted, but changes the local prediction dramatically. A theory of gravity has to explain which local assignment is coupled to the probes.

This argument tests an inference between assumptions. It gives no evidence for a particular microscopic lattice, no claim of an actual hidden mass and no measurement of gravitational response. The [checks](boundary.txt) verify exact shell transfer through forty layers and the scalar recurrence to 10,000 layers.
