# How much could a larger hidden system change the answer?

**R489 · [Model](Main.md) · [Formal inequalities](Transfer.lean) · [Test](moments.py) · [Results](moments.txt)**

Fix the two tags exactly. Let $V$ be an isometry taking the two small tags to the corresponding large ones. Let $A,H$ be the small and large Hermitian generators. Write $`\epsilon=\|HV-VA\|_{\rm op}`$. Then simultaneously at every contrast,
$$
 |c_H(d)-c_A(d)|\le\epsilon.
$$

Center each effect by subtracting $I/2$. The constraint becomes self-adjointness and norm at most $1/2$. Compression $F\mapsto V^\dagger F V$ and lifting $G\mapsto V G V^\dagger$ preserve those conditions and preserve contrast. The lift returns a half-yes test on the complement after undoing centering. Put $E=HV-VA$. The difference
$$
 [H,VGV^\dagger]-V[A,G]V^\dagger=EGV^\dagger-VGE^\dagger
$$
has norm at most $\epsilon$. The reverse estimate follows by interchanging the roles of $H,A$ and $V,V^\dagger$. Apply each inequality to a minimizer. [Lean](Kernels.md) checks the two norm estimates with contractions in one ring, applicable by embedding the two spaces as blocks of their direct sum. The coefficient one is sharp in general. With $V=I$, $A=0$ and $H$ swapping two tags, the gap at $d=1$ equals one.

## A certificate for a proposed small model

For fixed $V$, choose $A=V^\dagger HV$ to minimize the residual by orthogonal projection. Then

```math
 \epsilon^2=\|V^\dagger H^2 V-A^2\|_{\rm op}.
```

If a small effect has price $U$, its centered lift has commutator blocks bounded in norm by the entries of

```math
 \begin{pmatrix}U&\epsilon/2\\ \epsilon/2&0\end{pmatrix}.
```

Indeed $V^\dagger E=0$ and the complementary block of the centered lift vanishes. Applying this real matrix to the pair of block vector norms gives the improved upper bound $(U+\sqrt{U^2+\epsilon^2})/2$.

For any trial $A$, a small lower bound is

```math
 L=\lambda d-\tfrac12\| i[Y,A]-\lambda\Delta\|_1,\qquad
 Y=Y^\dagger,\quad\|Y\|_1\le1,\quad\lambda\in\mathbb R
```

where $\Delta$ is the small tag difference. Pair $Y$ with $i[A,G]$, cycle the trace and use $`\|G\|\le1/2`$. Thus $c_H(d)\ge\max(0,L-\epsilon)$. A feasible effect gives $c_H(d)\le U+\epsilon$ for arbitrary $A$.

## If the chosen columns are only nearly orthonormal

Take $X$ with first two columns the exact tags, followed by combinations of their powers under $H$. Put $M=X^\dagger X$, $`\|M-I\|\le g<1`$. In blocks its top row is $(I,B)$. Set

```math
 S=(M_{22}-B^\dagger B)^{-1/2},\qquad R=\begin{pmatrix}I&-BS\\0&S\end{pmatrix}.
```

Then $V=XR$ is isometric with both anchors fixed. Since $RR^\dagger=M^{-1}$, $`\|R\|\le1/\sqrt{1-g}`$ and $`S^2=(M^{-1})_{22}`$. The spectral bounds on $S$ and $`\|B\|\le g`$ give

```math
 \|R-I\|\le k_g=\sqrt{g^2/(1-g)+(1/\sqrt{1-g}-1)^2}.
```

For $Z=HX-XA$ use $HV-VA=ZR+X[A-aI,R-I]$ to obtain, for any real $a$,

```math
 \epsilon\le\|Z\|/\sqrt{1-g}+2\sqrt{1+g}\,k_g\|A-aI\|.
```

These estimates use $M$ and $Z^\dagger Z$. Their entries follow from the single and mixed returns by expanding inner products. Cross amplitudes can be recovered up to a common phase from the rank-one matrix of their pair products, using a nonzero pivot. Choose the relative tag phase and trial coefficients consistently. In a noisy experiment a pivot whose lower confidence limit is zero cannot support this division. One needs simultaneous bounds including all statistical and rounding errors. Treating a small eigenvalue as zero would provide no such guarantee.

## Example

For the unit four-site path with arbitrary extra levels attached only at the two interior sites, choose columns $u,Hu,Hv,v$ in that order and place the two anchors at the ends by permutation. These four columns are orthonormal. If the norm of the coupling to the extra levels is at most $0.001$, the residual is at most $0.001$ regardless of the energy scale outside. The required inner products involve powers through four, with a mixed pivot available at degree three on each side. At 98% correct the true price lies between $0.428325051$ and $0.430325052$. At certainty it lies between $0.499$ and $0.501$. These are synthetic bounds with exact anchors. Unknown preparation errors and unknown experimental controls need additional analysis.
