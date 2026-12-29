# How far apart are two observers without synchronized clocks?

**Daniel John Murray · Bounded Observer · R390 · Written theorem and synthetic checks**

[Local clocks](../Draft-R389/Time.md) · [Discarded answers](../Draft-R389/Four.md) · [Contact weights](../Draft-R388/Contacts.md) · [Calculation](rangecheck.py) · [Results](rangecheck.txt)

Measure a sign here. Allow another observer to measure a sign there and throw away the answer. Measure the first sign again. How fast does the difference from skipping the middle reading vanish as both waits shorten?

**In a pairwise qubit network with at least two independent spin directions on every bond, these data recover the minimum number of links between the observers.** Only the two endpoints are touched. Reversing their roles also determines how their local clocks compare. With access to all leaves of an otherwise hidden tree, one can go further and reconstruct its internal couplings in the isotropic cases below.

The apparatus consists of two copies of the entire system and ideal local exchange readings. A common start of the two copies, the ability to place the middle intervention in the intended interval and reproduction of the waits are real resources. No site along the route needs to be prepared or controlled individually. The contrasts concern an influence on a correlation. Collecting them still requires comparing records. They give no instantaneous message, physical length or absolute speed.

## 1. A three-reading distance test

Let $H$ be an arbitrary fixed finite Hamiltonian on a tensor product of sites, in units $\hbar=1$. Take two independent copies in the maximally mixed state. Write $G=H\otimes I+I\otimes H$, $D=-i[H,\cdot]$, $L=-i[G,\cdot]$. Use normalized trace and its Hilbert–Schmidt inner product. $F_a$ exchanges the copies of site $a$. Every sign reading uses the two projectors $(I\pm F_a)/2$ with the projective update.

For distinct sites $a,b$ estimate the difference $\Delta_{ab}(s,t)$ between the mean products of the two outer signs in two settings.

* Read $F_a$, wait $s$ then $t$, and read $F_a$.
* Use the same schedule, also reading $F_b$ between the waits. Discard its answer.

The sign of the difference uses the first setting minus the second. Let $P_b X=(X-F_b X F_b)/2$, an orthogonal projection. Summing over the middle answer applies $I-P_b$. The signed initial state is $F_a$ divided by total dimension. Hence
$$
\Delta_{ab}(s,t)=
\langle P_b e^{-tL} F_a,P_b e^{sL}F_a\rangle .
$$
The inverse appearing in the inner product is an adjoint in the calculation. Both experiments evolve forwards.

Let $r=r_{ab}$ be the least positive $m$ such that $P_b L^m F_a\ne0$. Use infinity if there is none. Put $`\Gamma_{ab}=\|P_b L^r F_a\|_2^2`$ for finite $r$. Expanding both factors gives
$$
\Delta_{ab}(s,t)=\frac{(-1)^r\Gamma_{ab}}{(r!)^2}
(st)^r(1+O(s+t)). \tag{1}
$$
This holds even when one positive wait shrinks much faster than the other. For infinite order the contrast vanishes identically. Since $`2\|P_b X\|_2=\|[X,F_b]\|_2`$, expanding
$$
[e^{sL}F_a,F_b]= e^{sL}[F_a,e^{-sL}F_b]
$$
proves that both $r$ and $\Gamma$ are symmetric. This is a statement about the first term. A general finite-duration contrast need not be a positive square.

**A finite error bound.** If $`\|L\|_{2\to2}\le B`$, the relative error in (1) is at most $q_s+q_t+q_s q_t$ with $q_s=B^{r+1}s/((r+1)\sqrt{\Gamma_{ab}})$. Indeed the norm of the Taylor remainder after order $r$ is bounded by $(Bs)^{r+1}/(r+1)!$ using real-time unitarity. A useful finite test needs bounds on these quantities. An arbitrarily weak unseen bond cannot be excluded by finitely many noisy readings.

## 2. Why this measures single-copy influence

Let $Q_b$ discard the component proportional to the identity on site $b$. The integer $r$ above equals the first $m$ for which $Q_bD^m A$ is nonzero for some $A$ on $a$. Equivalently this is the first nonzero commutator with a local operator on $b$. Thus the contrast can identify the onset order of operator spreading without a choice of Pauli direction.

To prove this, call the first single-copy order $m$. Choose local Hermitian orthonormal bases including identity. Write $P_\lambda$ for that on $a$, $B_\beta$ for the traceless members on $b$ and $R$ for a product basis on the rest. Put
$$
Q_bD^m A=\sum_{\beta,R} z_{\beta R}(A)\otimes B_\beta\otimes R .
$$
Each $z$ is a derivation of the matrix algebra on $a$. In the product rule for $D^m(AC)$ all intermediate powers give terms independent of $b$, leaving $z(A)C+A z(C)$. Such a derivation is a commutator. For matrix units $E_{ij}$ take $M=\sum_i z(E_{i1})E_{1i}$. The product rule on $E_{jk}E_{i1}$ gives $[M,E_{jk}]=z(E_{jk})$. In particular $z$ is antisymmetric for the trace pairing.

Use $F_a=d_a^{-1}\sum_\lambda P_\lambda\otimes P_\lambda$, $d_a$ the dimension at $a$. Up to order $m-1$ every term is independent of $b$. At order $m$ either one copy carries all $m$ derivatives or the term is killed by $P_b$. Suppress $\beta,R$ and put $T=\sum_\lambda z(P_\lambda)\otimes P_\lambda$ on the two copies of $a$. Interchanging copies sends $T$ to $-T$ by antisymmetry. The surviving summand after projection is
$$
\frac1{2d_a}T (B_{\beta,1}-B_{\beta,2})(R_1+R_2)
$$
where subscripts denote copies. Orthogonality gives

```math
\Gamma_{ab}=\frac1{d_a^2}\sum_{\lambda,\beta,R}
 (1+\mathbf1_{R=I})\|z_{\beta R}(P_\lambda)\|_2^2 . \tag{2}
```

This is strictly positive, proving $m=r$. If no such $m$ exists, the same expansion gives zero at every order.

## 3. Which distance, and when?

For qubits consider any onsite terms and pair terms $\sigma_u^\top J_{uv}\sigma_v$, with $\sigma=(X,Y,Z)$ and $J_{uv}$ a nonzero real three by three matrix on each edge. Reverse orientation by transposition. Let $d$ be the shortest graph distance between $a,b$. Every nonzero bracket must touch the current support. To reach $b$ within $d$ steps, all insertions must be successive edges of a shortest path. Each visited site retains a traceless factor because a commutator on one site is traceless. Different shortest paths have different vertex sets since the step of each vertex is fixed by its distance from $a$. Thus their contributions are orthogonal, regardless of bond signs.

Compute the exact leading mass along a path as follows. Start with $C=I_3$ and for each bond replace

```math
C\ \longleftarrow\ 4J^\top((\mathrm{Tr}\, C)I_3-C)J . \tag{3}
```

Here $\mathrm{Tr}$ is ordinary matrix trace. The starting three Pauli directions give the initial covariance. For a coefficient vector $v$ on the front site, the new contribution for output axis $k$ at the next site has old-site vector $2 J_{\cdot k}\times v$. Taking dot products over the old-site axes and summing over the orthogonal earlier strings gives (3). At $d\ge2$ sum the final traces over all shortest paths and divide by four, by (2). At $d=1$ divide by two because $R=I$.

If the sum is positive, $r=d$. Otherwise $r>d$ or is infinite. In particular, if each bond on some shortest path has rank at least two, then each $C$ has rank at least two, because $`(\mathrm{Tr}\, C)I-C`$ is positive definite in that case. This proves the promised distance theorem. Under the stronger uniform bound $\sigma_2(J)\ge g>0$ on that path, its second eigenvalue stays at least $(4g^2)^d$ by induction, giving a lower bound on the mass.

**A failure with real consequences.** For $Z_1 Z_2+Z_2 Z_3$ the end contrast vanishes forever, although both links have order one. Adding $X_2$ gives order three at distance two. Thus passive order can even violate the triangle inequality. Chains of three and four pure $ZZ$ links of unit strength, with tracial hidden sites, give identical endpoint histories under arbitrary endpoint interventions. Hidden $Z$ labels are conserved, the two endpoint neighbours are independently uniform in either chain, and hidden-only phases cancel within each classical sector. Compare [R366](../Draft-R366/Access.md) for a functioning hidden channel with ambiguous length and for recovery with additional controls. The rank assumption here is sufficient and testable in a supplied model. An endpoint fit cannot by itself certify it.

## 4. Removing clock labels

Let $f_a(s)$ be the ordinary probability that two readings of $F_a$ differ across a single wait $s$. It satisfies

```math
f_a(s)=\alpha_a s^2+O(s^4),\qquad
\alpha_a=\|LF_a\|_2^2/4
```

by the autocorrelation formula. Finite order to any partner implies $\alpha_a>0$. Calibrate the two waits separately by repeated local trials. No numerical time value or equality between the waits is required. For $x=\sqrt{f_a(s)f_a(t)}$,
$$
r=\lim_{s,t\downarrow0}\frac{\log|\Delta_{ab}(s,t)|}{\log x},
\quad K_{ab}=\lim_{s,t\downarrow0}\frac{|\Delta_{ab}(s,t)|}{x^r}
=\frac{\Gamma_{ab}}{(r!)^2\alpha_a^r}.
$$
Hence
$$
\frac{\alpha_a}{\alpha_b}=\left(\frac{K_{ba}}{K_{ab}}\right)^{1/r}. \tag{4}
$$
These are squared intrinsic rates. The ratio of the rates of $\sqrt{f}$ at short times is $\sqrt{\alpha_a/\alpha_b}$. This does not calibrate an arbitrary nonlinear external display. Each observer can run its own schedule. Ratios propagate over any connected network of finite orders. Their products around loops must be one. The common rate unit and all time origins remain free. This result requires actual short waits, since an accidental long-time return can also make $x$ small. For fixed delays the same two whole copies suffice in each trial. On the three-site isotropic example with couplings 1 and 2, $r=2$, $\Gamma=192$, $\alpha_a=3$, $\alpha_b=12$, and the predicted $K$ values are $16/3$ and $1/3$.

**Correlated jitter.** A random pair $`0<S,T\le\epsilon`$ is common to parallel trials. The schedule is drawn independently of preparation and setting choices. Conditional on the waits, each trial follows the stated measurement law, with independent replicas. Its joint law may change arbitrarily as $\epsilon\downarrow0$. Randomly run either contrast setting with equal probability and score twice the outer sign product times $+1$ for skip or $-1$ for measure. Two conditionally independent pairs on the same schedule give a product with expectation $A=\mathbb E\Delta_{ab}(S,T)^2$. Separately, $2m$ independent pairs on that shared schedule give the probability $M_m=\mathbb E[(f_a(S) f_a(T))^m]$ that $m$ pairs disagree across each of the two waits. Use the same schedule law in both experiments. Then

```math
A/M_m\longrightarrow
\begin{cases}
0&m<r,\\
K_{ab}^2&m=r,\\
+\infty&m>r.
\end{cases}
```

The expansions are uniform and $\mathbb E[(ST)^{2j+2}]\le\epsilon^4\mathbb E[(ST)^{2j}]$. Estimating $M_m$ this way requires $4m$ copies. Replacing the joint moment by separate averages can introduce an unbounded bias. The calculation illustrates this for the unsquared order-two contrast and waits $S=T$ equal to $1/n$ with probability $1/n$ and $1/n^2$ otherwise. The estimate using separate mean mismatch rates inflates the leading coefficient by a factor asymptotic to $n$.

## 5. Recovering an entire hidden tree

Assume a finite tree with every leaf labelled and accessible, all interior sites hidden. There are at least two leaves. With the rank condition above the pair orders give its complete leaf distance table. This determines even the number of hidden sites along each branch. For a direct construction, for every pair $a,b$ list each integer position $j=0,\ldots,d_{ab}$ along their path. A third leaf $c$ meets that path at projection coordinate $p=(d_{ac}+d_{ab}-d_{bc})/2$ and height $d_{ac}-p$. Thus the distance from position $j$ to $c$ equals $d_{ac}-p+|j-p|$. Identify positions with the same vector of distances to all leaves. Every vertex occurs and different vertices are separated by some leaf beyond one of them. Consecutive positions give exactly the tree edges. This uses the tree premise. Other graph models could yield the same leaf table.

Now restrict the couplings to

```math
H=\sum_{e=uv} g_e\,\sigma_u^\top O_e\sigma_v ,
\qquad O_e\in SO(3),\quad g_e\ne0,
```

with no local fields. On a tree choose frames successively from a root to remove all $O_e$. The common rotation of a site's two copies preserves its exchange measurement. The three axes are internal Pauli labels. No position in three-dimensional space has been assigned.

Along a path of $d$ edges (3) gives $C=8^d I\prod_e g_e^2$. For $d\ge2$,
$$
\Gamma_{ab}=\frac34 8^d\prod_{e\in a\leadsto b}g_e^2 .
$$
Double this at $d=1$. Thus (4) recovers **all leaf path products** in a chosen common unit.

For the remaining steps suppose that local duration ratios can be obtained, for example by the exact dense [R389 replay conditions](../Draft-R389/Time.md) on each nonconstant leaf comparison. These are extra assumptions beyond a supply of unlabelled short waits. The choice of local duration unit is fixed by the inferred $\alpha_a$ through the local small-wait limit. The two-sign autocorrelation at a leaf is
$$
1-2 f_a(t)=\frac{1+3\lambda_a(t)^2}{4},
\qquad
\lambda_a(t)=\langle X_a,e^{tD}X_a\rangle .
$$
Indeed the projection of the three evolved Pauli operators onto the original local Pauli space commutes with every common rotation, so is scalar, and the swap expansion squares its coefficients. The branch $\lambda_a(0)=1$ therefore determines every moment $`\mu_m(a)=(-1)^m\lambda_a^{(2m)}(0)=\|D^m X_a\|_2^2`$. In particular $\alpha_a=3g_e^2$ for the incident edge.

**Uniform sign, including hidden chains.** Suppose all couplings have one common sign. Reconstruct their magnitudes by successively removing a pendant edge from the tree of still unknown edges. For each such edge choose an original leaf $a$ on its already learned side. That edge is the unique closest unknown edge, reaching depth $m$ from $a$. Compute $\mu_m^{\rm known}(a)$ from the already determined terms alone, choosing a common positive sign. This is invariant under reversal of all signs. The only additional word in the bracket expansion at step $m$ must follow the unique path to the far end of the edge. Its resulting support is orthogonal to the known terms, which cannot reach that end. By isotropy, a single input axis gives a third of the summed squared norm in (3), so
$$
\mu_m(a)-\mu_m^{\rm known}(a)=8^m\prod_{e\ {\rm on\ this\ path}}g_e^2.
$$
All factors except one are known. Repeat until no edge remains. This needs no genericity assumption.

**Mixed signs and no hidden degree-two vertices.** Here the path products alone give every magnitude. Take logarithms of the squared magnitudes. A pendant log weight equals half the sum of its distances in this log table to two leaves in different other branches at the parent, less half the distance between them. For an internal edge choose two leaves on each side from distinct branches at its ends. Add two cross distances covering the four leaves, subtract the two same-side distances and divide by two. These formulas use additivity even if some log weights are negative. The single-edge case follows directly.

Every relative sign is also determined for generic magnitudes. Take two sign assignments differing on the relative sign of adjacent edges. Choose a leaf $a$ so that a path of length $m$ ends with those two edges in succession. This is possible by extending backwards to any leaf on the first edge's side. Enumerate path couplings $g_1,\ldots,g_m$. In the polynomial $\mu_{m+1}(a)$ the monomial
$$
g_1^2\cdots g_{m-2}^2g_{m-1}^3g_m^3
$$
has coefficient $-512\cdot8^{m-2}$. To see this set all off-path couplings to zero. In $(-1)^k\langle X_a,D^{2k}X_a\rangle$, a term with the first edge exactly twice must use it first and last. By skew adjointness the remaining moment is on the next site, weighted by the two orthogonal old-site Pauli factors from the first bracket, each of magnitude two. Thus extracting the quadratic coefficient drops one edge, lowers $k$ by one and multiplies by eight. On the final two edges with weights $x,y$, expanding three brackets with $-i[X,Y]=2Z$ and cyclic permutations gives
$$
\mu_3=2048x^6+3328x^4y^2-512x^3y^3+1024x^2y^4 .
$$
The [exact script](rangecheck.py) also isolates the mixed cubic coefficient by finite differences. The two sign choices therefore differ by a nonzero moment polynomial. Only a finite union of proper polynomial zero sets is excluded. Equal relative signs on all adjacent pairs leave precisely a common reversal.

The common sign ambiguity is physical. In the aligned frames $H$ is real, as are all exchange projectors. Reversing $H$ complex conjugates every experiment with a tracial preparation and only these readings, leaving every history probability unchanged. Yet a single positive bond has a nondegenerate ground state and the reversed bond has a threefold ground state. A further preparation or observation rule is required to choose between them.

## 6. Scope and related work

The [script](rangecheck.py) checks the coefficient by independent single-copy and doubled Pauli calculations, tests signed trees, and computes the unequal-wait example directly from the projectors. These are synthetic checks. The tree inversion relies on exact short-time data. Small high-order coefficients, the cost of fresh replicas and imperfect knowledge of elapsed intervals can make estimation impractical.

The method combines the [forward interruption experiment](../Draft-R370/Record.md) with local exchanges and an onset calculation. For related work see [operator growth on interaction graphs](https://arxiv.org/abs/1905.03682), [Bell-state probes of scrambling](https://arxiv.org/abs/2006.15093), [indirect Hamiltonian identification through a gateway](https://arxiv.org/abs/0903.0612) and [recovery of trees from pair distances](https://arxiv.org/abs/math/0403508). The assumptions and observed quantities differ. No priority claim is made.

Here geometry means the graph an internal observer can infer under specified interaction rules. A physical metric, a universal finite signal cone and the origin of the tensor factors remain open. No measurement of the external universe or formal verification is claimed.
