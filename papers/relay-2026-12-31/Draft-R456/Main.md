# A record has a different cost when the store is local

**Daniel John Murray · Bounded Observer R456 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Starting point](../Draft-R455/Stream.md) · [Spectral theorem](Edges.md) · [Sharp examples](Build.md) · [Prior work](Context.md)

A finite device turns uniform independent inputs into a prescribed biased stream. The inputs lose entropy. At minimum memory cost there is just enough internal space to take that entropy. The final store must therefore look nearly maximally mixed in entropy per site. Where is the energy of that state inside the available energy range? This depends on how the physical parts of the store interact.

![Energy costs and a finite event test](Cost.svg)

## 1 · The comparison

Keep the [R455 stream contract](../Draft-R455/Stream.md). A finite source $B$ starts independently of $N$ uniform $d$-level systems and transforms them by a unitary commuting with
$$
 H_B+\sum_{i=1}^N C_i,\qquad C=\mathrm{diag}(e_j).
$$
Let $\eta$ be the actual total variation distance between the full word distribution and the independent law $p^{\otimes N}$. A quantum trace distance guarantee suffices. All logs are natural unless indicated. Put
$$
 D=\log d-H(p),\qquad a=\sum_j e_j(p_j-1/d),\qquad
 L=\max_j e_j-\min_j e_j .
$$
The total gain $\Delta$ of the ports satisfies $|\Delta-Na|\le N L\eta$. Include every private degree of freedom in the dimension $m$, including unused states. Write $w=\lambda_{\max}-\lambda_{\min}$ for the full width of the **free** source Hamiltonian and $\mu=\mathrm{tr}(H_B)/m$. Denote its initial ergotropy by $\mathcal E_B$, the maximum energy extractable by a unitary on the source.

Which storage Hamiltonians are possible? Which gates can operate them? The lower bounds allow even unrestricted energy-preserving gates. The upper examples state the required gates separately.

## 2 · Result at the minimum memory rate

Assume $a\ne0$, $\eta\to0$ and $\log m=ND+o(N)$. The private space is a tensor product of sites of dimensions $2\le d_i\le q$, with $q$ fixed. $H_B$ is a sum of one-site and two-site terms on a bipartite graph. An open line is an example. Write

```math
 b_i=\inf_{F=F^\dagger}\|H_B-I_i\otimes F\|,\quad
 B_2=\sum_i b_i^2,\quad \bar b=\frac1n\sum_i b_i,
```

where $n$ is the number of private sites. These are the [R454 contact parameters](../Draft-R454/Speed.md) applied inside the source. Assume $B_2=O(N)$, as for a line with bounded local terms at the stated memory rate. Then

```math
 \boxed{\liminf\frac wN\ge\frac{q^2}{q^2-1}|a|,\qquad
 \liminf\frac{\mathcal E_B}N\ge\frac{q^2}{q^2-1}[a]_+.}
```

For one-site terms only replace $q^2$ by $q$. Both constants are sharp over families with freely chosen bounded local scales, as [the constructions](Build.md) show. More precisely the [edge proof](Edges.md) permits replacing $q^2$ by the largest dimension of an allowed term's support.

For two-state sites and a unit gap, the 75–25 stream favouring the high output requires $D/\log 2\simeq0.188722$ bits per output. At this memory rate the minimum initial extractable energy and width per output are each $1/2$ for one-site energy terms, $1/3$ for a line and $1/4$ for the unrestricted R455 store. The three cases have the **same** prescribed output. Energy per site is bounded in each design. Fixing a particular small maximum local gap can force extra memory as well.

## 3 · How much of the store can remain unused?

Write $\rho_i,\rho_f$ for the initial and final source states. Use $S$ for von Neumann entropy. Set
$$
 s=\log m-ND+h_2(\eta)+N\eta\log d
$$
where $h_2$ is binary entropy in nats. Then
$$
 S(\rho_i)+\log m-S(\rho_f)\le s.
$$
Indeed the initial joint entropy is $N\log d+S(\rho_i)$. The final output entropy is at most that of its basis readings because dephasing is an average of unitaries. Couple those readings to the target with mismatch probability $\eta$. The mismatch flag costs at most $h_2(\eta)$ and specifying the word after a mismatch costs at most $N\log d$. Apply subadditivity and unitary invariance. This argument needs neither an uncorrelated final state nor a pure launch.

By the [quantum transport estimate](Context.md), for any state $\rho$,
$$
 |\mathrm{tr}(H_B\rho)-\mu|\le\sqrt{2B_2(\log m-S(\rho))}.
$$
To see it, interpolate from the uniform state to $\rho$ by taking the first $j$ sites in their joint marginal, independently uniform elsewhere. Each consecutive difference vanishes under trace over site $j$. Its pairing with $H_B$ therefore costs at most $b_j$ times its trace norm. Quantum Pinsker bounds the squared trace norm by twice the relative entropy between those consecutive states in that order, new relative to old. These relative entropies telescope to $\log m-S(\rho)$. Apply Cauchy-Schwarz.

In particular the final mean energy is within $t=\sqrt{2B_2 s}$ of $\mu$. Near-maximal entropy per site is sufficient. The full final state need not be close to the uniform state in trace norm.

## 4 · The bottom of a mixed launch's orbit

The minimum mean energy on the unitary orbit of $\rho_i$ can exceed $\lambda_{\min}$. Here the excess is at most
$$
 4\bar b\left(1+S(\rho_i)/\log 2\right).
$$
Order the energies increasingly. Depolarize the $k$ sites of smallest contact of $H_B$ by normalized partial trace with identity restored. For site $j$ the change in operator norm is at most $2 b_j$ by subtracting an optimal term omitting it and using contractivity. For multiple sites telescope the commuting contractive maps. The sum of the smallest $k$ contacts is at most $k$ times their overall mean. The new Hamiltonian has ground multiplicity at least $2^k$ and norm distance at most $2k\bar b$ from the old one. By eigenvalue perturbation, its ground level and each of the first $2^k$ old levels differ by at most $2k\bar b$. Thus the $`l`$th old energy is at most $\lambda_{\min}+4\bar b\lceil\log_2 l\rceil$. If this many sites are unavailable, depolarizing every site gives the same estimate.

Pair these levels with the decreasing eigenvalues $r_l$ of $\rho_i$. Since $r_l\le1/l$, the mean of $\log l$ is at most $S(\rho_i)$. This proves the stated orbit estimate, including highly mixed states with small probability on many directions.

## 5 · A finite certificate

Suppose both distances from $\mu$ to the spectral ends are at least $c w$. For a line use $c=1/q^2$ by [Edges](Edges.md). Then
$$
 \boxed{N(|a|-L\eta)\le(1-c)w+t,}
$$
$$
 \boxed{\mathcal E_B\ge N(a-L\eta)+cw-t-4\bar b(1+s/\log 2).}
$$
For the first inequality use $|\Delta|$ and the fact that no initial mean lies farther than $(1-c)w$ from $\mu$. For the second use the lower estimate $\mu-t+\Delta$ for the initial mean and subtract the orbit upper estimate. The orbit correction may be omitted for a pure launch, whose minimum energy equals the ground energy.

At minimum memory $s=o(N)$ and $n=\Theta(N)$ since $`0<D`$, $2\le d_i\le q$. Thus $t=o(N)$ and $\bar b\le\sqrt{B_2/n}=O(1)$, giving an orbit correction of $o(N)$ as well. Divide by $N$, apply the width estimate in the second inequality for $a>0$ and use nonnegativity for $a<0$. These are the bounds in section 2. [A stronger failure test](Reject.md) shows that a fixed width shortfall drives the entire word distribution to maximal error.

## 6 · What a record can tell us about its substrate

At minimum memory, a stream with positive gain cannot take its full required energy from a local battery whose energy range is only that gain. Some of that range must remain below its final mean. The [graph extension](Colour.md) rules out simultaneous R455 optima for any bounded number of colours, even with many neighbours. In contrast a dense pair interaction attains the old rates with bounded contact at each site. The result needs a quantitative account of the storage available, the energy ordering and the initial independence. Stream frequencies alone cannot reveal a spatial geometry.

The [gate construction](Operate.md) separates a scheduled bounded-range implementation from a constant generator. The lower proof constrains both. [Cells](Cells.md) studies the cost of fixing a finite cell energy ceiling. The [earlier clock](../Draft-R455/Clock.md) alone cannot establish a nearest-neighbour autonomous implementation on an array of bounded sites. No universal physical law has been inferred from the imposed quantum evolution.
