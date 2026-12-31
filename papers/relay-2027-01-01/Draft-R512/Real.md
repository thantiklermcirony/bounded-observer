# Real pairs under a continuous interaction

**Daniel John Murray · Bounded Observer R512 · Written argument for review**

[Guide](README.md) · [Proof scope](Kernels.md) · [Interaction theorem](Interaction.md) · [Calculation](dynamics.py) · [Results](dynamics.txt)

The distinction is between the span of the product readings at one instant and the span of readings available after controlled motion. In finite-dimensional real quantum theory, **one genuinely interacting generator and independent local rotations suffice to span all real symmetric observables**. Reflections are unnecessary, including in dimension four. This does not assert arbitrary joint control or establish that nature uses real quantum theory.

## The exact coefficient

Let $A=\mathbb R^m$, $B=\mathbb R^n$, $m,n\ge2$, with the ordinary real tensor product. Use unnormalized Frobenius pairing $\langle X,Y\rangle=\mathrm{tr}(X^T Y)$ everywhere. Denote symmetric and skew matrices in dimension $d$ by $S_d$ and $D_d$. Transposition on the tensor product gives the orthogonal sum

$$
S_{mn}=S\oplus T,\qquad S=S_m\otimes S_n,\qquad T=D_m\otimes D_n .
$$

In particular $\dim T=\binom m2\binom n2$. The span of real rank-one product projectors is exactly $S$, by polarizing rank-one projectors on each factor.

For $K^T=-K$ put

```math
K_{\rm loc}=\frac{\mathrm{Tr}_B K}{n}\otimes I_n+
 I_m\otimes\frac{\mathrm{Tr}_A K}{m},\qquad K_* = K-K_{\rm loc}.
```

These are orthogonal projections onto the local-generator space and its complement in $D_{mn}$. The two local summands are orthogonal because skew matrices have zero trace. Define $L_K:S\to T$ by $L_K(X)=P_T[K,X]$. Then

```math
\boxed{\displaystyle \|L_K\|_{\mathrm{HS}}^2
 =\sum_{X\in\mathcal B_S}\|P_T[K,X]\|_F^2
 =\frac{mn}{4}\|K_*\|_F^2 .}
```

Here $\mathcal B_S$ is any orthonormal basis of $S$. Counting both off-diagonal blocks of the commutator on $S_{mn}$ doubles the answer, since the commutator is skew-adjoint in this pairing. Dividing by $\dim S$ gives the mean over a unit sphere in $S$. These are three different normalizations.

For $U(t)=\exp(tK)$ the same quantity equals

```math
\lim_{t\to0}\frac1{t^2}
\sum_{X\in\mathcal B_S}\left\|P_T\big(U(t) X U(t)^T\big)\right\|_F^2 .
```

This is a short-time identity. A particular nonzero time can return the signal to zero.

## Proof with one local calculation

For an arbitrary real $d\times d$ matrix $M$ define $\Phi_d(M):S_d\to D_d$ by
$$
\Phi_d(M)X = MX-XM^T.
$$
For $M$ skew this is an anticommutator. For $M$ symmetric it is a commutator. For the orthonormal symmetric basis $\mathcal B$ consisting of $E_{ii}$ and $(E_{ij}+E_{ji})/\sqrt2$ for $`i<j`$,
$$
\sum_{X\in\mathcal B}X^2=\frac{d+1}{2}I,\qquad
\sum_{X\in\mathcal B}X M X=\frac{M^T+\mathrm{tr}(M)I}{2}.
$$
Both follow by expanding the basis matrices. Thus

```math
\begin{aligned}
\|\Phi_d(M)\|_{\rm HS}^2
 &=2\sum_X\left(\|MX\|_F^2-\mathrm{tr}(MXMX)\right)\\
 &=d\|M\|_F^2-(\mathrm{tr}\,M)^2
 =d\left\|M-\frac{\mathrm{tr}\,M}{d}I\right\|_F^2 .
\end{aligned}
```

By polarization, $\Phi_d/\sqrt d$ is isometric on traceless matrices and kills the scalar part.

On a simple tensor $a\otimes b$ with one skew and one symmetric factor, the $T$ component of $[a\otimes b,X\otimes Y]$ is
$$
\tfrac12\big(\Phi_m(a)X\big)\otimes\big(\Phi_n(b)Y\big).
$$
This follows by expanding the two products and keeping the skew factors on both sides. Such tensors span all skew generators. The Hilbert–Schmidt pairing on tensor products of maps is the product of the local pairings, hence $L_K=\tfrac12(\Phi_m\otimes\Phi_n)K$ under the natural map identification. Discarding scalar factors discards exactly $K_{\rm loc}$. This proves the coefficient and both directions of the zero test.

## Why one interaction suffices for full observable span

Assume access to all product-probe directions in linear span, a short interval of interaction times of at least one sign, and arbitrary independent local rotations on the conjugated observables. Physically, the ordering of controls must let one take the local orbit of the evolved probes. Let $W$ be the linear span of these readings and the original product readings. It contains $S$. Since a finite-dimensional linear subspace is closed, differentiating the time curve at zero puts $[K,X]$ in $W$ for each $X\in S$. Subtraction of its $S$ component gives $L_K(X)\in W\cap T$. The same holds for all local conjugates. If $`K_*\ne0`$, at least one such vector is nonzero.

With $O(m)\times O(n)$, independently averaging conjugations by diagonal sign matrices with weights $\epsilon_i\epsilon_j$ on one side and $\eta_a\eta_b$ on the other selects any one coefficient of a skew-blade product. Here $J_{ij}=E_{ij}-E_{ji}$ is a blade. Local permutations take one nonzero blade product to every other, so $T\subset W$.

With $SO(d)$ the same sign argument uses sign patterns of product $+1$. Two coordinate pairs have the same character exactly when they coincide or are complements. Indeed a subset with trivial sign character is empty or full, as flipping any two coordinates shows. In dimension two the skew space is one-dimensional, so the trivial character suffices. In dimension four the complementary pair ambiguity is genuine. An oriented swap of the two coordinate planes splits each ambiguous line pair into the two eigendirections $`J_{ij}\pm *J_{ij}`$, with $`*`$ the Hodge star for a chosen orientation. For instance $(13)(24)$ swaps $J_{12}$ and $J_{34}$. Taking the sum and difference of the identity and that action separates the directions. Orientation-preserving signed permutations reach every blade line of each fixed chirality. For dimensions other than four, signed permutations of determinant $+1$ reach every individual blade line.

It remains essential to show that the interaction actually reaches **each** chirality sector when either or both local dimensions equal four. Irreducibility of the whole skew space under $SO(4)$ would be false.

## The four-dimensional check

Write $`P_\pm=(I\pm *)/2`$ on $D_4$. For a nonzero skew $a$, choose $i$ with $ae_i\ne0$. Then $\Phi_4(a)E_{ii}$ is the nonzero simple blade $(ae_i)e_i^T-e_i(ae_i)^T$. Its two chiral projections have equal nonzero norm. Thus $a\mapsto P_\pm\Phi_4(a)$ is injective on $D_4$ for each sign. On the traceless symmetric subspace the same injectivity follows by diagonalizing $b$ with an oriented orthogonal basis and taking an off-diagonal symmetric probe on coordinates with different eigenvalues.

These two local images are Hilbert–Schmidt orthogonal even after selecting a chirality. Before projection this follows by polarization. For the star cross term diagonalize $b$ as above. Diagonal probes give $\Phi_4(b)X=0$. At probe $(E_{ij}+E_{ji})/\sqrt2$ the star of $\Phi_4(b)X$ is supported on the complementary pair, whereas $\Phi_4(a)X$ has an index in $`\{i,j\}`$ on every nonzero entry. The pairing vanishes term by term.

Consequently each projected local map is injective on the entire traceless matrix space. Tensoring these injective maps proves that **every combination of available chirality sectors** gets a nonzero contribution from any $`K_*\ne0`$. The sign and plane projections just described then span every sector independently. This proves $W=S_{mn}$ under the connected rotations, including $2\times2$, $2\times4$ and $4\times4$.

The same conclusion holds for one sufficiently short fixed nonzero interaction time and the local rotations. In each of finitely many sectors the projected map from $S$ has a nonzero derivative at zero and vanishes at zero. It therefore remains nonzero at every sufficiently small nonzero time. No derivative is needed in an actual span calculation.

### Optional sector weights

More precisely, setting $a_\pm=P_\pm a$ for skew $a$ and taking $b$ traceless symmetric gives

```math
\|P_\pm\Phi_4(a)\|_{\rm HS}^2=\|a_\pm\|_F^2+3\|a_\mp\|_F^2,\qquad
\|P_\pm\Phi_4(b)\|_{\rm HS}^2=2\|b\|_F^2 .
```

For the first formula use an oriented orthonormal basis in which $a=\alpha J_{12}+\beta J_{34}$ with signed coefficients. In the sum $`\sum_X\langle\Phi_4(a)X,*\Phi_4(a)X\rangle`$ the four probes crossing the two planes contribute $-2\alpha\beta$ each and all other terms vanish. This is $`-2\langle a,*a\rangle`$. For the second formula every output on the diagonalizing probe basis is zero or a simple blade. Thus even with two four-dimensional factors no sector can vanish by cancellation between the two types of interacting generator.

## Checks and limits

An independent numerical check used the standard symmetric and skew bases, computed the full commutator, and paired it directly with the skew-product basis. NumPy's default generator with seed 512 drew one integer matrix $M$ per row, in the order below, using entries from $-7$ through $7$ inclusive, then $K=M-M^T$. The total and each sector formula agreed in the eight sampled cases to absolute error below $10^{-7}$.

| Dimensions | $`\|K_*\|_F^2`$ | $`\|L_K\|_{\rm HS}^2`$ |
|---|---:|---:|
| $2,2$ | 629 | 629 |
| $2,4$ | 1432 | 2864 |
| $3,4$ | 3591 | 10773 |
| $4,2$ | 1560 | 3120 |
| $4,4$ | 8479.5 | 33918 |
| $4,5$ | 11068.9 | 55344.5 |
| $3,5$ | 8128.4 | 30481.5 |
| $5,3$ | 6870.8 | 25765.5 |

The controls matter. For example take $n\ge3$ and $K=a\otimes E_{11}$ with $a$ nonzero skew. Without the orbit of evolved probes under local conjugations, the evolution is the identity on $A\otimes\mathrm{span}(e_2,\ldots,e_n)$. Its restricted product readings remain orthogonal to $D_m\otimes J_{23}$ there for all times. Local changes that merely permute the initial set of product probes add nothing. Full observable span means that linear combinations of available readings can separate states. Individual product measurements still miss $T$ at a single instant. Accessible span alone says nothing about experimental conditioning, preparation of every state, or the choice between real and complex quantum mechanics.
