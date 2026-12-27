# Which launches are hardest to collect?

**R262 · Critical walk · Paper proof for any fixed number of launch sites**

[Guide](README.md) · [One-site spectrum](Spectrum.md) · [Critical scaling](Crossover.md) · [Exact calculation](source.py) · [Output](source.txt)

At the critical speed, adding a second launch site changes the smallest lifetime collection probability from order $L^{-5}$ to order $L^{-9}$. The extra site lets the sender cancel two more terms of the wave that reaches the receiver. All the inputs are normalized to one excitation.

## Result

Use the constant real coin and the absorbing receiver of the [spectrum calculation](Spectrum.md),

```math
C=\begin{pmatrix}c&s\\s&-c\end{pmatrix},
\qquad c=\tfrac12,\quad s=\tfrac{\sqrt3}2.
```

An excitation starts in a coherent superposition of right and left components at $x=-2r$ for $`0\le r<m`$. Each tick applies the coin and shifts the components one site right and left respectively. At tick $n$ all amplitudes at $x\ge L+\lceil n/2\rceil$ leave permanently into fresh outputs. Here $L$ is a positive integer. Fix $m\ge1$ as $L$ grows.

The map from the $K=2m$ input amplitudes to the sequence of all removed amplitudes has lifetime Gram matrix $G_L$. In descending order, its eigenvalues satisfy

```math
\boxed{\lambda_j(G_L)\sim C_j L^{-3-2j},\qquad
0\le j<K,\qquad C_j>0.}
```

These are probabilities for the orthonormal input singular vectors. The singular values themselves have exponents $3/2+j$. The hardest probability falls as $L^{-(4m+1)}$. The easiest falls as $L^{-3}$ for every fixed $m$.

For two sites the leading coefficients below all multiply $1/(2\pi\sqrt3)$.

| Input in descending order of collection | Inverse power of $L$ | Multiplier |
|---|---|---|
| First | 3 | $8/3$ |
| Second | 5 | $133/24$ |
| Third | 7 | $4$ |
| Fourth | 9 | $2145/2128$ |

For a concrete launch, put the following two-component amplitudes at sites $0$ and $-2$, respectively,

$$
\frac{(-7,3\sqrt3)}{\sqrt{152}},\qquad
\frac{(-1,5\sqrt3)}{\sqrt{152}}.
$$

This fixed input already reaches power nine. Its multiplier is $210/19$. Choosing the minimizing input for each $L$ reduces the leading probability by a further factor of about eleven. Small changes to the input can matter when several orders cancel.

## How many terms can vanish?

Let $\xi$ collect the source components $(a_r,b_r)$ and define

$$
P(t)=\sum_{r=0}^{m-1} a_r t^r,\qquad
Q(t)=\sum_{r=0}^{m-1} b_r t^r,\qquad t=z^{-2}.
$$

Only a right-moving component can arrive, at even tick $2k$ and position $L+k$. All the launches have the same spatial parity. Translating the one-site source by $-2r$ simply replaces its distance by $L+2r$. The [one-site transform](Spectrum.md) therefore gives the generating function

$$
Y(q)=\sum_k y_k q^k=z^{-L}[P(t)+wQ(t)],\qquad
q=z/\beta^2,\qquad w=z(\beta-cz)/s .
$$

We use the branch obtained from the open unit disk. Near the peak at $q=1$ write $u=\log z$. The function $w$ is analytic in $u$ there, with $w(0)=1/\sqrt3$. Eliminating $\beta$ gives

$$
s t w^2+c(1+t)w-s=0.
$$

The two roots $w,\widetilde w$ are distinct and analytic near $t=1$. Their product identity is

$$
s t(P+wQ)(P+\widetilde wQ)
=s t P^2-c(1+t)PQ-sQ^2.
$$

The right side has degree at most $2m-1$. For a nonzero source it cannot vanish identically. If $Q=0$ this is immediate. Otherwise $-P/Q$ would be a rational root of the quadratic in $w$. Its discriminant $(t^2+14t+1)/4$ has two simple zeros, impossible for a rational square.

Since $t=e^{-2u}$ has nonzero derivative at zero, the same upper bound $K-1$ holds on the order of cancellation in $u$. Write

```math
P(e^{-2u})+wQ(e^{-2u})=\sum_{j\ge0} B_j\xi\,u^j
```

with coefficient rows $B_j$. The first $K$ rows have zero common kernel, hence are independent. In particular every cancellation order from zero through $K-1$ is attainable.

## From a local cancellation to a lifetime probability

Orthonormalize the columns $B_0^\dagger,\ldots,B_{K-1}^\dagger$ in that order. The resulting orthonormal source basis $v_j$ has $B_i v_j=0$ for $`i<j`$ and $d_j=B_j v_j>0$. The phases can always be chosen this way. Let $V$ be the matrix of these columns and $D_L=\mathrm{diag}(1,L,\ldots,L^{K-1})$.

Parseval integrates $|Y|^2$ with angular measure $d\theta/(2\pi)$. The two half-circles contribute equally since $q\mapsto-q$ changes $z$ and $\beta$ to their negatives and leaves $w,t$ unchanged. On $q=e^{-i\theta}$ near $1$, set $\tau=L^3\theta$. The [critical scaling calculation](Crossover.md) gives

```math
Lu\longrightarrow U(\tau)
=(\sqrt3+i\,\mathrm{sgn}\,\tau)|\tau|^{1/3}.
```

For the input $v_j$, multiplying its transform by $L^j$ gives the limit $d_j U^j e^{-U}$. In a fixed small neighbourhood of $1$ the source factor is bounded by a constant times $|u|^j$. There $|u|\le C|\theta|^{1/3}$ and $\Re u\ge b|\theta|^{1/3}$ with $b>0$. Each rescaled transform is thus dominated by a constant times $(1+|\tau|^{j/3})e^{-b|\tau|^{1/3}}$. The rest of this half-circle contributes exponentially little even after multiplying by any fixed power of $L$. These estimates justify the limit of every Gram entry,

```math
L^3 D_L V^\dagger G_L V D_L\longrightarrow
\mathrm{diag}(d_j)\,M\,\mathrm{diag}(d_j),
\qquad
M_{ij}=\frac1\pi\int_{\mathbb R}\overline{U}^{\,i} U^j e^{-2\Re U}\,d\tau .
```

The limiting matrix is positive definite because a nonzero polynomial cannot vanish along an entire ray of values of $U$. In fixed dimension the entrywise convergence also gives convergence in operator norm.

## Why the small eigenvalues retain their powers

Let $M_r$ denote the first $r$ rows and columns of $M$, let $`B_{<r}`$ stack the first $r$ coefficient rows and put

```math
E_r=\det(M_r)\det(B_{<r} B_{<r}^\dagger),\qquad E_0=1.
```

The second determinant is $`\prod_{j<r}d_j^2`$ by orthogonalization. In the basis $V$ the principal minor for indices $I$ of size $r$ is asymptotic to a positive constant times

$$
L^{-3r-2\sum_{j\in I}j}.
$$

The leading minor, with $`I=\{0,\ldots,r-1\}`$, uniquely has the smallest inverse power. It is asymptotic to $E_r L^{-r(r+2)}$. The product of the largest $r$ eigenvalues is at least that minor by compression interlacing and at most the sum of all size-$`r`$ principal minors by the elementary symmetric identity. Both bounds have the same leading term. Dividing consecutive products proves the stated powers and gives

$$
C_j=E_{j+1}/E_j .
$$

For a fixed source $v_j$ the corresponding leading coefficient is $d_j^2 M_{jj}$. The determinant ratio includes the improvement obtained by readjusting the earlier components at finite $L$.

## Exact checks

Substitute $p=2|\tau|^{1/3}$ on the two rays. Then

```math
M_{ij}=\frac{1}{2\pi\sqrt3}
\frac{(i+j+2)!}{2(\sqrt3)^{i+j}}
\cos\!\left(\frac{(j-i)\pi}{6}\right).
```

After removing $1/(2\pi\sqrt3)$ these entries are rational. So are the source Gram entries, since $W=\sqrt3 w$ solves $tW^2+(1+t)W-3=0$ with $W(0)=1$ in the $u$ variable. The [script](source.py) checks positive rational determinant ratios through $m=5$, verifies the one-site and two-site coefficients, and checks the fixed two-site cancellation. That launch has first nonzero coefficient $3/(2\sqrt{152})$ at order three. The [output](source.txt) checks finite arithmetic examples. The asymptotics for every fixed $m$ rely on the proof above.

The argument requires a single coherent excitation, the stated lattice of launch positions, a homogeneous coin and permanent removal. It provides no uniform estimate as the launch region grows with $L$.
