# From a period on three records to a period on every record of a qubit

**R518 · Written extension of the R517 clock · [Proof dependencies](Kernels.md) · [Calculations](orbit.py)**

## 1. The conclusion

In a reconstructed or separately justified four-level system, use one two-level reference and the same joint step as in [Protect](Protect.md). Reuse the **reduced** step $T$ with a fresh neutral reference each time. Compare independently prepared system records by the calibrated qubit swap instrument. This last assumption requires a system comparison, or a correction of the trace scale if using a neutral partner. Write $T(v)=Av+b$ on the unit Bloch ball and use $p,q=T(p),r=T(q)$ for the three inputs.

Let $\delta=2(9/16-\Pr[\text{opposite signs}])$ in the two successive comparisons, and $h=\sqrt{8\delta}$. For density matrices $X,Y,Z$ of the three inputs the mean sign product is $`\mathrm{Re}\,\mathrm{Tr}(XYZ)`$. Expanding the Pauli products gives
$$
h^2=|p+q+r|^2+\sum_{v=p,q,r}(1-|v|^2).
$$
The total reference sign error $L$ is the **sum** of the three axis error probabilities.

**Result.** At $\delta=L=0$, $T$ is a proper rotation through one third of a turn and $T^3$ is the identity on the entire qubit. For finite errors there is a uniform estimate

```math
\boxed{\sup_{|v|\le1}\tfrac12|T^3(v)-v|\le\min\{1,762h+80L\}.}
```

The constants are deliberately conservative. Section 3 gives a tighter estimate using the measured planar singular values. The order $O(\sqrt\delta+L)$ cannot improve uniformly in either input. The statement is about this particular calibrated qubit. There is no claim that the whole universe, apparatus or an arbitrary extension of the qubit is periodic.

## 2. Exact triangle, imperfect reference

The identity at $h=0$ makes the three vectors unit with sum zero. Thus they form an equilateral triangle in a central plane. An affine map preserving the ball contracts distances, by applying it to opposite unit vectors. Equality on the first chord forces $b=0$ by adding the two squared output lengths on that diameter. Now $Ar=p$. Let $R$ be the proper rotation making this cycle. On the triangle plane $R^{-1}A$ is the identity. The remaining unit normal must map to a scalar multiple of itself, since a linear contraction carries saturation directions orthogonally to the images of their orthogonal complement. Write the scalar as $\lambda\in[-1,1]$.

The Choi matrix of this map, after undoing $R$ and using the normal as the imaginary axis, has singlet expectation $(\lambda-1)/4$. This follows from the Pauli expansion in [Protect](Protect.md). Its eigenvalues are invariant under system output rotation and a common change of input and output coordinates, by unitary conjugation. Therefore
$$
\lambda\ge \max(-1,1-2L),\qquad
\sup_{|v|\le1}\tfrac12|T^3(v)-v|\le
\frac{1-\max(-1,1-2L)^3}{2}.
$$
Equality holds for every $0\le L\le1$ by mixing identity and **joint** transposition with transpose weight $L$, then rotating the output system by $R$ about the imaginary axis. Every experiment confined to the triangle plane misses this error. A normal input sees the entire loss. With no loss the joint map on the chosen four-level states is actually $\mathrm{id}\otimes T$, so it too has period three there. This last statement uses Section 4 of [Protect](Protect.md).

## 3. Uniform control of the other directions

Assume $h\le1/64$. Let $U,V$ be orthonormal vectors spanning $p,q$, and $W$ their unit normal. In [Rival, Section 4](Rival.md) the elementary ball inequalities before the extra two-copy assumption give
$$
|b|^2\le1.5h,\qquad H_U+H_V\le16h,\qquad H_D=1-|b|^2-|AD|^2.
$$
They apply to the plane here since $H_U+H_V$ is unchanged by basis rotation within the plane. No extension of a swap test to two shared inputs is needed for these particular estimates.

Let $s_1,s_2$ be the singular values of $A$ restricted to this plane. Define
$$
e=2-s_1-s_2\le2-s_1^2-s_2^2=2|b|^2+H_U+H_V\le19h,\quad
t=e+2L,\quad D=4t .
$$
For the nontrivial case take $D\le1/4$. Otherwise $10D+2h\ge1$. Align the two image singular vectors to the two input singular vectors by a proper rotation $R^{-1}$. Complete the third direction by the right-handed rule. In these axes

```math
M=R^{-1}A=\begin{pmatrix}s_1&0&a_1\\0&s_2&a_2\\0&0&z\end{pmatrix}.
```

The Bell expectation $(1-s_1-s_2+z)/4$ of the rotated reduced Choi matrix is at least $-L/2$ by [Protect](Protect.md), using the Bell vector whose correlation signs relative to the identity channel are $(-,-,+)$. Off-diagonal entries and the translation give zero contribution to this expectation. Thus $1-z\le t$. This is where the reference constrains the previously unobserved direction.

By positivity of $I-M^{\mathsf T}M$, the two principal minors with the third column give
$$
s_i^2 a_i^2\le(1-s_i^2)(1-|MW|^2)\le4(1-s_i)t.
$$
Consequently $|(a_1,a_2)|\le2\sqrt{et}/(1-e)$, and $`\|M-I\|_{\rm op}\le t+2\sqrt{et}/(1-e)\le D`$. Also $|b|\le D$ by testing the ball at the input mapped by $R$ onto the direction of $b$ when it is nonzero. We have $|T(v)-Rv|\le2D$ everywhere in the ball.

The sum identity gives $|Rr-p|\le2h+4D$ by subtracting the first two step errors from $(R-I)(p+q+r)$. Thus $|R^3p-p|\le2h+8D$. Any nonidentity proper rotation in three dimensions has an axis. The length of $p$ perpendicular to that axis is at least
$$
|Rp-p|/2\ge(\sqrt{3-2h-3h^2}-2D)/2\ge0.6
$$
by the first chord bound from the sum identity. The same inequality excludes the identity here. All perpendicular vectors have the same displacement per unit length under $R^3$. Hence $`\|R^3-I\|_{\rm op}\le(2h+8D)/0.6`$. Telescoping the three uniform errors gives
$$
\sup_{|v|\le1}\tfrac12|T^3(v)-v|\le
3D+(2h+8D)/1.2\le10D+2h .
$$
This bound is valid also for $D>1/4$ by the trivial distance bound. Using $D\le76h+8L$ proves the displayed theorem. For larger $h$ the bound is already trivial.

**Sharpness in order.** A unitary rotation through $2\pi/3+\theta$ on an equatorial start has $h=|1+2\cos(2\pi/3+\theta)|$ and maximal return distance $|\sin(3\theta/2)|$. Thus the order in $h$ is necessary at $L=0$. The exact transpose mixture has return error $3L+O(L^2)$ for small $L$ at $h=0$. These are different families. At nonzero $L$ the measured error can be entirely in the reference with no effect on the reduced action.

## 4. A local consistency check inside a joint record

There is a smaller algebraic step worth separating from the full reconstruction. For a normalized joint record $\omega$ put $f(D)=G(\omega,D)$, with a unit $e$ on its support. If $f(K^2),f(D^2)\le1$, positivity on squares implies
$$
|f(D)-f(DK)|^2\le2(1-f(K)).
$$
Indeed apply Cauchy–Schwarz to $e-K$ and $D$ in the positive form $f(uv)$. This needs only a few tested products. [Guard.lean](Guard.lean) derives the estimate and its following three specializations.

For illustration, take reference axes $X,Y,Z$, and system axes $U=X_{\rm sys}, V=Z_{\rm sys}, W=Y_{\rm sys}$. Write $XU$ for their joint contrast and $F=Y_{\rm ref}$. For $c^2+d^2=1$ put $K=cU+d ZV$. If the reference $Z$ label almost perfectly predicts a system direction $cU\pm dV$, then $f(K)$ is close to one. The products of $K$ with $X,XV,cXW-dF$ in the Jordan sense are $cXU,0,0$ respectively. All four squared observables are the unit. Each of
$$
|f(X)-cf(XU)|,\qquad |f(XV)|,\qquad |cf(XW)-df(F)|
$$
is therefore at most $\sqrt{2(1-f(K))}$. In particular the last transverse correlation can be hidden in an unchecked reference reading. This is a conditional diagnostic. Its premises alone do not control how an arbitrary operation acts on every input.

The numerical [examples](orbit.txt) test the exact family, noisy channels and these product identities. The all-input theorem is a written argument awaiting independent scrutiny.
