[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R119/Offset/Return.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How much can one reader give back at every displacement?

[Two copies and finite displacement](README.md) · [Two widths at one origin](../Anchor/README.md) · [Calculations](../../../../papers/records-2026-12-25/Inside-R119/Offset/check.py)

This section concerns one unit-gap signal, any displacement on the ladder and fixed real nonnegative amplitudes $x_j$. The signs are equiprobable. A joint test requires both a correct orthogonal label and the physical signal projected onto its actual input state. The **full test** also projects the clock onto its initial pure state. No untested reservoir can change its internal energy in the full test. The signal-only joint test can discard the final clock and residual energy. These tests are separate from the probability of getting the sign right alone. Use a one-level buffer or more.

Put $B=\sum_j x_j x_{j+1}$ and $C=\sum_j x_j x_{j+2}$ with zero padding. Write $S=(1+C)/2$. The exact worst-displacement optima are

```math
 \boxed{\begin{aligned}
 D&=(1+B)/2,\\
 F_{\rm signal}&=\frac{1+S+\sqrt{(1-S)^2+4B^2}}4,\\
 F_{\rm full}&=(1+B^2)/2 .
 \end{aligned}}
```

The optimizing readers need not be the same. The **entire boundary** of simultaneously attainable lower guarantees on the three scores is obtained by taking the downward closure of this single family with $1/2\le u\le1$.

```math
 \begin{aligned}
 D(u)&=1/2+B\sqrt{u(1-u)},\\
 F_{\rm signal}(u)&=[u+(1-u)S+2B\sqrt{u(1-u)}]/2,\\
 F_{\rm full}(u)&=(\sqrt u+B\sqrt{1-u})^2/2.
 \end{aligned}
```

The parameter $u$ is a probability of leaving the original excitation in place on a basis input. At $u=1$ the machine guesses and disturbs nothing. At $u=1/2$ the decision is optimal for every positive profile. The full score there is $D^2$. Choosing $u=1/(1+B^2)$ instead maximizes full return.

## 1. Universal reduction

For every total energy $b+n$ in the interior write $a_n,c_n$ for the probabilities of returning the ground signal on input $|0,b+n\rangle$ and $|1,b+n-1\rangle$, respectively. The two output columns of a conserving isometry are orthonormal. Separate them by ground or excited signal, by flag, and by residual. An independent apparatus initially in an energy eigenstate can be absorbed in the constant offset and unused degeneracy. An independent stationary mixture can be treated by averaging or giving the device a coherent inert copy of its classical index in a purification with constant total energy.

For placement zero, the projection onto the correct sign and correct label leaves a pair of residual vectors indexed by the source sign. In residual energy $b+j$, their direct-sum norm divided by $\sqrt2$ is bounded by
$$
 \frac{L_j}{\sqrt8},\quad
 L_j=x_j\sqrt{a_j}+x_{j-1}\sqrt{c_j}
     + x_{j+1}\sqrt{1-a_{j+1}}+x_j\sqrt{1-c_{j+1}}.
$$
Indeed each of the four terms has one factor $1/\sqrt2$ from preparation, one from signal projection and one from equal priors. The components from each column run over the two correct labels for the two signs. Apply the triangle inequality. The signal score is bounded by $\sum_j L_j^2/8$. Projecting also onto $x$ gives the full bound $(\sum_j x_j L_j)^2/8$. The decision contrast in sector $n$ is bounded by the overlap of the ground fractions and the excited fractions, giving
$$
 D\le \frac12+\frac12\sum_n x_n x_{n-1}
   \left(\sqrt{a_nc_n}+\sqrt{(1-a_n)(1-c_n)}\right).
$$
This follows by taking the off-diagonal matrix element of the signed pointer observable, which acts separately on each returned signal energy. For placement $q$, shift every fraction subscript by $q$.

All three right sides are concave jointly in all fractions. Expanding squares gives affine terms and nonnegative multiples of geometric means of two nonnegative affine terms. Average over $`0\le q<L`$ and apply concavity. Take a convergent subsequence of the mean pair. Each of its finitely many required translates has the same limit since the difference is at most the translation length divided by $L$. Thus a constant pair dominates every worst-case triple, even for a reader using complicated energy-dependent couplings.

For constant fractions $a,c$, exchanging $(a,c)$ with $(1-c,1-a)$ reverses the three coefficients multiplying $x_{j-1},x_j,x_{j+1}$. This leaves all three bounds invariant by symmetry of autocorrelations. Average the two pairs. The result is $(u,1-u)$. The formulas above follow by expansion. Replacing $u<1/2$ by $1-u$ can only improve the return scores since $S\le1$ and $B\le1$.

## 2. One machine saturates the bounds

In the basis $(|0,b+n\rangle,|1,b+n-1\rangle)$ write the block for pointer result $s=\pm1$ as

```math
 V_s=\frac1{\sqrt2}\begin{pmatrix}
 \sqrt u&s\sqrt{1-u}\\
 s\sqrt{1-u}&\sqrt u
 \end{pmatrix}.
```

The two blocks together obey $\sum_s V_s^\dagger V_s=I$. Complete to a conserving unitary. The same matrix works at every occupied energy. Direct projection aligns all four terms of $L_j$ for each correct label and gives all three scores. It can be implemented by a coupling independent of clock occupation. On the paired space let $X$ exchange one excitation with the ladder. In an auxiliary pointer basis the isometry is $`\sqrt u\,I|0\rangle+\sqrt{1-u}\,X|1\rangle`$. It is the exponential of a constant pulse proportional to $X\otimes Y$ on a blank pointer, followed by reading the pointer in its balanced basis. The unpaired ground level can be left idle. A spatial contact can trigger the same isometry.

Optimizing the signal formula gives half the top eigenvalue of the matrix with rows $(1,B)$ and $(B,S)$. The full formula follows by scalar Cauchy-Schwarz. Both optima are over a single reader for the entire displacement range.

## 3. The leading price of failure to locate the clock

Allow arbitrary real nonnegative profiles on $M+1$ sites. The exact optimal full error is $\sin^2(\pi/(M+2))/2$, by the first-neighbor path bound. The signal error has this same leading term because $F_{\rm signal}\le(1+S)/2$ by the trace bound and $C\le\cos(\pi/(\lfloor M/2\rfloor+2))$. The eigenvalue matrix is positive semidefinite by Cauchy-Schwarz on the shifted amplitudes. Thus both optimized joint errors are asymptotic to $\pi^2/(2M^2)$, twice the leading decision error. Absolute values in the projection bounds give the same ceilings for complex amplitudes.

At width eight, the sine clock gives 2.447174% decision error. Even after retuning the interaction for full return, the best full error over all placements is 4.774575%. With the clock position known, that very same sine clock allows signal return at no extra cost on correct answers for this even width. Requiring a fixed operation across trials changes the physical question.
