# The same follow-up operation on every axis

**Daniel John Murray · The Bounded Observer · R310 · Working derivation**

[Guide](README.md) · [Channel tests](Rigidity.md) · [Array calculation](array_test.py) · [Output](array_test.txt)

What if the apparatus can vary from place to place, discard information or send it to an unseen environment? The observed probability of a sign normally leaves its effect on the next reading undetermined. Here a preparation choice and an extremal memory score identify the entire recorded operation up to **one common channel**. The argument uses no assumption of spatial homogeneity, reversibility of the spin, rotational symmetry or absence of an environment.

## What is available

Use the [R300 three-letter writer](https://github.com/thantiklermcirony/bounded-observer/blob/065563740ce7f47e6f6043f13812611d0a21fc14/docs/relay252/Inside-R300/Aim.md) and a four-dimensional spin. The closed writing step has the exact dephasing and memory constraints stated there. The **reader** after writing may be open. For this study the spatial register consists of three cyclic counters of sizes $N_i\ge3$. No angles or metric between counters are specified.

* A single physical channel acts on counters and spin. Its output contains counters, four spin states and possibly an arbitrary discarded environment. In an isometric dilation $W$ a basis input at $x$ has output support only at $x+b$ with each $b_i=\pm1$. The dilation includes all unobserved labels. The device has no extra wire giving it the axis, origin or written word.
* On a question about $i$, put counter $i$ at a uniformly random origin $r$. Prepare the others in their uniform coherent vectors. Call this position vector $u_{ir}$. Keep $r$ privately. Read the signed displacement of counter $i$, then retain only the spin for another flight. Discarded positions, origins and environments cannot feed back. The preparation, sign extraction and handover have to implement this operation. An extra spin kick during extraction is a different instrument.
* A reference preparation uses the all-uniform coherent position $u=N_i^{-1/2}\sum_r u_{ir}$, the same for every $i$. Sending the spin through this preparation and retaining only the spin gives the channel $T$. Write $W_0\psi=W(u\otimes\psi)$ and $W_{ir}\psi=W(u_{ir}\otimes\psi)$.
* Choices of direction, origin and any late challenge are independent of the writer and uncontrolled apparatus before use. This is an input. A fair histogram on its own is inadequate, as shown by [R306](https://github.com/thantiklermcirony/bounded-observer/blob/065563740ce7f47e6f6043f13812611d0a21fc14/docs/relay252/Inside-R306/Dynamics.md).

Let $Q_{iy}$ project onto output coordinate $i=y$. The effect $E_{irs}=W_{ir}^\dagger Q_{i,r+s}W_{ir}$ is positive and bounded by identity. Its average over $r$ is the effect used to answer the late question. The mean optimum for independent uniform questions and signs is $(1+1/\sqrt3)/2$. Equality in R300 gives complementary projections $P_{is}=(I+s A_i)/2$ for these average effects. The $A_i$ are anticommuting Hermitian involutions with each sign having rank two. The equally weighted writer outputs average to $I/4$. The last letter gives both sectors of $\Omega=iA_1A_2A_3$ with equal dimension.

## A sharp average leaves no freedom at any origin

If positive contractions average with strictly positive weights to a projection $P$, they all equal $P$. Indeed, a vector in its kernel has zero quadratic form for every summand. On its range apply the same argument to the complementary effects. Positivity makes these vector equations. Thus $E_{irs}=P_{is}$ separately at every origin. Consequently

```math
 W_{ir}P_{is}=Q_{i,r+s} W_{ir},\qquad
 W_{ir}P_{is}=\sqrt{N_i}\,Q_{i,r+s} W_0 P_{is}.
```

For the first identity the wrong branch has squared norm zero. For the second, expand the uniform preparation. No other origin can reach the indicated output coordinate on this spin sector.

For arbitrary input $\rho$, possibly part of a larger entangled system, average the unnormalized output of the recorded sign over the private origin. Trace all outputs except the spin and any retained reference. The result is exactly

```math
 \boxed{\quad {\cal I}_{is}(\rho)=T(P_{is}\rho P_{is}).\quad}
```

Indeed the sum over $r$ removes the factor $N_i$ and inserts a complete resolution by the orthogonal $Q_{iy}$ on the discarded output. Tracing that output removes this pinching. All equalities survive tensoring with identity. No assumption of a repeatable projective update after detection was made. The projection precedes a common, as yet unknown, completely positive trace-preserving map.

The same conclusion follows for a more general common input superposition with known nonuniform coefficients if the sampling probabilities equal their squared moduli, the conditional preparations are its slices and every relevant origin has positive weight. The coefficients cancel in the density matrices. Uniformity is useful later for coherent propagation.

## What a coherent packet inherits

For a spin-valued wave $r\mapsto\psi_r$ on the selected coordinate with uniform transverse counters the output component at $y$ obeys

```math
 Q_{iy} W\sum_r u_{ir}\otimes\psi_r
   =\sqrt{N_i}\, Q_{iy}W_0 \sum_{s=\pm1}P_{is}\psi_{y-s}.
```

This holds before tracing the environment. It identifies a conditional shift followed by the local slice of the common isometry. It does not say these slices preserve the coherence of a propagating packet. A device can keep a perfect position record in its environment while passing every spin-only test. [The distinction is tested separately](Waves.md).

[Origin.lean](Origin.lean) checks the finite sum and support argument. The connection between the score and projections and the physical interpretation of the sums are separate mathematical arguments.

## The price of the premise

Changing the initialization changes the conclusion. If the laboratory reveals the axis as a separate classical setting, an instrument can project onto $P_{is}$ and prepare any state depending on the setting. If the origin is fixed, cross-origin consistency is lost. If a hidden memory travels from one trial to the next, one-step channels need not compose. The theorem applies to the stipulated handover including all physical memory that is allowed to persist.

A reversible relabelling can translate the measured coordinate back conditional on the sign. Retaining the sign costs one binary register. Discarding other records, restoring the coherent state and preventing a hidden return path are physical tasks. The calculation assumes those capabilities and derives the map they implement.
