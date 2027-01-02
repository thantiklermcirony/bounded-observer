# How many hidden phases remove a reference's accuracy advantage?

**Bounded Observer R569 · Conditional mathematical result for review**  
[Two inputs](Two.md) · [System-only measurement](../Draft-R567/Records.md) · [Full hidden frame](../Draft-R568/Reference.md) · [Spin calculation](labels.py) · [Results](labels.txt)

For $n$ equally weighted Pauli spins the system-only joint error has order $n^{-1/4}$. With a matched reference the error can be zero. R568 restores the system-only optimum exactly by hiding a choice among $d^2$ shift and phase operations on a $d=2^n$ dimensional register. How many possibilities suffice to restore its **order of magnitude**?

Within a family of hidden phases on orthogonal sectors, the sharp answer is **order $\sqrt n$**. A single instrument must work for every allowed phase. The reference preparations can have large overlaps. The result counts possible hidden preparations, without assuming that all of them can be perfectly discriminated, or that the sector measurements are easy to implement.

## 1. Set-up and exact cost

Use the notation of [Two](Two.md), including a maximally entangled $\Omega$. Given an orthogonal partition of identity $E_j$ on the system, $`0\le j<K`$, apply an unknown cyclic phase to the reference,

```math
 \psi_\ell=\left(I\otimes\sum_{j=0}^{K-1}e^{2\pi i\ell j/K}E_j^T\right)\Omega,\qquad
 0\le\ell<K.
```

The apparatus knows the partition and the possible phases. Let $e_K$ be its best worst-case joint RMS error on these $K$ states under the same definition as in Two. Every state has both marginals maximally mixed. Write $p_j=\tau E_j$ and $\tau_j(Z)=\tau(E_j Z)/p_j$, omitting empty sectors. Let $s_j,t_j$ be the conditional variances of $A,B$ and $c_j=|\tau_j(C)|/2$ for $C=i[A,B]$. Then

$$
 e_K^2=\max_{\lambda\in[0,1]}\sum_j p_j F_j(\lambda),
 \qquad
 F_j(\lambda)=\frac{S_j-\sqrt{S_j^2-4\lambda(1-\lambda)c_j^2}}2,
 \quad S_j=\lambda s_j+(1-\lambda)t_j .
$$

Indeed uniform averaging over $\ell$ kills all interference between distinct sectors. Measuring the flag $E_j^T$ on the reference first preserves both targets and makes each error identical over $\ell$. The proof and the pure-state attribution in [Two §§1–2](Two.md) then apply verbatim to the finite set of sectors. The minimized worst-case cost equals the optimum for the uniformly averaged input. That input is a mixture of orthogonal pure sector vectors with weights $p_j$, hence has entropy $-\sum_j p_j\log p_j$.

## 2. A limit for every partition

Take $A=\sum_i w_i X_i$ and $B=\sum_i w_i Y_i$ on trace-product slots as in [Records](../Draft-R567/Records.md). Assume $\sum_i w_i^2=1$, $h=(\sum_i w_i^4)^{1/4}\to0$, and centered single-slot matrices $X,Y$ with uniformly bounded fourth moments for $X,Y,D=i[X,Y]$. Assume the real two-by-two covariance matrix with entries $\tau X^2,\tau XY,\tau Y^2$ has both eigenvalues bounded below by a positive constant. The Pauli example and the orthogonal unit-test regime satisfy this condition. For a constant independent of the dimensions, partition and weights,

```math
 e_K^2\le C_* h^3\sqrt K .
```

Consequently $K=o(h^{-2})$ cannot recover a positive fraction of the system-only RMS cost whenever the latter has order $h$. Here $`C_*`$ may depend on the moment and covariance bounds. We now give a proof without a classical joint value assumption for $A,B$.

### A two-variable concentration bound

As in [Two §4](Two.md), use the auxiliary law with masses $\tau(P_x Q_y)\ge0$ for the single-slot spectral projections of $X,Y$. This time we pair the two targets themselves. The induced sum vector $Z$ of independent weighted copies has rectangle probabilities $\tau(P Q)$ for the corresponding spectral windows $P,Q$ of $A,B$. Only this ordered trace is used.

Its characteristic function obeys $|\phi_Z(u)|\le\exp(-c |u|^2)$ for $|u|\le c_0/h$, since $\max |w_i|\le h$. To see this, square the modulus of each single-slot function by taking the difference from an independent copy. That real cosine expectation at $z$ is at most $1-c_1 |z|^2+C_1 |z|^4$ by the covariance lower bound and fourth moments. Apply it at $w_i u$ and multiply.

For any center $(a,b)$ and half-width $r\ge0$ this gives

$$
 \tau(P Q)=\Pr(|Z_1-a|\le r,\ |Z_2-b|\le r)
 \le C_2(r^2+h^2).
$$

In detail, choose $L=C_3(r+h)$ with $C_3$ sufficiently large. The product of $\mathrm{sinc}^2((Z_j-a_j)/L)$ over the two coordinates is bounded below by a positive constant on the rectangle, with $\mathrm{sinc}(x)=\sin(x)/x$. Each squared sinc is the characteristic function of the sum of two uniform variables on $[-1,1]$. Integrating the two-coordinate characteristic function of $Z$ against those rescaled triangular densities costs at most $C L^2\int_{\mathbb R^2} e^{-c |u|^2}du$, since the densities are supported in $[-2/L,2/L]^2$. This proves the bound. The auxiliary probability and Euclidean norm here are tools on two outcome axes. No spatial geometry is assumed.

### A sector of high probability has a minimum spread

Set the windows at the conditional means in sector $j$, with $r=4\sqrt{s_j+t_j}$, and use normalized Hilbert–Schmidt norm. By the spectral theorem,

```math
 \|(I-P)E_j\|_2^2\le p_j s_j/r^2,\qquad
 \|(I-Q)E_j\|_2^2\le p_j t_j/r^2.
```

When $r=0$ take the exact mean eigenspaces and both norms vanish. The triangle inequality now gives $`\|P Q E_j\|_2\ge\sqrt{p_j}/2`$, and $`\|P Q E_j\|_2^2\le \|P Q\|_2^2=\tau(PQ)`$. Thus

$$
 p_j\le C_4(s_j+t_j+h^2).
$$

In particular $s_j+t_j\ge p_j/(2C_4)$ if $p_j>2C_4 h^2$.

### Summing the sector costs

Put $T=C/h^2$ and $v_j=\tau_j(T)$. The tracial second and fourth moments of $T$ are bounded by expansion over independent slots as in [Two §3](Two.md). Scalar Jensen on its spectral distribution in each sector gives $\sum p_j v_j^2\le\tau T^2$ and $\sum p_j v_j^4\le\tau T^4$. Rationalizing $F_j$ and using $S_j\ge\lambda(1-\lambda)(s_j+t_j)$ gives

$$
 F_j\le c_j,\qquad F_j\le 2c_j^2/(s_j+t_j),\qquad
 c_j=h^2 |v_j|/2 .
$$

Take $F_j=0$ if $s_j+t_j=0$. On the sectors $p_j>L h^2$ with $L\ge2C_4$ the second bound therefore gives $\sum p_jF_j\le C h^2/L$. On the other sectors the first and Cauchy–Schwarz give

$$
 \sum_{p_j\le L h^2}p_j F_j\le C h^2\sqrt{\sum_{p_j\le Lh^2}p_j}.
$$

These estimates also imply an entropy requirement. If $`e_K^2\ge c_* h^2`$ for some fixed $`c_*>0`$, choose $L$ sufficiently large that the large sectors give less than half this cost. The total mass in sectors with $p_j\le Lh^2$ must then stay bounded below, forcing $-\sum p_j\log p_j=\Omega(\log(1/h))$.

For the stated dependence on $K$, take $L=2C_4$. The small-sector estimate already gives $C h^3\sqrt K$. On the large sectors, use the stronger sum

$$
 \sum_{p_j>Lh^2}p_j F_j
 \le C h^4\sum_{p_j>Lh^2}v_j^2
 \le C h^4\left(\sum p_j v_j^4\right)^{1/2}
           \left(\sum_{p_j>Lh^2}p_j^{-1}\right)^{1/2}
 \le C' h^3\sqrt K.
$$

The inequalities are uniform in $\lambda$. This proves the bound.

## 3. A spin construction attaining the threshold

Take even $n$ with equal weights, $X=\sigma_x,Y=\sigma_y$, $h=n^{-1/4}$. With $J_x,J_y,J_z$ the sums of the single-slot Pauli operators divided by two,

$$
 A=2J_x/\sqrt n,\quad B=2J_y/\sqrt n,\quad C=-4J_z/n.
$$

We construct at most $O(\sqrt n)$ orthogonal sectors whose phase family has $e_K\ge c h$. The upper bound $e_K\le C h$ follows by ignoring the reference and applying [Records](../Draft-R567/Records.md). This proves that the threshold for recovering the order of the system-only error is sharp. It does not assert equality of the leading constants.

### How much space lies in the required spin blocks?

The spin decomposition has a basis $|j,m\rangle$ in each multiplicity copy, with $m=-j,\ldots,j$ and integer $0\le j\le n/2$. Here $J_z|j,m\rangle=m|j,m\rangle$ and $J_+=J_x+iJ_y$ sends it to $c_m|j,m+1\rangle$ where $c_m=\sqrt{(j-m)(j+m+1)}$. To see the decomposition directly, take a highest $J_z$ eigenvector of eigenvalue $j$ and apply $J_-=J_+^\dagger$ repeatedly. The commutators $[J_z,J_\pm]=\pm J_\pm$ and $[J_+,J_-]=2J_z$ give the squared step sizes $r(2j-r+1)$ at downward step $r$ by induction. The chain stops after $2j$ steps, and its orthogonal complement is invariant. Repeat there. Counting the dimensions of successive nonnegative $J_z$ eigenspaces gives the multiplicity

$$
 g_j=\binom n{n/2-j}-\binom n{n/2-j-1}
 =\binom n{n/2-j}\frac{2j+1}{n/2+j+1}.
$$

Use $\sqrt n/2\le j\le 5\sqrt n/4$. In this interval $\binom n{n/2-j}/2^n$ is between constants times $n^{-1/2}$ by Stirling's formula at the center and the product of ratios $(n/2-k)/(n/2+k+1)$ for $`0\le k<j`$. The logarithm of the ratio product is bounded in absolute value by $`O(\sum_{k<j}(k+1)/n)=O(1)`$. Each $j$ therefore supplies order $n^{-1/2}$ of the dimension after multiplying by $2j+1$. The chosen interval carries a positive fraction of all the trace.

### Orthogonal packets with both targets narrow

Put $L=8\lceil 2/(8h)\rceil$. On each selected spin chain split the interval $j/3\le m\le5j/6$ into disjoint complete blocks of length $L$, discarding only the leftover end. In a block beginning at $m_0$ take

$$
 \xi_k=\sqrt{2/L}\sum_{r=0}^{L-1}
       \sin(\pi r/L)e^{-2\pi i k r/L}|j,m_0+r\rangle,\qquad
 k=0,2,\ldots,L-2 .
$$

These are orthonormal since the squared sine has discrete Fourier support only at $0,\pm1$ and distinct chosen frequencies differ by a nonzero even residue. Repeat after rotation by $\pi$ around the $x$ axis, giving disjoint negative-$`m`$ supports with $B,C$ reversed in sign. The packets together carry a fixed positive fraction of the full trace because $L=o(j)$ and half the modes of each full block are retained.

Set $`m_*=m_0+L/2`$ and $`z=2 c_{m_*} e^{2\pi i k/L}/\sqrt n`$. On that latitude range the step weights change by at most $O(L)$ across the block and its immediate neighbors, with absolute size $O(\sqrt n)$. The normalized sine sequence extended by zero differs in Euclidean norm from its one-step translate by $O(1/L)$, by the sine difference bound including the endpoints. Consequently

```math
 \|(A+iB-z)\xi_k\|+\|(A-iB-\bar z)\xi_k\|
 =O(L/\sqrt n+1/L)=O(h).
```

The first estimate uses the raising step, the second the lowering step. Also $\langle C\rangle_{\xi_k}\le-2h^2/3$ since every occupied $m$ is at least $\sqrt n/6$. The reflected packets have the same estimates with $z$ conjugated and the opposite order sign.

### Grouping and the lower bound

Round $`\mathrm{Re}\,z`$ and $`\mathrm{Im}\,z`$ each to the nearest multiple of $h$. Group all packets by that pair and the sign of their latitude, including all multiplicity copies. Project onto each resulting span. The centers stay in a bounded square, giving $O(h^{-2})$ projections. Include the orthogonal complement as one more sector.

Each packet has total squared deviation from the shared center $O(h^2)$ by the two estimates above and the parallelogram law. Tracing over an orthonormal basis of the grouped sector gives $s_j+t_j\le C h^2$ for its conditional variances. Here the index $j$ now denotes a sector. The common sign ensures $c_j\ge h^2/3$. Thus at $\lambda=1/2$,

$$
 F_j(1/2)=\frac{c_j^2}{2(S_j+\sqrt{S_j^2-c_j^2})}
 \ge \frac{c_j^2}{4S_j}\ge c' h^2.
$$

Summing over the selected sectors gives $e_K^2\ge c h^2$ because their total probability is bounded below. The necessary and sufficient label counts within this class therefore have the same order $h^{-2}=\sqrt n$. Under the equal prior the averaged state's entropy is of order $\log n$. Equivalently the classical phase label needs only $\tfrac12\log_2 n+O(1)$ bits, with the number of labels rounded as required. This does not bound the complexity of implementing the phase operations.

## 4. Computation and boundaries

The [calculation](labels.py) evaluates the lower bound at $\lambda=1/2$, groups all equal multiplicity copies and uses the tridiagonal spin formulas directly. At $n=1024$ it also constructs the spin matrices to check packet moments. The [transcript](labels.txt) gives the rounded values. At $n=1,048,576$ the construction used 4,183 labels with lower bound $0.12949h$ and selected trace mass 0.16209. There was no simulation of $2^n$ amplitudes or physical preparation.

The general necessary count assumes orthogonal sectors with a hidden cyclic phase. Other hidden ensembles or different error definitions could behave differently. The matching construction here is for Pauli spins. [Selection](Selection.md) supplies the separate argument needed for the five-door matrices. Neither the initial purification nor the sector control is generated by the present proof.
