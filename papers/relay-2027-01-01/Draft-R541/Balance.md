# Protecting the count without distorting the sample

**Daniel John Murray · Bounded Observer R541 · Paper theorem and proposed experiment**

[Selection theorem](Motion.md) · [Count register](Record.md) · [Code](balance.py) · [Results](balance.txt) · [Formal components](Selection.lean)

A reader can have the right list and the wrong count. We want the lowest energy to favor correct counts, while keeping all lists equally likely at **each** stationary energy, even in a faulty sector. These demands compete. Within the ring architecture they select two angles when the two energy margins are valued equally.

## 1. The failed design

In [Record](Record.md) the pointer error is an offset $b$ conserved around an odd cycle of $M$ lists. Accurate counts have $b=0$. A natural choice adds a positive diagonal energy cost to every wrong offset at one reference list.

With a simple flat lowest mode, this does raise the lowest energy of every wrong sector. Equality would require a lowest vector vanishing at the reference, which is impossible. But the added term changes one diagonal entry. If every stationary vector in that sector still read uniformly, the diagonal of its generator would be constant by the first-moment argument of [Motion](Motion.md). This design sacrifices exactly the property needed for the one-reference check. The [numerical controls](balance.txt) retain this failure.

## 2. A phase on just one connection

Use the same scalar strength $w>0$ and common on-site term in every sector. On crossing the reference edge, compute whether the display agrees with the reference count in the local coordinates on that side. Apply a phase conditional on agreement, in addition to the reversible pointer update. The reverse edge is the adjoint. In decoded coordinates this chooses one full-turn phase for the correct sector and another for every wrong sector. No other dependence on offset is required.

Write $\theta$ for a full-turn phase angle and $d\in[0,\pi]$ for its angular distance from $\pi$ modulo $2\pi$. For odd $M\ge3$, after subtracting the common on-site energy, the levels are

$$
 E_j(d)=2w\cos\left(\frac{2\pi j+\pi-d}{M}\right).
$$

Reversing the orientation preserves this spectrum. For $`0<d<\pi`$, every stationary read is uniform in that sector. Its lowest energy and minimum pairwise separation are

$$
 E_0^{\min}(d)=-2w\cos(d/M),\qquad
 G(d)=4w\sin(\pi/M)\sin\left(\frac{\min(d,\pi-d)}M\right).
$$

For the first identity, find the angle closest to $\pi$. For the second, the absolute difference of energies at $i,j$ factors into $4w$ times the absolute sines at the half difference and half sum of their angles. The first has minimum $\sin(\pi/M)$ for neighbors. For neighboring indices the sums cover all residues modulo $M$ because $M$ is odd. Thus the smallest second sine can be attained at the same time.

## 3. Optimizing the weaker margin

Let $d_g,d_b$ describe a good and a bad counter. The energy preference for correct counting is

$$
 B=2w\big(\cos(d_g/M)-\cos(d_b/M)\big).
$$

Require $`0<d_g<d_b<\pi`$. Maximize the smaller of $B,G(d_g),G(d_b)$. Equal weighting and common edge strength are explicit design choices. $G$ concerns separation **within** an offset sector, which controls the stationarity estimate in [Record](Record.md). This objective makes no assumption about a device's temperature.

Set $\alpha=\min(d_g,\pi-d_b)$. Then $0<\alpha<\pi/2$. The weaker within-sector separation is $4w\sin(\pi/M)\sin(\alpha/M)$. At fixed $\alpha$ the largest $B$ occurs only for $d_g=\alpha,d_b=\pi-\alpha$. Its value is $4w\sin(\pi/(2M))\sin((\pi/2-\alpha)/M)$. The first margin strictly increases with $\alpha$ and the second strictly decreases. The crossing is the unique optimum in distances. If several faulty sectors choose different phases the same upper bound applies to each, forcing the same bad distance at equality.

With $u=\pi/(2M)$ and $v=\alpha/M$, the equality reads $2\cos u\sin v=\sin(u-v)$. Hence

```math
 \boxed{\alpha_*=M\arctan\left(\frac{\tan(\pi/(2M))}{3}\right)},
 \qquad
 \boxed{G_*=4w\sin(\pi/M)\sin(\alpha_*/M)}.
```

Choose return angles $`\pi-\alpha_*`$ for correct counts and $`\alpha_*`$ for incorrect counts. Independent reversals are immaterial to the two margins. The coefficient three comes from balancing these two trigonometric expressions. It carries no claim about spatial dimensionality. The [Lean result two_prices](Selection.lean) verifies the algebraic maximization after the angle reduction.

| Lists | $`\alpha_*`$ in radians | $`G_*/w`$ |
|---:|---:|---:|
| 3 | 0.570376810 | 0.654653671 |
| 715 | 0.523599524 | 0.000012870505 |
| 1,287 | 0.523599007 | 0.000003972383 |

For large $M$, $`\alpha_*\to\pi/6`$ and $`G_*/w\sim2\pi^2/(3M^2)`$. The cap on the count is protected at a steep cost in energy resolution.

## 4. What equilibrium buys

The lowest-energy selector and counter have exactly zero offset. The statement holds in each fixed evidence sector. A separate evidence energy may favor some patterns. If the selector and pointer energy above the good minimum is at most $\epsilon$ on average, the probability of a bad offset is at most $`\epsilon/G_*`$. This follows by bounding the Hamiltonian from below on its two types of sectors. For a stationary state the one-reference rule still holds. For an arbitrary low-energy state the error bound alone does not imply sampling uniformity.

For a Gibbs distribution at inverse temperature $\beta$ in the decoded apparatus, write $Z_g,Z_b$ for the two spectral sums of $\exp(-\beta E_j)$. With $k$ equivalent bad offsets, the exact wrong fraction is $kZ_b/(Z_g+kZ_b)$. An independent evidence factor cancels from this ratio. At $\beta=0$ the wrong fraction is $k/(k+1)$. The [transcript](balance.txt) gives illustrative crossings for **one** bad offset, distinct from the full $k+1$ position counter. A closed system conserving its energy cannot generally remove a wrong offset on its own. The energy preference explains which sector a low-energy preparation occupies. It supplies no dynamical cooling mechanism.

## 5. A concrete three-list experiment

Three lists can be the three pairs of three positions. Use a count modulo three. There are two wrong offsets. This small case tests the transport and display mechanism. The R540 accuracy threshold concerned thirteen batches and does not transfer to it.

At the optimum let $\lambda=w\sqrt{3/7}$. The three energies in the correct sector are $(-3,1,2)\lambda$. Each wrong sector gives $(-2,-1,3)\lambda$. To check, the ring cubic is $E^3-3w^2 E-2w^3\cos\theta=0$. At this optimum $`\tan(\alpha_*/3)=1/(3\sqrt3)`$, so $`\cos\alpha_*=3(3/7)^{3/2}`$. Dividing by $\lambda^3$ gives $z^3-7z+6$ for good and $z^3-7z-6$ for bad. Their roots are the listed integers. The predicted good-to-bad ground splitting is $\lambda$.

**Proposed test, no measurements yet.**

1. Calibrate the common on-site energy and hopping magnitude from the isolated links. Fix the two return angles independently of the spectral fit. Test all eight binary patterns of three flags. Count every run.
2. Resolve the six distinct energies and their sector multiplicities. Check the offset in the lowest mode. The scaled spectrum is predicted before fitting the coupled device.
3. In each offset sector prepare several distinct launch states. For any chosen launch, average the list and offset probabilities at $0$, $2\pi/(3\lambda)$ and $4\pi/(3\lambda)$ in units $\hbar=1$. The three integers in each energy triplet are distinct modulo three. The phase sum kills every within-sector off-diagonal term. The predicted list probabilities are exactly one third conditional on the offset. The [matrix replay](balance.py) checks all 72 corresponding operator identities. Cross-sector coherences need not vanish because these effects ignore them.
4. Remove the phase and prepare a standing wave with a node at the reference. An incorrect pointer can now avoid the calibration check. Separately, put the diagonal penalty back and test its sampling bias.

A discrepancy exceeding independently established calibration and sampling uncertainties would falsify the specified device model or its implementation assumptions. No discovery of a new universal constant is claimed. The fitted energy ratios are consequences of ordinary finite quantum mechanics with these design demands. A physical mechanism making those demands unavoidable remains open.

Controlled circulation in a small superconducting loop has experimental precedent in [Roushan and collaborators](https://arxiv.org/abs/1606.00077). That experiment did not implement this counter. For a related analysis of history-state Hamiltonians, penalties and spectral gaps see [Bausch and Crosson](https://arxiv.org/abs/1609.08571).
