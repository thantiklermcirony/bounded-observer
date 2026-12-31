# What can the instrument actually learn?

A localized launch on the infinite cover has output coefficients $u_n$. An interferometric reference and a basis of input and output labels can estimate their real and imaginary parts with repeated preparations. A position count alone gives squared moduli. A finite periodic wrap combines labels. The [theorem](Main.md) presumes access to separate complex arrivals and a trusted external cost bound. If a protocol can query exact phase settings in addition, the lower bounds for integrated readings alone do not automatically cover that enlarged interface.

## Why positive precision matters

An upper bound can be supplied by an independent device specification. Merely failing to see a rare long trip cannot certify a high moment under no tail restrictions. In fact a rotation

```math
 C_{N,t}=\cos t\,I+i\sin t\,(\cos(Nx_1)X+\sin(Nx_1)Y)
```

with Pauli $X,Y$ has cubic cost $N^3\sin^2 t$ and can be uniformly close to identity at arbitrarily large cost.

On the impossibility side, the examples converge strongly in $L^2$. Multiplication by the unitary matrices and their adjoints then converges strongly on every fixed input, by first testing bounded inputs and then using uniform operator bounds. Fixed finite sequences with arbitrary intervening unitaries, fixed ancillas and final measurements inherit this by telescoping and density of finite tensor sums. The same holds for finite adaptive circuits by recording the branches coherently. Singular point evaluations are excluded. Thus even a sequential scheme with probability of a wrong declaration at most $\eta$ for each admissible step declares the correct degree at the limiting target with probability at most $\eta$ in these cases. For each finite horizon its probability of giving that answer is the limit of probabilities of giving a wrong answer on the competitors. Then increase the horizon. This argument uses the same supplied cap across competitors.

## Exact cubic cost, no fixed deadline

The [strict stopping test](Readout.md) works at every smooth target when given the exact cost as a tight upper bound. It cannot have a uniform finite deadline at cost one. A sequence of degree zero steps $C_{N,t}$ with $\sin t=N^{-3/2}$ tends uniformly to identity at cost one. Start a second sequence with shrinking [single changes](Bubble.md) at the identity of degree one and limiting cost $`c_*<1`$. For each fixed smooth member $V$, vary $t$ from zero to $2N^{-3/2}$ in $C_{N,t} V$. At the upper endpoint this adds $4+o(1)$ in cost as $N\to\infty$. Indeed the off-diagonal matrix shifts the two rows in opposite directions, so each translated squared coefficient acquires weight asymptotic to $N^3$ for each fixed index. Smooth decay gives dominated convergence after division by $N^3$. The cross term tends to zero by pairing with the fixed smooth $|D|^3 V$. Continuity gives cost one, and the multiplier has degree zero. Choosing $N$ large separately for each member preserves the strong limit. Every fixed finite experiment sees two sequences tending to the same response with the same declared cost.

## Lower powers lose even pointwise recovery in general

Replace the cubic power by $\alpha\in(0,3)$. Let $V=\cos x_1 I+i\sin x_1 Z$ and $V_t=\sqrt{1-t^2}V+t iX$, a unit quaternion of cost $1-t^2$ and degree zero. Multiply it by a fixed smooth degree-one compact change dilated to radius proportional to $\rho$. The departure has squared $L^2$ norm a positive constant times $\rho^3$ uniformly in $t$, since multiplication is isometric. Each Fourier coefficient is $O(\rho^3)$ by support, so frequencies below $\epsilon/\rho$ carry at most half the norm squared for fixed sufficiently small $\epsilon$. Its cost is therefore at least $c\rho^{3-\alpha}$. The matching upper bound follows by integrating by parts on the rescaled compact chart, giving coefficient decay $C_j\rho^3(1+\rho|n|)^{-j}$ uniformly for small $t$. The cross term with the low block is $O(\rho^3)$. At $t=0$ cost exceeds one. At $t=C\rho^{(3-\alpha)/2}$ for a large fixed $C$ it is below one. Interpolate to hit one exactly with degree one while converging to $V$.

## Finite digital settings can miss even with exact cubic cost

Let the target have nonzero degree. At finitely many phase settings with all derivatives up to any finite order $q$, [R468](../Draft-R468/Threshold.md) supplies a degree-zero finite translation word $V$ agreeing exactly with arbitrarily small cost. Norm equivalence gives the same conclusion for this cubic weight. The cost can be increased to the target value without disturbing any prescribed reading.

Start with $Y=\exp(tX_0)$, $X_0=E_{12}-E_{21}$. At each prescribed setting $p$, repeat $q+1$ times the replacement
$$
 Y\gets B_p Y B_p^{-1}Y^{-1},\qquad
 B_p=\mathrm{diag}(e^{iN(x_1-p_1)},1).
$$
At $p$ each commutator raises the order of agreement with identity by at least one, since $B_p-I$ vanishes there and $B_pY-YB_p=[B_p-I,Y-I]$ in additive commutator notation. It preserves prior orders elsewhere. At $t=0$ all words are identity, and the upper-right derivative is $\prod_p(e^{iN(x_1-p_1)}-1)^{q+1}$. For $h$ replacements the coefficient at $hN$ has modulus one. Take at least one setting by adding a dummy one if needed. The second $t$ derivatives are bounded uniformly in $N$ by the fixed word length. For fixed small positive $t$ the coefficient has modulus at least $t/2$.

All frequencies of $Y$ are multiples of $N$ in that direction. If the support radius of $V$ is $r$, taking $N>2r$ separates the translated blocks. For the coefficient matrix $A$ of $Y$ at $hN$, Parseval gives $`\sum_n V_n V_n^*=I`$ and hence total mass $`\|A\|_F^2/2`$ in this block of $YV$. Its cost is at least $(hN-r)^3 t^2/8$. This exceeds any fixed target for large $N$. Interpolate in $t$ starting at zero. The determinant stays one and the word stays degree zero. The cost and all requested jets now agree exactly.

[Worked digital pair](../Draft-R468/Pair.md) · [Replay](word.txt) · [Scope and sources](Context.md)
