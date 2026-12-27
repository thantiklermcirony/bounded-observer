# Using the last contact to remove the remaining overlap

R288 · [Decision theorem](Decision.md) · [Construction](split.py) · [Reproduction](split.txt)

Here we prove attainability at all the small widths missing from the simple control. Take $S=1,2,3$ or 4. Set $D=S+1$, $g=e^{i/100}$, $m=314$. The reader uses the [two-branch compressor](Reader.md) on the first $m$ contacts. The last input is computed coherently from the compressed record. This proof also supplies a sufficient condition for other angles and widths.

## Store dynamics and the pair of amplitudes

Purify the initial maximally mixed store with an inaccessible reference. For a fixed input $h$ or $k$ let $H$ or $K$ be the respective channel on the store with the outgoing signal forgotten. The reflection columns give $K=(1-z^2)I+z^2 H$, $z=t/(1-t)$, with $I$ here the identity map. Let $J$ reshape a store superoperator to the normalized Choi matrix on final and initial store indices. Write

$$
 A=H^m,\quad B=K^m,\quad R=J((A+B)/2),\qquad C=(A+g^m B)/2.
$$

Both possible final densities of the inaccessible registers are $R$. The off-diagonal transition operator between the two global states, tracing the observer, is $J(C)$ because the two control labels are orthogonal. Equivalently stack the two amplitude arrays as columns of $X$ with rows on the observer and columns indexed by hypothesis, final store and initial store. The pair Gram in our order is

```math
 X^T\overline X=\begin{pmatrix}R&J(C)^\dagger\\J(C)&R\end{pmatrix}.
```

## Turn this pair into a physical input

Define $Y=(H-gK)^{-1}HC$ and $Z=C-Y$. The eigenvalues of $H$ are positive and those of $K$ real, with the same eigenbasis. Thus the inverse exists for the stated phase. The identities $Z+Y=C$ and $HZ+gKY=0$ are the entire cancellation. We must still show that the two pieces are physically accessible.

For $L=Z,Y$ form $M(L)$ with diagonal blocks $R/2$ and lower-left block $J(L)$, upper-right its adjoint. We prove below that both matrices are positive definite. Their sum is $X^T\overline X$. Stack the transposed positive square roots of the two matrices and map $X$ to that stack by an isometry on the **observer alone**, since the column Grams agree. With the square compressor the matrix is explicitly the stack times $X^{-1}$. The two output groups are orthogonal tags, retained in the observer. Send $h$ for the first group and $k$ for the second. All operations preserve charge. The superoperators preserve store-index difference, so their reshaped matrices preserve final minus initial charge. This permits the square roots and the isometry separately in each charge sector. The two inputs have equal physical charge.

After the last use the cross block on the forgotten registers is $J(HZ+gKY)=0$. Hence **every** accessible amplitude column of one hypothesis is orthogonal to every column of the other. Project onto the span of the first set. This readout works for all initial store states by linearity in the initial index, even if entangled with an unused reference. No inverse operation on the unknown device is involved. The construction uses $2D^2$ logical slots before the split and $4D^2$ including the final tag, plus the pending carrier, clock, programmed rotations and terminal measurement.

## Strict positivity without relying on rounding

Write $v$ for the unit sine vector and $V=\mathrm{diag}(\sqrt{v_i})$. Conjugating matrices by $V$ on both sides gives the similarity from the symmetric transfer in R287 to $H$. In the symmetric coordinates $H,K$ are diagonal in a common orthonormal basis, with eigenvalues $\lambda$ and $\mu=1-z^2(1-\lambda)$. The common stationary component reshapes to $\Omega=\mathrm{diag}(v_i^2)\otimes I/D$.

For these widths every nonstationary eigenvalue of either map has modulus less than $r=0.9695$. Indeed the largest nonstationary $\lambda$ is $\eta_{S-1}/\eta_S$, at most $(5+\sqrt5)/(2(2+\sqrt3))$ among the four. Check the other three values with $\eta_0=2,\eta_1=3,\eta_2=2+\sqrt2,\eta_3=(5+\sqrt5)/2$. The transfer is positive in symmetric coordinates, $1\le z^2<1.87$ and $1-z^2\le\mu\le\lambda$. Also $D\le5$ and $\min v_i^2\ge1/12$.

If a residual operator in the symmetric basis has norm at most $u$, its Frobenius norm is at most $Du$. Reshuffling preserves that norm. In the relative matrix $\Omega^{-1/2}J(\cdot)\Omega^{-1/2}$ each entry then carries factor $1/\sqrt{v_i v_j v_a v_b}$ for the four indices. This follows from the similarity factors $\sqrt{v_i v_j/(v_a v_b)}$ and cancellation of the Choi normalization. Thus its relative operator norm is at most $Du/\min v_i^2$. Set

$$
 e=60(0.9695)^{314}<0.0037 .
$$

It follows that $R\succeq(1-e)\Omega$. The stationary amplitudes in both $Y,Z$ have modulus $|\cos(1.57)|/(2\sin(0.005))<0.08$. On every other eigenvector the multipliers of $C$ for these two solutions have modulus at most $1/\sin(0.01)<101$. This follows by bounding $|\lambda-g\mu|$ below by either $|\mu|\sin(0.01)$ or $|\lambda|\sin(0.01)$, using real eigenvalues. The residual eigenvalues of $C$ have modulus at most $r^m$. Consequently both off-diagonal blocks in the relative metric have norm at most $0.08+101e<(1-e)/2$. Strict block positivity follows from twice the product of two norms being at most their squared sum. See [Lean](Record.lean) for the scalar margins and matrix cancellation.

[The numerical check](split.txt) constructs the actual isometry, applies the full reflected gate on the final input and tests all cross columns independently. Its sufficient bound is loose at larger widths. A negative split eigenvalue at width six only rejects this particular allocation of the diagonal blocks. The one-qubit echo already solves that width.
