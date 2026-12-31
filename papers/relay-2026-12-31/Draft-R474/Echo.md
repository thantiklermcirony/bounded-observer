# How soon can the signal get back?

**R474 · [Main paper](Main.md) · [Direct checks](echo.py) · [Transcript](echo.txt)**

The menu in [R473](../Draft-R473/Local.md) allowed a choice at every step. What happens if we launch at one point, leave the [twenty-component tick](Main.md) alone, and measure only at the launch point? Here there is no writable register. The field is prescribed.

## Statement

Let $T_1,T_2$ be fixed transverse unitaries on every plane, $T_3$ the cyclic forward step in $z$, and $T_4$ multiplication by $e^{i\mu_z}$. Start at $z=0$ with a transverse site $p$. Two profiles first differ at positive distance $a\ge1$, with phases $\phi,\psi$ there. Assume no nearer or equally distant difference on the negative side and no short wrap. For definiteness the ring may have length greater than $2a+2$ and the profiles may agree from $-a$ to $a-1$. Let $K_t$ denote the full return matrix at the point. Define

```math
 B=4I-\mathrm{Re}\,T_1-\mathrm{Re}\,T_2,\qquad
 L=\prod_{j=1}^{a-1}[(B-\cos\mu_j I)/64]^2 .
```

Write $\Delta$ for first profile minus second. The earliest difference and its operator norm are

| Condition | Tick | Norm of $\Delta K_t$ |
|---|---:|---:|
| $\Delta\sin\ne0$ | $4a-1$ | $\lvert\Delta\sin\rvert\langle p,Lp\rangle/(64\sqrt2)$ |
| $\Delta\sin=0,\ \Delta\cos\ne0$ | $4a$ | $\lvert\Delta\cos\rvert\langle p,BLp\rangle/(256\sqrt2)$ |

Both differences have rank two. Since $2I\preceq B\preceq6I$, the indicated coefficients cannot vanish. They also decay at least exponentially with distance, since $`\|L\|\le(7/64)^{2(a-1)}`$. Existence of a first response is a weak performance standard.

## Derivation

Use $C=(I-iR)/2$ acting on the routes, $J=C|3\rangle$, $r=\langle3|$, $A_\pm=-i\chi P_3^\pm$. A signed vertical step has internal coefficient $JA_\pm r$. Without a vertical step the coefficient is $K_j^{(0)}=C(I+iS_{\perp,j})$, where $S_{\perp,j}$ is $S$ with route 3 zeroed at layer $j$. Put
$$
 Z_j=\chi(4I-D_1-D_2-D_{4,j}),\qquad
 M_j=rK_j^{(0)}J=3iI/8-i Z_j/64.
$$
Indeed $C^2=-iR/2$ and the off-diagonal entries of $C$ are $-i v_jv_k$ for the real route amplitudes $v$. The terms of $Z_j$ containing the imaginary link parts commute with $\Gamma_3$, while $\chi$ interchanges its two signs. Therefore
$$
 A_\pm^2=0,\qquad A_\pm M_j A_\pm=-[(B-\cos\mu_j I)/64] A_\pm .
$$

Two consecutive steps in the same vertical direction vanish. At least $2a-1$ ticks are required to reach layer $a$. A dependence on its phase costs a separate tick. The return trip costs at least $2a-1$ more. In either leg a reverse detour would require $a+1$ steps of the desired sign, hence at least $2a+1$ ticks. There is no such contribution through time $4a$. At $4a-1$ the only surviving words alternate vertical and nonvertical steps and spend a single intermediate tick at the turning layer. Their difference at the original point is
$$
 \Delta K_{4a-1}=\frac{\Delta\sin}{64}\langle p,Lp\rangle
             J\Gamma_4\chi P_3^+ r.
$$
Here $A_-\Delta M_a A_+$ retains just the sine part. If the sines agree, every word with only one tick at the turning layer still vanishes in the difference. At $4a$ the extra tick must be spent there. Expanding $C(I+iS_\perp)C(I+iS_\perp)C$ between $r,r^\dagger$ gives
$$
 \Delta(r(K_a^{(0)})^2J)=2\Delta M_a-i\Delta(Z_a^2)/512 .
$$
For the quadratic term use $C=(1+i)I/2-i vv^\dagger$ and $S_\perp^2$ independent of the phase. When the sines agree, $\Delta Z_a=-\chi\Delta\cos$ and $\Delta(Z_a^2)=-2B\Delta\cos$ by anticommutation and equality of the squared cosines. Thus
$$
 \Delta K_{4a}=-\frac{i\Delta\cos}{256}\langle p,BLp\rangle J P_3^+ r .
$$
In each case $J^\dagger J=1/2$ and the spin part is isometric on the positive two-dimensional subspace. This gives the norms in the table.

## Is the phase observable at one point?

Return amplitudes alone are not probabilities. Here is one local way to compare them. Assume the transverse links shift to distinct nearest neighbours, with phases permitted and no one- or two-site transverse periods. Assume the common launch layer phase is known. At the first differing tick choose a unit maximizing input $x$ on route 3 and let $\Delta K x=d y$ with $d>0$ and $y$ unit.

There is a unit point vector $u$ orthogonal to both $x,y$ with $\Delta K u=0$ and $|\langle u,K_t u\rangle|\ge1/5$ at every tick under either profile. To construct it, choose a sign $\sigma=\pm1$. Let $A,D$ be the spin eigenspaces of $\chi$ and $-\chi D_{4,0}$ at sign $\sigma$. Unless the initial phase is $\pi$ modulo $2\pi$, these spaces are complementary. A common vector would require $D_{4,0}$ to have eigenvalue $-1$. The map $F:(a,d)\mapsto2a+d$ from $A\oplus D$ is then invertible. Pick unit $w$ maximizing $`b=\|F^{-1}w\|^2\ge1`$, using any unit vector in $D$ for the lower bound. At the point put $F^{-1}w$ on routes 0 and 4, $-w/2$ on both transverse routes, and zero on route 3. Normalize this point part to get $u$. It obeys $V^\dagger u=0$, hence $u^\dagger J=0$.

For the proof only, complete the unnormalized vector by adding the $\sigma S$ images of its two transverse components on their four neighbours. Their total squared norm is $1/2$. At each neighbour cancel its route sum by adding the corresponding negative inverse under $F$ on 0 and 4. The additional squared norm is at most $b/2$. This gives a common $S$ eigenstate annihilated by $V^\dagger$. It is an eigenstate of $W$ with eigenvalue $i$ or $1$. The normalized point input has squared overlap at least
$$
 (b+1/2)/(b+1/2+(1+b)/2)=(2b+1)/(3b+2)\ge3/5.
$$
The other spectral components can cancel at most the remaining $2/5$, giving the lower bound. At phase $\pi$ use the point state proportional to $(|0\rangle-2|4\rangle)$ tensored with any $\sigma$ eigenvector of $\chi$.

Launch $(x+u)/\sqrt2$ and $(x-u)/\sqrt2$ on separate trials. Read the two Hermitian quadratures of $2|u\rangle\langle y|$ in separate settings, assigning zero on absence. Subtract the two launch means. The resulting complex contrast differs between profiles by $2d$ times the conjugate of the common $\langle u,K_tu\rangle$, with the choice of quadrature convention in [the replay](echo.py). Its magnitude is at least $2d/5$. This is a local test with no external phase standard in flight. The sampling tick and orientations are still chosen. The common eigenmode supplies interference. It cannot absorb a new record from its orthogonal complement, which is invariant under the unitary.

[Fourteen direct tests](echo.txt) include transverse phase loops, both sine and cosine cases, the two reference signs and the full return matrices. The smallest computed leading norm is about $7.4\times10^{-23}$. The program propagates the difference by a separate forced recursion to avoid subtracting two order-one amplitudes.
