# What survives a missed tick?

Daniel John Murray · Bounded Observer · R294 · 27 December 2026 UTC

[Guide](README.md) · [Exact four-position result](Half.md) · [Even clocks](Bands.md) · [Trial](Trial.md) · [Numerical checks](error.py)

A real clock can miss its next position. The bounds here require only the average advance probability, the width budget and the same static finite clock model. No nearby perfect shift, particular lap or forbidden link is assumed. The constants are conservative. The limits at perfect advance are sharp in the ranges indicated.

## Variables and result

Let $P_j$ be $N\ge4$ even cyclic positions of equal finite dimension $d$, exhausting the space. Write $K=HT/\hbar$, with spectral width bounded by $B$. Adding a scalar leaves all probabilities unchanged, so take $0\le K\le BI$. Put $a=2\pi/N$, $U=e^{-iK}$ and $V=e^{-iK/2}$. With uniform input positions and maximally mixed internal states, set

```math
 p=\frac1{Nd}\sum_j\|P_{j+1}UP_j\|_F^2,\quad
 r=\frac1{Nd}\sum_j\|P_{j+N/2}VP_j\|_F^2,\quad
 q=\frac1{Nd}\sum_j\|P_{j+N/2}KP_j\|_F^2 .
```

Here $p$ refers to a full tick, $r$ to a half tick, and $q$ to the initial quadratic coefficient. Put $E=2N(1-p)$. In each case below the conclusion is

```math
 \boxed{N\sqrt R\ \ge\ [c-H\sqrt E]_+},\qquad [x]_+=\max(0,x).
```

**Two possible split residues.** For $B<2\pi+2a$, put

```math
 s=\tfrac14\min(2a,2\pi+2a-B),\qquad D=\pi/(4s),\qquad
 w_k=\max((k+1)a-s,B-ka+3s)\quad(2\le k<N).
```

Use $H=(c+M)D+\sqrt{N\sum_{k=1}^{N-1}C_k^2}$ with the following choices.

| Quantity | $c$ | $M$ | $C_1$ | $C_k$ for $k\ge2$ |
|---|---|---|---|---|
| $R=r$ | $\sec(\pi/(2N))$ | $N$ | $1/\sqrt2$ | $1/(2\cos(w_k/4))$ |
| $R=q$ | $\pi$ | $NB/2$ | $\pi/2$ | $w_k/(2\sin(w_k/2))$ |

**One fixed sign.** For $N=4$, use any $2\pi\le B<7\pi/2$ bounding the width, increasing a smaller budget to $2\pi$ if needed. For $R=r$ take

$$
 s=\tfrac14\min(2a,7\pi/2-B),\quad D=\pi/(4s),\quad C=1/(2\sin(s/4)),
 \quad c=\sqrt{4-2\sqrt2},
$$

$$
 H=(c+4)D+2\left(\sqrt3 C+2D\sqrt{34}/c\right).
$$

When both bounds apply use the stronger. In particular at $B=2\pi,N=4$ the first gives $\sqrt r\ge0.2705980-8.816260\sqrt{1-p}$ with the constants rounded outwards. The paper [test](Trial.md) uses looser rational constants.

## 1. Turn a positional error into a phase error

In what follows $\tau$ is the trace divided by $Nd$ and $`\|X\|_2^2=\tau(X^\dagger X)`$. Define

$$
 Z=\sum_j e^{iaj}P_j,\quad A_k=Z^{-k}KZ^k,\quad
 e_k=e^{-iA_k}-e^{-ika}U .
$$

For $X=V$ or $K$ respectively define $S=\sum_{k=0}^{N-1}(-1)^kZ^{-k}XZ^k$. Directly on block $(i,j)$ the phase factor is $e^{-ika(i-j)}$. Orthogonality of finite Fourier modes gives

```math
 \sum_k\|e_k\|_2^2=E,\qquad \|S\|_2=N\sqrt R,\qquad Z^{-1}SZ=-S.
```

Indeed the first sum contributes zero on advance blocks and $2N$ times the squared norm on every other block. The second sum keeps only opposite blocks and multiplies them by $N$. Also $`\|S\|_{\rm op}\le M`$ by the triangle inequality, centering $K$ at $B/2$ in the generator case.

## 2. Localize one part of the energy circle

Take a window of length $a+2s$ on the phase circle. Let $g$ rise from zero to one as $\sin(Dx)$ over the first $2s$ from its left edge, stay one, fall by reflection over the last $2s$ and vanish outside. Write $g(e^{-iy})$ for its value at angle $y$. Because $2s\le a$, neighboring squared ramps add to one. Thus

$$
 \sum_k g(e^{-ika}z)^2=1
$$

for each $|z|=1$. The function is $D$-Lipschitz in chord length. For angular separation $t\in[0,\pi]$, the difference is at most $\sin(\min(Dt,\pi/2))$, by clamping the angular distance to the nearest window edge inside the interval. This is at most $2D\sin(t/2)$ by monotonicity of $\sin x/x$ and $D\ge1/2$. The same Lipschitz inequality holds for normalized Hilbert–Schmidt distances of functions of unitaries. Expand both in their own spectral projectors. Squared distances are sums of scalar squared differences weighted by the nonnegative traces of products of projectors.

Put $G=g(U)$, $G_k=Z^{-k}GZ^k$ and $J_k=g(e^{-ika}U)$. Then $`\sum_k\|G_k-J_k\|_2^2\le D^2E`$ and $\sum_k J_k^2=I$. The triangle inequality on lists of matrices gives

```math
 \sqrt N\|G\|_2\ge1-D\sqrt E,\qquad
 \sqrt N\|SG\|_2\le\|S\|_2+MD\sqrt E.
```

For the second statement, $SG_k$ has the same norm for each $k$ by the sign change of $S$, and $`\sum_k\|S J_k\|_2^2=\|S\|_2^2`$. It remains to give a lower bound on $`\|SG\|_2`$.

## 3. At most two residues can wrap

Use the angular interval $[-3s,a-s]$. On a $K$-eigenvector $v$ in this window of unit norm, let $y$ be the representative in the interval. Its actual energy is $y$ or $y+2\pi$. For $k\ge2$ the distance from any eigenvalue $\lambda$ of $A_k$ to $y+ka$ is bounded by $w_k\le2\pi-s$. Replacing $A_k$ on $v$ by this scalar costs at most $`C_k\|e_kv\|`$ in vector norm. This follows in the spectral measure of $A_k$ by the ratio of a linear difference to its unit-circle chord. For the half-time exponential the ratio of half-phase to full-phase chord lengths is $1/(2\cos(|\lambda-y-ka|/4))$.

For $k=1$ replace each eigenvalue by the nearer of $y+a$ and $y+a+2\pi$. This is a nearest lift among all integer translates. Indeed $\lambda-(y+a)$ is between $-\pi$ and $3\pi$ from the definitions. The residual is at most $\pi$, giving the constants in the first column of errors. The $k=0$ value is exact.

After those replacements the alternating sum on $v$ has norm at least $c$. To see this, split $v$ by the two spectral projections for the $k=1$ choice. On each component the replacement for $k=0$ is the same scalar, since it was evaluated on $v$ before splitting. The generator sum is $-\pi$ plus an integer multiple of $2\pi$. For half time the [alternating geometric sum](Bands.md) has squared modulus $\sec^2(\pi/(2N))+8\cos(\pi/N)Q(1-P)$, where $`P,Q\in\{0,1\}`$ describe the two lifts. Either way the required norm follows.

Thus $`c\le\|Sv\|+\sum_{k\ge1}C_k\|e_kv\|`$. Multiply by the nonnegative window weight and take the normalized square-sum norm over an eigenbasis of $K$. Minkowski and Cauchy–Schwarz give

```math
 c\|G\|_2\le\|SG\|_2+\sqrt{\sum_{k\ge1}C_k^2}\sqrt E.
```

Combining with section 2 proves the first pair of bounds.

## 4. Three possible split residues at four positions

Use the window $[B/2-a/2-s,B/2+a/2+s]$. For $\lambda\in[0,B]$ and $y$ in that interval we have $|\lambda-y|\le 2\pi-s$. Therefore on the supported $K$-eigenvectors the actual energy must be $y$. Take $F_0=I$. For $k=1,2,3$ partition the spectrum of $A_k$ by the integer $l$ that makes $B/2+ka+2\pi l$ nearest to the spectral value. Define $F_k$ by the signs $(-1)^l$ on this partition. Ties may be broken consistently. These are fixed involutions independent of $y$.

Each eigenvalue differs from its chosen $y+ka+2\pi l$ by at most $\pi+a/2+s\le2\pi-s$. The half-time chord estimate with constant $C$ and the triangle inequality now give

```math
 \|SG\|_2\ge\|L G\|_2-\sqrt3 C\sqrt E,\qquad
 L=I-e^{-i\pi/4}F_1-iF_2+e^{i\pi/4}F_3 .
```

Here the common phase $e^{-iy/2}$ multiplies each eigenvector column on the right and leaves the norm unchanged.

The exact scalar-sign argument used cyclicity of the trace. The inserted $G^2$ need not commute with the $F_j$. Set $`b=\|G\|_2`$ and $`f_j=\|[F_j,G]\|_2`$. Since $F_j$ commutes with $g(e^{ija}e^{-iA_j})$, the Lipschitz estimate gives $`f_j\le2D\|e_j\|_2`$.

For $z_{ij}=\tau(G^2F_i F_j)$, replacing it by $\tau(G F_i G F_j)$ costs at most $b f_i$ by Cauchy–Schwarz. The replacement is real by adjunction and cyclicity. Interchanging indices also bounds $`|\mathrm{Im}\,z_{ij}|`$ by $b\min(f_i,f_j)$. The real score

```math
 \mathrm{Re}\,\tau\left[G^2(F_1-F_3+F_2F_1+F_2F_3)\right]
```

is at most $2b^2+2bf_2$. Move one $G$ across $F_2$ in the last two terms, and then use the positive weights $G(I\pm F_2)G$ against $F_1,-F_3$.

Expanding $`\|LG\|_2^2`$ gives $4b^2$ minus $\sqrt2$ times the real score, plus imaginary terms of absolute value at most $\sqrt2 b(2 f_2)+2b\min(f_1,f_3)$. Terms involving $F_0=I$ are real. Consequently

```math
 \|LG\|_2^2\ge c^2 b^2-b(4\sqrt2 f_2+2\min(f_1,f_3))
 \ge c^2 b^2-2D\sqrt{34}\,b\sqrt E .
```

The last step uses $2\min(f_1,f_3)\le f_1+f_3$. Taking the positive part before squaring shows $`\|LG\|_2\ge cb-(2D\sqrt{34}/c)\sqrt E`$. Section 2 now gives the one-fixed-sign bound.

## Scope

The [checks](error.txt) test 420 matrices and budgets, including small perturbations and cases where the result becomes vacuous. The proof is independent of hidden dimension. The bound can require very high advance reliability, especially near the spectral threshold. A missed tick here means an incorrect final position under one common static generator. Unknown duration jitter, drift between the two run types, hidden input bias and readout errors are separate calibration problems. No bound for them is silently assumed.
