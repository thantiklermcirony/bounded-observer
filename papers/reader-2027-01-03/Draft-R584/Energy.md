# A weighted error estimate for the generator seen through one port

**Bounded Observer R584 · Supporting proof for [Forecast](Forecast.md)**  
[Exact case](../Draft-R583/Repeat.md) · [Numerical checks](forecast.txt)

Use the symbols and assumptions in Forecast. In particular energies are multiplied by the duration $T$ and divided by $\hbar$. All the following estimates apply within the direct sum of visible blocks, with their probabilities included in $\sigma$. A total label $t$ has constant weight $x=r^{t-1}$ on each vector in the weighted trace

$$
 \tau(Z)=\mathrm{tr}[\Theta Z],\qquad
 \Theta=\mathrm{diag}(1/r,1)\otimes\sigma .
$$

Thus on label-preserving matrices it is a sum of ordinary traces with positive scalar weights, and $`\|Z\|_\tau=\tau(|Z|)`$ is the corresponding sum of trace norms. Write $P,Q_0$ for occupied and empty. In a given label let $l,h$ be the lowest and highest energies, $w=h-l$, $A_t=H-l$ on that label, $W=\max w$. Use $A_t$ also as a direct sum where unambiguous. For a hidden label $z$ put $g_z=l_{z+1}-h_z$. [R583's passive swap](../Draft-R583/Repeat.md) gives $g_z\ge(m-1)W$.

## 1. Observable error parameters

Use $`K,u_*,e,\Delta,\eta,\gamma`$ of Forecast. Define

$$
 a=\sqrt{2r^{D-1}\eta},\quad \delta=|p-K|+a^2,\quad
 c_0=K-\delta,\quad b=\pi a/\sqrt{c_0},\quad
 B_0=\gamma+(1+r)[\pi\delta/2+(1+\pi/2)a],\quad
 v=B_0/(m-1).
$$

If $c_0\le0$ or $v>\pi/2$, use the trivial distance bound one. Otherwise put

```math
 \begin{aligned}
 G&=B_0+2(m-1)b, & V&=v+\pi a,\\
 I_0&=(B_0+(m-1)b)/r, & N&=I_0+\pi(a+v),\\
 R&=I_0+6(9N+4a+2V).
 \end{aligned}
```

These are explicit upper bounds. Their size, especially for small $r$, can make them uninformative at laboratory precision.

## 2. Near-perfect paths force small energy excesses

Take the singular vectors of $B=Q_0 e^{-iH}P$ in each label, identifying the two port spaces with the corresponding hidden subspaces. A pair is active when its squared singular value $\lambda$ is at least $1/2$. Let $X$ and $Y$ project onto the occupied and empty active vectors respectively. There are equally many of each in the label. The phase convention is $C=-e^{il}B$. By [Forecast, section 1](Forecast.md),

```math
 \mathrm{tr}\,\sigma |X-B^\dagger B|
 \le 2\mathrm{tr}\,\sigma B^\dagger B(I-B^\dagger B)\le a^2.
```

Thus $c=\tau(X)=\tau(Y)$ lies in $[c_0,1]$ with $|c-K|\le\delta$. The weighted sum of $\sqrt{1-\lambda}$ over active vectors of either kind is at most $a$, by Cauchy–Schwarz. The weighted sum of $\sqrt\lambda$ on inactive transfers is also at most $a$. For the latter use that the total occupied weight is one.

Each active occupied unit vector has survival amplitude at most $\sqrt{1-\lambda}$ in modulus. The same is true of the corresponding empty vector under reversed evolution. If $w<\pi$, the spectral arc after removal of its midpoint phase has real part at least $\cos(w/2)\ge(\pi-w)/\pi$. Thus $`(\pi-W)_+\le b`$ by squaring and summing. Also $`\tau(X(\pi-w)_+)\le\pi a`$.

The scalar bound $\cos y\ge1-2(y+\sin y)/\pi$ for $y\ge0$ from [the exact proof](../Draft-R583/Repeat.md) gives mean distance from the lower endpoint at least $\pi/2-(1+\pi/2)\sqrt{1-\lambda}$ for each active occupied vector. Apply it to $h-H$ on the empty active vectors. The dimensionless energy increment equals

```math
 u=\mathrm{tr}\,\sigma g+\tau(P A_t P)+r\,\tau(Q_0(w-A_t)Q_0).
```

Write $I_{\rm occ},I_{\rm emp}$ for the traces of the last two positive compressions restricted to their inactive subspaces, without the factor $r$. Subtraction yields

```math
 \mathrm{tr}\,\sigma[g-(m-1)W]+(m-1)(W-\pi)
       +I_{\rm occ}+r I_{\rm emp}\le B_0.
```

It follows that $W\le\pi+v$, $I_{\rm occ}+I_{\rm emp}\le I_0$, and $`\mathrm{tr}\,\sigma|g-(m-1)\pi|\le G`$ by adding twice the negative part. The width error satisfies $\tau(X|w-\pi|)\le V$. This is the hidden-weight estimate on $w_{z+1}$ used in Forecast.

## 3. Why a trace estimate avoids a second square root

A vector-norm estimate from the mean energy alone can lose a square root. Instead sum all eigenvalue distances to the closer spectral endpoint first. For $0\le y\le w\le\pi+v$,

$$
 \min(y,w-y)\le(\pi/2)(\sin y+v).
$$

For $y\le\pi$, use the sine chord bound with $w$ replaced by $\pi$, allowing an extra $v$. For $y>\pi$ use $\sin y\ge-(y-\pi)$. Apply this inequality on the active compressions. Each sine expectation has absolute value at most the survival modulus since it is the imaginary part of a phase-adjusted return amplitude. On the inactive compressions use their distances from the appropriate endpoint directly. Thus

$$
 \tau(\min(A_t,w-A_t))\le N.
$$

Here and below scalar functions of a Hermitian matrix are evaluated in its eigenbasis. For $`0<w\le3\pi/2`$ put $z(w)=w/(1-e^{-iw})$, with $z(0)=-i$. Then $|z(w)|\le4$ and $|z(w)-\pi/2|\le2|w-\pi|$. Indeed $z=w/2-i(w/2)\cot(w/2)$. Below $\pi$ use $\sin(w/2)\ge w/\pi$ and $\cos(w/2)\le(\pi-w)/2$. Above $\pi$ use the chord upper bound for $\tan$ on $[0,\pi/4]$. The residual $y-z(w)(1-e^{-iy})$ vanishes at both endpoints and its derivative has modulus at most five. In particular

```math
 \|A_t-z(w)(I-e^{-iA_t})\|_\tau\le 9N.
```

The relaxed constant nine is used throughout. The identical estimate holds with $A_t$ replaced by $w-A_t$.

## 4. Assemble the comparison

Define $H_0$ by the blocks in [Forecast, section 2](Forecast.md). Check its difference from $H$ in three parts.

1. On the occupied diagonal compare $P A_t P$ to $\pi X/2$. Its columns in $X$ cost at most $9N+4a+2V$. The chord bounds the residual. The compression $P e^{-iA_t}X$ has weighted singular sum at most $a$, because the other output carries the singular values $\sqrt\lambda$. The scalar endpoint error contributes $2V$. By adjunction the row across the cut costs at most the same amount. The inactive square is positive with trace $I_{\rm occ}$.
2. On the empty diagonal use $w-A_t$ and $Y$. The reversed unitary gives the same singular estimate. The cost is at most twice the same bound plus $I_{\rm emp}$.
3. For the off-diagonal from occupied to empty the chord gives $z(w) C$ up to $9N$. Compare to $\pi C/2$ on active inputs at cost $2V$. On inactive inputs $|z(w)-\pi/2|\le 2|w-\pi|$ alone is insufficient for the chosen constant. Instead $z(w)-\pi/2$ has real part at most $\pi/2$ in modulus and imaginary part at most $3\pi/4$ in modulus (use $x\cot x\le1$ for $x\le\pi/2$). Thus its modulus is at most four and the cost is at most $4a$. Include the adjoint block too.

Adding gives $`\|H-H_0\|_\tau\le R`$. Because $H-H_0$ preserves the total labels and $`I_2\otimes\sigma=\Theta\,\mathrm{diag}(r,1)`$ with port notation understood, this implies the ordinary weighted trace-norm estimate used in Forecast. It does not bound the largest eigenvalue error on an arbitrarily rare sector.
