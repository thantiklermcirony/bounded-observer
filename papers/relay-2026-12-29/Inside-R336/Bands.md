# What one step fixes, and what it hides

**Daniel John Murray · Bounded Observer · R336 · Main classification, written proof**

[Guide](README.md) · [Return theorem](Return.md) · [Hidden-phase tests](twist.txt) · [Integer gap test](bands.txt)

The two paths from a corner to a face cancel. Given that fact, the strengths of the individual transitions tell us much more than they appear to. On a periodically repeated triangular torus, **all bands of the incidence generator are determined up to a common shift of the two boundary phases**. The finite cell alone can still have the wrong stationary count if the shift is ignored.

This is a statement about an explicitly specified model. The starting information is the marked, oriented simplicial torus, the Hermitian incidence pattern in [Return](Return.md), nonzero incidences, a common time scale and exact corner cancellation $X^\dagger Y=0$. There is **no stationary-mode assumption** in this chapter. We count the generator's bands, excluding ancillas in any walk realization.

## 1. Remove the phases on the covering space

Use the notation of Return. From the one-step probabilities form the signed matrices

$$
P_{ei}=B_{ei}|X_{ei}|,\qquad Q_{ef}=D_{ef}|Y_{ef}|.
$$

A common factor $1/\Lambda$ is harmless if the data are in walk units. In each corner the two products of magnitudes agree, and the incidence signs are opposite. Thus $P^tQ=0$. Write $\alpha_{ei}=X_{ei}/P_{ei}$ and $\beta_{ef}=Y_{ef}/Q_{ef}$ on incidences. Both have magnitude one. At corner $(i,f)$ with adjacent edges $e,d$,

$$
\overline{\alpha_{ei}}\beta_{ef}
=\overline{\alpha_{di}}\beta_{df}.
$$

Regard $\alpha,\beta$ as transports to the edge node from a vertex or face node. Reversal conjugates the transport. The displayed equality says that the product around each quadrilateral $i,e,f,d,i$ is one. Those quadrilaterals tile the torus. On the simply connected cover the product along a path between any two nodes is independent of path, by successive removal of cell boundaries and retraced steps. Therefore the phases are ratios of node phases $g_a$ obtained by transport from one root. The lifted generator is the signed generator conjugated by the diagonal $g$.

Under a period translation $m\in\mathbb Z^2$, the ratio $g_{a+m}/g_a$ is independent of $a$ by periodicity of all steps. It is a character $e^{i k_0\cdot m}$. Multiplication by $g$ carries every signed-reference wave at twist $k$ to an original wave at $k+k_0$ with the same energy. This proves the band statement, including multiplicities. The unknown is the origin of the whole dispersion diagram. To locate that origin one needs two loop phases, or an equivalent calibration. The signed reconstruction uses the supplied topology and pooled data from every incidence.

## 2. A binary decision about low frequencies

For an edge $i\to j$ form the positive number

$$
r_{ij}=\frac{|X_{ei}|}{|X_{ej}|}=\sqrt{\frac{s_{ei}}{s_{ej}}}.
$$

Reverse it on reversal. The product around each triangle is one. Indeed the corner equations in absolute value identify $|X_{ei}||Y_{ef}|$ at the two edges meeting $i$ in $f$, so the factors telescope. The only independent products left are those around two generating cycles. Equivalently propagate a positive amplitude from a root along a spanning tree and check every remaining edge.

* **Both products are one.** Propagation gives $u_j=r_{ij}u_i$ consistently, so $Pu=0$. The [return proof](Return.md) applied to $P,Q$ yields a reciprocal network. At its zero twist there are one vertex, one face and two edge zero modes. The original has these four modes at $k_0$. There are no other twists with zero modes modulo $2\pi$. For a vertex mode, the equations transport positive magnitude and constant phase in the signed gauge, hence require trivial twist. For a face mode use the reciprocal form and the connected lifted dual graph. The two column spaces are orthogonal and their dimensions sum to the number of edges when both are full. This excludes a separate edge zero mode at any other twist.
* **Either product differs from one.** There is no nonzero $u$ in the kernel of $P$, since any such $u$ must propagate by these ratios. There is no kernel for $Q$ either. To see the latter, a nonzero $Qv=0$ could be made positive by connectivity. Put $b_e=|Q_{ef}|v_f$, which is independent of the side $f$. At a corner $|P_{ei}|b_e$ is independent of the incident edge within that face, and hence equals some $a_i>0$ around the entire vertex by its cyclic link. Then $u_i=1/a_i$ solves $Pu=0$, a contradiction.

In particular a real loop gain and a loop phase have different consequences. The gain controls the existence of a zero, the phase controls where the minimum occurs.

## 3. Size of the gap

Use $`\sigma_{\min}(P)=\min_{\|x\|=1}\|Px\|`$, including zero for a kernel. At every twist the magnitude of each two-term difference is at least the absolute difference of the magnitudes. Thus

```math
\|X(k)x\|_2\ge\|P|x|\|_2\ge\sigma_{\min}(P)\|x\|_2 .
```

The same holds for the face block with $Q$. Cancellation persists at every twist since corner loops are contractible. The combined matrix $[X(k)\ Y(k)]$ is square by Euler's formula and its Gram matrix is block diagonal. Its singular values give the absolute generator frequencies, repeated for the two signs. The signed minima are attained at $k_0$ by Section 1. The distance from zero to the full periodic spectrum is therefore

```math
\delta=\min\{\sigma_{\min}(P),\sigma_{\min}(Q)\}.
```

In the second case this is strictly positive. In the first case one can compute the entire return prediction, including the speed ratio, from the signed matrices. Finite returns then provide a separate test once the phase origin is known. Short pulses alone cannot certify a zero mode.

For known incidences with exact cancellation, entry errors $\epsilon_{ei}$ in $P$ move its singular minimum by at most $\sqrt{\sum\epsilon_{ei}^2}$ by the norm triangle inequality on unit vectors. Use the analogous estimate for $Q$ and take the smaller lower bound. This can certify a positive gap. A small lower bound cannot establish exact gaplessness. Unknown corner interference is a different error source.

## 4. Two controls

[twist.py](twist.py) uses an $n\times n$ grid with axial and diagonal steps. Write $w_e$ for horizontal edge winding. Set $X_{ei}=-1$, $X_{ej}=b^{w_e}e^{i\theta w_e}$. For each face lift with first corner in the base cell let $\ell_{fi}$ be the horizontal cell of the tail of $e$ on that face. Use $Y_{ef}=D_{ef}b^{\ell_{fi}}e^{-i\theta\ell_{fi}}$. The products at each corner cancel because the head offset is $\ell_{fi}+w_e$.

For $b=1$, changing $\theta$ preserves all onsets. At nontrivial twist the finite cell loses four zero modes. On the [walk](Walk.md) scaled by 8 the diagonal encoded vertex amplitudes agree with the unshifted cell through step $2n-1$. Odd returns vanish. Even returns are Chebyshev polynomials in the squared vertex block. A path of fewer than $n$ vertex steps cannot wind. At step $2n$ only the leading power can wind. Horizontal winding requires advancing horizontally in the same sense at every step. Closing vertically allows all axial or all diagonal steps. These four oriented walks give absolute difference

```math
4(1-\cos\theta)\,2^{2n-1}/8^{2n}.
```

The [replay](twist.txt) checks every vertex for sides 3 through 6. Even far beyond this deadline, a small phase can hide the loss of the stationary space. At side three with a 136-step filter the sum of success probabilities is 4.00011120 at zero and 4.00011117 at 0.0001 radians. The ranks differ by four. Every fixed finite pulse varies continuously with the phase.

For $b=2$ and side three the loop gain is nontrivial. [bands.py](bands.py) takes the real phase-zero pair, doubles it to obtain integer matrices $A$ in each sector and verifies exact corner cancellation. All leading principal minors of $49A^t A-4I$ are positive for each matrix. For the face matrix $\det(36 A^t A-4I)<0$. By the positive-definiteness test and Section 3, in generator units

$$
1/7<\delta<1/6.
$$

The calculation bounds the minimum over **all** boundary phases. [Results](bands.txt) include the integer determinants and separate floating-point tests. This gap belongs to a designed linear device. Interpreting it as a particle mass would require further physical evidence.
