# Three short readings force the hidden clock levels into pairs

**Daniel John Murray · Bounded Observer · R487 · 31 December 2026 · Research draft**

[Plain overview](../Where-we-stand-R487.md) · [Two pairs](Doubles.md) · [Errors](Near.md) · [Independent checks](Kernels.md)

Send one half of a singlet through a device and later send its partner. Count how often the pair leaves the singlet. If the probabilities at delays of zero, one and two ticks are exactly $0,(2-\sqrt2)/4,1/2$, what does the device do after four ticks? Within the model below the answer is **certain escape**. With the same three inputs one can also infer how the eigenvalues of the unseen tick fit together.

## The inference

Keep the preparation, storage and controls of [R486](../Draft-R486/Main.md). The hidden register has unknown finite dimension $h$. Each trial starts in $I/h$, independent of the qubit pair. Each visit applies the same qubit–register unitary $R$. Each tick applies the same register unitary $V$. There is no other evolution, loss, memory or readout error. The observer supplies the schedule, the singlet and the test of singlet membership. The clock inferred here measures relative phase per supplied tick. Its period in seconds is unspecified.

Fix an integer $L\ge3$. Set $\theta=\pi/L$, $c=\cos\theta$. If the three escape probabilities are
$$
p_0=0,\qquad p_1=(1-c)/2,\qquad p_2=1-c^2,
$$
then for every integer $n\ge0$
$$
p_n=\sin^2(n\theta/2).
$$
The hidden dimension is even. In some basis $V$ is a real two-level rotation by $\theta/2$ tensored with an arbitrary unitary on $h/2$ levels. **No double trial and no observation at the predicted long gap enter the premise.** The reading operation may still use the other levels. [The whole family of possible disagreement rates](Doubles.md) describes what remains free.

## 1. A probability becomes an overlap

On both carriers and the register let $J$ project onto the singlet tensored with the register. Use $R_i$ for a visit of carrier $i$. Set
$$
P=R_1 J R_1^\dagger,\qquad Q=R_2^\dagger J R_2,\qquad
T(X)=(I_4\otimes V)X(I_4\otimes V)^\dagger .
$$
Use the real inner product $\langle X,Y\rangle=\mathrm{Tr}(XY)/h$ on Hermitian matrices. The initial density matrix is $J/h$. Cyclicity of trace gives $p_n=1-\langle Q,T^nP\rangle$. Both projections have rank $h$ and norm one. Thus $`p_0=\|P-Q\|^2/2`$ and $P=Q$.

Diagonalize $V$ with eigenvalues $e^{i\phi_j}$, listing multiplicities. Write $P_{ij}$ for the four-by-four carrier blocks in this basis. Put weight $`\|P_{ij}\|_{\rm HS}^2/h`$ at $x=\cos(\phi_i-\phi_j)$, using the ordinary unnormalized Hilbert–Schmidt norm for blocks. The weights sum to one. The escape probability is the mean of $1-T_n(x)$, where $T_n(\cos t)=\cos(nt)$ is the [Chebyshev polynomial](https://dlmf.nist.gov/18.5.E1). The polynomial subscript distinguishes it from the conjugation operator $T$.

## 2. Why the fourth reading was unnecessary

Write $A=(1-c)^{-2}$, $B=4cA$. For $-1\le x\le1$,
$$
r(x)=2A(x-c)^2-(1+T_L(x))
=(1-T_L(x))-A(1-T_2(x))+B(1-x)\ge0.
$$
The only zeros are $c$ and $1$. Indeed, the roots of $1+T_L$ come from odd multiples of $\pi/L$ in $[0,\pi]$. The interior roots are double by the cosine formula. The endpoint $-1$ occurs once for odd $L$. These account for all $L$ roots. Remove the double root $c$ and normalize at $1$. The remaining product is
$$
\frac{1+T_L(x)}{2A(x-c)^2}=\prod_j\frac{x-b_j}{1-b_j}
$$
with each $`b_j<c`$. When $2c-1\le x<1$, every factor has absolute value less than one, and at least one remains. Below $2c-1$ the quadratic exceeds two. This proves the inequality and its equality cases.

Taking the mean gives $p_L\ge A p_2-Bp_1=1$. As escape has probability at most one, the mean of $r$ is zero. The spectral weights lie entirely at $1,c$. The first reading at a nonzero delay fixes weight $1/2$ at $c$. This proves the full prediction. [Lean checks the finite weighted step](Pairs.lean) given the scalar bound.

## 3. Why the hidden levels must come in pairs

Write $P_L=T^LP$. Since $\mathrm{Tr}(P P_L)=0$, the two projections have orthogonal ranges. Then $X=P-P_L$ has $X^2=P+P_L$. Its only nonzero blocks connect phases separated by $\pm\theta$ because the constant component cancels.

The partial trace over both carriers sends $P$ to $I_h$. Tracing out the untouched partner leaves $I_2/2\otimes I_h$ unchanged by the visit. Tracing out the other carrier gives the claim. The same holds for $P_L$. Thus for **each individual eigenvector** $i$

```math
\sum_j \|X_{ij}\|_{\rm HS}^2/2=1.
```

These symmetric nonnegative weights define a fractional pairing with no isolated level. Color the phase circle in $2L$ alternating sectors of width $\theta$, choosing an origin away from all eigenvalues. Every allowed edge crosses colors. The two color classes have equal size by summing the weights. Each subset on one side has at least as many neighbors on the other side as its own size, since each neighbor receives at most one unit. Hall's theorem supplies an actual perfect pairing. [Lean checks the capacity and matching argument](Pairs.lean).

Each pair has phases $\psi-\theta/2,\psi+\theta/2$ for some midpoint $\psi$ modulo $2\pi$. Collect the midpoints into a diagonal unitary and change the common two-level basis from the eigenbasis to a real rotation. This gives the claimed factorization, with no preferred basis or spatial interpretation. A two-level rotation and controlled phase visit [attain the premise](../Draft-R486/Main.md).

## 4. What is essential

* A passive $2L$-position cycle [also attains the readings](../Draft-R486/Test.md). In the finite unitary realization, its equally spaced eigenvalues pair exactly as required. Identifying the spectrum alone cannot decide whether visits affect the clock.
* If a sector is never populated, adjoin an inaccessible single level with arbitrary phase to the two-level example. All observed probabilities stay the same while the dimension becomes odd. This explains why the starting state matters. Even with a tracial start, adding one idle level to many ideal copies makes every finite error tolerance compatible with odd dimension.
* At $L=2$ the scalar remainder vanishes identically. The argument that forces the spectral support uses $L\ge3$.
* This result concerns identification under trusted preparations and a prescribed class of dynamics. Related work uses [temporal correlations to certify measurements](https://arxiv.org/abs/2110.01041) and [bounds on sequential measurement statistics](https://arxiv.org/abs/2206.06092). Here the object inferred is the register tick spectrum. Priority is open. The exchange law supplies neither the tracial preparation nor the tick schedule.
