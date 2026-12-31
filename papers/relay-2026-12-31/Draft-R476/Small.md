# Reading a stored phase by the same motion

**R476 · [Guide](README.md) · [Exact propagation](small.py) · [Transcript](small.txt)**

The [R475 pair](../Draft-R475/Main.md) was read by granting a comparison of two signs. Here the final test can be a carrier position or **one ordinary sign**. The price is a new probe prepared coherently on both sides of the pair. A probe confined to just one suitable side lacks this resource.

All examples use the unchanged [R474 step](../Draft-R474/Main.md), including $T_1=T_2=I$, $\cos\mu=2/3$, the forward flip on departure and the reverse flip on arrival. There is no control between launch and a single read. Every example is a model calculation.

## 1. The first visible difference

Number the two detector bonds 0 and 1 in order of travel. Write $A=|+-\rangle$, $B=|-+\rangle$ and $\psi_\eta=(A+\eta B)/\sqrt2$ for the symmetric and antisymmetric choices $\eta=\pm1$. Assume other cells have definite common signs or blanks. For a ring of at least seven sites, a product probe with arbitrary position and internal state cannot reveal $\eta$ through any joint observation of position and sign labels after zero, one or two free ticks. The internal spin and route are discarded.

To see this, a phase-dependent term needs two paths ending at the same site with equal final signs. Across those paths, each of the two detector bonds must occur an odd number of times in total. Every hop uses route 3. Its spin in the $\Gamma_3$ basis is reversed by $\chi$ and unaffected by the route coin. Two consecutive hops in the same direction are therefore zero. In two ticks any surviving path either stays put, backtracks with no net flips, or crosses exactly one bond. Only a pair arriving at site 1 from sites 0 and 2 can interfere.

At the first tick the two arrivals have opposite spins. At the second, remove the common final unitary route coin when computing the overlap. A fresh hop resides on route 3, with its prescribed outgoing spin. A prior arrival that waits has only the identity contribution on route 3, again with the opposite spin to a fresh arrival from the other side. For two prior arrivals that both wait, the waiting map before the common coin is $I+i S_{\rm stay}$ up to normalization. Its squared norm operator is $I+S_{\rm stay}^2$, diagonal in routes and scalar on spin, because the local involutions are retained except for the omitted moving block. The prior spin overlap remains zero. This covers arbitrary superpositions, hence mixtures, in the initial probe. An intermediate spin measurement or a different interaction changes the question.

Now work in the conserved positive spin sector of [the transfer reduction](../Draft-R474/Resonance.md). Use the fresh carrier
$$
 \frac{|0,3,\uparrow\rangle+h|2,3,\downarrow\rangle}{\sqrt2},
 \qquad h=\pm1,
$$
where the labels denote position, route and $\Gamma_3$ sign. Let cell 2 be blank. At $h=1$ the probability of finding the carrier at site 1 is

| Tick | Symmetric | Antisymmetric |
|---|---:|---:|
| 1 | $1/2$ | $1/2$ |
| 2 | $57/64$ | $57/64$ |
| 3 | $10041/16384$ | $9529/16384$ |
| 4 | $1792271/4718592$ | $135255/524288$ |

The tick-three difference is exactly $1/32$. These rational values follow by four steps of the integer recurrence below. The answer does not use a fresh visit to the source in cell 3. Indeed, during tick one each component either stays or moves towards site 1. The earliest visit to site 3 or site $-1$ is at tick two. Returning from either site to 1 by tick four would require two consecutive hops in the same direction. The entire site-1 probability through tick four thus depends only on the local state of cells 0, 1 and 2.

## 2. Applied to the actual finite record

At any chosen free tick in the R475 pair window discard the previous carrier and insert the independent fresh one above. The cells are left in their reduced state. This substitution and the known launch phase are additional resources. The source remains in place. No exchange measurement is made.

Let $E_h$ be the site-1 effect on the $A,B$ subspace. Left and right launch components starting with the same detector pattern have different conserved sectors, since a third active bond is present. Launch components from opposite sides with opposite patterns match. Equivalently the two routes to the middle flip different detector bonds. Thus $E_h$ has the same diagonal for both values of $h$, with off-diagonal $h c$ for $`c=(E_1)_{AB}`$. The real part of $c$ is half the difference of the table columns. Replacing $\eta$ by $-i$ and $i$ and taking half the probability difference gives $`\mathrm{Im}\, c`$. It is zero at tick three and $\sqrt5/12288$ at tick four.

The old carrier position and the source distinguish the two sheets when traced out. On each fixed position and sheet, the detector alternatives are either both antiparallel or both parallel. The reduced pair therefore has no cross terms between those two subspaces. Let $\rho$ be its unnormalized antiparallel block, $`X=2\mathrm{Re}\,\rho_{AB}`$, $`Y=2\mathrm{Im}\,\rho_{AB}`$. For target parity $\eta$ the [R475 finite bounds](../Draft-R475/Finite.md) give

```math
 1-\mathrm{tr}\,\rho<4\times10^{-6},\qquad
 \frac{\mathrm{tr}\,\rho+\eta X}{2}>0.99801183 .
```

The first follows from the separate bound on failing to return. The second uses the guarded joint probability, which already requires the intended Bell state on the restored interval. Consequently $\eta X>0.996$ and $|Y|<0.09$ by positivity.

Take $h$ uniformly at preparation and keep it for the decision. If the carrier is at 1, declare $\eta=h$. Otherwise declare $\eta=-h$. The original source sign is $-\eta$. The two launch settings cancel the common diagonal bias. Averaging over $h$, the success probability **for either original source** is at least

```math
 1/2+0.996\mathrm{Re}\,c-0.09|\mathrm{Im}\,c|-4\times10^{-6}.
```

The last allowance charges the small parallel block pessimistically. This gives **above 51.55% at tick three** and **above 56.06% at tick four**. The ticks are counted from the second launch. These modest advantages concern one use of the actual R475 record. Repeating this probe on the same pair need not preserve it.

## 3. Two higher-contrast designs in a separate small ring

Prepare the **ideal** $\psi_\eta$ in a 19-site ring. The only other nonzero cell is a positive sign at site 10. The two launch arms occupy sites $11,\ldots,18,0$ and $2,\ldots,10$. Their relative phase is fixed, independent of $\eta$. The [calculation](small.py) lists every amplitude as small Gaussian integers, normalized together. Each design uses its own initial pulse.

| Read | Decision for symmetric | One chosen tick in | Lower bound, both inputs |
|---|---|---|---:|
| Carrier position | In $11,\ldots,18,0$ | 114–133 | 95.16% |
| Sign of the first detector | Positive | 190–250 | 90.57% |

These windows certify each individual read time. The second experiment converts a phase into a population of an existing cell. It can change the stored pair. Neither result asserts repeated noninvasive reads, permanent storage or the same accuracy on the longer R475 ring.

For design, regard each arm as a vector of position and coin amplitudes. For an output projector $P$, let $L_q,R_q$ be the two arm-to-output maps including the free evolution in orbit $q$ and projection by $P$. For arms of equal incident weight with unit vectors $x,y$, the probability difference for the two phases is $`\mathrm{Re}\,\langle x,\sum_q L_q^\dagger R_q y\rangle`$. The top singular vectors at a selected tick therefore give a useful initial pulse. We approximated each vector by one or two separable profiles and rounded the coefficients. The [finite certificate](small.txt) uses the listed integers directly and makes no optimality claim.

## 4. How the exact replay works

For each initial detector sign $q$, use the R474 doubled orbit through the word $(q,-q,0,\ldots)$ with one further positive or negative sign at $m$. On the left arc a physical launch at $z>m$ belongs at lifted coordinate $N+z$ and a launch at zero belongs at zero. On the right arc $2\le z\le m$ it belongs at lifted coordinate $z$ in the orbit with the **opposite** initial detector sign. These two orbits are disjoint. Thus a product of the carrier with $(A+\eta B)/\sqrt2$ assigns relative coefficients $(1,\eta)$ and $(\eta,1)$ to the two arms across the two orbits. Actual signs at the output are reconstructed from the sheet and the crossed prefix.

Use the basis ordered by routes 0 through 4 and within each route by up then down. Put $a=(2,1,1,1,1)^t$. With a common denominator of 24 per step, the numerator update is
$$
 y=3w+i(3S)w,\qquad w_{\rm next}=4y+i(4I-aa^t)y .
$$
Here $3S$ has entries in the integer ring generated by $\sqrt5$. The program propagates real and imaginary coefficients of $1,\sqrt5$ separately with unbounded integers. It checks the full starting norm times $24^{2t}$ at every reported tick. Probabilities are evaluated as $x+y\sqrt5$ with rational coefficients, rounded down using the adjacent integer square-root bounds at scale $10^{24}$. No eigensolver or approximate trajectory is required for replay.
