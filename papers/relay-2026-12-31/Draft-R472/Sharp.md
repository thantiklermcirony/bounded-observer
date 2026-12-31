# How small can the order cost be?

**R472 · [The two index bounds](Index.md) · [Exact minors and numerical check](limit.py) · [Output](limit.txt)**

The powers on the loop costs in the index bounds are optimal for constants uniform in register size, even for families with gaps bounded uniformly away from zero. The constants themselves may be improvable. A single unit of index is a fraction $1/d$ of the register dimension.

For the total cost, append arbitrarily many one-dimensional summands with all four links identity to [the example of index one in magnitude](Index.md). On added summands $K=-\chi$ is gapped with zero signature. The index stays fixed and the normalized total cost decays as $1/d$. No bound on $|\nu|/d$ by a constant times a higher power of that cost can hold.

The mixed cost $J_4$ permits faster decay. The following sequence realizes $|\nu|=1$, $d=4N$, $J_4=2\sin^2(\pi/N)$ and a positive gap bounded away from zero for all sufficiently large multiples $N$ of four. Thus no exponent greater than $1/2$ on $J_4$ alone works. Nontrivial overlap indices for matrix-valued links have prior work in [reduced gauge models](https://arxiv.org/pdf/hep-lat/0309067#page=1). We give a finite-matrix argument for the required scaling.

## Two clocks

Let $L_p$ be a forward cyclic shift. Use the shift and $\mathrm{diag}(1,i,-1,-i)$ on a four-site factor. On the second factor use $L_N$ and $\mathrm{diag}(e^{il_j})$ with $l_j=(2j+1)\pi/N$. Only the third of the first three links fails to commute with the fourth, giving the stated $J_4$ by the phase increment $2\pi/N$.

For Pauli matrices $X,Y,Z$ write
$$
 h(t)=X\otimes S_1+Y\otimes S_2+Z\otimes((1+t)I-C_1-C_2)
$$
on the first factor with a two-state spin. The real and imaginary parts $C_i,S_i$ refer to the first two links. Introduce the Hermitian matrix function
$$
 f(k,l)=X\otimes h(2-\cos k-\cos l)
       +Y\otimes I_8\sin k+ Z\otimes I_8\sin l .
$$
Replace $e^{ik}$ by $L_N$, functions of $l$ by the corresponding diagonal arrays. The result is the kernel of [Index](Index.md) up to a constant basis and overall sign. Indeed the five spin matrices used here are $X\otimes X,X\otimes Y,Y\otimes I,Z\otimes I,X\otimes Z$. They anticommute and have volume $-I$. Reversing all five gives volume $I$ as for the original matrices. The first four generate the full four-state matrix algebra since the sixteen ordered subset products are trace-orthogonal. Matching the first four and the volume gives a unitary change of frame.

## Reducing the count

By squaring, the symbol is invertible over the torus exactly when $h(0),h(2),h(4)$ are invertible. The leading principal minors of $h(0)$ after placing index zero last are
$$
 1,\ 7/4,\ 3/2,\ -3/4,\ 2,\ -13/4,\ 5,\ -3 .
$$
The ratios of successive minors, starting at one, have five negative signs. These are the pivots in Hermitian elimination. [Integer expansion](limit.py) verifies the minors. At $t=2,4$ the top diagonal block is positive definite and the bottom negative definite, so the Schur complement gives four negative signs.

Deform the three matrices at $t=0,2,4$ through invertible Hermitian matrices to their respective values of $\mathrm{diag}(-I_4,I_3,t-1)$. The inertia agrees at each point, so this is possible by changing eigenvalues without crossing zero and rotating eigenvectors continuously. Extend the three differences by quadratic interpolation in $t$. Then interpolate the entire resulting function linearly to the target diagonal one, holding all three values fixed. The square argument keeps the full symbol invertible along the path.

The seven constant channels can now have both sine terms shrunk to zero. Their signatures vanish. In the final two-by-two channel the diagonal is $\pm\sin l$ and the top-right entry is $1-\cos l-e^{ik}$. Deform that entry linearly to
$$
 b(l)-a(l)e^{ik},\qquad a=\max(\cos l,0),\quad b=\max(-\cos l,0),
$$
using its conjugate below. For $l=0$ it stays $-e^{ik}$ and for $l=\pi$ it stays in the open right half plane throughout the deformation. At other points the diagonal keeps the gap open.

## Why the finite matrices keep the gap

For a sum $\sum_m f_m(l)e^{imk}$ with boundedly many terms and continuous matrix coefficients place each diagonal coefficient to the left of $L_N^m$. For any two such families on the compact path the norm of the difference between the product of their matrices and the matrix of the product tends uniformly to zero. In each term the only difference is a translation of a coefficient by $2\pi m/N$. Uniform continuity suffices. The same statement holds for adjoints. For Hermitian symbols symmetrize the resulting matrices, changing them by a uniformly vanishing norm.

The inverse symbols have a uniform bound on their first two $k$ derivatives by compactness and the uniform symbol gap. Integration by parts twice gives a uniform $O((1+|m|)^{-2})$ bound on their Fourier coefficients. Truncate this inverse so its tail in the sum of coefficient sup norms, multiplied by the corresponding norm of the original family, is below $1/4$. The product estimate now gives an approximate inverse with defect below $1/2$ for large $N$, of uniformly bounded norm. This proves a uniform gap along the finite path and constancy of inertia for each sufficiently large $N$. Intermediate matrices need not themselves be link kernels.

## The two unmatched states

For the last symbol use the top-right block $\mathrm{diag}(b)-\mathrm{diag}(a)L_N$ and its exact adjoint below, permissible by the same vanishing-norm estimate. Where cosine is positive the sites form a single cyclic interval running from $3N/4$ through $N/4-1$. Delete the shift entry in the first of those rows and its adjoint. Its magnitude is $\sin(\pi/N)$ and does not close the gap for large $N$.

Negative-cosine sites pair locally, one sign each. Every positive-cosine site except the first pairs its upper component with the preceding lower component. Each such block is within $2\pi/N$ of a traceless Hermitian involution by replacing the preceding sine with the current one. These also have one sign each. The first upper and the last lower component are unpaired. Both diagonal entries are negative. This leaves signature $-2$, hence index of magnitude one. The seven finite sizes in the [replay](limit.txt) illustrate the proof. They do not supply its large-size conclusion.

The result concerns an order cost per state. It does not make a universal numerical prediction for a physical coupling.
