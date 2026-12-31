# How many active questions pay for the full response?

**Bounded Observer R529 · Paper proof for review**  
[Three-site comparison](Three.md) · [Offset data](Offset.md) · [Response score](Two.md)

One comparison identifies a shared word. A second asks what the readers can do with it. For an $n$-bit word, **$n+1$ suitably chosen active masks suffice** to force the full ideal storage cost. With fewer masks there is always some nonzero word that can escape this cost if the sign convention is unknown. At imperfect active scores, a sorting rule gives the exact minimum reader dimensions.

Throughout, use the three-site model of [Three](Three.md) with **perfect additive score** $\beta=1$. This is a population hypothesis. The offset test still uses all uniform mask pairs. We count distinct mask choices in the *active* comparison only. The reference must use the same instrument on a given mask in both comparisons.

## 1. The additive check already makes each local table readable

Use a purification $\psi$ and common local reflection dilations of all the sign measurements. Since the average product at offset zero is one and every pair occurs with positive probability,

$$
A_{s+t} B_s C_t\psi=\psi
\quad\text{for all }s,t\in\mathbb F_2^n.
$$

Every reflection preserves its local occupied support. For example $A_r\psi=B_{r+t}C_t\psi$ replaces its action by an operation entirely on the other side of the local Schmidt cut. Comparing Schmidt components gives the claim. Thus restricting to occupied supports costs no extra dimension, even when the original measurements were general binary effects.

For a **common** $t$, move the two reference actions to the other sites in reverse order. Then

$$
A_r A_s\psi=B_{s+t}C_t B_{r+t}C_t\psi=B_{s+t}B_{r+t}\psi.
$$

For $A_s A_r\psi$ use the common index $t'=r+s+t$. This gives $B_{r+t'}B_{s+t'}\psi=B_{s+t}B_{r+t}\psi$ in exactly the same order. Hence the reference signs commute on their occupied support. The equation for triples whose masks sum to zero is symmetric in the sites, so the same proof works at both helpers.

Consequently one can simultaneously read all the local signs in this comparison. On each joint table of positive weight, write their values as $a_u,b_s,c_t$. Then $a_{s+t}=b_s c_t$. Taking $s=0$ and $t=0$ in turn gives $a_0 a_{s+t}=(a_0 a_s)(a_0 a_t)$. A character on this binary group is determined by its values on the unit masks. Thus for one common word $x$,

$$
a_u=\lambda_A\chi_x(u),\quad b_u=\lambda_B\chi_x(u),\quad
c_u=\lambda_C\chi_x(u),\quad
\lambda_A\lambda_B\lambda_C=1,\qquad
\chi_x(u)=(-1)^{x\cdot u}.
$$

Each site can recover $x$ by comparing its own signs with its own zero-mask answer. The intercepts $\lambda_i$ may differ. The product at offset $v$ is $\chi_x(v)$, so the inverse transform of $F$ gives the distribution $p_x$. Write $`X=\{x:p_x>0\}`$ and $D=|X|$. The word labels occupy orthogonal local sectors, giving at least $D$ dimensions at each site.

## 2. Exact cost under a budget for missed responses

Choose a nonempty active mask set $M$ with positive weights $w_u$ summing to one. Let $\bar\Delta=\sum_{u\in M}w_u\Delta_u$ in the score units of [Three](Three.md). Put

```math
g=3\sqrt3-4,\qquad
c_x=\min\big\{\Pr_w[\chi_x(u)=+1],\Pr_w[\chi_x(u)=-1]\big\}.
```

The cheapest possible intercept makes the reference answer negative on a fraction $c_x$ of active queries for that word. Sort the $D$ numbers $p_x c_x$ for $x\in X$ into increasing order $q_1\le\cdots\le q_D$. For any budget $L\ge0$ define

```math
m(L)=\max\{m\in\{0,\ldots,D\}:g\sum_{j=1}^{m}q_j\le L\}.
```

**Theorem.** Given the offset response, $\beta=1$ and $\bar\Delta\le L$, the simultaneously attainable minimum local dimensions are

$$
\boxed{d_A=D,\qquad d_B=d_C=2D-m(L).}
$$

The minimization allows free choice of intercepts. Individual sign frequencies and individual active deficits, if also fixed, can impose further costs.

**Lower bound.** Let $T$ consist of the words for which at least one reader's local word sector has rank one. Condition on the reference table $(x,\lambda_A)$. This refines the reference sign on every active mask and leaves the conditional readers in their respective word sectors. The refinement is legitimate even with coherence across tables, since the reference is traced out and the measured sign is diagonal in this decomposition. The edge questions are independent of this conditional state.

For $x\in T$ the conditional reader state is product, since one local factor has dimension one. On a positive reference answer the ceiling is 6. On a negative answer the quantum ceiling is $3\sqrt3$ and the product ceiling is 4. Indeed the six required edge signs multiply to minus one while any deterministic assignment multiplies to plus one. One failed edge suffices, for instance with local sign lists $(+,-,+)$ on both readers. Randomization cannot improve that ceiling. Hence each negative answer in such a sector costs at least $g$. All other deficits are nonnegative. Either choice of reference intercept costs at least $g c_x$ on average in that word. Thus

$$
g\sum_{x\in T}p_x c_x\le\bar\Delta\le L.
$$

Sorting gives $|T|\le m(L)$. Each reader needs at least one dimension per word in $T$ and at least two per other word.

**Attainment.** Share orthogonal labels with law $p$. For every word choose $\lambda_A(x)$ giving the cheaper negative frequency, and take $\lambda_B(x)=\lambda_A(x)$ and $\lambda_C(x)=+1$. The additive comparison uses the three character tables in section 1, so all offset statistics are preserved. Give the $m(L)$ cheapest labels one product line per reader. Give each remaining label one Bell pair between the readers. On an active query both readers infer the reference sign from the label and the mask. For a positive answer both output plus. For a negative answer they use the optimal classical assignment on a product line or the optimal chained strategy on a Bell pair. This realizes precisely the stated dimensions, with mean deficit $g\sum_{j\le m(L)}q_j$. Only one edge is tested on each preparation.

For uniform words and uniform active masks over all $N=2^n$ possibilities, $c_0=0$ and $c_x=1/2$ otherwise. Thus the reader minimum is

```math
\max\left\{N,\,2N-1-\left\lfloor 2NL/g\right\rfloor\right\}.
```

## 3. The sharp mask count at perfection

Let $L=0$. A word avoids the extra reader dimension precisely when its character is constant on $M$, allowing a sign convention that makes every active answer positive. For any $u_0\in M$ let

```math
V=\mathrm{span}_{\mathbb F_2}\{u+u_0:u\in M\},\qquad
Z=X\cap V^\perp .
```

Here the annihilator $V^\perp$ consists of the binary linear functionals vanishing on $V$. No spatial geometry is used. Constancy is equivalent to $x\in Z$. The reader minimum is $2D-|Z|$. With uniform words and affine rank $r=\dim V$ this becomes $2N-2^{n-r}$.

If $M$ affinely spans the mask group, $Z$ contains only the zero word when present. The choice $0,e_1,\ldots,e_n$ suffices. With at most $n$ masks, $`r<n`$ and some nonzero $x$ escapes. Choosing its intercept to cancel its constant sign attains that saving. This proves sharpness for full support, or for a guarantee independent of the unknown support. A restricted support can require fewer masks.

At zero deficit even **one** active mask $u_0$ makes the reference intercept jointly recoverable with $x$ at both readers. By [Two](Two.md) each has a local projection predicting $a_{u_0}$ perfectly. Its reflection agrees on $\psi$ with $A_{u_0}$, while each local word projection agrees on $\psi$ with the corresponding reference word projection. Moving both actions to the reference in reverse order proves commutation on the reader support, since the reference projections commute. Each reader recovers $\lambda_A=a_{u_0}\chi_x(u_0)$. This recovers the full reference table even if many untested masks would have required additional resources for the active response.

In every word outside $Z$ some active mask has negative sign for each possible intercept. The extraction and entropy argument of [Three](Three.md) therefore gives the sharp minimum total correlation in bits

$$
2H(p)+2\sum_{x\notin Z}p_x .
$$

The construction in section 2 attains it. For $n=3$ with uniform words, four affinely spanning masks already force dimensions **8, 15, 15** and **7.75 bits** of total correlation.

### One fair active mask

A single active mask with unconstrained sign frequency can always be made positive on every word. Suppose instead the reference is observed to answer negatively with probability exactly $1/2$ on that mask, with $\Delta_{u_0}=0$ and eight equiprobable words. At least four word sectors must have some negative weight. Each such sector needs at least two dimensions on both readers by the product ceiling. This gives **8, 12, 12**. For equality, select four words and choose their intercepts to give a negative answer, selecting the opposite answer on the others. Use one Bell pair in each selected sector and product lines elsewhere, with the same intercept conventions for the additive check as in section 2. The total correlation minimum is seven bits by conditioning on the full common reference table.

These statements concern exact population constraints. The [finite trial](Trial.md) uses one active mask with an unknown sign frequency and permits imperfect additive scores. Its decision rule cannot claim any of these exact minima from finite samples.
