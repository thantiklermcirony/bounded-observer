[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Local/Precision.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What survives an imperfect reading?

[Exact theorem](Range.md) · [Computed examples](../../collection/Inside-Local/leak.txt) · [Transfer simulation](../../collection/Inside-Local/leak.py) · [Speed bounds](Centered.md)

An arbitrarily small error in a return equality can conceal a nearly perfect channel. The useful experimental prediction has to include how long the observer is willing to wait.

## 1. A certificate for a finite horizon

Keep the fixed product reference, two local preparations and two-sided propagation radius $n$ from [the exact test](Range.md). For a unit input $x$ prepared alone, let $D_j$ be the determinant of the Gram matrix of its first $j$ successive states starting at time zero. Set $D_0=1$. For a trial order $r$ with $D_r>0$ define

$$
e_r=\frac{\sqrt{D_{r+1}D_{r-1}}}{D_r},\qquad
\theta_r=\arcsin e_r .
$$

All entries are differences of times in the return readings. The determinant formula is an identity for exact data. For estimated data a small $D_r$ can make the ratio unstable. A numerical factorization with propagated uncertainty is preferable to comparing a raw determinant with zero.

Here is the meaning of the ratio. Put $p=\lfloor r/2\rfloor$ and let $E$ be the span of $W^j x$ for $`-p\le j<r-p`$. Let $P_E$ be orthogonal projection onto $E$. Then $e_r$ is exactly the largest one-pulse amplitude escaping this span,

```math
e_r=\|(I-P_E) W|_E\|_{\rm op}.
```

Indeed the first $r-1$ generators stay in $E$ after applying $W$. Orthogonalizing the last against them gives a residual of norm $\sqrt{D_r/D_{r-1}}$ by the Gram volume formula. The length escaping after applying $W$ to that residual equals $\sqrt{D_{r+1}/D_r}$, since all subtracted terms stay inside. Dividing gives the formula. Shifting the whole window by $p$ does not change any of these inner products.

Take the unitary polar factor $V_E$ of $`P_E W|_E`$, with a unitary extension between null spaces if necessary. Its real overlap with $W$ on any unit vector in $E$ is at least $\sqrt{1-e_r^2}$ by the smallest singular value. Thus a unitary reference evolution confined to $E$ approximates one step within angle $\theta_r$. Distance here means the real spherical angle between unit vectors, which bounds the projective angle.

### Two inputs

Take trial orders $r,s$ for Alice and Bob, with half-widths $u=\lceil r/2\rceil$, $v=\lceil s/2\rceil$. Use the sufficient condition $d>n(u+v)$. This can be one layer of radius $n$ more conservative than the exact bound. Under it, both centered spaces and their one-step images fit in disjoint regions. Every vector in each centered space is a linear combination of the corresponding local operators applied to the reference. The conjugated operators after one step also fit in the stated regions. Therefore $W$ on a product of these two spaces produces the product of its separate outputs, with the blank background elsewhere.

Use the product of the two polar evolutions on those spaces. To control its real overlap, note that each single overlap $\langle V_E u,Wu\rangle$ is real nonnegative by construction. Therefore the joint angular error per step is bounded by
$$
\theta_{AB}=\arccos(\cos\theta_r\cos\theta_s).
$$
Iterate by the angle triangle inequality and unitarity. Compare Bob's meter to the paired reference evolution and separately to his isolated reference. The reference predictions agree exactly on his side. For a yes/no effect the difference in probabilities between two pure states is at most the sine of their projective angle, as follows by diagonalizing the difference of their two rank-one projectors. Consequently at tick $k$,

```math
|p_{XY}(k)-p_Y(k)|\le
\min\{1,\ \sin(\min(\pi/2,k\theta_{AB}))+\sin(\min(\pi/2,k\theta_s))\}.
```

For an **empty receiver** $Y=I$ take its exact stationary space with zero leakage. In fact only $d>n\lfloor r/2\rfloor$ is needed. The ideal $V_E^k x$ stays inside that smaller ball at every tick, so its reduced state at Bob is the blank. The comparison with $W^kx$ uses the isolated angular bound and requires no product of two moving spaces. For a click impossible on the reference the probability is at most $\sin^2(\min(\pi/2,k\theta_r))$, by resolving the vector parallel and perpendicular to the reference prediction.

### Keeping the exact distance threshold with two imperfect preparations

We can also work at the [rounded distance threshold](Range.md) itself. Suppose both trial Gram matrices are positive definite, both preparations can be implemented by local unitaries on the product blank, and
$$
d>n\lfloor(r+s)/2\rfloor.
$$
Choose the order of the two parties, temporarily named $A,B$, so that their trial orders $i,j$ obey $\lceil i/2\rceil+\lfloor j/2\rfloor=\lfloor(r+s)/2\rfloor$. Keep $s$ for the actual receiver's order. Write $G_i$ for the leading $i$ by $i$ Gram matrix of $A$ and put

```math
h_m=2\sin(\theta_m/2),\qquad
C_A=\begin{cases}1&i\text{ odd},\\
\sqrt{i/\lambda_{\min}(G_i)}&i\text{ even}.
\end{cases}
```

The $h$ values are indexed by the corresponding preparation, even if the orders coincide. Then the difference of the two actual receiver probabilities is bounded by

```math
\boxed{|p_{XY}(k)-p_Y(k)|\le\min\{1,k(h_i+C_A h_j+h_s)\}.}
```

This comparison loses accuracy when an even-order basis is poorly conditioned. Use the smaller bound whenever both methods apply.

To see why, let $u,v$ be arbitrary unit vectors in the two centered spaces. Write $u=A\Omega$ and $v=B\Omega$ using operators on their respective floor-radius balls. Choose $A$ so that $\alpha(A)=WAW^\dagger$ has radius at most $n\lceil i/2\rceil$ and norm at most $C_A$. For odd $i$ any unitary preparing $u$ on its ball works, since increasing that radius by $n$ is allowed. For even $i$ use the linear combination of the $i$ conjugated preparations in the centered window. Each summand before weighting is unitary and has the required support after conjugation. The coefficient vector $c$ satisfies $c^\dagger G_i c=1$, hence $`\|c\|_1\le\sqrt{i/\lambda_{\min}(G_i)}`$.

Choose a unitary $B'$ on the second floor-radius ball taking $\Omega$ to $V_Fv$, where $F$ is the second centered space. Such a unitary exists because the reference is product. The norm of the error in replacing
$$
WAB\Omega=\alpha(A)Wv
\quad\text{by}\quad
\alpha(A)B'\Omega=B'Wu
$$
is at most $C_A h_j$. Here the displayed commutation uses precisely the chosen orientation. Replacing $Wu$ by $V_Eu$ costs at most $h_i$. The result is the product of the two ideal evolutions. Unitarity of $W$ and induction give a total vector error at most $k(h_i+C_A h_j)$ on the joint input. The receiver alone costs at most $kh_s$. The two ideal predictions coincide at the receiver. A difference in probabilities is bounded by the vector distance for unit pure states. This proves the claim, including the case of an even and an odd order where the two outward supports may overlap.

In particular, if the isolated leakage estimates vanish, the comparison excludes a message for all time at the same distance as the exact theorem. With nonzero leakage it gives an exclusion time for any specified contrast. This extension is a written proof under the product and preparation assumptions above.

A [six-qubit calculation](../../collection/Inside-Local/leak.py) uses $d=5$, $n=2$, $r=2$ and $s=3$. Here the rounded limit is four links and the sum of both outward radii is six. The calculation compares the full joint state with the product of polar evolutions and checks the receiver's reduced states over 32 ticks for 12 devices. All 384 checks pass. For 190 of them the probability bound is strictly below one. At a small mixing angle of $0.03$ radians, $C_A$ exceeds 66, illustrating how nearly parallel columns can weaken a certificate. See [results](../../collection/Inside-Local/leak.txt).

## 2. The two-reading case without a determinant

For normalized $x$, $g_1=a$ real, $|a|<1$, let $g_2=\langle x,W^2x\rangle$. On the space spanned by $W^\dagger x,x$,
$$
e_2^2=1-\frac{|g_2-a^2|^2}{(1-a^2)^2}
\le \frac{2(\Re g_2-2a^2+1)}{1-a^2}.
$$

The inequality drops a nonnegative squared term. It only needs a signed second reading. For a real first amplitude bounded by $|a|\le A<1$ and an upper bound $g$ on the nonnegative second excess, use $e_2\le\min(1,\sqrt{2g/(1-A^2)})$. This gives a conservative exclusion time for a target click probability $p$ at an initially empty receiver. A threshold crossing requires $k\arcsin(e_2)\ge\arcsin\sqrt p$ using the certified upper bound on leakage. For example at $a=0.09569504$ and excess at most $10^{-6}$, a 50% click requires at least 553 pulses. This example takes the first amplitude as exact. For calibration intervals, maximize excess and $|a|$ over the allowed region.

## 3. Why waiting can defeat every nonzero tolerance

Fix an integer distance $d>4$ and $`0<a<1`$. Use sites $0,\ldots,d$ with a vacuum and two excitation colours per site. A local gate on a bond exchanges either colour between its sites, acts as identity on vacuum, and may be extended by identity on the double-occupation sector. The computational example stays in the one-excitation sector.

On that sector choose hopping strengths
$$
H_{j,j+1}=H_{j+1,j}=\sqrt{(j+1)(d-j)}
$$
and zero otherwise. This is the engineered chain of [Christandl, Datta, Ekert and Landahl](https://arxiv.org/abs/quant-ph/0309131), used here to build a perturbation of a two-return calibration. One proof of perfect transfer under $e^{-i\pi H/2}$ restricts the sum of $d$ independent bit flips to the symmetric subspace. In the basis labelled by Hamming weight its matrix is $H$, and a half-turn flips all bits.

Split bonds into even and odd matchings. With $N$ large put $t=\pi/(2N)$ and
$$
U_N=e^{-it H_{\rm odd}}e^{-it H_{\rm even}},\qquad
W_N=U_N\otimes R_{\alpha_N},\qquad
\cos\alpha_N=\frac a{\cos(t\sqrt d)}.
$$

$R$ rotates the two colours identically at every site. This one-site operation can be included in the first matching, using one-site gates on any unmatched vertices. The pulse has two local layers. At fixed $N$ this same pulse repeats without reset. Different $N$ in the table specify **different devices**.

Start with one excitation of the first colour at site zero. A first return has amplitude exactly $a$. Writing $c=\cos(t\sqrt d)$, the second is
$$
g_2=\left[c^2-(1-c^2)\cos(t\sqrt{2(d-1)})\right]\cos(2\alpha_N).
$$
This follows by listing the paths that stay put or go to the first neighbour and return. In particular $g_2-(2a^2-1)=2(1-a^2)d t^2+O(t^4)$. The second reading approaches the saturated value quadratically. Yet $U_N^N$ tends to $e^{-i\pi H/2}$ because the local product differs from the exact small step by $O(t^2)$ in operator norm and the telescoping sum costs $N$ such terms. Measuring **either colour** at the last site thus succeeds with probability tending to one. The no-input control stays empty.

| Links | Repetitions | Second excess | First tick reaching 50% | Arrival at final tick |
|---:|---:|---:|---:|---:|
| 11 | 32 | 0.0514311 | 28 | 99.9119% |
| 11 | 512 | 0.000205159 | 431 | 99.9999987% |
| 11 | 8,192 | 0.000000801470 | 6,890 | >99.999999% |

The [simulation](../../collection/Inside-Local/leak.txt) includes additional sizes, verifies the leakage ratio directly from singular values and tests the two empty-receiver estimates at every step. The final column is one scheduled measurement on fresh runs, with no intermediate monitoring. The asymptotic scale of the waiting time, proportional to inverse square root of the second excess at fixed distance, agrees with the lower bound up to constants. The example establishes the need for a time horizon. It supplies no preferred interaction strength of nature.
