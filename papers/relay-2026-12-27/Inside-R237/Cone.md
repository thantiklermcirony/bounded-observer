# Charge the interaction to the past of the answer

**Daniel John Murray · The Bounded Observer · R237 · Conditional transfer from R236**

[Guide](README.md) · [Classical cone](Geometry.md) · [Propagation tails](Lattice.md) · [Formal scope](Checks.md)

## A resource bound for one decision

Consider a finite acyclic quantum circuit with a single decision at one output. Include field, apparatus, message wires and control registers. Input entanglement across sites is unrestricted. Local randomness, measurements, adaptive choices and discarded outcomes are represented by unitary dilations with unused wires retained. Gates and possible controls have a common causal graph across the experiments compared. Use the union of possible paths when a control can route information in different ways. All trials count. A rejection is scored as a fair guess.

For each equally likely input compare an active and a reference circuit starting in the same state for that input. The reference output has the same statistics on the two inputs. Let $C$ consist of the ancestor gates of the output. Within each gate let the active Hamiltonian differ from the reference by $W_g(t)$. Suppose

$$
 -\frac{\kappa}{N^2}D_g(t)\le W_g(t)\le\frac{\kappa}{N^2}D_g(t),\qquad D_g(t)\ge0 .
$$

Use finite-dimensional wires, or require the same common form domains, overlap identities and unitary gate evolutions in an infinite-dimensional implementation. For input $j$ let $e_{agj}$ be the expectation of $D_g$ along the **actual** evolution of gate $g$ in circuit $a=0,1$. Set

```math
 B_C=\max_j\sum_{g\in C}\int_g (e_{0gj}+e_{1gj})/2\,dt .
```

Then

$$
 P_{\rm success}\le\frac12+\sqrt{\frac{2\kappa B_C}{\hbar N^2}},
 \qquad P_{\rm success}\ge\frac34\ \Longrightarrow\
 \kappa B_C\ge\frac{\hbar N^2}{32}.
$$

This is a necessary condition. If the right side of the probability bound exceeds one, use one.

**Proof.** Pull the final effect backwards. Every gate outside $C$ sees the identity on its outputs and drops out. The same is true for each charge expectation inside $C$ since every ancestor of an included gate is included. This step preserves the input marginal, including any pre-existing entanglement. It would fail for conditioning on a distant outcome delivered by no wire.

Retain the ancestor gates in a common topological order, with a shared purification of the initial state for each input. Compare the two vectors on this reduced circuit. The overlap starts at one. During gate $g$ its derivative has magnitude bounded by

$$
 \frac{|\langle\psi_0,W_g\psi_1\rangle|}{\hbar}
 \le\frac{\kappa\sqrt{e_{0gj}e_{1gj}}}{\hbar N^2}.
$$

For the form inequality, on the support of $D$ sandwich $W$ by $D^{-1/2}$ and use the resulting operator norm bound. Positivity of the two bounding forms kills the kernel and cross terms. Equivalently use the completed seminorm space of the form. Integrate, use the arithmetic mean and sum. The real part of the overlap is at least $1-\kappa B_C/(\hbar N^2)$. Vector distance is therefore at most the square root in the display. The probability of any event changes by at most that distance by the pure-state trace-distance formula. Apply this separately to the two correctness events, whose reference probabilities average to one half. This proves the bound.

## What can be transferred to the gravitational example?

The [R236 cost calculation](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R236/Cost.md) uses a single reduced mode. In a proposed **local** implementation let each independent volume element have a term $W=y^2K/(2tb)$ with $`\|K\|\le\kappa`$ commuting with $y,b$, and $b>0$. The positive form $D=N^2 y^2/(2tb)$ per unit reference charge is the material spatial energy term divided by $t^2$ in that normalization. Integrate over the local gate support. This is an access assumption. The global mode is not a tensor product of local wires.

Assume in addition that the ancestor gates sample each carrier element at most once per instant with total sensitivity bounded as above, their past is contained in the common **outer** cone of [the classical solutions](Geometry.md), and the relevant mean spatial energy per unit charge never exceeds $`E_*`$ on either circuit. Then the exposure for a decision by $t=2$ satisfies

```math
 B_C\le E_*\int_1^2 C_{\rm outer}(t,2)\frac{dt}{t^2}<1.009\,E_*
```

for $`E_*>0`$, using the explicit cubic envelope in section 2 of the geometry calculation. This can be imposed for cell integrals or taken along refinements with the same upper bound and converging output probabilities. Consequently $`N^2\le32(1.009)\kappa E_*/\hbar`$ is necessary for 75% success in this implementation. At $\kappa=16\pi$, $`E_*=\hbar=1`$ this excludes all integers $N\ge41$. The numerical units are illustrative. A bound on the spatial **average** over the entire torus would not suffice. A common outer cone, a local interaction, a density cap, and a neutral reference output are independent requirements.

There is no contradiction with the global construction. A collective phase can have zero accessibility to a local reader. As an exact example, take two equally weighted product branches $|0\cdots0\rangle$ and $|1\cdots1\rangle$ with a relative phase. Tracing out even one participating site kills the off-diagonal term. No operation confined to the other sites can distinguish phases zero and $\pi$. Conversely a bit copied redundantly in a basis could be read at one site. The R236 collective register does not by itself specify either local encoding.

The [lattice proof](Lattice.md) permits propagation tails instead of an exact circuit cone. [A rate sensor](Rate.md) gives a classical way to leave the assumed channel. [The separate free-field theorem](Deadline.md) constrains even direct measurements in a specified quantum state family. None identifies the local algebra of quantum gravity.
