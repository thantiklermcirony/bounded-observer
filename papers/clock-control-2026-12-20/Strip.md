# The three-order linear strip

Use the three rows of [the clock calculation](ORDER.md) other than $(6,5,5,5)$. Assume a finite linear stencil, even-translation covariance, symmetric inputs and outputs, conservation and reciprocity with ordered indices. This calculation does not classify nonlinear direct rules. [Exact transcript](Strip.txt) · [Stable example](Shift.md)

Write $T$ for translation by $u=(10,12,12,12)$ and $S$ for translation by $v=(2,2,2,2)$, both in doubled coordinates.

**Result.** Every such rule is
$$
W^{ij}=\sum_a P_a H_{ia,ja},\qquad
P_i=f_i(T)\quad(i=1,2,3),\qquad
P_0=f_0(T)+Sg(T)+S^{-1}g(T^{-1}).
$$
The $f_a$ are finite real Laurent polynomials invariant under inversion. The finite real Laurent polynomial $g$ is arbitrary. In particular the shared line alone misses one pair of shifted generators. Every rule displayed satisfies the original three access restrictions. The spatial generator uses only spatial differences contributing at most 10 units and $S$ contributes 2 more. Each $T$ has zero rank in all three orders.

## Exact finite calculation for the whole infinite strip

[Strip.py](Strip.py) uses fraction-free integer elimination. Unit scales suffice since dividing $h_{ij}$ by $\alpha_i\alpha_j$ and multiplying $W^{ij}$ by the same factor preserves the pairing and reduces gauge and conservation to unit scales. Each generator is rescaled by a nonzero constant. Reciprocity gives both sides of each cut and makes the output invariant under compact symmetrized gradients by conservation.

At displacement $(t,x)$ define $w_i=6t+5(2x_i-\sum x_k)$ for spatial $i$. Then $x_i=6t/5-(w_j+w_k)/10$ with $`\{i,j,k\}=\{1,2,3\}`$. Since $|w_i|\le12$, each coordinate is within 2.4 of $6t/5$. Enumerating this finite box with even sum suffices. All positions repeat up to $u$ after ten times.

For one output component, let the variables be its kernel coefficients indexed by admissible input step and offset. In the times 1 through 9, form the rows of the gradient map restricted to vector controls at times 2 through 8. No input outside that window is affected by these controls. The boundary times are 1,2,8,9 and the gap times are 3 through 7.

| Output | Boundary rows | Boundary rank | Gap rows | Combined rank |
| --- | ---: | ---: | ---: | ---: |
| diagonal | 144 | 114 | 46 | 160 |
| mixed time | 132 | 54 | 54 | 108 |
| mixed spatial | 132 | 104 | 46 | 150 |

The entire set of gap rows is independent modulo the boundary rows. Every row relation therefore has zero coefficients on the gap. This holds after any translation by $u$, so the stencil splits into separate blocks of times $-2,\ldots,2$ around multiples of $u$. Taking one difference in either index cannot couple two blocks.

Within a single block form the full gradient rows and a basis of their relations, then apply output divergence to those basis stencils.

| Output | Step rows | Gradient rank | Relations |
| --- | ---: | ---: | ---: |
| diagonal | 198 | 182 | 16 |
| mixed time | 153 | 149 | 4 |
| mixed spatial | 177 | 169 | 8 |

On the $4\cdot16+3\cdot4+3\cdot8=100$ remaining coefficients, divergence has rank 94. The checker verifies six independent solutions. Four are the ordinary coincident generators. Two are the translates by $\pm v$ of $H_{i0,j0}$. Taking the weighted transpose fixes the four and exchanges the pair. Reflection also sends block $m$ to block $-m$. This proves the stated classification.

## An additional argument excluding long translations under mode stability

This part is a written argument independent of the finite rank check. Require the same bounded two-sided vacuum curvature for all real spatial frequencies as in [the wave criterion](ORDER.md). Then each $f_i$ for spatial $i$ must be constant. Also $f_0$ and $g$ are constant. The surviving $S$ term is still allowed and needs a separate stability test.

Use a temporal multiplier $z$ per tick and an axial spatial multiplier $x$ per full step along axis $j$. Thus $T=z^5x^6$ and $S=zx$. Set $A=\alpha_0^2(z+z^{-1}-2)$, $B=\alpha_j^2(x+x^{-1}-2)$. For $i,l$ the other two spatial axes, the transverse mixed step $h_{il}$ by itself has scalar vacuum equation
$$
F_j(z,x)=A f_j(T)+B P_0(T,S)=0 .
$$
A zero polynomial in $z$ at some unit $x$ is impossible since then growth is unrestricted. At $x=1$, $f_j$ must be nonzero with $f_j(1)\ne0$. A zero at 1 would give a root of order at least four for $F_j$ by inversion symmetry, allowing a cubic time history with growing curvature. All other nonzero roots of $F_j$ at unit $x$ must have modulus one and be simple. A repeated root gives the derivative of the plane wave with respect to $z$, whose curvature grows unless both differences vanish. The same test requires every root of $f_i$ to have modulus one and differ from 1.

Let $m$ be the largest exponent of $f_j$. The Laurent width of $F_j$ in $z$ is exactly $d=10m+2$ for all unit $x$. It has this width at $x=1$. For the generic largest and smallest exponents, neither extreme coefficient can disappear at any unit $x$. Otherwise as that point is approached from generic $x$, factoring into roots of unit modulus bounds all coefficients by a fixed multiple of the vanishing extreme coefficient. This would give the zero polynomial.

**Winding observation.** For any such family of width $d$ not divisible by 5, the values $z^5x^6$ on the roots meet every point of the unit circle. If some point were missed, one single-valued continuous argument off that point could be summed over the roots, counting multiplicities, giving zero winding for their product after the transformation. The actual winding is $5w+6d$ where $w$ is the integer winding of the product of the roots $z$. This cannot vanish. Roots need only vary as an unordered multiset, which follows by compactness of the unit circle and uniqueness of polynomial factorization.

Fix a root $s$ of $f_i$ and choose $j\ne i$. At a nonzero axial difference pair the symmetric form on the three transverse directions is diagonal with entries $a=f_i(T), b=f_l(T), c=F_j$, up to nonvanishing factors. Indeed use the two untouched axes and the vector $(d_j,-d_0)$ on the time-axis plane, extending to a basis locally analytic in $z$ wherever either difference is nonzero. The alternating-pair formula gives on the three transverse diagonal amplitudes the block

```math
\begin{pmatrix}0&c&b\\ c&0&a\\ b&a&0\end{pmatrix}.
```

The determinant is $2abc$. If exactly two diagonal weights vanish the block has rank two and the determinant has at least a double zero in $z$. This contradicts stability. For example when $a=c=0$ and $b\ne0$ at the point, multiply the displayed matrix by $(-a,b,-c)^{\mathsf T}$ to get $(0,-2ac,0)^{\mathsf T}$. This is a nonvanishing analytic amplitude with a residual of at least second order. Permute for the other cases. To lift back, take the two untouched directions and $(d_j,-d_0)$ in the kernel of the difference covector, completing the basis by any analytic vector on which that covector takes value one. In this basis the only loop components needed are the transverse symmetric entries of the step tensor, multiplied by fixed signs. Returning to the original basis multiplies the residual by analytic invertible factors. Differentiating its plane wave gives an exact vacuum mode with growing curvature. The basis change is analytic locally even on the staggered lattice by choosing a local square root of $z$. The selected amplitude has nonzero curvature because it is transverse modulo gradients. If the determinant vanishes identically the same column works.

If $f_l(s)\ne0$, the winding observation supplies a root of $F_j$ with $T=s$, producing precisely two zero weights. If $f_l(s)=0$, the same instability occurs unless $F_j$ is zero everywhere on the unit curve $T=s$. In that case $T-s$ divides $F_j$ as a Laurent polynomial. Indeed $T,S$ are unimodular coordinates with $z=S^6/T$, $x=T/S^5$, and the Laurent polynomial at $T=s$ vanishes for every unit $S$. If $d<5$ divisibility is already impossible. Otherwise the quotient has width $d-5$ and all its roots remain on the unit circle. Applying the winding observation to the quotient produces a double scalar root at $T=s$, also impossible. Both differences cannot vanish since $s\ne1$.

Consequently every spatial $f_i$ is constant by inversion symmetry. Now $d=2$ and the extreme exponents are $-1,1$ as at $x=1$. In $P_0$ the powers of $z$ from the three terms have distinct residues $0,1,-1$ modulo 5. Thus no power beyond $-1,0,1$ can occur, forcing $f_0$ and $g$ constant as well. This argument assumes the full circle of real spatial frequencies, not just one finite torus.

## Exact stability region for the remaining five constants

The last six results in [Signature.lean](Signature.lean) check the discriminant identity, a sufficient positive margin in the example, uniqueness from one phase, the signed axial factors and the two-zero matrix identity. The winding and mode reductions are written proofs.

[The example that changes the sign](Shift.md) corresponds to one subfamily. Write $P_0=t+\gamma(2-S-S^{-1})$ and $P_i=p_i\ne0$ for the remaining constants. The strict criterion below applies to all spatial frequencies of the infinite grid. The variables are independent of clock index.

First, $t\ne0$. To see this without dividing by a possibly singular time symbol, use a spatial amplitude $h$ with no time entries, with $\sum_j d_j h_{ji}/p_j=0$ and $\sum_j h_{jj}/p_j=0$ on spatial indices. On these amplitudes the time outputs vanish and each spatial output is a fixed nonzero factor times
$$
 \left(d_0^2+P_0\sum_{j=1}^3 d_j^2/p_j\right)h_{il}.
$$
This follows by first taking scalar nonzero $P_0$ in the Ricci identity, cancelling that scalar, and using polynomial identity before substituting the operator. Choose two spatial indices $r,l$ with $1/p_r+1/p_l\ne0$, possible since the three reciprocals cannot cancel pairwise. Give them phases $k_r=-k_l$ strictly between zero and $\pi$ in magnitude and set the third phase to zero. The spatial difference covector is non-null for the reciprocal weights. The four homogeneous constraints on six symmetric entries allow a nonzero amplitude. Its spatial curvature is nonzero. Indeed zero spatial loops would make it a gradient, by aligning a basis with the nonzero spatial covector, and the divergence equation for a gradient has eigenvalues proportional to the nonzero squared covector and twice that value. If $t=0$, the shift combination kills an affine time factor at this phase sum. So does $d_0^2$. This would allow linearly growing spatial curvature.

The axial modes at small frequency require $b_i=-(t/p_i)(\alpha_i/\alpha_0)^2>0$. If the sign is wrong, the time polynomial has no unit roots for sufficiently small nonzero axial phase. Away from zero temporal phase the time term dominates as the spatial phase goes to zero. Near zero the time term and spatial term have the same sign. The extreme coefficients remain nonzero there. Thus all spatial $p_i$ have the same sign.

Put $\delta=\gamma/(-t)$, $s=\sum k_i$ and $\rho=\sum b_i\sin^2(k_i/2)$. For each nonzero spatial phase the exact additional condition is
$$
 \boxed{1-4\delta\sin^2(s/2)-(1-4\delta)\rho>0.}
$$
This is a necessary and sufficient test on the entire spatial phase cube. The common overall multiplier remains undetermined.

**Proof.** Multiplying Ricci by $P_0$ and cancelling gradients as in [the short-shift proof](Shift.md) gives the scalar equation above for every curvature entry. The spatial weights have one sign, so a nonzero spatial amplitude obeying the four transverse and trace conditions exists at every nonzero spatial frequency and carries nonzero curvature. Thus a scalar instability always lifts to the tensor equation. The homogeneous case gives zero curvature.

With time multiplier $e^{-\mathrm i\omega}$, the scalar condition becomes
$$
 1-2\rho(1-2\delta)=\cos\omega+4\delta\rho\cos(s-\omega).
$$
If the two sides form a nonconstant trigonometric equation, there are two distinct unit roots exactly when the squared amplitude on the right exceeds the squared constant on the left. Their difference is
$$
 1+8\delta\rho\cos s+16\delta^2\rho^2-(1-2\rho(1-2\delta))^2
 =4\rho\left(1-4\delta\sin^2(s/2)-(1-4\delta)\rho\right).
$$
Equality gives a repeated root or an identically zero equation. A negative difference gives growing solutions unless the right amplitude vanishes with a nonzero left constant. Even this exceptional case cannot rescue **all-frequency** stability. Nearby nonzero phases with nonzero right amplitude still have negative difference by continuity. Such phases exist by varying the sum $s$. This proves the criterion. At $\delta=0$ it reduces exactly to $\sum b_i<1$.

One consequence concerns identifiability. At given nonzero $\rho$ the measured phase constrains
$$
 \sin^2(\omega/2)=\rho\big(1-4\delta\sin^2((s-\omega)/2)\big).
$$
After the long-wave axial ratios have been calibrated, one phase with $s-\omega$ away from multiples of $2\pi$ determines $\delta$. All other phases become tests. A measured response to a source is still needed for the overall gain.
