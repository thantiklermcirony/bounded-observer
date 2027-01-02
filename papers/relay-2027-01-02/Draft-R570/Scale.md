# The number of distinguishable orientations and the size of a clean register

**Bounded Observer R570 · Written theorem for independent review**  
[Physical application](Site.md) · [Controllers](Control.md) · [Finite checks](scale.py) · [Transcript](scale.txt)

A reader can rotate the internal components of a sample without distinguishing its individual carriers. How many messages can those rotations write? A different question asks how large a blank quantum register the same sample already contains. The two answers agree up to a constant factor under the hypotheses below. The constant can depend on the allowed error. No assumption about spatial dimension or distance between physical objects enters this calculation.

## 1. The quantities being compared

Take $d$ internal components, fixed, on $N$ orbitals. The site is the fermion Fock space over $\mathbb C^d\otimes\mathbb C^N$. Write $R(U)=\Gamma(U\otimes I_N)$ for $U\in U(d)$. All collective operations commute with changing the orbital basis by any $U(N)$. This symmetry is a restriction on the reader. It does not follow from ignorance of a basis alone.

Let $\rho$ be a number-preserving Gaussian state of one-particle occupation $C$ with $0\le C\le I$. This includes a part of a Slater determinant as in [R569](../Draft-R569/Cut.md). Define $H$ by $\mathrm{tr}(HX)=\mathrm{Tr}(C(X\otimes I_N))$. Write its eigenvalues in decreasing order as $h_1,\ldots,h_d$ in $[0,N]$. Use both the eigenvalue gaps $g_{ij}=h_i-h_j$ for $`i<j`$ and the following number

```math
 \mathcal B_N=\prod_{i<j}(1+g_{ij}/\sqrt N)^2.
```

Assume for every complex $d$ by $d$ matrix $X$, writing $\widehat X=X\otimes I_N$,

```math
 \mathrm{Tr}(C\widehat X^\dagger(I-C)\widehat X)
 \ge \nu N\|X\|_F^2
 \tag{1}
```

with fixed $\nu>0$. This lower fluctuation bound is used for the converse only. It is checked for the model in [Site](Site.md). It excludes some exactly pure or exactly constrained directions. The upper bound with coefficient one is automatic.

The collective algebra is the complex linear span of $R(U)$, a finite-dimensional star algebra. Write its block decomposition as $\bigoplus_\lambda \mathrm{End}(V_\lambda)\otimes I_{\mathcal M_\lambda}$ with $d_\lambda=\dim V_\lambda$. Central labels can be read. The reader cannot move information into arbitrary addresses of the multiplicity spaces $\mathcal M_\lambda$.

* **Messages.** A sender chooses one of $M$ operations $R(U_x)$. One common collective measurement must identify the chosen label with error at most $\epsilon$ for each label.
* **Clean quantum dimension.** In every block, choose a subspace of $V_\lambda$ identified with $\mathbb C^r\otimes \mathcal K_\lambda$, leaving any unused dimensions aside. The input weight in the logical-zero subspace $|0\rangle\otimes\mathcal K_\lambda$, summed over blocks, must be at least $1-\epsilon$. Zero-dimensional choices on bad blocks are allowed. There is no postselection or additional fresh register in this definition. A coherent state on the good subspace factors with a pure logical zero even when the other degrees of freedom have a purification. For weight $1-\epsilon$ the actual purification is within $\sqrt{2\epsilon}$ in vector norm of such a state by normalized projection. The quality statement for later unitaries counts this error once.

**Theorem.** For fixed $0<\epsilon<1/2$, both the maximum $M$ and the maximum $r$ are between $c_{d,\epsilon}\mathcal B_N$ and $C_{d,\nu,\epsilon}\mathcal B_N$. The upper bound on messages holds even for average error and arbitrary collective unitary writers. The constructions can use $H$. In the two-band application a common choice independent of the individual tuple suffices. These are alternative uses of a single sample. Summing their capacities would double count it.

The factor $\sqrt N$ is a fluctuation scale in an occupation count. A pair of bands separated by order $\sqrt N$ adds a bounded factor. A pair separated by order $N$ adds order $N$. If the mean has extensive gaps between groups of multiplicities $m_a$ and all within-group gaps are $O(\sqrt N)$, either capacity in bits is

$$
 \frac{d^2-\sum_a m_a^2}{2}\log_2 N+O_{d,\nu,\epsilon}(1).
$$

Here constants in the gap assumptions enter the remainder. The coefficient is half the real dimension of the space of distinguished group orientations. This calculation also handles intermediate separations via $\mathcal B_N$.

## 2. A weighted occupation bound

We use the finite-dimensional highest-weight theory of $U(d)$, including [Weyl's dimension formula](https://pi.math.cornell.edu/~allenk/courses/16spring/WCFandGC.pdf). A polynomial sector has a nonincreasing list of integers $\lambda_i$ between zero and $N$, since its highest vector is a weight vector of this Fock representation. In a basis diagonalizing $H$, put $J_{ij}=d\Gamma(E_{ij}\otimes I_N)$. The commuting $J_{ii}$ have joint occupation weight $m=(m_i)$. Put

$$
 A=\sum_{ij}(J_{ij}-\delta_{ij}h_i I)^\dagger
                   (J_{ij}-\delta_{ij}h_i I).
$$

By the Gaussian covariance identity $\langle A\rangle\le d^2 N$. This identity follows by compressing the Slater determinant, or by filling the columns $(\sqrt C,\sqrt{I-C})^T$ on a doubled one-particle space and applying the wedge identity in [Cut §1](../Draft-R569/Cut.md). The same argument gives $`\mathrm{Var}\,d\Gamma(\widehat X)\le N\|X\|_F^2`$ for Hermitian $X$.

The quadratic Casimir $\sum J_{ji}J_{ij}$ commutes with all generators by the matrix-unit brackets. On a highest vector the raising operators $J_{ij}$ for $`i<j`$ vanish, so its scalar is $`\sum_i\lambda_i^2+\sum_{i<j}(\lambda_i-\lambda_j)`$. Therefore on every weight in each sector

```math
 A(\lambda,m)=
 \|\lambda-h\|_2^2 + 2\sum_i h_i(\lambda_i-m_i)
 +\sum_{i<j}(\lambda_i-\lambda_j).
 \tag{2}
```

Each of the three terms in (2) is nonnegative. In particular a lowering operator $J_{ji}$ for $`i<j`$ incurs cost $g_{ij}$ in the middle sum before doubling. Ordered lowering monomials span the sector by commuting generators past one another, moving all raising operators to the right, and then acting on the highest vector. Each interchange adds a term of lower degree by the bracket relation. Thus the nonnegativity holds on every occurring weight. Markov's inequality gives

$$
 \Pr(A>K N)\le d^2/K .
$$

These probabilities refer to commuting block and weight projectors. The state itself need not be diagonal in the weight basis.

## 3. How large a blank fits inside the likely subspace?

Fix $K>d^2/\epsilon$. In the ordered list $h$, put a cut wherever $h_i-h_{i+1}>4\sqrt{KN}$. Call pairs whose indices lie across at least one cut separated. For all other pairs $g_{ij}\le 4d\sqrt{KN}$.

In a block with $`\|\lambda-h\|_2^2\le KN`$, define

```math
 d_0=\prod_{i<j\ \mathrm{in\ the\ same\ group}}
  \frac{\lambda_i-\lambda_j+j-i}{j-i}.
```

The lowering monomials confined to individual groups, acting on the highest vector, span the corresponding product of irreducibles of dimension $d_0$. Indeed the vector is highest for each factor. In a unitary decomposition all of its nonzero projections are highest with the same highest weights. The cyclic span is one copy of that representation. Order all other lowering operators to the left of the within-group ones. Keeping only weights with $A\le KN$ permits at most $\lfloor KN/(2g_{ij})\rfloor$ uses of each separated operator. Hence the whole likely subspace in the block has dimension at most

$$
 d_0\prod_{\rm separated}\left(1+\lfloor KN/(2g_{ij})\rfloor\right).
$$

In the full dimension formula the factors omitted from $d_0$ are at least $g_{ij}/(2d)$ on separated pairs. Since $g_{ij}\le N$, the dimension fraction is bounded by

```math
 \prod_{\rm separated} \frac{C_{d,K}N}{g_{ij}^2}
 \le C'_{d,K}/\mathcal B_N.
```

Within-group factors of $\mathcal B_N$ are bounded by constants. In each block fit the entire likely subspace as the zero slice of a logical dimension $`r=\lfloor \mathcal B_N/C'_{d,K}\rfloor`$ when that number is positive. This just uses $r$ orthogonal copies of the same dimension within $V_\lambda$. Dimension one always works. This proves the clean lower bound.

## 4. Why the reader cannot do better in the same algebra

Write $\rho_\lambda$ for the unnormalized state on $V_\lambda$ after tracing out multiplicities within that block, and $`\varphi(U)=\mathrm{tr}\,\rho R(U)`$. The lower bound (1) forces this coefficient to be localized near identity. In the doubled-space purification let $F$ be the occupied isometry and let $W$ act by $\widehat U$ on the site and identity elsewhere. Then

```math
 |\varphi(U)|^2
 =|\det(F^\dagger W F)|^2
 \le \exp[-\|(I-FF^\dagger)W F\|_F^2]
 \le \exp[-\nu N\|U-I\|_F^2].
```

For the first bound use $1-x\le e^{-x}$ on the losses of squared singular values. For the second, replace $W$ by $W-I$ inside the norm. The squared norm becomes the left side of (1) with $X=U-I$. A fixed neighborhood of identity in $U(d)$ has smooth bounded Haar density in exponential coordinates of real dimension $d^2$ and distance comparable to the coordinate norm. The rest contributes exponentially little. Thus $`\int|\varphi(U)|\,dU\le C_{d,\nu} N^{-d^2/2}`$.

By orthogonality of the irreducible matrix coefficients,

```math
 \rho_\lambda=d_\lambda\int\varphi(U)R_\lambda(U)^\dagger\,dU,
 \qquad \|\rho_\lambda\|_{\rm op}
 \le C_{d,\nu} d_\lambda N^{-d^2/2}.
```

One can obtain the identity by averaging a matrix unit between two representations. Its average intertwines them, hence vanishes for inequivalent irreducibles and equals its trace times identity divided by dimension for identical ones.

Restrict first to $`\|\lambda-h\|_2^2\le K N`$. The total weight lost is at most $d^2/K$, also after any collective unitary. The number of remaining lists is at most $C_{d,K}N^{d/2}$. Weyl's formula gives $d_\lambda^2\le C_{d,K} N^{d(d-1)/2}\mathcal B_N$ on this set. Consequently

```math
 \sum_{\lambda\ \mathrm{retained}} d_\lambda \|\rho_\lambda\|_{\rm op}
 \le C_{d,K,\nu}\mathcal B_N.
```

A zero slice has rank at most $d_\lambda/r$ in the block. Its success probability is at most $d^2/K+C\mathcal B_N/r$. For a message code, sum the traces of all its decoding effects in each block to obtain $d_\lambda$. Each transmitted state in that block has the same operator norm. Uniform success is at most $d^2/K+C\mathcal B_N/M$. Fix sufficiently large $K$ to get both converses. In particular if either dimension divided by $\mathcal B_N$ tends to infinity, success tends to zero by letting $K$ tend to infinity last.

## 5. Encoding by ordinary internal rotations

It remains to show enough distinct messages using just the linear rotations. Give the orbit of $H$ the Frobenius distance between mean matrices. This norm comes from the variance bound on the allowed tests. It is unrelated to a metric on space.

**Volume estimate.** For $s>0$ and normalized Haar measure,

```math
 \Pr(\|[H,U]\|_F\le s)
 \asymp_d \prod_{i<j}(1+g_{ij}/s)^{-2}.
```

For the lower bound exponentiate a small box of skew-Hermitian matrices $Y$ with bounded small diagonal and each off-diagonal complex entry bounded by $c_d/(1+g_{ij}/s)$. Then $`\|[H,e^Y]\|_F\le\|[H,Y]\|_F`$ by integrating unitary translates. Haar density is bounded below on the box.

For the upper bound cluster consecutive $h_i$ with cuts at gaps $>Ls$ for a sufficiently large constant $L$ depending only on $d$. The off-block Frobenius norm of $U$ is at most $1/L$. The unitary is within $O_d(1/L)$ of the corresponding block subgroup by polar decomposition of its diagonal blocks. Indeed the sum of the squared singular-value losses relative to one is at most the squared off-block norm. Cover the subgroup by a fixed small-radius net of bounded size depending only on $d$. Write $U=K e^Y$ near one such net point $K$, in a fixed exponential chart near identity. The within-block diameters of the spectrum are at most $dLs$, so $`\|[H,K]\|_F\le C_d s`$. Thus $`\|[H,K^\dagger U]\|_F\le C'_d s`$ and the convergent series for $\log(I+Z)$ at $`\|Z\|<1/2`$ gives $`\|[H,Y]\|_F\le C''_d s`$ by telescoping powers. The entries of $Y$ then obey the preceding box bounds up to fixed constants. Bounded chart density proves the estimate.

A maximal separated list of orbit points at distance $A\sqrt N$ covers the orbit by balls of that radius. The volume bound gives at least $c_{d,A}\mathcal B_N$ members. Compactness gives finiteness.

**Readout with a single sample.** Use a fixed orthonormal Hermitian basis of $d^2$ matrices. Sequentially measure each corresponding collective observable with bins of width $B\sqrt N$, using a uniformly random offset of the grid for each coordinate. Keep the bin index, without resolving eigenvalues within the bin. On the initial translated state the chance of missing the bin containing the mean, averaged over offsets, is at most $1/B$ by the variance bound and Cauchy–Schwarz. Indeed two numbers at separation $u$ land in different bins with probability at most $|u|/(B\sqrt N)$.

For fixed offsets purify the input. The vector on the branch of all correct bins differs from the original by at most the sum of the square roots of the individual initial miss probabilities, by telescoping the product of projections. The average failure on this branch is at most $2d^2/\sqrt B$. On success the list of bin centers reconstructs the translated $H$ within $dB\sqrt N/2$ in Frobenius norm. Choose $B$ sufficiently large, then $A>dB$, and decode by nearest neighbor. Averaging over offsets defines one measurement with the same guarantee for every message. A finite offset grid can add arbitrarily small error by bounding each miss probability by the previous estimate plus grid discrepancy. This completes the proof.

## 6. Limits and prior work

The sector method is related to [Keyl and Werner's spectrum estimation](https://arxiv.org/abs/quant-ph/0102027) and [quantum compression of identically prepared mixed states](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.116.080501). Independent identical tensor copies are not required here. The Gaussian input supplies both the variance estimate and the Fourier decay. The measurement lower bound needs only the variance estimate. The upper bounds would also work with a different proof of the same integrated Fourier decay. No priority claim is made.

Mean separation at the fluctuation scale achieves the leading count. Higher moments can distinguish extra messages. One clean quantum dimension requires a place for the input state to fit under the same access restriction. Changing the operational algebra or the fluctuation condition can change the answer. In particular the calibrated reader in [Purity](Purity.md) can distinguish orbital modes.

The [finite calculations](scale.txt) use exact character counts and model states in small dimensions, together with checks of the fluctuation and block bounds. The uniform theorem for fixed internal dimension is an analytical argument.
