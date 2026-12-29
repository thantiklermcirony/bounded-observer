# How much of the device can a near-maximum certify?

**Daniel John Murray · Bounded Observer R405 · Working extension**

[Short-time inference](Root.md) · [Tests](intervene.py) · [Log](intervene.txt) · [Operator checks](root.py)

Use the notation of [Root](Root.md), with $\mu>0$, $[K,\rho]=0$ and $\Delta=(1-1/m)\mu^2-\gamma$. Let $r=\mu/m$ here, a squared coupling. Choose a schedule of free evolutions of total duration $T$ with arbitrary operations on the visible system, reference, auxiliary systems and retained records between them. These operations may depend on the records. They have no direct access to the hidden sector. The schedule of free intervals is common to both models. Count every outcome, including failed branches.

Compare the actual experiment, starting with the specified independent hidden state, with the same experiment on a hidden root and $m$ vector labels starting at the root. The latter has Hamiltonian

```math
 H_*=\sqrt r\sum_{i=1}^m F_i\otimes(|i\rangle\langle0|+|0\rangle\langle i|).
```

The total variation distance between the observable record distributions is at most
$$
 \min\left(1,\ T\sqrt{\frac{d(m+2)\Delta}{r}}
         +\frac{\sqrt{(1+4m)\Delta}}{r}\right). \tag{1}
$$

This gives a uniform statement about a whole family of experiments, including the fresh pair test. It can be weaker than [the specific return estimate](Root.md). Neither controls the conditional distribution of an arbitrarily rare postselected result.

## Proof

Write $R_{ij}=V_i V_j-r\delta_{ij}I$ and $`E=\sum_{ij}\|R_{ij}\|_\rho^2`$. Orthogonally resolving the diagonal average in (3) of Root gives

```math
 \Delta=E+\|S-\mu I\|_\rho^2+\tfrac12\sum_i\|J_i\|_\rho^2.
```

In the purification gauge of section 5 of Root, let $J$ be a linear map on the ideal memory, given by $J|0\rangle=x$, $J|i\rangle=V_i x/\sqrt r$. Suppress identities on the visible system. It need not be an isometry.

### Dynamics

The root column of $`\widetilde H J-JH_*`$ vanishes. On column $j>0$ the identity coefficient is $[K,V_j]x/\sqrt r$ and the other coefficients are $R_{ij}x/\sqrt r$. The tensor $T_{ijl}=\mathrm{Tr}(F_iF_jF_l)/d$, viewed as a matrix with rows $i$ and columns $jl$, satisfies
$$
 TT^\dagger=(m-1)I.
$$
Indeed if the $l$ index includes the identity, completeness in that index gives the normalized inner products of the matrices $F_j F_i$ for fixed $j$ and varying $i$. Summing over $j$ gives $mI$. The deleted identity column for each $j$ removes a total of $I$. Thus the norm of the tuple of commutators is at most $`\sqrt{\sum_i\|J_i\|_\rho^2}+\sqrt{m-1}\sqrt E`$, since the diagonal mean has zero contraction with $T$. By weighted Cauchy–Schwarz its square is at most $(m+1)\Delta$. Adding $E$ and converting the normalized visible trace to an ordinary trace bounds

```math
 \|\widetilde H J-JH_*\|_{\rm op}\le\sqrt{d(m+2)\Delta/r}.
```

### Geometry of the embedded labels

The vector-by-vector block of $J^\dagger J-I$ has squared Hilbert–Schmidt norm at most $E/r^2$. For each $j$ choose $i\ne j$ by one cyclic shift. Then
$$
 r\langle V_j\rangle=\langle V_iR_{ij}\rangle-\langle R_{ii}V_j\rangle ,
$$
by expanding both products in the state $\rho$. By Cauchy–Schwarz the squared right side is at most $`2\mu(\|R_{ij}\|_\rho^2+\|R_{ii}\|_\rho^2)`$. Sum over $j$. These entries are all distinct. Accounting for both off-diagonal blocks gives

```math
 \|J^\dagger J-I\|_{\rm op}\le\sqrt{(1+4m)\Delta}/r.
```

For a nontrivial bound in (1) the right side is less than one. The polar isometry $J_0$ of $J$ then satisfies $`\|J-J_0\|_{\rm op}\le\|J^\dagger J-I\|_{\rm op}`$ by $|s-1|\le |s^2-1|$ for singular values.

### All records together

Purify controls and keep a copy of every record. The initial map $J$ carries the ideal hidden launch to the actual launch exactly. Every accessible control intertwines this map because it acts on other factors. Differentiating $`e^{-i(t-u)\widetilde H}J e^{-iuH_*}`$ and integrating gives a contribution at most $`t\|\widetilde HJ-JH_*\|_{\rm op}`$ from each free interval of length $t$. The errors add by the triangle inequality since subsequent actual evolutions and controls are isometric. At the end replace $J$ by $J_0$, adding at most the second error. This isometry leaves ideal visible probabilities unchanged. The total variation of any final readout is bounded by the distance between the two normalized pure vectors. This proves (1).

## Why the square root matters

In the canonical device take $d=2$, $\mu=1$, $K=0$, and add $\eta|0\rangle\langle0|$ to the first hidden coefficient after reducing the common coupling $g$ to $\sqrt{1-\eta^2}$. The actual $\mu$ stays one. Equation (3) gives $\Delta=O(\eta^2)$. The initial visible Hamiltonian now has the term $\eta F_1$, while the canonical one vanishes in the initial hidden state. Choose input and measured Pauli axes transverse to $F_1$ and to each other. The first time derivative of the output mean changes by $2\eta$ up to sign. By analyticity the derivative in $\eta$ is nonzero at some fixed small positive time. A bound linear in $\Delta$ cannot hold for every accessible control experiment. The uninterrupted pair probability is less sensitive.

The claim uses both a stationary hidden preparation for the free hidden part and a specified tensor cut. It does not reconstruct hidden directions that never affect an observed record.
