# How many independent views prevent cancellation?

**Daniel John Murray · The Bounded Observer · R202 · 26 December 2026**

[Guide](README.md) · [Main proof](Opening.md) · [Lean](Ports.lean) · [Dependencies](Ports-log.txt) · [Calculations](rank.py) · [Transcript](rank.txt)

The relevant count is the number of independent combinations of new-channel amplitudes that can be excited from the sources. Adding a second copy of the same detector does nothing.

**Result.** Suppose a reciprocal system has $r$ independent new loss directions at an energy just above onset. Let $k$ here denote the rank of their partial spectral matrix on the available sources. If $2k>r$, an analytic total response across the opening is impossible under the continuation assumptions below. The threshold may still be arbitrarily difficult to detect. At $2k=r$, there is a physical linear model with exact concealment at every energy.

## 1 · What a projected measurement would have to hide

Use the analytic setup in [Opening §§1–3](Opening.md). At a chosen positive detuning let $D=T-S_+$ and $E=T-S_-$. Write $G=D^{-1}$ and $H=E^{-1}$. The inverse $H$ is needed for this argument. Let the columns of a real matrix $Q$ be the sources. A fixed complex source basis can instead use its adjoint on the left. Here the reciprocal case uses real sources and a symmetric $G$ in that basis. The outgoing convention for the older channels is held fixed throughout.

Assume the projected **total** jump $J_Q=Q^T(G-G^\dagger)Q$ has a single analytic extension across zero detuning. Below the opening it equals

$$
 F(z)=Q^T\big[(T(z)-S(z))^{-1}-(T^\sharp(z)-S(z))^{-1}\big]Q
$$

on the real axis. The equality extends to the connected region where both inverses exist. Isolated determinant zeros can be deleted. We require an approach to the lower boundary at the chosen detuning with finite inverse limits. The continued expression there is $Q^T(H-G^\dagger)Q$. Equating this with the physical upper reading gives

$$
 Q^T(G-H)Q=0 .
$$

It is this difference that analytic concealment must kill. A purely algebraic comparison of two final-state rates would miss it.

## 2 · The exact count

At that energy let $`\mathrm{Im}\, S_+=VV^T`$ with $V$ real of full column rank $r$. This follows from a symmetric passive new response. The jump is $E-D=2iVV^T$. Define

$$
 X=V^T G Q,\quad Y=V^T H Q,\quad W_{\rm new}=X^\dagger X.
$$

The formula for the partial loss comes from the resolvent loss identity. Thus $`k=\mathrm{rank}\,X`$ is also the rank of the partial matrix $W_{\rm new}$. Multiplying $G-H=2iGVV^TH$ on either side by the appropriate factors gives

$$
 X=(I+2iV^T G V)Y,\qquad Y=(I-2iV^T H V)X .
$$

Both have rank $k$. Reciprocity gives $Q^T G V=X^T$ and

$$
 Q^T(G-H)Q=2i X^T Y,\qquad
 \mathrm{rank}(X^T Y)\ge 2k-r .
$$

Indeed the image of $Y$ has dimension $k$ and the kernel of $X^T$ has dimension $r-k$. At most that many dimensions can be lost. Hence $2k>r$ rules out analytic concealment. To rule out analyticity in *any* neighborhood require this strict inequality at regular points arbitrarily near zero, reachable as in §1. To use this for a mass law require such access at the putative transverse crossings of the fixed-mass slices.

Without reciprocity write $E-D=LR$ and use arbitrary left and right source maps $P,Q$. The same calculation gives

$$
 \mathrm{rank}\big(P(G-H)Q\big)\ge
 \mathrm{rank}(PGL)+\mathrm{rank}(RGQ)-r .
$$

The rank on one side is insufficient when the two differ. [Ports.bound](Ports.lean) formalizes this inequality. [Ports.crossing](Ports.lean) combines the analytic identity and boundary limits with the reciprocal obstruction, absorbing $2i$ by taking $L=(1+i)V$. The adjoint convention and the partial loss formula are interpreted on paper. The relevant $r$ counts the independent new losses at the coupling interface, which can be smaller than the number of possible outgoing states.

## 3 · Sharpness and stability

The [two-lead construction](Hidden.md) has $r=2$ and $k=1$ at a single source near the opening. Its entire source response is identical to that of a graph without those two leads. Taking independent copies attains the same equality for every even $r$. Measuring both central amplitudes on each copy raises $k$ to $r$. This example uses reciprocal, bounded self-adjoint dynamics. It tests the sharpness of the visibility criterion in that class. It makes no spacetime spectral claim.

There is a quantitative statement for a regular square-root opening. Suppose the leading new loss matrix is $VV^T\sqrt{x}$ above onset and the background inverse at the opening is invertible. Use $G_0$ at zero detuning, $X_0=V^T G_0 Q$ and $`k=\mathrm{rank}\,X_0`$. Here $r$ refers to the rank of the **leading** loss, which can differ from the exact rank at nonzero $x$. By [the expansion](Bands.md) the two coefficient matrices in the total projected loss are $`-\mathrm{Im}\, C`$ and $`\mathrm{Re}\, C`$ with $C=X_0^T X_0$. Since $C$ is symmetric these are entrywise real and imaginary parts. They can be reconstructed from real source sums. Their squared Frobenius norms add to $`\|C\|_F^2`$.

If $2k>r$, at least $2k-r$ singular values of $C$ are at least $\sigma_k(X_0)^2$, where $\sigma_k$ is the smallest positive singular value. Indeed the image of $X_0$ intersects the orthogonal complement of the kernel of $X_0^T$ in dimension at least $2k-r$. Pull this intersection back through the restriction of $X_0$ to its kernel complement. On that subspace each of the two factors expands lengths by at least $\sigma_k$, because transposition preserves singular values. Apply the singular value minimax principle. Thus

```math
 \sqrt{\|\mathrm{Re}\,C\|_F^2+\|\mathrm{Im}\,C\|_F^2}
 \ge\sqrt{2k-r}\,\sigma_k(X_0)^2 .
```

The same small singular value that weakens the bound also makes empirical rank assignment fragile. An application needs an independently justified upper bound on $r$, resolution of the partial spectral matrix including relative phases, and error bars that bound the positive eigenvalues away from zero. The partial matrix is used for counting only. Analyticity is imposed on the unfiltered total response.

[The replay](rank.txt) checks noncommuting examples, both boundary limits, the rank inequality, singular value bounds and half-rank failure. Its flat-opening example evaluates an algebraic boundary difference at positive detunings. It does not infer a holomorphic old background from those values.
