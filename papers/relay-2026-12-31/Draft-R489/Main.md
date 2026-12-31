# What two records reveal about their generator

**Daniel John Murray · R489 · Written finite-dimensional result**

[Guide](README.md) · [Exact slope](Spectrum.md) · [Four sites](Four.md) · [Finite errors](Errors.md) · [Formal scope](Kernels.md)

Two records are physically distinct. Could an apparatus tell them apart using a question that commutes with its own generator? There is an exact test in terms of returns. When that fails we can also ask how far a question must depart from commutation at a given reliability.

## Inputs

The [one-law theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) gives a finite complex matrix representation in which returns are traces of products. We use finite linear combinations of recorded words as in the [path argument](../Draft-R486/Paths.md). Here we additionally specify a Hermitian generator $H$ and two orthogonal rank-one projections $P=uu^\dagger,Q=vv^\dagger$ in that span. Both vectors have norm one. Check projection and orthogonality equations by traces of squared residuals, and rank one by trace one. We assume the requisite words and coefficients are available. The law alone selects neither a generator nor a laboratory method for implementing the tests.

An effect $0\le F\le I$ is a yes/no test. Its contrast is $d=\mathrm{Tr}((Q-P)F)$. Reversing the outcome changes the sign. With equal priors the success probability is $(1+d)/2$. In energy units define

```math
 c_H(d)=\min\{\|[H,F]\|_{\rm op}:0\le F\le I,\ \mathrm{Tr}((Q-P)F)=d\},\qquad 0\le d\le1.
```

The feasible set is compact and contains $dQ$. The curve is convex by mixing, nonnegative and nondecreasing since $c_H(0)=0$. It is invariant under common unitary conjugation, independent of energy origin and homogeneous in generator scale. For fixed $F$, the largest absolute instantaneous change in its probability over all input states evolving under $H$ is $`\|[H,F]\|_{\rm op}/\hbar`$, by the spectral theorem applied to $i[H,F]$. Thus the curve gives the smallest possible worst-case instantaneous drift. It says nothing by itself about dissipated heat, measurement disturbance or elapsed readout time.

## Exact reconstruction without a dimension supplied

Let $\lambda_i$ be the distinct eigenvalues with weight on at least one tag, and $\Pi_i$ their spectral projections. Suppose there are $r$ such levels. Measure

```math
 m_j=\mathrm{Tr}((P+Q)H^j),\qquad M_t=(m_{a+b})_{0\le a,b\le t}.
```

For every polynomial $h$ of degree at most $t$, the quadratic form on its coefficients is $`\|h(H)u\|^2+\|h(H)v\|^2`$. The first singular matrix is $M_r$. Its monic null polynomial is the product of $x-\lambda_i$. This stopping rule uses exact arithmetic. It need not be stable with noisy data.

Take interpolation polynomials $L_i$ of degree at most $r-1$ with values $\delta_{ij}$ on the occupied levels. On either tag $L_i(H)$ acts like $\Pi_i$ regardless of other levels. Recover

$$
 p_i=\mathrm{Tr}(P L_i(H)),\quad q_i=\mathrm{Tr}(Q L_i(H)),\quad
 C_{ij}=\mathrm{Tr}(P L_i(H)Q L_j(H))=z_i\overline{z_j},\quad z_i=u^\dagger\Pi_i v.
$$

Single-tag powers through $2r$ and mixed words $\mathrm{Tr}(PH^aQH^b)$ for $`0\le a,b<r`$ suffice. If $C$ vanishes all $z_i$ vanish. Otherwise divide a column by the square root of its positive diagonal entry to recover $z$ up to the common phase of $v$. In each level realize two vectors with Gram matrix

```math
 \begin{pmatrix}p_i&z_i\\\overline{z_i}&q_i\end{pmatrix}.
```

Their direct sums reconstruct the tags and the action of $H$ on their joint cyclic space $`\mathcal K=\mathrm{span}\{H^j u,H^j v:j\ge0\}`$ up to unitary equivalence. Its dimension is at most $2r$. That space reduces $H$. Compressing any effect to it preserves contrast and cannot increase the commutator norm. Conversely extend by $I/2$ on its complement. This preserves both. The reconstructed finite optimization therefore gives the **entire** curve. A formula for its first segment is given [here](Spectrum.md).

If $u^\dagger H^j v\ne0$ then $PH^jQ$ supplies a multiple of the dyad $uv^\dagger$. Multiplying dyads by powers on both sides spans every matrix on $\mathcal K$. Its identity projection and the global identity supply the extension. Otherwise the two cyclic spaces are orthogonal and reducing. Projection onto the second, obtained from its own dyads, distinguishes the tags perfectly while commuting with $H$. Experimental access to such combinations is a separate assumption.

## The threshold for a stationary answer

A commuting effect is block diagonal in energy. Its maximum contrast is

```math
 d_0=\tfrac12\sum_i\|\Pi_i(Q-P)\Pi_i\|_1
 =\tfrac12\sum_i\sqrt{(p_i+q_i)^2-4|z_i|^2}.
```

Here $`\|\cdot\|_1`$ denotes trace norm. Choose the positive spectral projection in each block and use zero total trace. The second equality follows from the two possibly nonzero eigenvalues of the difference of two rank-one blocks. Their product is $|z_i|^2-p_iq_i$ with a zero eigenvalue added if necessary. Scaling the maximizing effect gives exactly $c_H(d)=0$ for $0\le d\le d_0$.

So $d_0=0$ precisely when the two tagged vectors in each occupied eigenspace coincide up to phase. For real vertex states this is [strong cospectrality, Godsil and Smith](https://arxiv.org/abs/1709.07975). A positive $d_0$ makes the unconstrained spectral distance infinite. The bounded question still has a finite curve. When $d_0=0$, maximizing contrast divided by commutator norm over arbitrary self-adjoint observables gives the initial inverse slope since scaling and adding a constant fit every direction into the effect interval. For context see [D'Andrea and Martinetti on spectral distance duality](https://arxiv.org/abs/1807.06935).

## A control that breaks reconstruction from separate readings

Take $H=\mathrm{diag}(1,1,-1,-1)$, $u=(e_1+e_3)/\sqrt2$, $v=(e_1-e_3)/\sqrt2$, $w=(e_2+e_4)/\sqrt2$. Every single-tag moment agrees among the three. On $u,v$ the generator interchanges the tags. One commutator entry has magnitude $d$, attained in norm by a diagonal test, so $c_H(d)=d$. For $u,w$ the supports in each level are orthogonal, so the curve vanishes. The mixed return $\mathrm{Tr}(PHQH)$ is respectively 1 and 0. This single comparison distinguishes alternatives that no number of separate readings could tell apart.

[Reconstruction and error tests](moments.py) · [Transcript](moments.txt)
