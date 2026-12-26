# When relative rest has no energy left to give

**Daniel John Murray · Bounded Observer · R193 · Interaction criterion**

[Guide](README.md) · [Finite error](Threshold.md) · [Calculations](rest.py) · [Transcript](rest.txt)

Suppose two systems are prepared at rest relative to one another. A change in how the whole pair moves should not create a usable energy difference between them. What does that cost?

Here we take a different route from the [energy table](Energy.md). We only use one laboratory's spatial and temporal calibration. We make active preparations using named commands, each of which acts by the appropriate free boost on each system. Their numerical laws may be different. We require the pair to remain at the bottom of its energy curve at fixed total momentum in a small number of preparations. The requirement is about available relative motion. It is stronger than a single observed absence of a click.

**With three independent directions, six preparations suffice to force equal spatial forms**, even if the two systems have different rest energies, different initial speed scales and no presumed common angle between the directions. The shared laboratory momentum accounting and the form of the free dynamics are essential.

## 1 · The contact test

Consider two massive bodies with individually calibrated free energies in a single laboratory,

$$
 E_s(p)=\sqrt{m_s^2+p^\top G_s p},\qquad m_s>0,\quad G_s>0,\qquad s=A,B .
$$

Here $G_s$ are arbitrary symmetric matrices on the common space of momentum covectors, as allowed by separate applications of the preceding free-sector result. Write $K_s=G_s^{-1}$ for the corresponding form on velocities. A body's group velocity is $v_s=G_s p/E_s$. There is no supplied equality between the two forms. This use of velocity requires that it represents the motion of the freely prepared record in the stated calibration.

Grant the laboratory access to sufficiently small momentum transfers $q$ of both signs spanning the directions, with no uncharged source of work. Ask whether the incoming state minimizes

$$
 F(q)=E_A(p_A+q)+E_B(p_B-q).
$$

The derivative at zero in direction $q$ is $q^\top(v_A-v_B)$. The Hessian of each energy in direction $z$ is

```math
 \frac{(z^\top G_s z)E_s^2-(z^\top G_s p)^2}{E_s^3}
 \ \ge\ \frac{m_s^2\,z^\top G_s z}{E_s^3}>0\qquad(z\ne0).
```

Thus the minimum is attained at zero exactly when both group velocities agree. The necessary part uses only differentiability and the two signs of arbitrarily small available exchanges. Strict convexity makes this a global and unique minimum. This equal-velocity condition is established threshold physics. See [Baccetti, Tate and Visser](https://arxiv.org/abs/1111.6340) and [Mattingly, Jacobson and Liberati](https://arxiv.org/abs/hep-ph/0211466).

An energy-conserving collision cannot simply lose energy from the closed system. A positive decrease in $F$ is the possible budget for a receiving record or internal excitation, if the dynamics can use it. The [detector model](Apparatus.md) illustrates how actual thresholds restrict that inference. A forbidden transition, an insufficient observation time or an inaccessible momentum cannot by itself certify the minimum.

## 2 · How a command acts twice

For an individual sector, express a pure boost by the velocity $w$ it gives a body initially at rest. Set $\gamma=(1-w^\top K w)^{-1/2}$. On the pair $(E,Gp)$ the matrix acts as

$$
 (E,z)\longmapsto
 \left(\gamma(E+w^\top K z),\
 z+\left[\gamma E+\frac{\gamma^2}{1+\gamma}w^\top K z\right]w\right).
$$

Dividing the second output by the first gives the new velocity for an initial velocity $v$,

$$
 \Phi_{K,w}(v)=
 \frac{v+\left[\gamma+\gamma^2 w^\top K v/(1+\gamma)\right]w}
 {\gamma(1+w^\top K v)} .
$$

In particular $\Phi_{K,w}(0)=w$ and $\Phi_{K,w}(w)=2w/(1+w^\top K w)$. A separate rotation at each step would invalidate this formula.

Apply a command once from rest and require the pair to have no relative energy to give. Section 1 forces the resulting velocities to be the same $w$ in both sectors. Apply the identical command twice from rest. If the minimum is preserved again, the two values of $w^\top K_s w$ agree for nonzero $w$. Use a basis and all pair sums, scaled down as necessary. Polarization gives $K_A=K_B$. That protocol takes twelve settings in three dimensions. A single step can be misleading. Systems with arbitrary limiting speeds can each be accelerated once to the same velocity.

## 3 · Six preparations and a counterexample to using only five of them

Start with three commands giving independent $w_1,w_2,w_3$ on the first sector. The three single-command minima enforce the same outputs on the second. Take the ordered pairs $(1,2),(2,3),(3,1)$ and require the minimum after each. In a pair $(i,j)$ apply $i$ first. Put $x=w_j^\top K w_i$. The common output has a unique decomposition $a w_i+b w_j$. For either sector,

$$
 a=\frac1{\gamma_j(1+x)},\qquad
 b=\frac{1+\gamma_j x/(1+\gamma_j)}{1+x}
   =\frac{\gamma_j}{1+\gamma_j}(1+a).
$$

The coefficients recover

$$
 \gamma_j=\frac{b}{1+a-b},\qquad
 w_j^\top K w_j=1-\gamma_j^{-2},\qquad
 w_j^\top K w_i=\frac1{a\gamma_j}-1.
$$

All denominators are positive. The cyclic order uses each direction as the second command exactly once and covers every unordered pair. Hence the two Gram matrices agree on a basis. Their equality implies $K_A=K_B$, so $G_A=G_B$. The argument compares velocity coordinates using the single laboratory pairing between momentum and displacement.

Take $K_A=I$ and $K_B$ equal to $I$ except for the symmetric 1,3 entries set to $1/2$. Both are positive definite. Choose $w_i=(3/5)e_i$. Every single command, every repetition of a single command, and the pairs $(1,2),(2,3)$ give equal velocities. The pair $(3,1)$ has $x=0$ in the first sector and $x=9/50$ in the second. The coefficients of $w_3$ are $4/5$ and $40/59$, respectively. A nonzero amount of energy is now available to a suitable receiving system. This establishes the relevance of that last comparison in the stated design. There is no general lower bound of six on experiments with richer readouts.

## 4 · Physical scope

The common spatial calibration here is supplied by the ability to add real laboratory momenta before and after contact. The [energy protocol](Energy.md) instead identifies separate coordinate systems from conserved scalar readings. The two criteria have different experimental costs. Neither says that locality alone ensures preservation of the minimum. Only when the named maps are genuine symmetries of the shared physical preparations should one expect this property. If the commands refer to preparations in a medium with a preferred rest frame, or jointly inject relative motion, this experiment can fail.

For more than two sectors it suffices that each edge of a connected graph admit the same two-body comparison, with the same laboratory momentum units and no unaccounted third transfer. Equality then propagates around the graph. Massless rays have no rest mode of this type and are outside this protocol.
