# How much of a chain can one end see?

**Daniel John Murray · Bounded Observer R401 · 30 December 2026 · Written proof**

[Guide](README.md) · [Unannounced visits](Main.md) · [R400 shared sign](../Draft-R400/Repeat.md) · [Checks](mirror.py) · [Output](mirror.txt)

One station asks whether the number of occupied sites in its own block is even or odd. Under a specified exchange law, the way this answer disappears and returns can determine the length of the chain, every coupling strength and when a whole message will reach the other end. The same motion lets a single known sign protect a block of letters. Nobody needs to operate the chain during the trip.

There is a cost to waiting for the wrong moment. On seven sites with three at each end, a chosen parity bit arrives perfectly on schedule. At a uniformly timed visit over a period the best possible chance of getting it right is about 58.1%, even with access to all three receiving spins. A weak extra link can also make the exact inference from local data unreliable.

## 1. The local experiment and its conclusion

Assume a finite open line of $N\ge 2m$ qubits, $m\ge1$ known, in units $\hbar=1$. The length may be unknown. The Hamiltonian is fixed,
$$
 H=\sum_{j=1}^N a_j n_j+
 \frac12\sum_{j=1}^{N-1}J_j(X_jX_{j+1}+Y_jY_{j+1}),
 \qquad n_j=(I-Z_j)/2 .
$$
All fields are real. All bonds are real and nonzero. Local changes of transverse axes by $\pi$ about $Z$ make $J_j>0$ on an open line. Work in those axes. Write $h$ for the one-excitation matrix, with diagonal $a_j$ and off-diagonal $J_j$, $U(t)=e^{-ith}$ and $V(t)=e^{-itH}$. Let $A$ be the first $m$ sites, $B$ the last $m$ and $P_A=\prod_{j\in A}Z_j$. Use $\tau=2^{-N}\mathrm{Tr}$.

On each independently prepared maximally mixed chain, read $P_A$, wait $t$ and read it again. The mean product is
$$
 C(t)=\tau(P_A V(t)P_A V(t)^\dagger).
$$
This follows by expanding the two projectors $(I\pm P_A)/2$. The same curve is the mean final sign from the preparation $(I+P_A)/2^N$.

**Theorem.** Suppose $C$ has a zero of order $2s$ at $T>0$. Let $f$ count its distinct strictly positive angular frequencies with nonzero coefficients. Then
$$
 \boxed{s\ \le\ D=m(N-m)\ \le\ f.}
$$
Equality on the left alone is equivalent to exact one-particle reflection $U(T)=\gamma R$, where $R e_j=e_{N+1-j}$ and $|\gamma|=1$. If $s=f$, the first positive zero $`T_*`$ determines the entire following family,

```math
 \boxed{\begin{aligned}
 N&=m+s/m,\qquad g=\pi/(2T_*),\\
 a_j&=c,\qquad J_j=g\sqrt{j(N-j)},\\
 C(t)&=\cos^{2s}(gt),\qquad T/T_*\ \text{an odd integer}.
 \end{aligned}}
```

Conversely every such chain attains both equalities at its zeros. The common field $c$ and the original bond signs are invisible to this experiment. The assumed line, exchange form, accessible block, tracial preparation and elapsed time are inputs.

## 2. From a parity question to a moving block

Use fermion operators $b_j=Z_1\cdots Z_{j-1}(X_j+iY_j)/2$. The Pauli relations give $`\{b_j,b_k^\dagger\}=\delta_{jk}I`$, $`\{b_j,b_k\}=0`$ and $H=\sum h_{jk}b_j^\dagger b_k$. Commuting with one creation operator gives $V b_j^\dagger V^\dagger=\sum_k U_{kj} b_k^\dagger$. The vacuum is fixed. Thus on $r$ occupied sites, in increasing order, propagation is the exterior power $\bigwedge^r U$. In particular the amplitude of going from the filled block $A$ to any $m$-subset $I$ is $\det U_{I,A}$.

For a second block $Q$ of size $m$,
$$
 \tau(P_Q V P_A V^\dagger)=|\det U_{Q,A}|^2 . \tag{1}
$$
Indeed, take the two Majoranas $b_j+b_j^\dagger$ and $i(b_j^\dagger-b_j)$ at each site. Their ordered product on $A$ times $(-i)^m$ is $P_A$. Distinct ordered Majorana monomials are orthonormal under normalized trace, as follows from the Pauli strings. The evolved $2m$ factors are mutually orthogonal real linear combinations, so their product equals its antisymmetrization. Its coefficients are the corresponding minors of the real orthogonal action. The minor for both Majoranas at each site of $Q$ is the realification of $U_{Q,A}$ in matching orders, with determinant $\det U_{Q,A}\det\overline{U_{Q,A}}$. This proves (1).

Consequently $C=|F|^2$ for $F(t)=\det U_{A,A}(t)$. The order of the zero of $F$ at $T$ is $s$. The following argument locates it without fitting a decay curve.

Scan the rows of $`U(T)_{:,A}`$ in order and retain each row that increases the rank. Their indices $`j_1<\cdots<j_m`$ form a nonzero minor $J$. Any nonzero minor $I=(i_1,\ldots,i_m)$ has $i_k\ge j_k$ for every $k$, by the rank of each prefix. In the $m$-excitation Hamiltonian a single hop moves one particle by one site. The distance to $A$ is $d(I)=\sum_k(i_k-k)$, attained by moving the leftmost particle home first and continuing in order. All shortest paths have positive products of couplings, since adjacent hops cross no occupied sites. Diagonal steps cannot appear on such paths.

Expand $F(T+u)$ by inserting all $I$ after time $T$. Among nonzero amplitudes the unique nearest configuration is $J$. Its first term on returning to $A$ has degree $d(J)$ in $u$, with nonzero coefficient by shortest-path positivity. All others start later. Hence $s=d(J)\le D$. The maximum requires $j_k=N-m+k$ for every $k$. This says precisely that the first $N-m$ rows vanish and $U(T)A=B$ as one-particle subspaces.

### Why a whole block arriving forces a mirror

For $0\le k\le N-2$ write $k=a+b$ with $0\le a\le N-m-1$ and $0\le b\le m-1$. The vector $h^b e_1$ lies in $A$ and $h^a e_1$ is orthogonal to $B$. Commutation gives
$$
 \langle h^k e_1,U(T)e_1\rangle
 =\langle h^a e_1,U(T)h^b e_1\rangle=0 .
$$
The columns $h^k e_1$ have last nonzero entry at $k+1$, equal to $J_1\cdots J_k$. Thus $U(T)e_1=\gamma e_N$.

For completeness, put $W=\bar\gamma R U(T)$ and $h'=R h R$. Then $W e_1=e_1$ and $Wh=h'W$. Both matrices $h,h'$ are real symmetric tridiagonal with positive bonds. If $W$ fixes $e_1,\ldots,e_j$, compare the two sides on $e_j$. Taking the component along $e_j$ gives equality of the two diagonal entries. Projecting orthogonally to the first $j$ sites gives $`J_j W e_{j+1}=J'_j e_{j+1}`$ for $`j<N`$. Norms and positivity give equal bonds and $W e_{j+1}=e_{j+1}$. Induction yields $W=I$, so the entire matrix reflects. Conversely reflection takes $A$ to $B$.

## 3. Counting frequencies and fixing the spacing

The one-particle energies $\lambda_1<\cdots<\lambda_N$ are simple. The first entry of an eigenvector determines all subsequent ones by recurrence and cannot vanish. Entry $j$ is the first entry times a polynomial of degree $j-1$ in the energy with positive leading coefficient. Thus every minor on the first $m$ rows and any $m$ eigenvector columns is nonzero, by the Vandermonde determinant. The spectral expansion of $F$ contains **every** sum of $m$ distinct energies with positive weight, the squared modulus of the corresponding minor, added for repeated sums.

Write $S$ for the distinct sums. Incrementing one index at a time from $(1,\ldots,m)$ to $(N-m+1,\ldots,N)$, rightmost index first, produces $D+1$ strictly increasing sums. The positive frequencies of $C$ are exactly all positive differences of elements of $S$, since their weights add without cancellation. Differences from the minimum already give $f\ge |S|-1\ge D$.

At $f=D$ translate $S$ to minimum zero. Every positive difference must belong to the translated set, which has $D+1$ elements. Repeated subtraction of the smallest positive element $\delta$ shows all are multiples of $\delta$ with none missing up to the maximum. Each one-particle gap $\lambda_{j+1}-\lambda_j$ is a positive difference too, by holding $m-1$ other indices fixed. The increasing path above spans $D\delta$ in $D$ steps, each at least $\delta$. Every step is exactly $\delta$. Every gap appears, since index $k$ traverses bonds $k,\ldots,N-m+k-1$ and these intervals cover $1,\ldots,N-1$. Thus the one-particle spectrum itself is equally spaced.

To see why this fixes the couplings at $s=f$, let $v_r$ be normalized real eigenvectors. Reflection at $T$ implies $v_r(N)/v_r(1)=e^{-iT\lambda_r}/\gamma=\pm1$. For $`0\le k<N-1`$,

```math
 0=(h^k)_{N1}=\sum_r \lambda_r^k v_r(N)v_r(1).
```

The nullspace of these $N-1$ rows is one-dimensional. Its entries are proportional to $1/\prod_{l\ne r}(\lambda_r-\lambda_l)$, by the highest coefficient in Lagrange interpolation of each such monomial. Absolute values therefore give endpoint weights $v_r(1)^2=2^{1-N}\binom{N-1}{r-1}$ for equally spaced energies. They fix $h$ uniquely. Indeed orthonormalizing $1,x,\ldots,x^{N-1}$ in this weighted measure with positive leading coefficients produces polynomials whose evaluations on $h$ applied to $e_1$ are $e_1,\ldots,e_N$, by the triangular columns above. Multiplication by $x$ in that basis has matrix $h$.

The alternating signs in the interpolation argument also give a useful scale **for any exact mirror**, even with extra frequencies. Adjacent gaps times $T$ are positive odd multiples of $\pi$. Summing along the path gives
$$
  (\max S-\min S)T\ge\pi D .
$$
This is the $m$-particle spectral width. Equality requires every gap to be $\pi/T$. Compare the general transition bound in [R398](../Draft-R398/Copies.md).

### Construction and converse

Use the symmetric subspace of $N-1$ auxiliary two-level factors. In its normalized weight basis indexed by $j-1$ ones, $cI+g\sum_l X_l$ has diagonal $c$ and bonds $g\sqrt{j(N-j)}$, by counting single flips between neighboring weights. Its eigenvalues in the symmetric $X$ basis have spacing $2g$ and centre $c$. The all-zero vector has the binomial weights just derived. Take $g=\delta/2$ and $c=(\lambda_1+\lambda_N)/2$ to identify the unique matrix.

Up to $e^{-ict}$ its motion is the symmetric power of $M=\exp(-igtX)$. For $z=\cos(gt)\ne0$, determinant one gives a factorization of $M$ into a unit lower triangular matrix, $\mathrm{diag}(z,z^{-1})$ and a unit upper triangular matrix in that order, by eliminating the lower left entry. Their symmetric powers keep the triangular forms and unit diagonals of the outer factors. In the leading $m$-row and $m$-column minor only the first $m$ intermediate indices contribute. Hence
$$
 F(t)=e^{-imct}\prod_{k=0}^{m-1}z^{N-1-2k}
     =e^{-imct}\cos^{D}(gt).
$$
Continuity includes the zeros. The binomial expansion of $|F|^2$ gives precisely $D$ positive frequencies. At $`T_*=\pi/(2g)`$ each auxiliary factor acts by $-iX$, so $`U(T_*)=\gamma R`$ with $`\gamma=e^{-icT_*}(-i)^{N-1}`$. This completes both directions.

## 4. A finite exact test and a reason to distrust noisy equality

The full ideal curve can be certified from finitely many **exact means** in this model. Fix a proposed integer $s>0$ and time $`T_*>0`$. Set $L=2s+1$, $`g=\pi/(2T_*)`$. Require $C(t)=\cos^{2s}(gt)$ at the $4s+3$ distinct times

```math
 t=k\Delta,\qquad 0\le k\le L,\qquad
 \Delta\in\{T_*/L,\sqrt 2\,T_*/L\}.
```

Write $C(t)=\sum_\omega p_\omega e^{i\omega t}$ with $p_\omega>0$, including signed frequencies and zero. For either step take
$$
 Q_\Delta(z)=\prod_{j=-s}^{s}(z-e^{2igj\Delta}).
$$
The quantity $\sum_\omega p_\omega |Q_\Delta(e^{i\omega\Delta})|^2$ uses only the listed moments and their conjugates. It vanishes for the proposed curve, hence also for the unknown one. Positivity forces each frequency to land on a root on both grids. In units of $2g$, a frequency must be both $j+2Lk$ and $`j'+\sqrt2\,Lk'`$ with $|j|,|j'|\le s$ and integer $k,k'$. Irrationality forces $k'=0$, then $k=0$ and $j=j'$. The first grid has distinct nodes for these frequencies, so its Vandermonde system fixes their weights. The theorem applies with no prior frequency ceiling.

This is an identifiability result. The first grid alone admits the faster coupling scale $(1+2L)g$. Two exactly related grids still require ideal timing and exact means. More seriously, append one extra site to an ideal line with a weak nonzero bond $\eta$. Comparing to the disconnected extension, the Hamiltonians differ in operator norm by $|\eta|$. Integrating the difference of propagators gives $`\|V_\eta(t)-V_0(t)\|\le |t\eta|`$. The local return changes by at most $2|t\eta|$ while the one-particle amplitude reaching the **new** last site is at most $|t\eta|$. Thus even an entire bounded interval of high precision local data cannot uniformly guarantee transfer to the actual end without further controls on possible chains.

## 5. What the distant observer can read

For a fair sign $x$ sent in $(I+x P_A)/2^N$, projection onto the receiver's algebra leaves only the term $P_B$ of the evolved sign. Indeed it has Majorana degree $2m$. A Pauli string supported on $B$ and even under total parity is a product of an even number of Majoranas in $B$, since their Jordan–Wigner prefixes outside $B$ cancel. Odd strings are orthogonal by parity. The only degree $2m$ word on $m$ sites uses all their Majoranas. Equation (1) gives its coefficient $q(t)=|\det U_{B,A}|^2$. The two reduced states are $(I\pm q(t)P_B)/2^m$. Comparing their eigenvalues shows that measuring $P_B$ is optimal for every time.

In the selected chain $`U(T_*+u)=\gamma R U(u)`$. Thus $`q(T_*+u)=C(u)`$ and
$$
 P_{\rm best}(t)=\frac{1+\sin^{2D}(gt)}2,\qquad
 \overline P_{\rm best}=\frac12\left(1+4^{-D}\binom{2D}{D}\right).
$$
The second formula averages over one period, equivalently a uniform long visit. The same fixed read is optimal even with the time hidden. Here the original sign moves, no blank is required and there is no demand to keep a source copy. [The recorder problem](Main.md) imposes different conditions.

### One reference for a simultaneous exchange

Now change the preparation. Alice uses $A$, Bob uses $B$, and the interior is in any independent state. At $`T_*`$ every computational word of weight $r$ reverses with phase $\gamma^r(-1)^{\binom r2}$, by reversing $r$ ordered fermion indices. Bob sends an $m$-bit occupation word $b$. Alice sends a product of $X$ signs $x_1,\ldots,x_m$. Assume calibrated transverse axes and $\gamma$. Bob relabels by reflection, undoes the one-site phases $\gamma$ and applies the diagonal sign $D_m$ multiplying each word of weight $a$ by $(-1)^{\binom a2}$. This is an operation within his terminal block.

For each interior word of weight $u$, the only factor left that depends on Alice's individual occupation components is
$$
 (-1)^{a(u+|b|)}=K^a,\qquad K=(-1)^{u+|b|},
$$
by expanding $\binom{a+u+|b|}{2}$. Distinct interior words remain orthogonal after reflection, so the receiver sees the corresponding mixture even with initial interior coherences. Bob's $X$ read gives $y_j=Kx_j$ for all $j$. Alice reads $b$ exactly in the occupation basis. Taking $x_1=+1$ gives Bob the sign and all $m-1$ payload bits. This realizes the sign relation of [R400](../Draft-R400/Repeat.md) across a block in a **single interval**, with $2m-1$ independent payload bits in total.

When both interior parities are possible for the same known $b$ and Bob has no side information about them, complementary $X$ words have overlapping possible outputs. At most $2^{m-1}$ words can be distinguished without error in this alphabet. An empty interior makes the sign known to Bob. Using occupation words in both directions permits all $2m$ classical bits. The reference cost is specific to what is encoded and unknown.

There is also a read using only single-site axes. Alice prepares $Y$ signs, still with a pilot. Bob undoes only the one-site phases and measures $X$ signs in reflected order. Since $D_m$ is the product of controlled signs on all pairs,
$$
 D_m X_i X_j D_m=Y_iY_j\qquad(i\ne j).
$$
Indeed conjugation maps $X_i$ to $X_i\prod_{k\ne i} Z_k$, and the common factors cancel in pairs. The collective parity error commutes with $X_i X_j$. Thus for $m\ge2$ every read product $y_1 y_j$ equals $x_1 x_j$ with certainty, without identifying the hidden parity. Each individual $X$ mean is zero in this version.

For coherent transmission either end can encode in a fixed parity subspace of dimension $2^{m-1}$. With both ends using fixed parities, all cross phases depend only on those parities and the interior. After the same local phase corrections the two encoded states are exchanged, even with external references. For one direction with Bob's fixed $b$, both parities of the interior possible, no auxiliary side channel and no shared entanglement, this dimension is optimal. Exact correction of a positive mixture of the identity and parity conjugation corrects both branches separately by purity of the intended output on every pure logical input. It therefore corrects the equal mixture, which projects onto the two parity sectors and discards the label. Each resulting composite Kraus operator through a sector has rank at most $2^{m-1}$. The identity channel requires every such nonzero operator to be a multiple of the identity, by applying it to half of a maximally entangled pair. This proves the bound.

## 6. Checks and antecedents

Run [mirror.py](mirror.py) with Python 3.10+, NumPy and SciPy. It builds the spin Hamiltonian directly, checks the receiver's full reduced operator, tests the two grids and compares the two sign decoders on all 128 basis inputs of a seven-site example. The five-site spectrum $0,1,4,7,8$ gives a genuine mirror with $s=6$ and $f=11$. On three sites with zero fields and bonds $\sqrt3/2,1/2$, the first-site amplitude is $(1+3\cos t)/4$. Its zero gives $s=1$ and only $1/3$ probability at the other end. The checks are synthetic. The proof uses exact equalities.

Engineered reflection in every excitation sector is due to [Albanese et al.](https://arxiv.org/abs/quant-ph/0405029). For spectral reconstruction and mirror symmetry see [Vinet and Zhedanov](https://arxiv.org/abs/1110.6474). The maximum-bond speed limit for endpoint transfer is treated by [Yung](https://arxiv.org/abs/quant-ph/0603179) and [Kay, Xie and Tamon](https://arxiv.org/abs/1609.01854). Restricted-access identification has precedents in [Burgarth, Maruyama and Nori](https://arxiv.org/abs/0810.2866) and [Di Franco, Paternostro and Kim](https://arxiv.org/abs/0812.3510). For transfer through an unprepared chain and paired encodings see [Markiewicz and Wieśniak](https://arxiv.org/abs/0902.1095) and [Banchi](https://arxiv.org/abs/1309.0069).

The question here is what the zero order and frequency count of **one block parity return** certify jointly, and what that same chain can send. No historical priority is claimed. The motion is autonomous between preparation and inspection. The chain does not build its own stations, prepare the test ensemble, calibrate the transverse reference or tell the observer when to look.
