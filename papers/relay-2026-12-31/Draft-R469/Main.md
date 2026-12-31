# How much unseen motion can hide one unit of winding?

**Daniel John Murray · The Bounded Observer · R469 · 31 December 2026 · Mathematical study for review**

The [preceding paper](../Draft-R468/Main.md) studied an observer choosing a finite list of phase settings. This paper gives the observer a different physical interface. Let it compare complex amplitudes arriving at individually labeled displacements. That distinction changes the answer exactly at cubic order.

[Proposed 125-label test](Device.md) · [Two interacting changes](Two.md) · [What the apparatus must supply](Interface.md)

## The measured object

Let $u:\mathbb T^3\to S^3$ be a smooth unit-quaternion step, equivalently an $SU(2)$ transfer matrix. Use periods $2\pi$ and normalized Fourier coefficients $`u_n=(2\pi)^{-3}\int u(x)e^{-in\cdot x}\,dx`$. Our cost is

```math
 E(u)=\sum_{n\ne0}|n|_2^3 |u_n|^2.
```

Here $|u_n|^2$ sums the four component moduli squared, or half the squared Frobenius norm of the associated matrix coefficient. It is the displacement probability on a localized, uniformly mixed launch. The symmetric cost is independent of input polarization by [Fourier pairing](../Draft-R468/Threshold.md).

**Convention.** This numerical constant uses the ordinary quadratic norm on the specified integer labels. R468 used the maximum coordinate. The critical exponent is the same under equivalent norms. The numerical coefficient and equality analysis below must be recalculated if the convention changes. No universal spatial metric is inferred from this convention.


## Main theorem · a sharp local allowance

Assume a separately warranted upper bound $B\ge E(u)$. Each reading can estimate one specified $u_n$ in a common coherent reference to any **positive** accuracy. No value at an individual phase is supplied. Call a degree certified at $u$ if there is a finite list and a positive tolerance for which every admissible step inside that neighborhood of the actual readings has degree $\deg u$. The list may depend on the step. Put

```math
 s=B-E(u),\qquad c_*=\frac{3}{2\pi}=0.477464829\ldots
```

| Unaccounted allowance | Is a finite certificate possible? |
|---|---|
| $`s<c_*`$ | Yes, with a finite search |
| $`s=c_*`$ and $u$ constant | Yes |
| $`s=c_*`$ and $u$ nonconstant | No, either adjacent degree can hide |
| $`s>c_*`$ | No, either adjacent degree can hide |

Equivalently, the least **limiting** extra cost for smooth steps of different degree converging to a given smooth step in all arrival amplitudes is exactly $`c_*`$. At equality, which side of the limit is attainable matters. This is a local result for a specified target. It gives no energy bound linear in the size of an arbitrary degree jump.

**Why limits answer the finite question.** If no certificate exists, choose a different-degree step for the first $j$ coefficients to within $1/j$. The converse is immediate. Componentwise Fourier convergence gives weak $L^2$ convergence by density, with every norm equal to one. The limit also has norm one, so convergence is strong. Conversely strong convergence controls each coefficient. This equivalence needs a sphere-valued limit.

## Proof route

1. [Averaging](Averages.md) bounds local variance with sharp leading factor $2\pi/3$. [Reading the degree](Readout.md) turns this into a finite certificate whenever $`s<c_*`$. Applying that argument with any smaller fixed excess to a subsequence gives the liminf lower bound $`E(u)+c_*`$.
2. [The exact endpoint](Endpoint.md) resolves the constant case using the sign of the next lattice correction and a spectral gap.
3. [A local change of degree](Bubble.md) realizes the price. At a moving background the first correction can be strictly negative for **either** orientation of the change.
4. [What the observer can read](Interface.md) compares a calibrated total, a lower moment and discrete phase probes. The calibration can be a very strong additional piece of information. A finite record of rare displacements alone cannot establish it.

For one apparatus this is a difference between two kinds of experiment. An integrated reading on a localized launch contains information from the entire phase region. Even extremely accurate samples at isolated phases can miss a change confined between them. On a finite periodic lattice, arrivals generally combine several displacements. That is a different experiment. This result neither chooses the infinite cover for nature nor establishes a microscopic equation of motion.

[Guide, checks and scope](README.md) · [Prior work and conventions](Context.md)
