# Can a clock reveal its shape one event at a time?

**Daniel John Murray · Bounded Observer · R387 · Written mathematical argument**

[Returns](Returns.md) · [R386 count law](../Draft-R386/Count.md) · [Exact checks](singles.py)

A chain of twelve events and a three-by-four grid produce the same count distribution from empty under the R386 law. Even repeated readings of their first event can leave the two indistinguishable. Now let the observer choose **which** event to watch on each fresh run. What can those individual traces reveal if the observer never sees a pair?

**Result.** For the families below, the traces determine the entire prerequisite order up to renaming events, including the multiplicities of disconnected components. They also determine the normalized transition strengths by R386 uniqueness. They need not identify which physical label depends on which other label.

## What is supplied

The events form a finite partially ordered set $P$. A record is an ideal, so switching on an event requires all its predecessors. On the orthonormal record basis the Hamiltonian adds or deletes one legal event $x$ with real amplitude $g\sqrt{v_x}$, independent of the other events. There are no diagonal terms. Assume $g>0$, $v_x>0$ and the R386 normalized law

$$
\sum_{\mathrm{addable}} v_x-\sum_{\mathrm{removable}} v_x=m-2|I|,\qquad m=|P|.
$$

We restrict the **event order** to disjoint unions of the following shapes. A disjoint union of event orders gives a product of their record spaces.

* Chains of any positive size.
* Rectangles $[a]\times[b]$ with $2\le a\le b$, ordered coordinatewise, where $`[a]=\{1,\ldots,a\}`$.
* Shifted triangles $1\le i\le j\le q$ with $q\ge4$, also ordered coordinatewise.
* Even diamonds of size $n\ge6$. These are chains with exactly the two middle elements made incomparable.
* $J^2([2]\times[3])$ and $J^3([2]\times[3])$ of sizes 16 and 27. Here $J(Q)$ is the set of all ideals of $Q$ ordered by inclusion, including both extremes.

The size-four diamond is a square. The first three shifted triangles are chains of sizes one and three and a size-six diamond. We count each shape once. The background to these families is [Proctor's Dynkin diagram classification](https://doi.org/10.1016/0001-8708(86)90095-2). [Stanley, after (32)](https://math.mit.edu/~rstan/pubs/pubfiles/78.pdf) describes the related vertex labelling equation. The proof takes this explicit list as a hypothesis and uses no exhaustiveness claim.

Each trial starts empty, evolves freely, then measures whether one chosen event has occurred. Repeating trials gives the marginal $f_x(p)$, where $p=\sin^2(gt)$. The data are the multiset of these functions, one per event. We assume exact probabilities, consistent addressing across times and access to every event in separate trials. The common parameter can also be read from $\sum_x f_x(p)=mp$.

## What a single trace says

Disconnected components evolve independently. Holding all but one component empty shows its imbalance is a constant minus twice its local count. The terminating ladder argument of R386 fixes the constant to its size $n$. It suffices to work within one component.

For an ideal $I$ of size $k$, let $e(I)$ count its legal addition orders. With $X$ the raising operator in units of $g$, the coefficient of $I$ in $X^k|\emptyset\rangle$ is $e(I)\prod_{x\in I}\sqrt{v_x}$. The squared norm of that vector is $(k!)^2\binom nk$ by the ladder relations. The empty start puts binomial probability on each rank and stays in the span of these vectors. Thus

$$
\Pr_p(I)=\frac{e(I)^2}{(k!)^2}\prod_{x\in I}v_x\ p^k(1-p)^{n-k}.
$$

All coefficients here are positive. The smallest ideal containing $x$ is its down-set. The largest ideal missing $x$ is the complement of its up-set. Summing the displayed probabilities and taking the first nonzero powers therefore gives

```math
d=\mathrm{ord}_{p=0} f_x=|\downarrow x|,\qquad
u=\mathrm{ord}_{p=1}(1-f_x)=|\uparrow x|.
```

Both sets include $x$. We retain $(d,u)$ and just one more number, $T=4[p^2]f_x$ when $d=2$, with $T=0$ otherwise. The bracket denotes a polynomial coefficient at zero. Every trace has degree at most $m$ and endpoint values zero and one. Thus $m-1$ distinct interior parameter values suffice with exact data. This interpolation argument gives no noise tolerance.

## Recovering the components

Each listed component has one least event. It gives $(d,u)=(1,n)$ and no other event has $d=1$. This identifies the multiset of component sizes immediately. Process sizes in descending order, subtracting all signatures of each recovered shape with its multiplicity.

### First remove the nonsquare rectangles of size $n$

For a rectangle $`2\le a<b`$ with $ab=n$, look for the signature of $(1,2)$. The only two events in its down-set must occur in a fixed order. By the R386 rectangular weights they have normalized strengths $n$ and $(a+1)(b-1)$. Hence

$$
d=2,\qquad u=a(b-1),\qquad T=n(a+1)(b-1).
$$

Why can we count copies without knowing which component owns a trace? In any rectangle with a second event, orient the rectangle so this event is $(1,2)$ and call the number of rows $r$. The other side has length $1+u/r$. The same formula gives

$$
\frac{T}{u}=u+1+r+\frac{u}{r}.
$$

This equation holds also for all the listed shapes with a unique second event, taking $r=1$. Indeed that event lies below all remaining events, so its component has size $u+1$. The least event has weight $u+1$ by the empty law. The singleton law then sets the second weight to $2u$, giving $T=2u(u+1)$.

For the target signature, $r+u/r=a+(b-1)$, so $(r-a)(r-(b-1))=0$. Either the source is the intended rectangle or it has size $u+b-1\ge u+a=n$. Equality gives the same orientation. Larger sizes have already been subtracted. There is exactly one matching event per target rectangle, since its other second event has a different $u$. This determines each nonsquare multiplicity. All signatures to subtract are known from the order and the formula above.

### Then distinguish the remaining shapes of that size

An event with $d+u=n+1$ is comparable to every event of its size-$`n`$ component. A smaller component cannot produce this sum. Call such a position universal. For $n\ge2$, consider only positions $k=d\le\lfloor n/2\rfloor$. In each remaining shape the universal positions in this range are precisely $1,\ldots,h$.

| Shape | $h$ |
| --- | ---: |
| Chain | $\lfloor n/2\rfloor$ |
| Square | $1$ |
| Shifted triangle | $2$ |
| Even diamond | $n/2-1$ |
| Size 16 exceptional order | $3$ |
| Size 27 exceptional order | $4$ |

The chain and diamond entries follow by construction. In a square the two opposite off-diagonal corners together exclude every element except the least and greatest from being universal. In the shifted triangle any interior event $`1<i\le j<q`$ is incomparable with $(1,q)$. The first row from column three onwards is incomparable with $(2,2)$. The last column up to row $q-2$ is incomparable with $(q-1,q-1)$. The four universal events left have positions $1,2,n-1,n$.

For the exceptional entries, successive applications of $J$ to the two-by-three rectangle give the following counts of ideals by size, starting with size zero.

| Iteration | Counts |
| --- | --- |
| 1 | 1, 1, 2, 2, 2, 1, 1 |
| 2 | 1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1 |
| 3 | 1, 1, 1, 1, 2, 2, 2, 2, 3, 2, 2, 2, 2, 1, 1, 1, 1 |

These small lists can be generated by visiting events in prerequisite order, starting with the empty record, and adjoining a copy of each existing record that can take the next event, with that event added. For the next iteration order the records by inclusion. A singleton rank in $J(Q)$ is exactly a universal element, since any ideal extends and shrinks one event at a time to every other rank. The two exceptional orders therefore have universal positions $1,2,3,14,15,16$ and $1,2,3,4,24,25,26,27$ respectively.

For fixed $n$ the available $h$ values are distinct. At sizes 16 and 27 the exceptional values differ from all alternatives. At size six the overlapping triangle name was already removed. Count signatures with $(d,u)=(h,n+1-h)$ starting with the largest available $h$. Each remaining component with that value contributes one, and shorter prefixes contribute none. Subtract the recovered shape and continue. Size one is immediate. This proves reconstruction, including for mixtures and repeated copies.

## Two limits on the conclusion

**A fixed sensor.** In a connected component, occupancy of a universal event at position $k$ is exactly the indicator that the count is at least $k$. For instance the first event of either a two-by-six or a three-by-four rectangle has probability $1-(1-p)^{12}$. The two orders differ, with respectively two and three mutually incomparable events possible at most. Even an adaptive sequence of ideal projective count and first-event readings, interspersed with free evolution from empty, cannot distinguish them. Those projectors preserve the same normalized ladder subspace, where their matrices and the free generator coincide in the rank basis for equal size and rate.

**Physical labels.** Compare two disjoint chains $`A<C,\ B<D`$ with $`A<D,\ B<C`$. Both yield $2p-p^2$ at labels $A,B$ and $p^2$ at $C,D$ throughout. Yet $C$ without $A$ has zero probability in the first order and probability $p^2(1-p)^2$ in the second. The missing association is a real difference in joint predictions. A protocol measuring two labels in sequence on the same preparation would supply different data.

## Check

Run `python singles.py` with Python 3.10 or later. It solves the normalized strengths by rational elimination, enumerates ideals and legal addition orders, forms the individual probability polynomials and checks the reconstruction. The finite checks cover all 66 listed shapes through size 27, all 2,211 unordered pairs with repetition and one mixture of 132 components containing 2,085 events. The product tests combine separately computed marginal signatures by independence. They do not simulate a 2,085-event state vector. The two ambiguities are also checked. These are model calculations and a written proof, with no empirical or formal verification claimed.
