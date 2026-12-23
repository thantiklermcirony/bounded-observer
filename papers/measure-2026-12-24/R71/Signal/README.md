# A quantum memory that pays for its own response

**R71 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Motion and constraint](Dynamics.md) · [Proof](Bound.md) · [Unknown speed](Robust.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Signal.lean) · [Compiler](Lean-log.txt)

**Question.** Can the same equations move the source, register a difference between four candidate field geometries and account for what the memory contributes to gravity? In a deliberately restricted quantum model the answer is yes. All three effects use one Hamiltonian. We compare a carefully calibrated reader with a more useful reader that tolerates launch uncertainty.

Start with a charged source whose direction rotates in space. It moves along a radial path in a field space with sectional curvature $q/r_0^2$, $r_0=1/4096$. As it moves, paired internal rotors accumulate a relative phase. The two rotor states have equal kinetic energy outside a specified range of the source position. Inside that range the change of energy also changes the force on the source. We follow this feedback and the longitudinal expansion from a common initial state.

**The restriction matters.** This quantizes the symmetry sector of a torus with homogeneous stress, one winding of the field direction, a clock and homogeneous memory modes. The [classical local source](../Source/README.md) can be confined to a patch. The quantum state here occupies the full ring. The result is about a collective measurement in that restricted system.

## What the reader learns

For a launch speed of 6 the signed radial coordinate reaches the values below by log area time $s=1/4$. The column $J$ measures weighted time spent in the response region. The last column is the classical three-time longitudinal expansion comparison of [Source](../Source/README.md) with zero additional polarization.

| $q$ | Center at $1/4$ | $J$ | Expansion comparison in billionths |
|---:|---:|---:|---:|
| +1 | 1.487700 | 0.0888932341 | 0.407990 |
| 0 | 1.479893 | 0.0892332678 | 0.632438 |
| −1 | 1.467941 | 0.0896936406 | 0.944056 |
| −2 | 1.450342 | 0.0903178373 | 1.363899 |

In the exact-speed preparation the mean quantum expansion comparison stays within $1.61\times10^{-17}$ of its corresponding classical result. The indicator read from six pairs gives probability of choosing the wrong label below $1.25\times10^{-13}$ under the stated preparation and measurement assumptions. These are mathematical error bounds in model units. They do not include instrument drift or the engineering costs of achieving the assumed controls.

## How the six tests work

Number the hypotheses 0 through 3 in table order. Use one pair in each of the orders $(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)$. Their respective positive couplings are 4619.53170, 1962.49820, 1102.62029, 3412.00917, 1448.31324 and 2516.50878. They approximate $\pi/(2|J_j-J_i|)$, with a chosen read axis that depends only on the fixed design. The same hardware tests all labels.

Prepare each pair in $(|10\rangle+|01\rangle)/\sqrt2$. In the comparison evolution a readout at any $15/64\le s\le1/4$ is, up to overall phase,

$$
\frac{|10\rangle+e^{2ig_h J_q}|01\rangle}{\sqrt2}.
$$

The first state carries $+g_h$. Project in the basis whose first axis is $(|10\rangle+e^{2ig_h J_i^{\rm ref}}|01\rangle)/\sqrt2$. The reference list is 0.08889323411237, 0.08923326778409, 0.08969364061678, 0.09031783725675. Report $i$ for that outcome and $j$ for its orthogonal complement. For either member of the pair the phase miss is below $2\times10^{-8}$ radians by interval arithmetic, giving at most $10^{-16}$ failure for that comparison.

Choose between 0 and 1, then compare the winner with 2 and finally with 3. If each of the three pairs involving the true label answers correctly, that label wins. Other answers may be arbitrary. The union bound gives ideal error at most $3\times10^{-16}$. [The quantum proof](Bound.md) bounds the additional error amplitude from motion, memory recoil and finite geometric momentum width. The required projectors and the phase convention are supplied. Their implementation by further observers remains unspecified.

## Why this is still insufficient

At just 1% uncertainty in launch speed the four ideal $J$ intervals **all contain 0.0896**. No decoder that receives only this ideal number can tell the four preparations apart. The quoted exact-speed precision does not repair this ambiguity. [A different weighting](Robust.md) removes the leading effect of speed. It works on the same reduced dynamics with a different register and known radial scale.

Even a perfect answer would select from four stated alternatives. [The inverse problem](../Inverse/README.md) shows how much information is missing for a claim about unrestricted geometry. The quantum calculation also assumes Einstein dynamics, canonical quantization and a Born measurement, along with a calibrated response, initial condition, reference clock and a very large finite normalization. It does not derive quantum mechanics, physical constants or the geometry of our universe.
