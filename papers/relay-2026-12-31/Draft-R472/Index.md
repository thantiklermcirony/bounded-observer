# A handed imbalance excludes a passive fourth exchange

**R472 · [Loop costs](Loops.md) · [Exact finite example](index_example.py) · [Record](index_example.txt)**

## One return matrix, two established lattice constructions

The raw amplitude with four controls is $A=-D(3)/7$. Its difference from the zero-command reference gives [the unconditioned walk](Walk.md) through $\chi D(4)/8$. Separately, consider

```math
 K=\chi D(3)=\sum_{i=1}^4\alpha_i S_i+\chi B,\quad
 S_i=\mathrm{Im}\,T_i,\quad C_i=\mathrm{Re}\,T_i,\quad B=3I-\sum_i C_i,
 \quad\alpha_i=-i\chi\Gamma_i .
```

Here real and imaginary parts are the Hermitian parts $(T+T^\dagger)/2$ and $(T-T^\dagger)/(2i)$. The $T_i$ are arbitrary unitaries of size $d$. The spin has size four. Assume $K$ is invertible and $\gamma=\min|\mathrm{eig}(K)|>0$. The unitarily normalized return gives

```math
 O=I-A(A^\dagger A)^{-1/2}=I+\chi\,\mathrm{sgn}(K).
```

On the lattice this is the massless overlap construction for the Wilson kernel with negative mass parameter of magnitude one, up to orientation conventions. See [Neuberger](https://arxiv.org/abs/hep-lat/9801031) and [Adams, §3](https://arxiv.org/pdf/hep-lat/0109019#page=5). The overlap and index are established ideas. Our question concerns restrictions on the return measurements.

Writing $`V=\chi\,\mathrm{sgn}(K)`$ gives $V\chi V=\chi$ by the two involutions. Thus $O\chi O=O\chi+\chi O$, the Ginsparg–Wilson relation. With ordinary unnormalized trace define

```math
 \nu=\mathrm{Tr}\,\chi(I-O/2)=-\tfrac12\mathrm{Tr}\,\mathrm{sgn}(K).
```

This is integral since the dimension is even. It is the positive minus negative chirality count in $\ker O$. Indeed $\chi$ maps an eigenvector of $V$ to the conjugate eigenvalue, so nonreal phases contribute zero trace. The $+1$ phase has zero weight in $I-O/2$ and only the $-1$ phase remains. This sign depends on a choice of orientation. Neither a polar normalization nor a matrix sign is assumed to be a single finite-range physical step.

Use the costs $J_{\rm all}$ and $J_4$ defined in [Loops](Loops.md) at the original unitaries. Twists in that experiment are a way to read these costs. The index refers to the **untwisted** operator. The return costs obey

```math
 \boxed{|\nu|\gamma^4\le \tfrac92 d J_{\rm all},\qquad
        |\nu|\gamma^2\le 2\sqrt6\,d\sqrt{J_4}.}
```

In particular, a nonzero index rules out a perfectly conserved fourth phase, even when the spatial exchanges are themselves noncommuting. The same argument holds with any label designated fourth. The inequalities do not require the register to be a lattice.

## Proof of the total cost bound

In this proof $`\|\cdot\|_F`$ is the unnormalized Frobenius norm. Put $R=I_4\otimes(B^2+\sum_i S_i^2)$, $F=K^2-R$. The spin average of $K^2$ gives $R$, hence $R\succeq\gamma^2 I$. The ten pair products of the five Clifford generators are orthogonal in normalized spin trace. Expanding gives

```math
 \|F\|_F^2=4\left(\sum_{i<j}\|[S_i,S_j]\|_F^2+
                         \sum_i\|[S_i,B]\|_F^2\right)\le24dJ_{\rm all}.
```

In fact each $[S_i,B]$ has only three terms since $S_i$ commutes with $C_i$. Bound its squared norm by three times the sum of their squared norms. For each pair the four squared commutator norms for choices of real and imaginary parts add to $`\|[T_i,T_j]\|_F^2`$. To see this, average over independently replacing either unitary by its adjoint. Each full norm stays fixed and averaging removes the cross terms.

For every spectral projection $P$ of $R$ with eigenvalue $y^2$, $y>0$, the traces $\mathrm{Tr}(PK)$ and $\mathrm{Tr}(PK^3)$ vanish. The spin trace of any product of one or three of the five generators is zero by conjugation with an omitted generator. For $|x|,y\ge\gamma$,
$$
 \left|\mathrm{sgn}(x)-\frac{x(3-x^2/y^2)}{2y}\right|
 =\frac{(x^2-y^2)^2(|x|+2y)}{2y^3(|x|+y)^2}
 \le \frac{3(x^2-y^2)^2}{8\gamma^4}.
$$
Apply the scalar bound to $K$, take the trace against $P$ and sum. No commutation of $R$ and $K$ is required. The resulting sum of $\mathrm{Tr}(P(K^2-y^2 I)^2)$ is $\mathrm{Tr}(K^2-R)^2$. The left side bounds $2|\nu|$, proving the first inequality.

## Proof using only links to the fourth exchange

Let $U=\alpha_4$, $Y=I_4\otimes S_4$, $X=K-UY$. Then $UXU=-X$ and $UY=YU$. Define $K_s=sX+UY$ for $0\le s\le1$. Take the odd continuously differentiable function $f$ with $f(0)=0$ and $`f'(t)=2(\gamma-|t|)_+/\gamma^2`$. It equals sign outside the open gap. Its trace on $K_0$ vanishes by the balanced signs of $U$. At $K_1$ the trace is $-2\nu$. No gap is assumed along the intervening path.

For $s>0$ diagonalize $K_s$ with eigenvalues $\lambda_i$ and put $w_{ij}=|U_{ij}|^2$ in that basis. These symmetric weights have row and column sums one. The trace derivative is

```math
 \frac{d}{ds}\mathrm{Tr}\,f(K_s)=\mathrm{Tr}\,Xf'(K_s)
 =\frac1{4s}\sum_{ij}w_{ij}(\lambda_i-\lambda_j)
                         (f'(\lambda_i)-f'(\lambda_j)).
```

The first equality follows for polynomials by cyclicity and extends by uniformly approximating the derivative on the bounded spectral interval and integrating. For the second use $2sX=K_s-UK_sU$.

The absolute value of the product in the sum is at most $2|\lambda_i^2-\lambda_j^2|/\gamma^2$, using the Lipschitz dependence of $f'$ on absolute value and $|\lambda_i-\lambda_j|\le|\lambda_i|+|\lambda_j|$. Cauchy–Schwarz bounds the absolute derivative by

```math
 \frac{\sqrt{4d}}{2s\gamma^2}\|[K_s^2,U]\|_F
 =\frac{\sqrt{4d}}{\gamma^2}\|[X,Y]\|_F .
```

Direct expansion gives $[K_s^2,U]=2s[X,Y]$. Integrating yields $`|\nu|\gamma^2\le\sqrt d\,\|[X,Y]\|_F`$. Orthogonality of single spin generators gives

```math
 \|[X,Y]\|_F^2
 =4\left(\sum_{j<4}\|[S_j,S_4]\|_F^2+\|[B,S_4]\|_F^2\right)
 \le 24d J_4
```

by the same three-term estimate. This completes the proof.

## An integer check with opposite signs

On two eight-state factors use a one-place cyclic shift $L$ and the diagonal unitary $Z$ with numerators
$$
 (29,\ 20+21i,\ 29i,\ -20+21i,\ -29,\ -20-21i,\ -29i,\ 20-21i)
$$
over 29. Set $T_1=L\otimes I$, $T_2=Z\otimes I$, $T_3=I\otimes L$, $T_4=I\otimes Z$. Reverse the last one for the second run.

| Fourth exchange | Positive eigenvalues | Negative eigenvalues | Index |
|---|---:|---:|---:|
| Forward | 129 | 127 | −1 |
| Reversed | 127 | 129 | +1 |

[The program](index_example.py) forms the Gaussian-integer matrix $290K$. A numerical eigensolver only proposes a basis, rounded at scale 10,000. Exact integer congruences for $290K$ and $290K\pm58I$ are all strictly diagonally dominant with the displayed signs. Scaling the off-diagonal entries to zero cannot cross zero. The basis must therefore be invertible and congruence preserves inertia. Equal counts for all three shifts certify **$\gamma>1/5$**. The program checks the signed 64-bit arithmetic budget. The numerical value $0.2589119672$ and the overlap zero-mode calculations are separate [numerical checks](index_example.txt).

The loop costs stay the same on reversal, yet the index changes sign. Conjugating by $i\Gamma_1\Gamma_2\Gamma_3$ reverses $\Gamma_4$ and $\chi$ while keeping the first three $\Gamma_j$ fixed. Thus the two $K$ operators are related by a minus sign and conjugation. Measuring only unsigned costs cannot recover orientation. This is a finite matrix example, without identification of either sign with a particle in nature.
