# A closed moving cavity still distinguishes two speeds

[Main study](README.md) · [Verification scope](Checks.md)

**R151 · Conditional mechanics [D] · [Calculation](balance.py) · [Transcript](balance.txt)**

Do energy conservation, momentum conservation and the inability of a freely moving body to emit energy for free imply that moving laboratories agree on the stationary duration ratio in R150? Here is a counterexample to that implication. The body recoils at every reflection. Each trip restores the pulse and body momenta. For quadratic body energy the comparison between two laboratories is exactly independent of the kick size in a matched experiment.

## 1. The ground state and the clock

Take a one-dimensional translating rigid cavity of length $d$. Its rear has coordinate $X$, momentum $P$ for the entire support and differentiable strictly convex energy $F(P)$. Put $v=F'(P)$. A trapped pulse of momentum $p$ has energy $e_j(p)=\max(jp,Lp)$ on route $j=C$ or $R$, where $`L<0<C<R`$. It travels at $j$ for positive momentum and $L$ for negative momentum. The two routes have separately identified return channels of the same speed.

With $`L<v<C`$, the body alone is energetically stable against emitting **any number** of these pulses. At fixed total momentum $P$, the final energy excess obeys

$$
F(P-\textstyle\sum_i p_i)-F(P)+\sum_i e_{j_i}(p_i)
\ \ge\ \sum_i(e_{j_i}(p_i)-v p_i)>0
$$

for any nonzero emission. This is the energy argument behind the [Landau criterion](https://arxiv.org/abs/1701.08686), applied here to a specified transfer set. The empty support is a ground state at its momentum. A prepared pulse or a running clock costs resources. An excited cavity is not assumed to be a thermal equilibrium state.

Use the relative pulse position $y=x-X$ and total momentum $K=P+p$. The canonical one-form becomes $`K\,dX+p\,dy`$. Between the walls the autonomous Hamiltonian is $F(K-p)+e_j(p)$. At either hard wall in $y$, use the opposite relative-velocity root at fixed energy and $K$. This is a reversible billiard with no timed switch. A separate clock can have angle rate $\Omega>0$ from a term $\Omega I$ with conserved positive action $I$. Use a period longer than the comparison window and read elapsed phase at the rear. This clock assumes a common rate within each comparison. No rate matching between laboratories is needed.

## 2. Equal kicks, different transit times

Choose $q>0$ so $`u=F'(P+q)<C`$. At the front the support gains $q$. For each route the required outgoing pulse momentum at the rear and its value on the return leg are

```math
a=\frac{F(P+q)-F(P)}q,\qquad
p_j=q\,\frac{a-L}{j-L},\qquad k_j=p_j-q .
```

Convexity gives $`v<a<u`$, hence $`k_j<0<p_j`$. The balances are $P+p_j=P+q+k_j$ and $F(P)+jp_j=F(P+q)+Lk_j$. Since $`P<K<P+q`$, one has $`L<F'(K)<C`$. The relative Hamiltonian decreases on negative momenta and increases on positive momenta. These are the unique two roots. The rear reflection reverses the front transfer, restoring the state up to translation and elapsed clock phase. No work is left over. The prepared pulse energy and total momentum can differ between the two runs. The same support starts with the same momentum and receives the same kick.

The exact period and displacement above the initial drift are

$$
T_j=d\left(\frac1{j-v}+\frac1{u-L}\right),\qquad
\Delta X_j-vT_j=\frac{(u-v)d}{u-L}.
$$

The displacement correction is identical on the two routes. The measured ratio is

$$
\rho(P,q)=\frac{T_C}{T_R}
=\frac{R-v}{C-v}\frac{C-L+u-v}{R-L+u-v}.
$$

**At fixed kick the ratio strictly increases with initial momentum for every such convex body.** Set $a_1=1/(C-v)$, $a_2=1/(R-v)$ and $b=1/(u-L)$. The partial derivatives of $(a_1+b)/(a_2+b)$ with respect to $v$ and $u$ have respective positive numerators $(a_1-a_2)[a_1a_2+b(a_1+a_2)]$ and $b^2(a_1-a_2)$ over $(a_2+b)^2$. Both velocities increase with $P$.

As $q$ tends to zero this becomes the R150 stationary duration ratio $r(v)$. For $F(P)=P^2/(2M)$ one has the stronger identity

$$
\rho(P,q)=r(v)\frac{1+q/[M(C-L)]}{1+q/[M(R-L)]}.
$$

Thus the recoil factor cancels in the quotient of ratios for equal $q/M$, even without taking a weak-pulse limit. With $L=-4/3$, $C=2/3$, $R=4/3$, $M=9$, $q=d=1$, the two laboratories initially at $v=0$ and $4/9$ measure $38/25$ and $76/25$. The unrecoiling values are $3/2$ and $3$. Both comparisons give a factor of two. This model predicts it for the specified preparations, with no estimate of physical losses or timing resolution.

## 3. Which work condition could distinguish these laboratories?

If both supports, pulses and all resources are restored up to translation, energy conservation forbids positive net work. If the two supports can exchange momentum and **change** their velocities, relative motion itself supplies energy. For two quadratic supports of masses $M_1,M_2$, sharing total momentum and with the same initially empty pulse sector, the greatest possible energy decrease is bounded by

$$
\frac{M_1M_2}{2(M_1+M_2)}(v_1-v_2)^2 .
$$

Complete the square at the common final velocity. The ground-state inequality excludes a cheaper state with additional pulses when that velocity lies between $L$ and $C$. Achieving the bound requires a mechanism to collect the energy. Neither the bound nor availability of that resource diagnoses a third signal speed.

A strictly collinear exchange also has a recoil constraint. While A stays to the left of B, every positive-momentum pulse sent from A to B and every negative-momentum reply decreases A's momentum. A nonempty exchange of only those pulses cannot reset both supports. A reset needs an additional impulse path that must appear in the accounting.

The cavity assumes ideal walls, a preferred medium, rigid translation, prepared trapped signals and a separate clock. It supplies a mechanical cycle with real recoil. It does not derive the material of the walls, a source from the ground state, a nonperturbing memory or the common signal list. The implication excluded here concerns ground-state stability and closed work accounting. Stronger symmetry requirements on how complete experiments are transported between moving laboratories remain separate.
