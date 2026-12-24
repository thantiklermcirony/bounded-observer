# Four spins • the exact price of equal-strength edges

[Back to R84](../README.md) · [Symbolic replay](check.py) · [Results](results.txt) · [Lean](Graph.lean) · [Axioms](Lean-log.txt)

**No simple graph on these four spins can copy the sector perfectly with one static exchange strength.** Even with unlimited waiting time the best triplet success is $8/9$. Sixteen of the 64 labelled graphs reach this value while also returning the singlet with certainty. If a second positive edge strength is allowed, the only ratio permitting perfection is **2 to 1**.

## Setting

Use $`H=\sum_{i<j}g_{ij}P_{ij}`$ with swaps $P$, evolution $e^{-itH}$ and $\hbar=1$. Each simple-graph weight is zero or one. Pair 12 carries a singlet or triplet and pair 34 starts in a singlet. A correct result requires **both** original pairs to carry the input sector. Write $K$ for success on singlet input and $F$ for success on triplet input. The triplet orientation may change. No relabelling, extra spins, switching or postselection is allowed.

In the one-down basis define

$$
A=(1,-1,0,0)/\sqrt2,\quad B=(0,0,1,-1)/\sqrt2,\quad Z=(1,1,-1,-1)/2.
$$

These represent the three total-spin-one possibilities $ST,TS,TT$. Every swap commutes with collective rotations and lowering, so the same multiplicity matrix works for all three magnetic components. The triplet test therefore requires transfer from $B$ to $Z$. On this subspace $H=(\sum g_{ij})I-L$ where $L$ is the graph Laplacian restricted to $A,B,Z$. The singlet test requires return to $SS$ in total spin zero.

Let $a=g_{12}$, $b=g_{34}$, and let the cross-edge array have rows $(c,d)=(g_{13},g_{14})$ and $(e,f)=(g_{23},g_{24})$. Set $k=c+d+e+f$ and

$$
u=(-c+d+e-f)/2,\quad v=(c+d-e-f)/\sqrt2,\quad w=(-c+d-e+f)/\sqrt2 .
$$

Direct restriction of the sixteen-dimensional Hamiltonian gives

```math
L=\begin{pmatrix}
2a+k/2 & u & v\\
u & 2b+k/2 & w\\
v & w & k
\end{pmatrix},
\qquad
H_{J=0}=\begin{pmatrix}
-a-b+k/2 & \sqrt3 u\\
\sqrt3 u & a+b-k/2
\end{pmatrix}
```

in the indicated spin-one basis and the ordered singlet basis $`SS,(TT)_{J=0}`$.

**Short obstruction.** Even a sequence of times with $F\to1$ forces equal expectations of $L$ in $B$ and $Z$. Evolution preserves that expectation, and the state would approach $Z$ up to phase. Thus $k=4b$. For unit edges all four cross weights must equal $b$, which makes $u=v=w=0$. Now $B$ stays fixed up to phase. This already rules out arbitrarily good copying.

## All 64 graphs and all times

If edge 34 is present, complement the graph first. The sum of all swaps is scalar on each total spin, so complementation reverses the evolution up to sector phases. It preserves $F$ and $K$. Swapping 1 with 2 or 3 with 4 preserves both as well. Classify the resulting cross edges by count and, for two edges, whether they share a row, share a column or form a matching. Counts below include the complements. A star in the $a$ column permits either value.

Write $s_q=\sin^2(qt)$ and $D=(5+3\cos^2 t-8\cos^3 t)/18$.

| Cross edges | $a$ | Count | $F(t)$ | $1-K(t)$ | Best $\min(F,K)$ |
|---|---:|---:|---:|---:|---:|
| 0 or 4 | * | 8 | 0 | 0 | 0 |
| 1 | 0 | 8 | $s_1/2$ | $3s_1/4$ | $2/5$ |
| 1 | 1 | 8 | $D$ | $3s_1/4$ | $8/9$ |
| 2 row | * | 8 | 0 | 0 | 0 |
| 2 column | * | 8 | $8s_{3/2}/9$ | 0 | $8/9$ |
| 2 matching | 0 | 4 | 0 | $3s_2/4$ | 0 |
| 2 matching | 1 | 4 | 0 | $s_{\sqrt3}$ | 0 |
| 3 | 0 | 8 | $s_{\sqrt2}/4$ | $s_{\sqrt3}/4$ | $1/4$ |
| 3 | 1 | 8 | $s_1/2$ | $3s_1/4$ | $2/5$ |

For a check of every row, take the distinct spectral values $\lambda$ of $L$ and set $p_\lambda=\langle Z|\prod_{\mu\ne\lambda}(L-\mu I)/(\lambda-\mu)|B\rangle$. These real coefficients sum to zero. Thus

$$
F(t)=-4\sum_{\lambda<\mu}p_\lambda p_\mu \sin^2((\lambda-\mu)t/2).
$$

For the two-dimensional singlet block let $\omega^2=(a+b-k/2)^2+3u^2$. Its square is $\omega^2 I$, so the leakage is $3u^2 s_\omega/\omega^2$, interpreted as zero when $\omega=0$. The script checks both blocks and every coefficient exactly.

The cubic $D$ peaks at $t=\pi$, since $18(8/9-D)=(1+\cos t)(8\cos^2 t-11\cos t+11)\ge0$. The two-column class peaks at $\pi/3$. The competing $s_1/2$ and $1-3s_1/4$ balance at $s_1=4/5$. In the three-edge row with $a=0$, $K\ge3/4$ throughout. These maxima are attained. Mixing graphs or times cannot beat the pointwise bound $F\le8/9$.

## When two strengths suffice

Now allow fixed nonnegative weights that are rational multiples of one common scale. Transfer arbitrarily close to one also requires equal second moments of $L$. With $k=4b$ this means $u^2=v^2$. Measuring weights in their common unit gives

$$
(-c+d+e-f)^2=2(c+d-e-f)^2 .
$$

Irrationality of $\sqrt2$ forces both linear forms to vanish. Consequently **the exact criterion for either perfect or arbitrarily accurate copying** in this class is

$$
c=e,\qquad d=f,\qquad 2b=c+d,\qquad c\ne d .
$$

Indeed equal rows leave the singlet unchanged up to phase. On $B,Z$, the detuning is $\delta=b-(c+d)/2$ and the coupling is $w=\sqrt2(d-c)$. Then $F=w^2\sin^2(t\sqrt{\delta^2+w^2})/(\delta^2+w^2)$, zero for $w=0$. At resonance the first perfect time is $\pi/(2|w|)$. The weight $a$ is free.

Even for two arbitrary positive strengths $`\ell<h`$ and absent edges, $k=4b$ forces a rational ratio for any nontrivial candidate. If $b=0$ or $h$, all four cross edges coincide. For $b=\ell$ a nonconstant cross array needs both high and missing edges, with the number of high edges times $h-\ell$ equal to the number missing times $\ell$. The criterion now applies. The only possible distinct endpoints with midpoint $\ell$ are 0 and $2\ell$. Thus the three edges $13,23,34$ with strengths $2,2,1$ suffice.

**Why the common-unit hypothesis matters.** The replay includes a positive irrational exception with $b=1$, $a-b=\sqrt{3/10}$, $k=4$, $u=v=\sqrt{7/30}$ and $w=-2(a-b)/3$. In the basis $A,(B+Z)/\sqrt2,(B-Z)/\sqrt2$ the last vector is an eigenvector. Subtract its eigenvalue. The remaining block squares to $I$, as does $H_{J=0}$. At $\pi$ both first coordinates reverse sign relative to the last, giving perfect transfer despite unequal rows.

A fixed unit graph has a strict ceiling, yet with continuously adjustable weights $c=e=1+\epsilon$, $d=f=1-\epsilon$, $a=b=1$, exact copying takes $`\pi/(4\sqrt2\,\epsilon)`$ for $0<\epsilon<1$. The diverging time explains the apparent discontinuity. See [the speed analysis](../Speed/README.md).

Run `python check.py` with SymPy 1.14.0 and `lean -j3 -DwarningAsError=true Graph.lean` in the project Lean 4.37.0-rc2 Mathlib environment. Lean verifies the scalar moment implications, two-strength midpoint and bounds. Representation theory, continuity and spectral interpretation are analytic steps. No physical implementation is assumed.
