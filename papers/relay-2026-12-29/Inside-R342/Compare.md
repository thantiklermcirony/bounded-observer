# A test using only complete ticks

**Daniel John Murray · Bounded Observer · R342 · Conditional prediction**

[Guide](README.md) · [Interrupted test](Archive.md) · [Replay](compare.py) · [Predictions](compare.txt)

Suppose the phase action and the advance are sealed inside the machine. We can still separate the two one-answer designs from the history theorem if we have two identical copies and can compare their full states.

## Protocol

Use the $k=1$ task in [the archive proof](Archive.md), with a fixed launch $x$, a phase $z=e^{i\phi}$ and a common finish space. For a given test the two copies have to implement the same phase-dependent family of operations. No measurement is made on the way.

1. Run one copy for $N$ ticks at angle $\phi$. Give it one further tick at angle zero.
2. Start the other copy in time for it to run just one tick at angle $\pi$.
3. Measure whether the combined state is antisymmetric under exchange of the **entire copies**, including the clocks and memories.
4. Average over $N+1$ equally spaced choices of $\phi$ on a circle, without repeating the endpoint.

This uses distinct launch times, a change of phase at a tick boundary, the ability to make aligned copies and a joint measurement. If only the final yes lights are accessible, this protocol is unavailable. The angles need not be known as real numbers to a device if these specific settings can be prepared. The two proposed models can be embedded in a common larger space by adding unused dimensions. The minimality assumption concerns the active realization.

## Prediction

Let $v=V(z)^Nx$, $u=V(-1)x$ and $w=V(1)v=Uv$. The probability for antisymmetry of two pure states is $(1-|\langle u,w\rangle|^2)/2$, from the projector $(I-\mathrm{Swap})/2$. The overlap is

$$
|\langle u,w\rangle|^2=|\langle (I-2Q)x,v\rangle|^2.
$$

When the launch memory is protected, $v$ is orthogonal to its initial sector, and $(I-2Q)x$ remains in that sector. The probability is exactly $1/2$ at every phase.

At the minimum scheduled dimension $2N+1$, write $y$ for the other vector of the launch pair. The [structure proof](Clock.md) places $y$ in the two-dimensional terminal space. Since $v$ is orthogonal to $x$, the overlap squared is the product of the interruption probability and $|\langle y,v\rangle|^2$. The first factor is at least $16c^2$ for terminal top harmonic magnitude $c>0$.

To bound the second factor, let $a,b$ be the orthogonal extreme coefficients of $v$. The phase average of $|\langle y,v\rangle|^2$ is a sum of squared coefficients. Keeping only the extremes gives at least

```math
|\langle y,a\rangle|^2+|\langle y,b\rangle|^2
\ge \min(\|a\|^2,\|b\|^2)\ge 4c^2.
```

The unit directions of $a,b$ span the terminal pair. Each norm is at most one and $`\|a\|\|b\|\ge2c`$ by the effect bound in the archive proof. Since the quantity averaged has frequencies through $N$, the finite grid integrates it exactly. Consequently

$$
\text{mean squared overlap}\ge64c^4,\qquad
\text{mean antisymmetric probability}\le\tfrac12-32c^4 .
$$

The comparison also has a direct expression in the founding return data. With a rank-one launch projection $X$ and $M=V(-1)^\dagger V(1)V(z)^N$, the squared overlap is $W(X M^\dagger X M X)$. The expression uses whole steps. The laboratory protocol avoids having to run their inverses. An observer would still have to justify access to copies, timing and exchange.

## Worked example

For the sixty-use scan the [conditional harmonic bound](margin.txt) is $c\ge0.06541990$. Every minimum scheduled design in the specified class has mean antisymmetric probability at most **49.9414%**. The particular implementation in the [simulation](compare.txt) gives **48.4441%**. A protected launch gives **50%**. The scheduled and protected examples have identical terminal yes probabilities at the test angles.

These are unmeasured predictions for alternative devices. They do not characterize the earlier laboratories. A test of the worst-case separation must resolve a difference of roughly six parts in ten thousand in probability. Unknown measurement bias, imperfect copies, wrong timing, noise and inaccessible degrees of freedom could overwhelm that gap. The [bound for early signals](Errors.md) addresses a different observable and does not establish robustness of this exchange comparison. A joint test of only the visible outputs has no such guarantee.
