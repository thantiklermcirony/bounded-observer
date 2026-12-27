[Reading edition](../README.md) · [R304 overview](../R304.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R304/Test.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

# Two tests the packet count cannot replace

Daniel John Murray · R304 · 27 December 2026 UTC · [Guide](README.md) · [Derivation](Echo.md) · [Numerical checks](../../../papers/relay-2026-12-28/Inside-R304/test.py) · [Output](../../../papers/relay-2026-12-28/Inside-R304/test.txt)

The [echo](Echo.md) has two distinct calibration requirements. It must bring the state to the selected subspace and it must bring the **right** state there. A reader can pass the first test exactly and fail the second on every message.

## 1 · A small experiment with three different predictions

In the calibrated 70-state echo let $d=Dx$, $j=Jx$ for a unit input $x$. Their overlap is $1/2$. In the plane with basis $j,f$, where $f$ is the normalized part of $d$ perpendicular to $j$, write $d=(\sqrt q,\sqrt{1-q})$. The calibration gives $q=1/4$. The two reflections on this plane are a sign flip of the first component followed by reflection about $d$. One can test the plane separately using one excitation on two paths, a real rotation preparing $(1/2,\sqrt3/2)$, a path phase, the inverse rotation, a relative phase of $\pi$ on the second path and the original rotation. Inspect the first path.

Before the first sign flip insert a tag that multiplies the off-diagonal entry of the two-path density matrix by $\lambda e^{i\phi}$. A perfect which-path record ignored afterwards gives $\lambda=0$. A pure phase shift has $\lambda=1$. The proposed success probability is

$$
 p=q[(1-2q)^2+4(1-q)^2+4(1-2q)(1-q)\lambda\cos\phi].
$$

Indeed, at the final first path the two contributions from the initial components have amplitudes $\sqrt q(1-2q)$ and $2\sqrt q(1-q)$. Only their cross term depends on the tag.

| Intervention at $q=1/4$ | First-path probability |
|---|---:|
| Leave alternatives coherent | 1 |
| Retain a perfect which-path record | 5/8 |
| Insert an additional phase of $\pi$ with no record | 1/4 |

A randomized phase can also give $5/8$. To claim a retained record one must read the tag on control runs. The corresponding ring intervention distinguishes the **selected packet subspace** from its complement. Counting every individual emission would implement a different operation.

A proposed small test fixes the preparation, phases and analysis before collecting outcomes, interleaves the three settings, counts losses as failures and counts **every** launch. If the independent null success probabilities for the untagged setting are at most $0.635$ including calibration and detection effects, 16 successes in 16 predetermined attempts have probability below $0.000699$. This example has a 14.85% miss chance at independent success probability 0.99. It applies only when the null cap is independently justified. A two-path result would test phase control. It cannot verify the 70-message apparatus, or distinguish the programme from ordinary quantum mechanics.

## 2 · Which part of the device was calibrated?

For a unitary traversal with actual isometry $D'$ and exact inverse, but the originally programmed light space $J$, put $C=J^\dagger D'$. Expanding the echo gives

$$
 Z=D'(I-4C^\dagger C)+2JC,\qquad
 J^\dagger Z=C(3I-4C^\dagger C).
$$

On a right singular vector of $C$ with squared singular value $p$, the probability of reaching the selected space is $p(3-4p)^2$, so failure is $(1-p)(1-4p)^2$. If all such $p$ differ from $1/4$ by at most $\delta$, the worst failure is at most $16\delta^2$. If the traversal is separately characterized and the tilt can be rebuilt, operator error $`\|D'-D\|\le0.015`$ preserves feasibility since $\sqrt{0.265993}-0.015>1/2$.

**A counterexample to certification by the flag.** Change the traversal to act first by an unknown unitary $R$ on the launch labels, with its true inverse on return. Now $D'=DR$, $C=R/2$ and $Z=JR$. Every flag is correct. A cyclic permutation with no fixed point makes every basis label wrong after the original formatter. A diagonal phase can pass every basis check and still corrupt superpositions. The clock profile is unchanged for an ideal implementation of the modified sequence. The problem is present even without noise.

For an exact channel check one can feed one half of a maximally entangled 70-dimensional pair and test the delivered pair against the original entangled state, keeping a trusted phase convention on the other half. Under the assumed deterministic unitary path, the relabeling above then passes with probability $`|\mathrm{Tr}\,R|^2/70^2`$. Unity requires $R$ scalar, by the triangle inequality for its unit eigenvalues. The reference is an additional resource. Passing a finite set of trials cannot prove exact equality.

[Phase drift](Drift.md) asks a different practical question about the reference that the one-way reader must maintain. None of these calculations is experimental data.
