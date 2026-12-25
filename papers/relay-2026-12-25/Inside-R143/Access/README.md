# How much of a network must the reader reach?

[Study](../README.md) · [Reconstruction code](check.py) · [Numerical results](check.txt)

Two devices can differ by a perfectly readable bit on a loop, yet a laboratory attached to one site can never distinguish them. Reach a second site and **the second power of the Hamiltonian already tells them apart**. The issue is which comparisons the reader can physically make.

## One site can miss a bit forever

Use the [R142 triangle](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/Inside-R142/Trace/README.md) with a two-state marker. In the scalar matrix $A$ take real site energies and positive hopping strengths. Multiply the hop from site 2 to site 0 by $i$, with its conjugate in reverse. The reference device uses $A\otimes I$. The alternative also flips the marker on that link. The two loop updates from site 0 are $iI$ and $iX$ after removing the positive weights. A zero bit ends in orthogonal states.

In the eigenbasis of the flip $X$, the alternative has channels $A$ and $\overline A$. There is a unitary $Q$ fixing the root vector at site 0 and carrying $A$ into $\overline A$ by conjugation. For every eigenvalue, the two eigenspaces have equal dimension and the projections of the root onto them have equal norm, by complex conjugation. Choose a unitary between those spaces matching the projections. Their direct sum is $Q$.

Apply $Q$ in the minus channel alone. This gives a unitary $W$ relating the two devices while fixing the whole root space pointwise. It may mix hidden sites. In fact no change of basis confined separately to each site could do the same job, since conjugating the scalar loop leaves it scalar.

Start the carrier at the root with any laboratory ancilla. Allow operations acting jointly on the root and laboratory, with no transfer across the boundary by the controls. On the hidden sector each operation acts on the laboratory alone. Such operations commute with $W\otimes I_{\rm lab}$, including each operator of an allowed measurement instrument. The free propagators intertwine under the same unitary. Induction along each branch of a finite adaptive experiment gives states related by this unitary, with identical branch probabilities. Extra visits, root pulses, clocks and coherent references cannot break this equivalence. Changing a hidden link or interrogating an interior marker would change the contract.

Now allow calibrated coherent access to sites 0 and 1. The block from 1 to 0 in the second power has a contribution through site 2. Its difference is

```math
i\,w_{02} w_{21}(I-X).
```

For weights 0.7 and 0.6 the operator norm is 0.84. The first powers restricted to the two sites agree. A complex transfer amplitude contains more information than a site probability.

## A sufficient boundary

**Written derivation.** Take a known finite simple graph with $q$ internal components per site and a Hermitian matrix $H$ supported on the sites and links. Start with a set $B$ of calibrated sites. At each round every reached vertex with exactly one unreached neighbour adds that neighbour. Choose one parent when there are several. Suppose this zero forcing process finishes in $d$ parallel rounds and every chosen parent-to-child hopping block is invertible.

Write $J_B$ for the injection of the boundary components into the whole space. The exact complex matrices

$$
M_j=J_B^\dagger H^j J_B,\qquad 0\le j\le 2d+1
$$

determine $H$ up to a unitary basis choice at each interior site. No hopping magnitudes or site energies need be known. One can allow arbitrary Hermitian on-site blocks. These data are the derivatives of the boundary propagator at zero after removing powers of $-i$ in units with $\hbar=1$. Access to these matrices is an assumption. The result gives neither a count of experimental shots nor stable numerical differentiation.

At round $j$, represent each reached site injection $J_v$ in a chosen orthonormal frame as a sum of terms $H^k J_B C_{vk}$ with $k\le j$. Boundary columns start at degree zero. Matrix elements $J_u^\dagger H J_v$ then use only moments through $2j+1$. For a parent $v$ with sole new neighbour $w$, subtract the reached components to form

$$
R_w=HJ_v-\sum_{u\ {\rm reached}} J_u(J_u^\dagger H J_v).
$$

The residual is supported entirely at $w$, has degree at most $j+1$ and spans the site because the forcing hop is invertible. Its Gram matrix $G_w=R_w^\dagger R_w$ uses only moments through $2j+2$. Thus $J_w=R_w G_w^{-1/2}$ fixes an orthonormal frame with computable coefficients. Use the old reached set for the entire round. Distinct new sites are automatically orthogonal. After the last round the desired blocks require moments through $2d+1$. The construction applies identically to any two realizations of these data, so they agree in the recovered frames. Conversely changing only internal site frames preserves all the data.

Invertibility matters. Two sites with a rank-one link between matching zero-bit modes and diagonal site energies already hide the energy of the unreached one-bit mode from the first site. Zero forcing is a sufficient graph rule under the stated rank condition. No necessity claim is made.

## Why the last order is needed

Take two arms of $d\ge1$ links each, join their boundary starts by a known link and connect the distant tips by another. Use zero site energies and unit hopping except for a common positive arm strength $a$. Compare identity and flip on the tip link. Both starts are in $B$. Each round reaches one more site on each arm.

A walk from the boundary crossing the tip link and returning to the boundary needs at least $2d+1$ hops. At that length the only such walk from one start to the other follows the long route directly. Thus all lower moments agree and the cross block at order $2d+1$ differs by $a^{2d}(I-X)$. The loop actions are distinct even up to site basis changes.

The example also prices precision. If each moment admits operator norm error $a^{2d}$, the midpoint data through this order are compatible with either device. With quarter-strength arms and depth six even the full moment gap is only about $1.19\times10^{-7}$ in the chosen energy units. Higher moments or different measurements may carry more information.

## Context and checks

The reconstruction uses the gateway idea of [Burgarth and Maruyama](https://arxiv.org/abs/0903.0612) and the zero forcing approach to matrix identification of [van Waarde, Tesi and Camlibel](https://arxiv.org/abs/1803.05247). [Cheng](https://arxiv.org/abs/2611.29644) studies a different observation law involving full spectra and variable link weights for SU(2) connections. Here the graph is fixed, boundary frames are available and the target includes matrix-valued hopping. No priority claim is made.

Run **python -B check.py** with NumPy. The script checks one intertwiner under 40 root perturbations, a second-site contrast, sharpness through depth 12 and four weak-link examples. It reconstructs 100 random ladders with scalar-weighted unitary hops and 100 with general invertible hops from boundary moments and the adjacency mask. For comparison it independently computes interior frames from the full matrices by singular value decomposition. All 200 cases use two boundary sites and up to five internal components. These are synthetic calculations.
