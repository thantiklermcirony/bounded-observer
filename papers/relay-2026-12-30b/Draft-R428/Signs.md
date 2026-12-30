# Can one-part records determine the actual law of motion?

**Daniel John Murray · Bounded Observer R428 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Exact calculation](signs.py) · [Output](signs.txt) · [Earlier ambiguity](../Draft-R427/Drift.md)

What follows if the observer can locate the parts but cannot directly drive the interactions or even measure a joint observable? Under a two-body assumption on a closed system of qubits there is a generic answer. The signed responses from one site to one site through Taylor order six suffice. Even exact data for all times leave one independent sign per interacting connected component. One extra joint measurement per such component resolves it.

## 1. Premises and conclusion

Take $n$ identified qubits with fixed Pauli axes, no additional levels or spectator, a calibrated time direction, normalized trace $\tau=2^{-n}\mathrm{Tr}$ and the static Hermitian generator

```math
 H=cI+\sum_i h_i\cdot\sigma_i
       +\sum_{i<j}\sum_{a,b=1}^3 J^{ij}_{ab}\sigma_i^a\sigma_j^b .
```

All coefficients are real. The graph consists of the nonzero $3\times3$ matrices $J^{ij}$. A proposed derivation of this class from weaker assumptions is a separate question. Use all oriented, signed functions

```math
 M^{ij}_{ab}(t)=\tau(\sigma_j^b e^{itH}\sigma_i^a e^{-itH}).
```

They can be interpreted as responses to placing one known bias on a maximally mixed background and reading one spin. The claim concerns their exact derivatives at zero, not a count of six measurements. The sites and their axes are common across trials.

**Result.** On each fixed simple graph, outside a proper algebraic exceptional set in its real coefficients, derivatives through order six identify $H$ among **all** such two-body models on these sites up to a scalar and flipping every interaction sign independently by connected component. Here one sign multiplies the entire list of pair terms in a component, with its single-site fields unchanged. A model with extra rank-one edges cannot escape the comparison. The graph need not be supplied to the reconstruction. Derivatives through order five are insufficient in general, even generically on the three-site path. No set of the stated two-point records at any lags removes the remaining component signs.

## 2. Which edges exist?

The first derivative within site $i$ is the skew matrix of the map $v\mapsto-2 h_i\times v$. All pair contributions are orthogonal to singleton probes. This determines $h_i$. For distinct $`i<j`$,

```math
 (M^{ij}_{ab})''(0)=8\,\mathrm{cof}(J^{ij})_{ab}.
```

Here $\mathrm{cof}$ uses signed minors in the original index positions. To see this, write $\mathcal L(A)=i[H,A]$. It is skew-adjoint in the trace inner product. Thus the second derivative is $-\langle\mathcal L(\sigma_i^a),\mathcal L(\sigma_j^b)\rangle$. Only the same pair $ij$ can contribute to both. The Pauli identity $[\sigma^u,\sigma^v]=2i\sum_w\epsilon_{uvw}\sigma^w$ reduces the derivative to

```math
 4\sum_{u,v,k,l}\epsilon_{auk}\epsilon_{bvl}J^{ij}_{uv} J^{ij}_{kl},
```

eight times the corresponding cofactor.

If $C=\mathrm{cof}(J)$ is invertible then $J$ is determined up to its overall sign, since $\det C=(\det J)^2$ and $\mathrm{cof}(C)=(\det J)J$. For a generic graph realization every nonzero edge has this property. A zero cofactor permits rank at most one. Such an edge could be invisible in all the cross-site second derivatives. Check the diagonal too:

```math
 -\frac18\sum_a(M^{ii}_{aa})''(0)
 =|h_i|^2+\sum_{j\ne i}\|J^{ij}\|_F^2 ,
```

using $J^{ji}=(J^{ij})^\top$. Indeed for each Pauli term incident to $i$ exactly two of the three axes anticommute with it, contributing four each. The nonzero commutator images for a fixed axis are mutually orthogonal. The known fields and invertible edges already exhaust these sums in the stated generic case. Every extra edge of a rival has zero squared norm.

For measured exact data this gives checks on applicability. A nonzero singular cofactor falls outside the generic argument. An unspent diagonal contribution points to an unresolved coupling or a failure of the model. More inferred weight than measured contradicts the assumptions.

## 3. Which signs survive?

In a nonzero commutator with a Pauli field the support size is unchanged. With a two-site Pauli it changes by exactly one. A term starting and ending on a singleton therefore uses an even number of pair interactions. Its support never leaves the connected component of the input. Flipping the signs of all pair interactions there changes no Taylor coefficient. The finite matrix exponentials are entire, so the ambiguity persists at all lags.

Now fix a sign choice that is nonconstant within one component. There are two adjacent edges with opposite chosen signs, since the edges of a connected component can be joined by steps between incident edges. Number their vertices $1,2,3$ along the path. The difference between the sixth derivatives before and after the sign change is polynomial in the coefficients. To prove it is not identically zero set all fields and every other edge to zero, even if other edges are present in the graph under study. This specialization tests a polynomial identity on the full coefficient space.

Take
$$
 H_\pm=\sum_{a=1}^3(\sigma_1^a\sigma_2^a\pm\sigma_2^a\sigma_3^a).
$$
For $A=X_1$ the sixth derivative of its self-return is $`-\|\mathcal L^3 A\|_2^2`$. The two values are $-5888$ and $-6912$. They can be checked by multiplying the eight-dimensional matrices or by the [integer calculation](signs.py). If the first edge flips instead, the component-wide ambiguity gives the same comparison. Thus each unwanted sign choice requires the vanishing of a nonzero polynomial. There are finitely many choices. Excluding their exceptional sets together with singular nonzero edge matrices still leaves an open dense set of full Lebesgue measure on each fixed graph.

For an exact instance, compute the finite list from the second derivatives and compare each candidate's first six derivatives with the data. If exactly one class survives, this test proves that instance identifiable within the model, even without a genericity argument. The list may be exponential. Genericity gives no uniform lower bound on a noisy separation.

## 4. Why five can be too few

On a tree, delete an edge to divide the qubits into two sides. A Pauli word starting on one site has identity on one side. A first nonzero bracket across this cut makes the word nonidentity on **both** sides. Any subsequent nonzero bracket entirely on one side preserves the property of being nonidentity there, since a commutator cannot produce a nonzero scalar on that side. So each used edge must be used at least twice to end on a singleton.

There are at most four pair factors in any contributing term of order at most five, since their number is even. Each used edge must occur an even number of times. The data therefore admit **every** individual edge sign on a tree through order five, for arbitrary fields. With two or more edges these give extra choices. This proves the worst-case sharpness for Taylor order. The argument does not assert that a single finite waiting time has the same limitation.

## 5. Resolving the last sign and the cost of the assumptions

After determining the relative signs, in each interacting component choose one nonzero $`J^{ij}_{uv}`$. Select $a\ne u$ and the third axis $w$. The signed derivative

```math
 \left.\frac{d}{dt}\tau(\sigma_i^w\sigma_j^v e^{itH}\sigma_i^a e^{-itH})\right|_{0}
 =-2\epsilon_{uaw}J^{ij}_{uv}
```

fixes the component sign. This is one two-site output coefficient per interacting component and uses a stronger measurement contract. If arbitrary two-site outputs were freely available from the start, the entire generator could be read by this first-order scheme.

The rank restriction has real content. With only commuting $ZZ$ edges and zero fields, $Z_i$ is constant and each transverse singleton autocorrelation is the product over its incident edges of $`\cos(2J^{ij}_{zz}t)`$. Other singleton correlations between distinct sites vanish because any transverse component retains the original site. All individual edge signs are then invisible forever. With a hidden spectator or higher-body terms the [all-lag counterexample](../Draft-R427/Echo.md) gives a different obstruction. Allowing unidentified parts revives [the path and star](../Draft-R427/Choice.md).

What the result removes is the need to assume independently switchable couplings to recover a **generic actual pair generator** in this finite class. It still needs the qubit factorization, the pair premise, normalized preparation, signed readout and time. It neither selects the numerical couplings in nature nor explains why this particular class should govern all physical systems.

## 6. Context

These are system identification questions. [Albertini and D'Alessandro](https://arxiv.org/abs/quant-ph/0307128) study controlled spin networks with magnetization readout. [Burgarth and Yuasa](https://arxiv.org/abs/1104.0583) treat identification from input and output behaviour. [Zhang and Sarovar](https://arxiv.org/abs/1401.5780) use time traces to infer Hamiltonian parameters. Here the records are specifically all signed two-point singleton traces at infinite temperature with one time-independent generator and known qubit axes. The issue is which finite derivative orders suffice in that contract. This comparison is not a novelty determination.

For a stronger result requiring no generic exception beyond invertibility on graphs without triangles or squares see [Girth](Girth.md). For an all-time counterexample at rank one, put unit $ZZ$ terms on every edge of either the complete bipartite graph with three vertices per side or the triangular prism. Every vertex has three neighbours. All transverse self-returns equal $\cos^3(2t)$ and all longitudinal ones equal one. The graphs disagree even on the presence of triangles. [Replay](signs.txt).
