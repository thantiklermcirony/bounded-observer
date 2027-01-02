# Perfect transfer along an open chain at finite passivity

## Result and assumptions

On an open chain of $n\ge2$ qubits write $`n_i=|1\rangle\langle1|_i`$, $N=\sum_i n_i$, and take

```math
H=D(n_1,\ldots,n_n)+
\sum_{i=1}^{n-1}(g_i|10\rangle\langle01|_{i,i+1}
+\overline g_i|01\rangle\langle10|_{i,i+1}),\qquad g_i\ne0.
```

Here $D$ is any real diagonal function, possibly involving the whole chain. Only the hopping is required to be local. Set $\hbar=1$, $T>0$, $U=e^{-iTH}$ and $B=\lambda_{\max}(H)-\lambda_{\min}(H)$. Impose two conditions.

1. For **every** initial occupation string, site $n$ reads the original bit on site $1$ with certainty at time $T$. This includes occupied receivers. Compared with [Transfer](Transfer.md), the loading condition is stronger. We ask for occupations, without requiring coherence transfer or unchanged spectators.
2. The state $\rho=e^{-\beta N}/Z$, $\beta>0$, is passive on $m\ge1$ independent copies for the sum of the $m$ Hamiltonians. All cyclic unitary tests are allowed. This tests a property of the reference state. The communication trials prepare individual strings separately.

Then the exact minimum $`b_*`$ of $b=BT/\pi$ is

```math
\boxed{b_* = nmM-M-A(r)},\qquad
n=2r+s,\quad s\in\{0,1\},\quad M=r(r+s)=\lfloor n^2/4\rfloor .
```

Use $L=2m-1$, $d=1$ for even $n$ and $d=m$ for odd $n$, and $h(k)=k(k+s)$. Set $A(k)=0$ for $0\le k\le d$. For $k>d$, split $k-d$ as evenly as possible among $L$ nonnegative integers $\ell_i$ and put

$$
A(k)=\sum_{i=1}^{L}\big[2h(\ell_i)+A(\ell_i)\big].
$$

For one copy $`b_*=n(n^2-1)/6`$. For ten sites and two copies the answer is **461**, above the simple estimate 415 from independently charging each adjacent gap. A uniform field on the standard mirror chain gives 495. The improvement to 461 uses a nonlinear function of the total occupation. The comparison concerns spectral bandwidth at fixed time, with no claim for a fixed interaction norm or a prescribed laboratory layout.

## 1. The endpoint condition forces every occupation to reverse

Since $n_n$ is a projection, probability one or zero on each column of $U$ makes that column an eigenvector. Thus $U^\dagger n_nU=n_1$. Suppose the rightmost $k$ occupations already map to their left mirrors, with $`1\le k<n`$. Let $R_k,L_k$ denote their respective sums. Then

$$
U^\dagger i[H,R_k]U=i[H,L_k].
$$

The diagonal part drops out. Only the bond across each cut contributes. Squaring each current gives $|g_i|^2 X_i$ on the cut bond $i$, where $X_i=n_i+n_{i+1}-2n_i n_{i+1}$ is the nonzero projection onto unequal neighboring bits. Equality of norms gives $|g_{n-k}|=|g_k|$. Dividing by the common nonzero square gives $U^\dagger X_{n-k}U=X_k$. Since

$$
1-2X_i=(1-2n_i)(1-2n_{i+1}),
$$

multiplication by the already known mirror involution recovers $U^\dagger n_{n-k} U=n_{k+1}$. By induction every string goes to its reversal up to phase. This argument uses a single bond at each cut and hopping amplitudes independent of the other bits.

## 2. Packing a block forces a spectral width

In charge sector $j$ take $x=1^j0^{n-j}$. The sum of occupied positions must increase by $w_j=j(n-j)$ to reverse it. One factor of $H$ changes that sum by at most one. Hence, for the spectral measure $\mu_x$ in that string,

```math
0=\langle x|H^a e^{-iTH}|x\rangle
=\int E^a e^{-iTE}\,d\mu_x(E),\qquad 0\le a<w_j .
```

If the sector width $W_j$ had $TW_j<\pi w_j$, a shifted cosine $\cos(TE-\phi)$ could have at most $w_j-1$ zeros in the spectral interval while avoiding all eigenvalues. Indeed the mean zero count over a uniform phase is $TW_j/\pi$, and hitting an eigenvalue has measure zero. Multiply by the real polynomial with simple roots at just these zeros, choosing the sign to make the product strictly positive on the spectrum. Its integral must vanish by the rotated real parts of the displayed moment equations, a contradiction. Thus $TW_j/\pi\ge w_j$.

At equality with $w_j>0$, use $\sin(T(E-E_{\min}))$ and a degree $w_j-1$ polynomial vanishing at the interior grid nodes $E_{\min}+a\pi/T$, $`1\le a<w_j`$. Their product can be chosen nonnegative with zeros only on the grid including both endpoints. Thus the measure is supported there. Its weights are exactly $2^{-w_j}\binom{w_j}{a}$, since alternating binomial weights annihilate polynomials of degrees below $w_j$ and the corresponding Vandermonde matrix has a one-dimensional kernel. This fixes the packed string's spectral measure, leaving potentially invisible eigenvectors unconstrained.

## 3. What the copy tests cost

Use energies in units of $\pi/T$ from here on, and shift the vacuum energy to zero. The product weight is strictly decreasing in total charge and constant within each charge. Passivity therefore orders energy between distinct total charges. An inversion would lower energy by swapping two eigenvectors, and the correct ordering suffices by the rearrangement inequality for doubly stochastic mixing. One-copy ordering follows by padding with identical spectators. The fully occupied energy is consequently $b$.

An immediate bound uses any adjacent pair of one-copy sectors. Pad each side with $m-1$ copies in the same widest sector, placing each spectator at the upper energy on the lower-charge side and the lower energy on the other side. Each adjacent gap must be at least $(m-1)M$, so

$$
b\ \ge\ \sum_{j=0}^n w_j+n(m-1)M
=\frac{n(n^2-1)}6+n(m-1)M.
$$

The sharper result uses all redistributions of charge. Shrink each sector's interval to width $w_j$ about its existing midpoint $c_j$. This only relaxes the ordering tests, and $c_0=0$, $c_n=b$. For every two lists of $m$ sector indices with $\sum_i y_i=\sum_i x_i+1$ we need

$$
\sum_i(c_{y_i}-c_{x_i})\ \ge\
\tfrac12\sum_i(w_{y_i}+w_{x_i}).\tag{1}
$$

These inequalities suffice for the shrunken intervals because every intermediate total charge occurs. The reflected centers $b-c_{n-j}$ satisfy the same inequalities by reversing the comparisons and reflecting all indices. By convexity average them with the original centers. It suffices to solve the problem with $c_{n-j}=b-c_j$.

## 4. Solving the ordering problem exactly

Write $z=j-n/2$, $|z|=k+s/2$, so $w_j=M-h(k)$. Define the odd function on this finite grid by

$$
F(z)=2[mM z-(c_j-b/2)],\qquad f(k)=F(k+s/2).
$$

In particular $f(r)=nmM-b$. Convert (1) to a row of $2m$ slots by taking the $z$ values of the $y_i$ and the negatives of the $z$ values of the $x_i$. Their sum is one. Every grid row summing to one is obtained this way by splitting it into halves. Condition (1) becomes

$$
\sum_{\rm slots}[F(z)-h(k)]\le 0.\tag{2}
$$

**Necessity.** We show $f(k)\le h(k)+A(k)$ on the grid. For even $n$, $f(0)=0$ and a row with one $+1$ and all other slots zero gives $f(1)\le h(1)$. For odd $n$, $m+1$ positive halves and $m-1$ negative halves give $f(0)\le0$. For $1\le k\le\min(m,r)$ use one $k+1/2$, another $m-k$ positive halves and $m-1+k$ negative halves. Then $f(k)-h(k)+(1-2k)f(0)\le0$, which implies $f(k)\le h(k)$. For $k>d$ take one $k+s/2$ and the $L$ slots $-(\ell_i+s/2)$ of the balanced split. They sum with the positive slot to one. Substituting the inductive bounds for the smaller indices in (2) gives the claimed bound. At $k=r$ this proves $`b\ge b_*`$.

**Sufficiency.** Choose $f(k)=h(k)+A(k)$, extend $F$ by oddness, and recover the centers from the defining equation with $`b=b_*`$. To check every possible row, first write $D_0(k)=2h(k)+A(k)$. The sequence $A$ is nondecreasing and discretely convex on all nonnegative integers. Indeed its forward differences vanish below $d$, and for $k\ge d$,

$$
A(k+1)-A(k)=D_0(q+1)-D_0(q),\qquad q=\lfloor(k-d)/L\rfloor .
$$

Since $`q<k`$ and $h$ has increasing differences, the assertion follows inductively. Thus $A$ is superadditive because $A(0)=0$. Convexity of $D_0$ also means its sum over $L$ slots of fixed total is smallest at the balanced split, by transferring a unit from larger to smaller whenever two entries differ by at least two.

In any row let $P\ge1$ be the number of positive slots and $K_+,K_-$ the sums of $k$ over positive and negative slots. For even $n$, $K_+-K_-=1$. For odd $n$, $K_+-K_-=m+1-P\le m$. Thus $K_+\le d+K_-$. Since there are at most $L$ negative slots, pad them with zero indices if necessary. We get

$$
\sum_+ A(k)\le A(K_+)\le A(d+K_-)\le\sum_-D_0(k).
$$

This is exactly (2). No relaxation in the ordering problem remains.

**Finite direct check.** A lower bound can also be certified by adding at most $2n$ literal comparisons (1), without assuming reflection symmetry. Start with the necessity row for $k=r$ and recursively add the row for every nonzero child $\ell_i$. At $k=d$ the balanced row uses zero children. At smaller positive $k$ use the odd half-padding row. Repeat this tree twice. Each row decreases pending index sum by at least one, so there are at most $2r$ rows, exactly $2r$ in the even case. In the odd case pad to $n$ rows using the row of halves for $k=0$. Every nonzero child cancels its parent slot with opposite sign. Apart from the two roots, the net halves cancel as well because the total of all slots is $n$. For each row use (1) in both orientations, swapping the two slot halves and reflecting the lower-charge list as prescribed above. The sum of the left sides is $2(c_n-c_0)=2b$, and all comparisons are tight at the proposed centers. The accompanying script verifies the cancellation and cost directly.

## 5. A Hamiltonian attains the bound

Let $\Pi_j$ project onto charge $j$. Use the mirror chain with the above optimized centers,

```math
\frac{TH}{\pi}=\sum_{j=0}^n c_j\Pi_j+
\frac12\sum_{i=1}^{n-1}\sqrt{i(n-i)}
\left(|10\rangle\langle01|+|01\rangle\langle10|\right)_{i,i+1}.
```

The single-excitation hopping matrix is the restriction of $\sum_{a=1}^{n-1}\sigma^x_a/2$ on $n-1$ auxiliary qubits to their symmetric subspace. In the normalized symmetric basis labeled by Hamming weight the off-diagonals are exactly those displayed. The eigenvalues are equally spaced from $-(n-1)/2$ to $(n-1)/2$. Evolution through angle $\pi$ flips every auxiliary bit, reversing the original single-excitation chain with phase $(-i)^{n-1}$.

On ordered $j$-particle configurations the hopping is the additive exterior power of this matrix. A nearest-neighbor move into an empty site preserves the order, and a hop into an occupied site vanishes in the exterior product. The energies sum $j$ distinct eigenvalues, so their extrema are $\pm w_j/2$. Reversing $j$ ordered positions contributes the sorting sign $(-1)^{j(j-1)/2}$. Including the sector centers, the phase on every reversed string is

$$
e^{-i\pi c_j}(-i)^{j(n-1)}(-1)^{j(j-1)/2}
=e^{-i\pi(c_j+w_j/2)}.
$$

Thus the shrunken intervals are realized exactly and the protocol attains $`b_*`$. The phases can depend on the other occupations. Perfect classical bit transfer alone does not guarantee a coherent qubit channel with an unknown background. The construction fails the $(m+1)$-copy test. Take any tight $m$-copy comparison from the lower certificate and append the highest and lowest energies of a common sector of positive width, respectively to its lower- and higher-charge sides. This creates a strict inversion. Conversely adding $\epsilon N$ in dimensionless units for any $\epsilon>0$ makes all ordering inequalities strict and leaves every occupation unchanged, at a cost $n\epsilon$ in $b$.

## 6. What genuinely local fields can do

There is a second exact answer if $D$ consists only of site fields and a constant, with no diagonal interactions. In that case

$$
\boxed{b_{\rm free}=n\left[mM-\frac{1-s}{2}\right]}.
$$

Remove the constant and gauge the hopping positive by local phases on the open path. The dimensionless one-particle matrix $J$ is real symmetric tridiagonal. Its first site is cyclic because $J^q|1\rangle$ reaches site $q+1$ for the first time with nonzero coefficient. Thus the eigenvalues $\lambda_1<\cdots<\lambda_n$ are simple and every eigenvector has nonzero first component. For a real normalized eigenvector $v_i$, the sign of $v_i(1)v_i(n)$ alternates with $i$. Indeed the endpoint element of $(zI-J)^{-1}$ is the product of off-diagonals divided by $\prod_i(z-\lambda_i)$, and its residues give these products. Perfect endpoint transfer equates $e^{-i\pi\lambda_i}v_i(1)$ to a common phase times $v_i(n)$. Consecutive gaps are therefore positive odd integers.

Write $C$ for the mean eigenvalue. The sequence $\lambda_i-C-[i-(n+1)/2]$ is nondecreasing with zero sum. Each prefix sum is nonpositive and each suffix sum nonnegative. The exterior-power argument now applies to $J$ including its fields, so the sector interval between its extreme energies contains $[Cj-w_j/2,Cj+w_j/2]$. Also $b=nC$.

Substituting these intervals into (1) requires $C\ge\tfrac12\sum_{\rm slots} w_j$ for every row. For odd $n$ the maximum is $mM$ by the row of halves. For even $n$, sum one requires at least one noncentral slot and the maximum is $mM-1/2$, realized by one $+1$ and all other slots zero. The uniform field $C N$ with the hopping in section 5 attains these bounds.

**An interacting class with the same exact minimum.** Suppose that after gauging the hopping real the dimensionless Hamiltonian minus $C N$ is invariant under the global bit flip. This includes a uniform field with arbitrary interactions $`\sum_{i<j}V_{ij}(1-2n_i)(1-2n_j)`$, including nearest-neighbor terms. Complementary sectors then differ in spectrum only by a shift $C(n-2j)$ from $j$ to $n-j$. Hence $b=nC$ and $c_{n-j}=c_j+C(n-2j)$. The reflection average in section 3 gives precisely $Cj$ even with these interactions, forcing the same lower bound. The uniform field mirror chain attains it in the class allowing the couplings $V_{ij}$ to be chosen freely, including zero.

For arbitrary site fields combined with diagonal interactions restricted to neighboring sites, the general lower and free upper bounds still apply. They have the same leading coefficient at fixed $m\ge2$, namely $m n^3/4$. In fact

```math
b_*=\frac{mn^3}{4}-\frac{mn^2}{4(m-1)}+O_m(n\log n).
```

To see this, set $a=2/(L-1)=1/(m-1)$ and subtract $ak^2$ from the recursion for $A(k)$. The balanced split satisfies $\sum_i\ell_i^2=(k-d)^2/L+O_m(1)$. Since $(2+a)/L=a$, the remaining error at a node is $O_m(k)$ plus the child errors. The sum of indices at each depth is at most the root index, and the depth is $O_m(\log(k+1))$ because $L\ge3$. Thus $A(k)=ak^2+O_m(k\log(k+1))$, yielding the expansion. The exact optimum with only nearest-neighbor diagonal interactions remains open here.

## 7. Checks, context and limits

Run `python route.py` with NumPy and compare [the recorded output](route.txt). For $n=2,\ldots,30$ and $m=1,\ldots,12$, [the script](route.py) checks 348 exact constructions with doubled integer energies, full extrema convolution across charge totals, matching lower certificates and strict failure on one further copy. Separately it diagonalizes all sectors for $n=2,\ldots,9$ and $m=1,2,4$, testing all 3,060 occupation columns, their phases, the sector endpoints and the binomial measures. These are finite checks of an analytic argument. They supply neither a formal proof assistant verification nor a physical test.

| Sites | Copies | Separate gaps | Arbitrary diagonal | Site fields only |
|---:|---:|---:|---:|---:|
| 5 | 2 | 50 | 54 | 60 |
| 10 | 2 | 415 | 461 | 495 |
| 10 | 3 | 665 | 717 | 745 |

The underlying mirror inversion is established in [Albanese, Christandl, Datta and Ekert](https://arxiv.org/abs/quant-ph/0405029). The free-chain spectral method belongs to the setting of [Vinet and Zhedanov](https://arxiv.org/abs/1110.6474). [Yung](https://arxiv.org/abs/quant-ph/0603179) treats a speed limit based on coupling strength. For finite-copy passivity and the separate issue of structural stability see [Salvia and Giovannetti](https://arxiv.org/abs/1912.02099). Here ties in energy between different charges are allowed. The question combined here is the total bandwidth cost of routing under a prescribed finite number of passivity tests. The derivation assumes a chain, excitation conservation and exact transmission. It does not select a microscopic Hamiltonian for nature.
