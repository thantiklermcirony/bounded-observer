# When a second reading usually agrees

**R525 · A sharp bound on repeated answers · Written argument and synthetic checks**  
[Calculation](stable.py) · [Transcript](stable.txt)

Two successive readings usually agree. How much can an imperfect instrument help a receiver answer a long string of fresh questions? For a fixed finite instrument with a single operator per label, one measured disagreement rate controls all lengths. If a label hides several possible internal operations, perfect repeatability can coexist with an automatic reset.

## One calibration experiment

Use $k\ge2$ labels and $n$ levels. Read the same instrument twice, with no step in between, starting at the maximally mixed state $I/n$. The operation for label $i$ sends $X$ to $L_i X L_i^\dagger$. Define

$$
A_i=L_i^\dagger L_i,\quad B_i=L_i L_i^\dagger,\quad
\sum_i A_i=I,\quad S=\sum_i B_i .
$$

Both $A_i$ and $B_i$ are positive contractions, with the same eigenvalues. In all formulas $`\|Z\|_F^2=\mathrm{tr}(Z^\dagger Z)`$. The probability of different readings is $E/n$, where

```math
e_i=\sum_{j\ne i}\|L_j L_i\|_F^2
=\mathrm{tr}\,B_i(I-A_i)=\mathrm{tr}\,A_i(I-B_i),
\qquad E=\sum_i e_i .
```

In the return language, each squared norm is $`W((l_j l_i)^*l_j l_i)`$ when $Q(l_i)=L_i$. An ensemble test starting at an unknown state cannot be substituted for this calibration. The factor of $n$ matters. A rare fault in one direction can be important if a controller can steer into it.

## Sharp spectral envelope

Define $\Lambda_k(E)=k$ for $E\ge k-1$, and $\ell_k(E)=0$ for $E\ge1$. Below their respective cutoffs use

$$
\Lambda_k(E)=\left(\sqrt{1-E/k}+\sqrt{(1-1/k)E}\right)^2,\qquad
\ell_k(E)=\left(\sqrt{1-E/k}-\sqrt{(1-1/k)E}\right)^2.
$$

Then $\ell_k(E)I\preceq S\preceq\Lambda_k(E)I$. Both envelopes are sharp with dimension allowed to vary. For every subsequent matrix $G$, $`\sum_i\|G L_i\|_F^2`$ is between the same multiples of $`\|G\|_F^2`$. This gives a direct bound on the error of additivity under any continuation.

**Proof.** For a unit vector $v$ let $p=\langle v,A_i v\rangle$ and $q=\langle v,B_i v\rangle$. If $q\ge p$ and $q>0$, put $x=\sqrt{B_i}v/\sqrt q$ and $w=\sqrt{B_i}x$. Then $\langle v,w\rangle=\sqrt q$, $`\|w\|\le1`$ and $`z=\|\sqrt{I-A_i}w\|^2\le e_i`$ by bounding the operator norm by the Frobenius norm. Splitting the inner product with $A_i+(I-A_i)$ gives

$$
\sqrt q\le\sqrt{p(1-z)}+\sqrt{(1-p)z}.
$$

Writing $p,q,z$ as squared sines of angles in $[0,\pi/2]$ bounds the angle of $q$ by the sum of the other two. Interchange $A_i,B_i$ for $`q<p`$. In both cases, including $p=q=0$,

$$
d(p,q)=\left(\sqrt{p(1-q)}-\sqrt{q(1-p)}\right)^2\le e_i.
$$

The function $d$ is jointly convex. In coordinates $u=2p-1$, $v'=2q-1$ set $a=\sqrt{1-u^2}$, $b=\sqrt{1-v'^2}$. Then $2d=1-uv'-ab$. Its Hessian inside the square has diagonal $b/a^3,a/b^3$ and determinant $[1-(ab+uv')^2]/(ab)^2\ge0$. Extend by continuity. Averaging over labels yields $`k\,d(1/k,\langle v,Sv\rangle/k)\le E`$. Solving for the angle of the second argument gives the two envelopes.

**Attainment.** Take $n=k$, basis vectors $u_i$, $v=\sum_i u_i/\sqrt k$ and

```math
b_i=\sqrt{1-E/k}\,u_i\ \pm\ \sqrt{E/k}\,
\frac{\sum_{j\ne i}u_j}{\sqrt{k-1}},
\qquad L_i=|b_i\rangle\langle u_i|.
```

The disagreement mass is $E$, and $v$ realizes the corresponding bound up to the stated cutoff. Beyond a cutoff, direct-sum extra two-level blocks with the first two labels exchanged by a variable rotation. Each can absorb any additional mass in $[0,2]$ while preserving the extremal eigenvalue of the original block.

## Fresh commands

Start at $I/n$ and read once. For each of $T\ge1$ rounds an independent uniform command $i$ selects a fixed unitary $U_i$, then the same instrument reads again. Count success only if all answers equal their commands. The initial reading is unrestricted. No external feed of the previous answer or fresh ancillary state is allowed.

The averaged successful operation is $\mathcal C(X)=\sum_i L_i U_i X U_i^\dagger L_i^\dagger/k$. It is positive and $\mathcal C(I)=S/k$ with trace $n/k$. The post-read initial state is $S/n$. Bound it above by $\Lambda_k(E)I/n$ and apply $T-1$ steps using the operator bound, then use the trace at the last step. This proves the sharp result

$$
\boxed{\Pr(\text{all correct})\le \left(\frac{\Lambda_k(E)}{k}\right)^T.}
$$

For every $0\le E\le k-1$ the plus construction attains equality at every length. Choose $U_i^\dagger u_i=v$. Then $\mathcal C(X)=\langle v,Xv\rangle S/k$ and a successful step restores the same averaged state after normalization. The first label is uniform. At $k=n=2$ and immediate disagreement probability $\delta=E/2\le1/2$, the exact per-step factor is $1/2+\sqrt{\delta(1-\delta)}$. Thus 1% disagreement allows a sharp factor of about 0.5995 instead of 0.5. Inputs and outcomes have to be retained to test this claim.

For **another preparation** with a uniform first label, measure its own immediate disagreement probability $\eta$. Let $D_i$ be its normalized state just after reading $i$. Then $0\preceq D_i\preceq I$ and $`\sum_i\mathrm{tr}\,D_i(I-A_i)=k\eta`$. The upper-envelope proof needs only the $q\ge p$ argument, equivalently the jointly convex function obtained by using zero in place of $d$ when $q\le p$. To see this, that function is $\min_{0\le t\le q}d(p,q-t)$, a convex partial minimization. Apply it to $B_i$ replaced by $D_i$. Thus $\sum_i D_i/k\preceq\Lambda_k(k\eta)I/k$. The probability is at most

$$
\min\left(1,\frac{n\Lambda_k(k\eta)\Lambda_k(E)^{T-1}}{k^{T+1}}\right).
$$

At $E=\eta=0$ this recovers the fair-display bound. These are model inequalities. Estimating their inputs requires an independent upper bound on dimension and an upper confidence bound on the relevant disagreement rates.

## How close are the individual operations?

There are mutually orthogonal projections $Q_i$ summing to $I$ and unitary rotations $G_i$ within their sectors, extended by zero outside, such that

```math
\sum_i\|L_i-G_i\|_F^2\le(5+\sqrt{15})E.
```

As $E\to0$ the right side can be improved to $E+O(E^{3/2})$ with dimension-independent constants. In particular zero disagreement forces sector rotations. A phase or an internal rotation can remain invisible in the label.

**Proof.** Put $D=\sum_i\mathrm{tr}(A_i-A_i^2)$. Expanding squares gives $`E=D+\tfrac12\sum_i\|A_i-B_i\|_F^2`$. Stack the $L_i$ into the isometry $V$ with one output block per label. Let $F_i$ project onto block $i$. The block diagonal of $V V^\dagger$ consists of the $B_i$. Select its largest $n$ eigenvalues, using eigenvectors within individual blocks, and let $P$ project onto them. The sum $t$ of the discarded eigenvalues satisfies $t\le D$. Indeed the sum of the $n$ largest is at least the sum of the squares, since the eigenvalues themselves are weights in $[0,1]$ summing to $n$.

Take the polar isometry $V_0$ of $PV$, completed to map onto the range of $P$. Then $V_0^\dagger V=\sqrt{V^\dagger P V}$ and $`\|V-V_0\|_F^2\le2t`$. Set $Q_i=V_0^\dagger F_i V_0$. These are orthogonal projections because $P$ commutes with every $F_i$. Then

```math
J=\sum_i\mathrm{tr}\, A_i(I-Q_i)
=\sum_i\|(I-F_i)V Q_i\|_F^2
\le\|V-V_0\|_F^2\le2D.
```

Write $`K=\sum_i\mathrm{tr}\, B_i(I-Q_i)`$. Since $`\sum_i\|Q_i-A_i\|_F^2=2J-D`$, expanding $K-J=\sum_i\mathrm{tr}(A_i-B_i)Q_i$ about $A_i$ gives

$$
K\le J+E-D+\sqrt{2(E-D)(2J-D)}.
$$

Complete the polar decomposition of each $Q_i L_i Q_i$ to a unitary $G_i$ on its sector. For the singular values $s$ on these sectors, counted with zeros, $`\sum_i\|L_i-G_i\|_F^2=2\sum_s(1-s)`$. Dropping rows and columns outside matching sectors loses at most $K+J$ of squared norm. Thus $\sum_s(1-s^2)\le J+K$. Maximizing $2(E+3D+\sqrt{6D(E-D)})$ over $0\le D\le E$ yields the displayed constant.

For the refinement, the retained eigenvalues have total deficit $t$ from one, and discarded eigenvalues sum to $t$, so $D\ge2t-2t^2$. Each eigenvalue of $V^\dagger P V$ is at least $1-t$. For small $E$ this gives $J\le2t/(1+\sqrt{1-t})\le D/2+O(D^2)$. Consequently $J+K\le E+O(E^{3/2})$, and $s\ge\sqrt{1-J-K}$ for every singular value, giving the improvement. The leading constant cannot decrease. In the two-dimensional plus example, any sector rotations have squared distance at least $`4-\sum_i\mathrm{tr}\,Q_i(A_i+B_i)`$ by Cauchy–Schwarz. For $k=2$, the eigenvalues of $(A_1+B_1)-(A_2+B_2)$ are $\pm 2(1-E/2)$, so this lower bound is at least $E$.

In an experiment using the instrument $m$ times, replacing it by these sector rotations changes the whole output distribution in total variation by at most $\min(1,m\sqrt{(5+\sqrt{15})E})$. To see this, retain the label coherently in a fresh register each time. For pure inputs, including any reference, the two joint output vectors differ by at most $`\|V-V_G\|_\infty`$ per replacement, where $V_G$ stacks the $G_i$. Its square is bounded by the summed squared Frobenius distances. Measurement changes probabilities in total variation by at most the vector distance, as follows by applying Cauchy–Schwarz to the differences of squared output norms. Purify mixed inputs and telescope, with the same later controls in both experiments. Without intervening controls a simpler bound on any change among $m$ successive readings is $(m-1)E$ by a union bound. Each pair has a positive mismatch effect of trace $E$.

## A hidden reset

Allow up to $r$ Kraus operators $L_{ib}$ per visible label. Sum their incoming and outgoing products within each label to define $A_i$ and $B_i$. Keep $\sum_i A_i=I$, $`E=\sum_i\mathrm{tr}\, B_i(I-A_i)`$. Now $B_i/r$ is a contraction. The one-sided argument yields

$$
S\preceq r\Lambda_k(E/r)I,\qquad
\Pr(\text{all correct from }I/n)\le
\min\left(1,\left(\frac{r\Lambda_k(E/r)}k\right)^T\right).
$$

At zero disagreement the factor $\min(1,r/k)$ is sharp. On $kr$ levels use $L_{ib}=|i,0\rangle\langle i,b|$ for $`0\le b<r`$. Each read resets the second register. A read from $I/n$ prepares a uniform mixture on the $k$ states $|i,0\rangle$. For command $i$ choose a permutation sending exactly $\min(k,r)$ of those states into sector $i$. This is possible because the sector contains $r$ levels. In the success branch every label has the same weight and resets to its state $|i,0\rangle$. Thus the conditional mixture is restored after averaging the commands. With $r=k$ every reply is correct indefinitely. A physical implementation that preserves information must export the hidden register or store it somewhere. Repeating the label alone does not certify the absence of that channel.

## Context and scope

The exact finite-dimensional repeatability result for pure measurements appears in [Buscemi, D’Ariano and Perinotti](https://arxiv.org/abs/quant-ph/0310041). For orthogonalizing nearly projective effects see [de la Salle](https://arxiv.org/abs/2103.14126). The argument above follows the operations and their outgoing sum as well as the effects. These are written deductions without a priority claim. The linked examples use simulated matrices and supply no laboratory evidence.
