[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Local/Centered.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How a local speed limit selects independent motion

[Forward convention](Speed.md) · [Amplitude and locality test](Range.md) · [Numerical check](../../collection/Inside-Local/charge.py) · [Transcript](../../collection/Inside-Local/charge.txt)

**Question.** The fastest unrestricted repeated pulse selects a joint rotation. Can a physical clock keep using that rule on two distant records?

For a reversible two-record apparatus, choose a cost that samples the pulse just before a clean reading and the pulse just after it. At separation greater than **twice the depth of one pulse**, the sharp optimum selects independent rotations on the prepared sector. Even a circuit that temporarily entangles its background cannot do better. Independence at this distance holds for every later return at the optimum. A different choice of when to charge energy changes what we can prove.

## 1. Which clock is being charged?

Use the two binary laboratories in [Speed](Speed.md), a fixed pure product reference $\Omega$, and a prescribed first block $\mathrm{diag}(1,b,a,ab)$ in order 00, 01, 10, 11, with $`0<a,b<1`$. Put $\alpha=\arccos a$, $\beta=\arccos b$. An actual pulse path $U(t)$ consists of $n$ layers of disjoint neighbouring gate paths, $U(0)=I$, $U(\tau)=W$. The starting and ending Hamiltonian need not coincide. The same path repeats. Only the completed pulse must leave the reference fixed.

Take $P$ to be the projection onto the four clean inputs. A centered experiment initializes each input $x$ at the **central** time. To realize its incoming half, one can prepare $W^\dagger x$ and run the pulse forward. Count the spread on the two consecutive uses starting on $W^\dagger x$ and $x$, with equal weights on both and all four inputs. In units $\hbar=1$,

```math
\rho(t)=U(t)\frac{W^\dagger P W+P}{8}U(t)^\dagger,\qquad
L=\int_0^\tau\sqrt{\mathrm{tr}(\rho H^2)-\mathrm{tr}(\rho H)^2}\,dt,
\quad i\dot U=HU .
```

This cost concerns the prepared experiment. Producing its initial ensemble from scratch and reading the record may cost more. The reference, the timing, the two directions and the weighting of the ensemble are assumptions. The unrestricted result in [Principle](../Inside-Reuse/Principle.md) applies unchanged to this pair of uses by replacing each base vector by $W^\dagger x$. The first overlaps and the two-time residual norms are unchanged.

**Local optimum.** If $d>2n$, then $L^2\ge(\alpha^2+\beta^2)/2$. With sufficient local auxiliary space the lower bound is attained by simultaneous two-level rotations, one per lab. Every optimizer has full return matrix
$$
F_k=\mathrm{diag}(1,\cos k\beta,\cos k\alpha,\cos k\alpha\cos k\beta)
$$
for every nonnegative integer $k$. The assertion is about the measured preparations. The optimizer is free on other sectors. Positive nonzero spread cap $E$ gives a minimum duration of $L_{\min}/E$ for these controls with no other time constraint.

## 2. The variance identity in both directions

Write $W=S(t)U(t)$, where $S(t)$ is the remaining part of this same pulse. Then
$$
U(t)W^\dagger=S(t)^\dagger .
$$
The order is essential. This identity does not generally hold for $W^\dagger U(t)$. The two paths, ignoring orientation in time, are therefore partial progress from clean inputs along either the forward circuit or its inverse. Both circuits have depth $n$ and both fix $\Omega$ at completion. Reading the incoming path in reverse order changes the Hamiltonian sign and leaves its variance unchanged.

In either orientation, inside layer $\ell$, the two evolved input flips lie within radii $\ell$ of their starting sites. Count entire gates of the current layer when forming each support. Let $R_{ij}$ be the instantaneous pure-state variance of the sum of the active gate generators for the input $ij$. Conjugate these generators back through the evolved input flips and evaluate in the evolving reference. Their sum has the form $A_i+B_j+C$ where $A_i,B_j$ are confined to the two complete cones at that layer and $C$ is independent of both choices. The disjoint gate condition makes the partition possible. Pushing $A_i,B_j$ forward through the rest of the circuit puts them inside disjoint radius-$`n`$ regions since the unfinished current gates are already included. The ending reference is product, so their covariance is zero. All other terms of the variance depend on at most one choice. Hence
$$
R_{00}+R_{11}=R_{10}+R_{01}.
$$
This proves the identity for both centered uses. It requires no product state at the intermediate time. The [implementation check](../../collection/Inside-Local/charge.txt) includes entangled intermediate references.

## 3. From the identity to rigidity

For use $u=-1,0$ write $R_{x,u},\mu_{x,u}$ for the variance and mean in the actual forward traversal. Write $\bar\mu=\mathrm{tr}(\rho H)$. Averaging the identity over inputs and dropping only the nonnegative contributions of the means in rows 00 and 11 gives

```math
\mathrm{Var}_{\rho}H\ge\frac18
\sum_{x\in\{10,01\}}\sum_{u=-1,0}
[R_{x,u}+(R_{x,u}+(\mu_{x,u}-\bar\mu)^2)] .
```

The first term is squared projective speed. The second is squared vector speed after removing the common mean-energy phase. For the two rows the integrated projective speeds of each use are at least $\alpha,\beta$ respectively. Apply the [two-vector angle bound](../Inside-Reuse/Principle.md) to the common-phase paths starting on $W^\dagger x$ and $x$. In detail, put $`\gamma=\int_0^\tau \bar\mu\,dt`$, $c=\cos\gamma$, $V=e^{i\gamma}W$, and $a_x=a$ or $b$. Put $z=W^\dagger x$. Use the columns $z,Vz=e^{i\gamma}x$. The constant phase on the second column leaves its speed unchanged. Rotate these columns into their normalized sum and difference with weights $1\pm ca_x$. This preserves the weighted sum of their squared speeds. Their endpoint real overlaps are $`ca_x\pm (r'_x)^2/[4(1\pm ca_x)]`$, where $`r'_x=\|(V+V^\dagger-2ca_x)x\|`$. The residual is unchanged on $W^\dagger x$ because $V$ commutes with $W$. The squared angle $\phi(q)=\arccos^2 q$ has $\phi''\ge2/3$ and $\phi'\le-2$. Strong convexity and the integral triangle inequality therefore give

```math
L^2\ge\frac14\sum_{x\in\{10,01\}}
\left[\phi(a_x)+\phi(ca_x)+\frac{(r'_x)^4}{48}\right].
```

Both $a_x$ are positive. The bound implies the stated minimum. Equality forces $c=1$ and both single-input residuals to vanish. Thus each isolated excitation stays in the span of its clean state and its backward image. On the product of these spans $W$ acts independently by the argument below. This finishes the selection proof without requiring a joint return law.

### How much an approximate optimum can hide

Let $\epsilon=L^2-(\alpha^2+\beta^2)/2$. The same estimates as [Speed, section 4](Speed.md) give

```math
r_x=\|(W+W^\dagger-2a_x)x\|
\le(192\epsilon)^{1/4}+4\sqrt{\epsilon/(a+b)}=:\eta .
```

For $\theta=\arccos a_x$, let $U_j=\sin((j+1)\theta)/\sin\theta$ with $U_{-1}=0$. Use a **backward** local basis and its unit vectors
$$
g_k(x)=U_k x-U_{k-1}W^\dagger x,\qquad
Wg_k-g_{k+1}=U_k(W+W^\dagger-2a_x)x .
$$
Unit norm follows from the first overlap. At the clean projection these vectors give $\cos(k\theta)x$. For the reference use $g_k(\Omega)=\Omega$.

The local basis vectors are confined to their radius-$`n`$ regions. Their **one-step images** are confined there too because $W W^\dagger x=x$. On every product of two such spans $W$ maps to the product of the separate images. For a backward factor use a backward-conjugated local preparation. For a clean factor use the original local preparation. Conjugating both by $W$ sends them respectively to the original and the forward-conjugated operators. The supports before and after are disjoint, so the two product descriptions are valid by linearity. This argument does not require disjoint $2n$ balls.

Telescoping now gives an error bound on each input tuple, and hence

```math
\frac{\|F_k-\mathrm{diag}(1,\cos k\beta,\cos k\alpha,\cos k\alpha\cos k\beta)\|_F}{2}
\le \min\{2,k(k+1)\eta\}.
```

Indeed $|U_j|\le j+1$ and at most two factors contribute to the one-step error. At equality the error is zero for every $k$. The sharper leakage method for a fixed empirical input is in [Precision](Precision.md).

## 4. The unresolved interval

For the original forward convention the two start states are $x,Wx$. The second path is generally longer in causal reach. At $d=5,n=2$ a [two-layer construction](../../collection/Inside-Local/charge.py) gives a nonzero first-layer defect $R_{00}+R_{11}-R_{10}-R_{01}=0.017898843$ on the second forward use at the 3∶4 setting. The first layer rotates endpoint pairs and phases simultaneous occupancy of the middle two sites. The next layer swaps each inner output one step toward the centre. The measured first block remains the same. During the next pulse the middle phase can see both departures. The centered variance identity survives.

This breaks that proof of the forward minimum in the interval $`2n<d<4n`$. It does not exhibit a cheaper optimum. For $d\ge4n$ the [forward binary theorem](Speed.md) applies. Smaller output regions can improve this threshold. Its final test gives a circuit with a defect of the opposite sign, even after counting mean deviations. For the centered convention the result above reaches the exact separation at which the [two-return distance obstruction](../../collection/Inside-Local/FiniteRange.lean#L63) applies. Neither convention establishes that nature optimizes this resource.
