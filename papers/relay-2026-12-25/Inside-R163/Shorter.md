# Five preset holds, or four with one adjustable label

**R163 · Shorter common preparations for the ideal test in R162**

[Exact arithmetic](shorter.py) · [Replay](shorter.txt) · [How equal-time comparisons give the derivative data](https://github.com/thantiklermcirony/bounded-observer/blob/ff7018d121202764518d18384da49d7593ac1f62/papers/relay-2026-12-25/Inside-R161/Frame.md)

Imagine two copies of a system. Each starts in the same state and runs the same preparation. Then the copies take different paths for equal amounts of time. Comparing the resulting states cancels any motion common to every path that commutes with the controlled dynamics. How many holds must the preparation spend to cover the part of the system that can be reached?

The answer for the **span of preparations** has a sharp worst-case bound. With three spatial labels the order can be fixed in advance as rest, first axis, rest, second axis, third axis. If one axis setting can be continuously adjusted, drop the second rest and choose a generic strength for the first axis. The two shorter orders give the same ideal characterization as R162.

| Settings in the common preparation, in time order | Hold count in dimension $d$ | For $d=3$ |
|---|---:|---:|
| $0,e_1,0,e_2,\ldots,e_d$ | $d+2$ | 5 |
| $0,u e_1,e_2,\ldots,e_d$ with variable $u$ | $d+1$ | 4 |

Choose the durations and, in the second row, $u$ jointly with a density on an open box, once for a fixed device. Repeat the resulting preparation on every trial. Its **span** means the linear span obtained by allowing these parameters to vary in the proof. Any individual preparation is just one vector.

The bounds are sharp for guaranteeing that this span equals the reachable space in every model satisfying the law. A shorter experiment might diagnose the law without covering the space. The lower bounds below do not exclude that possibility. All derivatives used here are exact. The count omits the subsequent comparison pulses and does not bound the number of repetitions or the required precision.

## 1. Target and observations

Assume a finite-dimensional Hermitian pencil $H(p)=B+\sum_i p_i A_i$ in real labels of dimension $d\ge2$. Start from a repeatable pure unit vector $\psi$. Assume a common time scale, instantaneous switches in one shared frame, independent copies and access to squared overlaps. For the fixed order the reference generators alone define this mathematical pencil by $B=H(0)$ and $A_i=H(e_i)-B$. An actual untested setting need not interpolate these references. The variable order assumes the stated affine dependence on its adjustable line, with arbitrary scalar phases allowed.

On the smallest joint invariant space $\mathcal U$ containing $\psi$, the target is

$$
H(p)=\ell(p)I+C(p)+C(z)+M+N,\qquad
C(p)^2=G(p,p)I,\qquad G>0 ,
$$

$$
M C(p)+C(p)M=0,\qquad [N,C(p)]=[N,M]=0.
$$

Here $\ell,C$ are real linear, all generators are Hermitian and $z$ is a shift. Test for a common $G$ across systems when required. The shared independent motion $N$ is invisible in the comparisons.

For clarity we recall the exact readout. Put $\rho=|\phi\rangle\langle\phi|$ for the prepared state. Write $L_X V=-i[X,V]$ and $X\star Y=-i[X,Y]$. Measure the real Hilbert-Schmidt Gram table of words of length through four applied to $\rho$, with letters

$$
L_{A_i},\qquad L_{i[B,A_i]},\qquad L_{i[B,i[B,A_i]]}.
$$

Replacing short pieces of rest with reference pulses on both paths and differentiating their lengths and start times gives these entries by the linked argument. The bracket is represented by the commutator of the $L$ operators. Linear combinations, products and norms below use these words. No absolute phase is read.

Let $S$ denote the span of the scheduled preparations and $T=S+\sum_i A_i S$. Differentiation of a single hold gives every nonnegative power of its generator in the span. Conversely the exponential belongs to the span of powers by finite dimensionality. The same holds after adding a scalar to that generator. Analytic continuation allows zero durations and unrestricted real parameter values in span arguments. A fixed analytic zero condition holding at the draw transfers almost surely to every parameter value, since any nonidentically zero real analytic function vanishes on a set of measure zero. We use only finitely many candidate conditions for each fixed device.

Both schedules contain $\psi,B\psi,A_i\psi$ in $S$. Both end on a fixed reference axis, so $H(e_d)S\subseteq S$ and **$BS\subseteq T$**. This last inclusion is enough to avoid a long sequence of reserve holds.

### The slope test

For each original axis and both pair sums and differences $n$, set $L=L_{A(n)}$ with $A(n)=\sum_i n_i A_i$. Take $a,b,c$ to be the squared norms of $L\rho,L^2\rho,L^3\rho$. Require $a,b>0$, $ac=b^2$, and that $g_n=b/(4a)$ fit a positive definite quadratic table $G$. Require also

$$
(L^3+4g_n L)L_{A_j}\rho=0
$$

for each original axis $j$. These moments are the second, fourth and sixth moments of the difference between independent draws from the spectral weights of $A(n)$ in $\phi$. Equality forces just one nonzero gap magnitude, hence exactly two visible eigenvalues. Almost surely the preparation sees every spectral projection nonzero on $S$. If $x$ is any outside eigenvalue, its distances to the visible pair cannot both equal their gap. In the block between $x$ and the visible eigenvalue with the wrong distance, the extra test forces $P_x A_j\phi=0$, where $P_x$ projects onto $x$. Thus the same two eigenvalues suffice on $T$ in the sense of spectral support.

Center the original axes at their visible midpoints. Write $E_i=A_i-\ell_i I$. Then $E_i^2=G_{ii}I$ on $T$. The expectation of $E_i$ varies on the unit vectors of $T$. Otherwise $\psi$ would be an eigenvector since $E_i\psi\in T$, and that extreme expectation would force a single sign. If $E_j=v E_i+wI$ there, both signs force $v\ne0$. Comparing squared norms forces $w=0$. Neither $1+v$ nor $1-v$ can vanish. The same comparison for the two pair directions then yields $g_\pm=(1\pm v)^2G_{ii}$, contradicting positive definiteness. Thus $I,E_i,E_j$ are independent on $T$ over the reals. Adding the centered square identities of $E_i\pm E_j$ forces the two midpoint offsets to vanish by this independence. Subtraction gives $E_i E_j+E_j E_i=2G_{ij}I$ there.

Use Gram-Schmidt in the original axis order with positive diagonal. In the resulting orthonormal frame write $C_i$ for the centered operators. Thus $C_i^2=I$ on $T$, distinct $C_i$ anticommute there and $E_i$ is a combination of $C_1,\ldots,C_i$ with positive coefficient at $C_i$. In particular $E_1=\alpha X$ with $X=C_1$ and $\alpha>0$.

### The fitted shift

Write $C(z)=\sum_i z_i C_i$ in this frame. Put

$$
D=B-C(z),\qquad J_i=C_i D C_i,\qquad
M_i(z)=-\tfrac14(D\star C_i)\star C_i .
$$

For each $`i<j`$ define $Q=Q_0+z_i C_i-z_j C_j$ with $Q_0=M_i(0)-M_j(0)$. Require a single $z$ satisfying

$$
L_Q\rho=L_Q L_{C_i}\rho=L_Q L_{C_j}\rho=0
\quad\text{for each pair},\qquad L_{D\star M_1(z)}\rho=0 .
$$

Bracketing with $B$ is a derivation. Its first two actions on the slopes are supplied by the measured letters up to sign. Expanding therefore requires at most four letters per arm.

To justify fitting to the same draw, $Q\phi=q\phi$ and the next two conditions give $[Q,C_i]\phi=[Q,C_j]\phi=0$. Indeed $(Q-qI)C_i\phi$ is orthogonal to $\phi$ and the zero condition forces its off-diagonal block to vanish. Consequently

$$
[Q_0,C_i]\phi=2z_j C_j C_i\phi,\qquad
\tfrac12 C_i C_j[Q_0,C_i]\phi=z_j\phi.
$$

The second step uses $C_i\phi\in T$. Interchange indices with the opposite sign for $z_i$. For a fixed device there are finitely many visible slope pairs, tables and associated frames. Each shift coordinate lies in the finite spectrum of a fixed matrix for that choice. This removes any uncountable selection issue. Almost surely the vanishing conditions thus hold on all scheduled preparations for the successful candidate. For a Hermitian matrix with every preparation an eigenvector the eigenvalue is constant by continuity, connectedness of the unrestricted parameter family and finiteness of the spectrum. In particular both $Q$ and $D\star M_1(z)$ are scalar on $S$.

## 2. Local identities without extra holds

Since $DS\subseteq T$, the formula $M_i(z)=(D-J_i)/2$ holds on $S$. Expanding the double bracket in $C(z)$ also gives $Q=(J_j-J_i)/2$ there. Both scalar conclusions can now be strengthened to zero using only first images of the seed.

* Evaluate $Q$ on $C_i\psi$ and $C_j\psi$ and add the expectations. The two terms involving $D$ on $\psi$ cancel. The remaining terms cancel since $C_i C_j\psi=-C_j C_i\psi$. Both vectors have norm one, so the scalar is zero.
* Write $J=J_1$. For $v=\psi,X\psi$, the expectation of $D\star M_1(z)$ is $i/2$ times the difference $\langle Dv,Jv\rangle-\langle Jv,Dv\rangle$. At $v=X\psi$, the first inner product is $\langle DX\psi,XD\psi\rangle=\langle J\psi,D\psi\rangle$. The two expectations again cancel. This uses the formula for $M_1(z)$ only on the two vectors themselves.

Thus $J_i=J$ on $S$. For $v,C_i v\in S$,

$$
D C_i v=C_i Jv,\qquad J C_i v=C_i Dv .
$$

For the first equality cancel $C_i^2$ on $D C_i v\in T$. For the second use $J_i=J$ on $C_i v$. Put $K=J-C(z)$ and $r_i=2z_i$. The corresponding equations are

$$
B C_i v=C_i K v+r_i v,\qquad K C_i v=C_i Bv-r_i v . \tag{1}
$$

If $v,Bv$ and every $C_i v$ are in $S$, then $Dv\in S$ as well, so $D\star M_1(z)=0$ on $v$ implies $[D,J]v=0$. The two exchange identities give $[C(z),D+J]v=0$. Hence

$$
[B,K]v=0 . \tag{2}
$$

These conditions on the input vector matter. At this stage neither equation has been established on the full reachable space.

## 3. Two families of words carry the long histories

Let $P$ be the span after the first three holds of the fixed order or the first two of the variable order. The remaining holds in both cases are $e_2,\ldots,e_d$. Define

$$
U_{a,b}=B^a X B^b\psi,\qquad R_{a,b}=X U_{a,b},\qquad a,b\ge0 .
$$

All $B^b\psi$ belong to $P$. For fixed settings write $F=H(e_1)-\ell_1 I=B+\alpha X$. The difference $B^a(F-B)B^b\psi$ shows that $U_{a,b}\in P$.

For variable settings use $F_t=B+tX$, where $t=\alpha u$ and scalar shifts are dropped only inside the span argument. Then

$$
f_a(t)=F_t^a X B^b\psi
=\frac{F_t^{a+1}B^b\psi-F_t^a B^{b+1}\psi}{t}
$$

belongs to $P$ for nonzero $t$. This is a polynomial, so its value at zero, $U_{a,b}$, and all its coefficients belong to $P$. No knowledge of $\alpha$ or of the scalar phase by the experimenter is needed. All these combinations serve the span proof. The physical controls implement only ordinary forward holds.

### A recurrence valid as soon as the lower rows are present

Suppose $R_{j,b}\in P$ for all $`j<a`$ and all $b$. For each such $U_{j,b}$ its $B$ image belongs to $P$ and its $X$ image is the known $R_{j,b}$. Its other axis images lie in $S$ by the remaining reference holds, subtracting the rest and earlier axes in triangular order. Thus (2) holds on each of these $U_{j,b}$. The same argument supplies (1) for $X$ on each $B^b\psi$, since $XB^b\psi=U_{0,b}$.

With $r=r_1$, move $K$ through $B^j$ using (2) on $U_{k,b}$ for $`k<j`$, then use (1) at $B^b\psi$. This gives

$$
K U_{j,b}=U_{j,b+1}-r B^{j+b}\psi,\qquad
B R_{j,b}=R_{j,b+1}+r(U_{j,b}-U_{0,j+b}). \tag{3}
$$

The second formula applies (1) at $U_{j,b}$. Also $BU_{j,b}=U_{j+1,b}$, $XU_{j,b}=R_{j,b}$ and $XR_{j,b}=U_{j,b}$. The two correction terms in (3) allow the first supplied axis to have any orientation relative to the fitted shift.

### Fixed order

The first three holds supply $B^i F^k B^b\psi$ for all nonnegative powers. In particular $X F^a X B^b\psi$ belongs to $P$ by expanding $(F-B)F^a(F-B)B^b\psi/\alpha^2$. Telescoping the difference of $F^a$ and $B^a$ gives

$$
X F^a X B^b\psi
=R_{a,b}+\alpha\sum_{j=0}^{a-1} X F^{a-1-j}R_{j,b}.
$$

Every summand on the right belongs to $P$ under the lower-row hypothesis. Expand $F=B+\alpha X$. On the known rows, $X$ exchanges the two families, and $B$ increases the first index by at most one by (3). Starting at $j$, only $a-1-j$ factors occur before the last $X$. No unknown row is used. Thus $R_{a,b}\in P$.

### Variable order

The coefficient of degree one in $f_{a+1}(t)$ is

$$
f_{a+1}'(0)=R_{a,b}+\sum_{j=0}^{a-1} B^{a-j} R_{j,b}.
$$

The span of all $U$ and the known $R$ rows is $B$-invariant by (3). Therefore every term in the sum belongs to $P$, so $R_{a,b}\in P$. This does not assume that the whole two-hold span is $B$-invariant.

In both arguments the sum is empty for $a=0$. Induction on $a$, simultaneously over every $b$, proves the result. Equation (3) now applies to all rows.

## 4. Finish the proof

Let $V_1$ be the span of all the $B^b\psi,U_{a,b},R_{a,b}$. It lies in $P$ and is invariant under $B$ and $X$. Since $X^2=I$ there, the second equation of (1) gives $K$-invariance as well.

In order, adjoin $V_i=V_{i-1}+C_i V_{i-1}$ for $i=2,\ldots,d$. Suppose the old space is accessible in the scheduled prefix and invariant under $B,K$ and the previous spatial letters. Then the next hold supplies $H(e_i)V_{i-1}$. Subtraction of the rest, scalar and earlier letters shows that $V_i$ lies in the new prefix span. The Clifford relations give invariance under the new and previous letters. Equation (1) gives invariance under $B,K$. It applies because both the old vector and its new spatial image now belong to $S$.

Consequently $V_d$ is invariant under every reference, contains the seed and is contained in $S\subseteq\mathcal U$. Minimality yields $S=\mathcal U$. On this space $J_i=J$ and $[D,J]=0$, and the required decomposition follows with

$$
M=(D-J)/2,\qquad N=(D+J)/2 .
$$

Conversely, under the target law both signs of each nonzero tested direction occur in the spectral support of $S$. If the seed has only one sign, a perpendicular invertible Clifford generator puts a vector of the other sign in $S$. A generic scheduled preparation thus sees both. The spatial tests hold and at the true shift $D=M+N$, $J_i=N-M$, giving all the zero conditions.

For any further fixed physical setting, testing that its discrepancy from the pencil commutes with $\rho$ also transfers almost surely to the scheduled family. By connectedness and the span result the discrepancy acts as a scalar on $\mathcal U$, including absence of leakage out of it. This holds simultaneously for a prespecified countable list. Extension beyond it requires additional structure such as continuity on its closure.

## 5. Why these span bounds cannot be reduced in general

Use basis vectors indexed by subsets of $`\{0,\ldots,d\}`$. Let $\Gamma_i$ toggle membership of $i$ with a sign of minus one if the number of lower indices present is odd, and plus one otherwise. These are symmetric involutions. Toggling the lower of two distinct indices reverses exactly one sign in the two possible orders, so the generators anticommute. Start with the empty subset.

**Even variable labels need at least $d+1$ holds for full span.** With $H(p)=\Gamma_0+\sum p_i\Gamma_i$ the entire space is reachable by products of the toggles. But $H(p)^2$ is scalar, so its exponential is a linear combination of $I$ and $H(p)$. One hold increases maximum subset size by at most one. After $d$ arbitrary holds every state misses the full subset.

**A single prescribed list of $d+1$ labels can fail.** This holds even if those fixed labels may be chosen anywhere before the device is specified. If they are affinely dependent, the proposed generators in the preceding example span at most $d$ Clifford directions. Products of their exponentials on the seed span at most $2^d$ dimensions by sorting a basis of these generators and reducing squares.

For affinely independent labels $p_0,\ldots,p_d$, choose $z$ so that all $`\|p_j+z\|`$ agree. The differences of the squared-length equations give a nonsingular linear system for $z$. Use a Euclidean table here only to give one permitted example. Put

```math
K(p)=\Gamma_0+\sum_i (p_i+z_i)\Gamma_i,\qquad
s=\sqrt{1+\|p_0+z\|^2},\qquad
H(p)=K(p)\oplus (K(p)+2sI).
```

Start in the equal superposition of the two empty subsets. The reachable dimension is $2\cdot2^{d+1}$. To see this, the common offset operator $N=0\oplus 2sI$ belongs to the generated algebra since $N=(D+C_1 D C_1)/2$. Its two projections separate the copies. The remaining toggles then generate every subset in each copy.

At each prescribed label the first copy has energies $-s,s$ and the second $s,3s$. Expanding the path in the spectral projections gives at most $2^{d+1}$ frequency tuples per copy as functions of the durations. The tuple $(s,\ldots,s)$ is common to both. Its two coefficient vectors multiply the very same function and contribute at most one vector to the span. Hence the scheduled span has dimension at most $2\cdot2^{d+1}-1$, even with unrestricted durations.

The obstruction concerns a **single fixed order** with variable times. It need not survive taking the union of several orders. Nor does it say that a derivative measured after preparation cannot reveal something outside the scheduled span.

## 6. Exact examples

Run **python -B shorter.py** with assertions enabled. The [replay](shorter.txt) uses integer elimination and the preceding two-copy example with spatial slopes $2k_i\Gamma_i$ and centered intercept $\Gamma_0-\sum k_i\Gamma_i$ before adding the second copy's offset. Thus $s^2=1+\sum k_i^2$. The chosen tuples make $s$ integral. The two direct summands here are parts of one internal system. They are distinct from the two experimental arms.

| Spatial scales $k$ | Reachable dimension | Preset schedule, successive span dimensions | First axis at half strength, successive span dimensions |
|---|---:|---|---|
| $(2,2)$ | 16 | 3, 7, 8, 16 | 3, 8, 16 |
| $(1,1,1)$ | 32 | 3, 7, 8, 16, 32 | 3, 8, 16, 32 |
| $(1,1,2,3)$ | 64 | 3, 7, 8, 16, 32, 64 | 3, 8, 16, 32, 64 |

In two and three dimensions the script also checks every order using each original reference once. Each misses exactly one dimension. Half strength works in these examples. The theorem uses a continuously variable strength in the span argument, and gives no guarantee for any universal preset fraction.

The calculation checks (3), the two reconstructions and the lower-index reductions for 25 pairs of exponents in the first example. The new span proof is a written argument. No physical readings, noise bound, or new formal verification of the shortened schedules are claimed.

