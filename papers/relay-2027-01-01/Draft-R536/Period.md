# How far can a finite cycle imitate a permanent record?

**Daniel John Murray · Bounded Observer R536 · Conditional results**  
[Sharp size theorem](Size.md) · [Which records fit](Window.md) · [Error cost](Spectra.md) · [Tree construction](trees.py)

A different finite reversible system can pass each finite test in the class below. No single such system can sustain a strictly rising continuous record forever. The order of the quantifiers decides what an observer can infer.

## 1. What the One Law gives

Begin with the project's [One Law reconstruction](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean). Assume its specific law on a complex loop functional $W$ on a monoid with echo $`*`$. This is a substantial hypothesis. Choose one step $g$ satisfying $`g^*g=1`$. The representation $Q$ supplied by the law makes $U=Q(g)$ unitary in a finite dimension. Arbitrarily large powers return as close to the identity in operator norm as desired.

Allow nonnegative continuous availability $a$ and marked weight $p$ with $p\le a$, evaluated on the evolving matrix. A prepared state, fixed readout and postselection can give such weights. Whenever $a(I)>0$, for **every** $`v<a(I)`$ and $r>p(I)/a(I)$ there are arbitrarily late $k$ such that

```math
 a(U^k)>v,\qquad p(U^k)<r a(U^k).
```

Use recurrence on the continuous function $\min(a-v,ra-p)$ positive at the identity. If the ratio never falls between any two available ages, it remains exactly its initial value. Apply the bound after any supposed increase, with $v=0$ and $r$ the increased value. This even allows ages at which the readout is unavailable. An external counter that never resets, a discontinuous first-visit rule or an unaccounted environment can invalidate the premise. The theorem gives no short bound within anyone's lifetime.

[Return.lean](Return.lean) proves this implication, including the link to the reconstruction, and gives a separate counterpoint. Take objects labelled by integers, one link between any ordered pair, a one-dimensional record at each object and all maps equal to one. Every finite restriction passes the project's law on the joined links. The choice $k\mapsto k+1$ has an inverse and the mark $1_{k\ge0}$ increases strictly on one step and never decreases. There is no single finite whole here. The linear extension to the Hilbert direct sum is a separate assembly assumption. Its bilateral shift is no single loop at one object. The ordering of objects is chosen and the trivial local tables cannot identify it. Neither a clock nor a shape of space has been derived.

## 2. Exact imitation with interventions

Let $S$ be a unitary without eigenvectors and $X$ an orthogonal projection. Take finitely many initial vectors. Test a finite tree built out of $`S,S^*,X,I-X`$, allowing choices dependent on earlier outcomes. Retain unnormalized branches, including those of zero weight. Finite coherent linear combinations may also be included.

**Claim.** A finite-dimensional unitary $U$ of finite order and a projection $P$ reproduce the entire tested tree under a common isometry. All complex overlaps, weights and conditional probabilities with positive denominators agree. No dimension, period or locality restriction is imposed in advance. The simulator can depend on the test design. No claim is made about additional trusted observables or the physical cost of the controls.

**Reduction.** Let $H$ span the pre- and post-operation vectors together with their $X$ images. Then $XH\subseteq H$. Write $n=\dim H>0$ and $`A=P_H S|_H`$. This contraction has spectral radius below one. A unit-circle eigenvalue would force full norm under compression and hence an eigenvector of $S$.

It suffices to have an isometry $J$ into finite space with $`J^* UJ=A`$ and $U^L=I$. If $v,Sv\in H$, the projection of $UJv$ onto $JH$ is $JSv$, already of full norm. Thus $UJv=JSv$. Read inverse edges backwards. Take $`P=J(X|_H)J^*`$, zero on the complement. Induction gives the result. [Pieces.lean](Pieces.lean) checks the real norm argument and finite propagation through a list of operations.

## 3. Explicit finite construction

On the circle with normalized Haar measure $m$, put

```math
 D(z)=(I-\bar z A)^{-1}(I-AA^*)(I-zA^*)^{-1}.
```

Multiplication on both sides gives $`D=(I-\bar zA)^{-1}+(I-zA^*)^{-1}-I`$. Stability gives norm-convergent series, so $`\int D\,dm=I`$ and $`\int zD\,dm=A`$. The adjugate formula writes $D=qB$ with $q(z)=|\det(I-\bar zA)|^{-2}$ strictly positive continuous and $B$ a positive semidefinite matrix Laurent polynomial of degree at most $n-1$ in either direction.

Here is a positive quadrature for $`q\,dm`$ through degree $n$ in both directions on $`L`$th roots. Put $\lambda=\min q$, $`R=\int q\,dm-\lambda`$. Start with $\lambda/L$ at each root. Send each point of the remaining mass to the nearest root. For $1\le j\le n$, the target minus actual moment $\delta_j$ for $z^j$ has magnitude at most $\pi jR/L$. At root $z_l$ add

```math
 \frac{2}{L}\mathrm{Re}\,\sum_{j=1}^n\delta_j z_l^{-j}.
```

For $L>\max(2n,\pi R n(n+1)/\lambda)$, orthogonality of the roots corrects every required moment, total mass is unchanged and the weights $w_l$ stay positive. Thus $W_l=w_l B(z_l)$ sum to $I$ and $\sum_l z_l W_l=A$. Take $`Jv=(W_l^{1/2}v)_l`$ on the direct sum of the ranges, with $U$ multiplication by the corresponding roots. This proves the claim.

The number of levels can be separated from the length of the cycle. Eliminate affinely dependent nodes among the normalized scalar weights preserving the $2n$ real moments until at most $2n+1$ remain. The dimension is then at most $`(2n+1)\mathrm{rank}(I-AA^*)`$ and the order divides $L$. A different [finite extension argument](Size.md) gives a sharp worst-case bound $2n-1$ for preserving the requested edges alone. In that argument one may take $n$ to be just the dimension of the visited span.

For the scalar positive Toeplitz case compare [Dembo, Mallows and Shepp, 1989](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Embedding-nonnegative-toeplitz-matrices.pdf). The present construction tracks an operator and its intervention histories. [Windows](windows.py) also checks single-orbit alternatives numerically. Every finite Gram of consecutive translates of a nonzero bilateral shift vector is positive definite. A polynomial relation would make the cyclic span finite dimensional, giving an eigenvector.

## 4. An infinite tail and a 31-step cycle

Take the bilateral right shift and the mark $j\ge0$. Launch the state

$$
 h(j)=r^{|j|}\sqrt{(1-r^2)/(1+r^2)}, \qquad r=1/3.
$$

After $t\ge0$ plain steps the marked probability is $1-1/(10\cdot9^t)$ by summing the negative tail.

For depth $d\ge1$ use the coordinate vectors at $-d,\ldots,d$, flanked by the two normalized tails $cr^k$ at $\pm(d+1+k)$ for $k\ge0$, $c=\sqrt{1-r^2}$. Translation or inverse expands the central region by at most one and a threshold keeps or deletes each exterior tail. Thus all histories through depth $d$ lie in this $n=2d+3$ dimensional space.

In this basis $A$ has subdiagonal ones except for the first and last entries $c$, and diagonal $r$ at the two ends, zero elsewhere. Then $`I-AA^*=gg^*`$ with $g=c e_{\rm left}-r e_{-d}$. Here $q=|1-rz|^{-4}$ has symmetric real Fourier coefficients

$$
 q_j=r^j\frac{1+r^2+j(1-r^2)}{(1-r^2)^3},\qquad j\ge0,
$$

by the geometric series differentiated once on each side. The absolute sum after degree $n$ equals $(1-r)^{-4}-q_0-2\sum_{j=1}^n q_j$, below $(1+r)^{-4}$ already at $n=5$ and decreasing. The truncation through $n$ is therefore positive everywhere. Use its values divided by $L=2n+1$ as weights. Products with $B$ and $zB$ have degree at most $2n$, hence their averages on the roots are exact. Each $W_l$ has rank one, giving just $4d+7$ levels and period $4d+7$.

[The replay](trees.txt) checks all $1+4+\cdots+4^6=5{,}461$ words through depth six. Each letter is a forward step, an inverse step, a positive projection or a negative projection. One 31-level cycle matches every branch. At step 31 of a plain run the cycle returns to $0.9$ and the infinite shift gives $1-1/(10\cdot9^{31})$. Earlier disagreement beyond the tested depth is allowed. These are constructed mathematical alternatives. There is no inference here that the physical universe is periodic.
