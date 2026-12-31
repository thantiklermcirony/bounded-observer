# The dimension cost of losing a timestamp

**Daniel John Murray · Bounded Observer · R480 · Research draft · 31 December 2026**

[Guide](README.md) · [Physical example](Cut.md) · [Turning source](Turn.md) · [Exact rank tests](dimension.py)

## Question

A logical state of dimension $d\ge2$ is encoded by an isometry $V:\mathbb C^d\to\mathbb C^D$. It evolves under one known unitary $U$. At readout its age is one of $N$ consecutive ticks, all with positive probability. The window is known and the actual tick is unavailable. We may act on the **whole** final $D$-dimensional system. No time register or copy of the input is available.

What is the largest window that still permits a perfect recovery with a success flag? A success must restore every input, including entanglement with an external reference. The target is one unknown copy. Reconstructing an initial density matrix from many independent preparations is a different problem.

## 1. Result

For a generic choice of spectrum and encoding, exact recovery with nonzero probability is possible precisely when
$$
                   (d^2-1)N < dD .
$$
For a qubit this holds for **any fixed unitary with distinct eigenvalues**, for generic encodings. Here generic means outside the rank exceptions defined by finitely many polynomial minors, hence with probability one under a smooth distribution on the indicated choices. There is no assertion of a positive uniform lower bound on the success probability.

| Task for a qubit, distinct eigenvalues | Largest number of consecutive possible ages |
|---|---:|
| Certain exact recovery, best choice of step and encoding | $\lfloor D/2\rfloor$ |
| Heralded exact recovery, generic encoding at any such step | $\lfloor(2D-1)/3\rfloor$ |
| Heralded exact recovery, best choice of encoding at any such step | $D-1$ |

In dimension 20 the three numbers are 10, 13 and 19. These are distinct questions. A specific apparatus need not realize the best design. [The R480 walk](Cut.md) realizes the middle boundary for three explicit launches. Its step is structured and its ranks were calculated directly.

## 2. The rank test for an actual experiment

Absorb the known window start by applying the inverse of its known power at the output. Put $V_t=U^t V$ for $`0\le t<N`$. Let the recovery operation on success have Kraus operators $K_b:\mathbb C^D\to\mathbb C^d$. Its composite with the random-age channel has Kraus operators $\sqrt{p_t}K_bV_t$. A positive multiple of the identity channel has a rank-one Choi matrix, so every contributing operator must be proportional to the identity. Conversely, if one matrix $K$ satisfies

```math
 K V_t=\gamma_t I_d \quad(0\le t<N),\qquad \gamma\ne0,
```

scale it to a contraction and take it as one successful Kraus operator. This gives a nonzero success probability for all inputs. This is a fixed-encoding application of the probabilistic correction criterion in [On the Probabilistic Quantum Error Correction](https://arxiv.org/abs/2206.05232), Theorem 1. For deterministic correction see [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034).

Let $r$ be the rank of the concatenated launch matrix $[V_0\ \cdots\ V_{N-1}]$. Let $h$ be the rank of the linear constraints that remove all nonscalar parts of the matrices $K V_t$. The solution space has dimension $dD-h$. Those solutions for which all products are zero have dimension $d(D-r)$, as every row then annihilates the launch span. Thus the dimension of the attainable coefficient lists, before scaling to a contraction, is
$$
                         g=dr-h .
$$
This is an exact test for any step and any encoding. Recovery is possible iff $g>0$. It does not require a simple spectrum. Neither the probabilities nor a common shift of the window change the test. The probabilities affect the optimum once recovery is possible.

For a qubit write $V_t=[a_t\ b_t]$, $K$ with rows $u,v$. The three constraints are $u b_t=0$, $v a_t=0$ and $u a_t-v b_t=0$. Stack the corresponding columns to form

```math
 H_t=\begin{pmatrix} b_t&0&a_t\\0&a_t&-b_t\end{pmatrix},\qquad
 h=\mathrm{rank}[H_0\ \cdots\ H_{N-1}].
```

All ranks are complex ranks. Right multiplying the launch by any invertible logical matrix preserves $r,h$ because the candidate inverse is transformed by the inverse matrix on the left, conjugating each product. In particular arbitrary full-rank launch columns may be orthonormalized after finding rank witnesses.

## 3. Qubits at any prescribed distinct phases

Work in the eigenbasis of $U$ with eigenvalues $z_i$. We prove that generically
$$
              r=\min(2N,D),\qquad h=\min(3N,2D).
$$
Each entry of the two matrices is polynomial in the launch entries. To obtain each generic rank it suffices to exhibit a launch attaining it. Different witnesses suffice, because the product of two nonzero polynomials is nonzero.

For $r$, split the $D$ rows as evenly as possible between $(1,0)$ and $(0,1)$. The two Vandermonde blocks have full possible rank, giving the first formula. For $h$, write the launch row at eigenvalue $z_i$ as $(a_i,b_i)$. A column dependency of the stacked $H$ is a triple of polynomials $f,g_1,h_1$ of degree below $N$ satisfying
$$
 b_i f(z_i)+a_i h_1(z_i)=0,\qquad a_i g_1(z_i)-b_i h_1(z_i)=0.
$$
The allowed triples of values at that point lie on the line generated by $(-a_i^2,b_i^2,a_i b_i)$. Divide the rows as evenly as possible among $(1,0),(0,1),(1,1)$. Their three lines give a basis. If a group has size $D_j$, its polynomial component must vanish at the $D-D_j$ other points. That leaves $\max(0,N-D+D_j)$ free coefficients, by distinctness. The three sizes differ by at most one. The sum of these dimensions is $\max(0,3N-2D)$, proving the second rank formula, including $D=2$.

Substitution gives $g=\min(N,\max(0,2D-3N))$. This holds simultaneously for all window sizes for generic launches. Only $N\le D$ need be considered since a successful inverse on a longer window also works on any shorter consecutive subwindow containing a nonzero amplitude. Its start can be absorbed into the recovery by a power of $U$.

## 4. Generic spectra in any logical dimension

The general result is $r=\min(dN,D)$ and $h=\min((d^2-1)N,dD)$ generically. Here the spectrum is allowed to vary. The proof needs actual rank witnesses because all the powers come from **one** unitary.

A relation among the columns defining $r$ is a vector polynomial $f(z)$ of degree below $N$ with $v_i f(z_i)=0$, where $v_i$ is row $i$ of the launch. For $h$, use the nondegenerate trace pairing against all trace-zero $d$ by $d$ matrices to remove the scalar part. The dual constraint sends a matrix polynomial $F(z)$ of degree below $N$ with identically zero trace to the list $v_i F(z_i)$. Indeed the pairing of $K V_t$ with a trace-zero coefficient $F_t$ is $\mathrm{Tr}(K V_t F_t)$. Consequently the dependency dimension for $h$ is the dimension of such $F$ with every column a relation for $r$.

Choose positive integers $k_1,\ldots,k_d$ summing to $D$ and differing by at most one. Form a generic square polynomial matrix $P(z)$ with column degrees $k_j$. Require its leading column vectors to be independent and its determinant to have $D$ distinct nonzero roots $z_i$. These are nonempty polynomial open conditions, witnessed by a diagonal matrix with disjoint simple root sets. At each root the matrix has rank exactly $d-1$, since a larger drop would also annihilate the determinant derivative. Take $v_i$ to span the left nullspace.

Every vector relation is uniquely $P(z)u(z)$ with $u$ polynomial. Indeed $\mathrm{adj}(P)f$ vanishes at all the simple roots by the left-kernel condition, so division by $\det P$ is exact. Independence of leading columns prevents cancellation at the highest degree. Thus $u_j$ has $\ell_j=\max(0,N-k_j)$ available coefficients. The relation space has dimension $L=\sum_j\ell_j=\max(0,dN-D)$, as required for $r$. Taking $N=1$ also shows the launch has full column rank.

Before requiring zero trace there are $dL$ free coefficients for $F$. The trace map has image spanned by
$$
             z^a P_{ij}(z),\qquad 0\le a<\ell_j,\quad 1\le i\le d.
$$
Generically this span has dimension $\min(N,dL)$. To see this, choose a monomial for each active entry. It supplies an interval of $\ell_j$ consecutive powers, with first exponent anywhere from $0$ to $N-\ell_j=k_j$. Place the intervals consecutively until the powers are exhausted or an interval would go past $N-1$. In that case end the interval at $N-1$ to cover all remaining powers. This witnesses a nonzero maximal minor. The witness need not itself have a simple determinant. The product of the nonzero polynomial conditions on the entries is nonzero, so some $P$ satisfies all of them together.

The dependency dimension is $dL-\min(N,dL)=\max(0,(d^2-1)N-dD)$. This proves the asserted rank of $h$ for one complex spectral witness. To return to unitaries, the rank minors are polynomials in the eigenvalues and the launch entries. A nonzero polynomial cannot vanish on the whole product of unit circles in its spectral variables and all complex launch entries. Fix all but one variable in turn and use the one-variable root bound. The same argument with integration shows the exceptional set has measure zero. Orthonormalizing the launch preserves both ranks. This establishes the generic theorem on physical unitaries.

## 5. What a deliberate design can do

**Certain recovery.** For the fixed encoding the deterministic correction condition is $V_s^\dagger V_t=c_{st}I_d$. The launch Gram matrix therefore has rank $`d\,\mathrm{rank}\, c`$. With distinct phases and $m$ occupied eigenvectors, $c$ is a Vandermonde Gram matrix weighted by the positive squared row lengths divided by $d$. Its rank is $\min(N,m)$. The launches live in an $m$-dimensional space, hence $dN\le m\le D$. The bound can be reached for a cyclic shift on $D$ sites by choosing $d$ starting sites separated by $N$ sites, with $dN\le D$. The time translates have disjoint supports and preserve the encoded amplitudes. At generic qubit launches even two ticks fail the deterministic condition because $V^\dagger U V$ is generically nonscalar. Two distinct eigenvectors as launch columns witness that failure.

**Heralded recovery for a designed qubit.** At $N=D$ the first $D$ powers span all spectral projectors by interpolation. Each product $K P_i V$ would then be scalar, hence zero since $P_i$ has rank one. This excludes any success. Conversely at $N=D-1$, choose a nonzero list $c_i$ with $\sum_i c_i z_i^t=0$ for $`0\le t<D-1`$. All entries are nonzero by the Vandermonde minors. Encode the first logical basis vector on eigenvector one, the second uniformly on the other $D-1$ eigenvectors. Choose the first column of $K$ to be $(c_1,0)^T$, and every other column $`(0,-\sqrt{D-1}\,c_i)^T`$. Then $K V_t=c_1 z_1^t I_2$ throughout that window. Scale to a contraction. This yields positive probability even at the last admissible width.

**Why the hypotheses matter.** A repeated eigenvalue with a $d$-dimensional eigenspace permits indefinite perfect storage. A retained copy of the time also allows exact inversion. Neither is part of the simple-spectrum bound. Encoding choices are a physical resource. The generic threshold does not hold for every design and the best design need not be locally implementable.


## 6. A second hidden variable counts like additional times

Suppose a preparation register has $b$ possible independent basis inputs, with $bd\le D$, and the preparation is a full-rank mixture on this register. The label and its purification are inaccessible. Launch by a joint isometry $J:\mathbb C^b\otimes\mathbb C^d\to\mathbb C^D$, and write $J_i$ for its restrictions to the $b$ basis inputs. Choose the register basis to diagonalize its state. Every age and label pair has positive weight. The same Choi test now requires
$$
                K U^t J_i=\gamma_{it} I_d
$$
for every pair and a nonzero list of amplitudes. The generic threshold becomes
$$
                (d^2-1)bN < dD .
$$
As before, for $d=2$ any fixed simple spectrum suffices for the generic-encoding statement.

**Proof.** Replace the $N$ launch matrices by $bN$ matrices. The maximum possible ranks from Section 4 with $N$ replaced by $bN$ are attained in unrestricted complex coordinates by taking $J_i=U^{iN}V$ for $`0\le i<b`$. The resulting matrices give exactly the original sequence of $bN$ powers. This is a polynomial witness only. Its different blocks need not be orthogonal.

The witness works for physical isometries by a separate argument. A holomorphic polynomial in the entries of a rectangular matrix, nonzero somewhere, cannot vanish on every isometry when the rows outnumber or equal the columns. Write its nonzero witness in singular value form $L\mathrm{diag}(s_j)R$ with $L$ isometric and $R$ unitary. The polynomial in the diagonal entries cannot vanish for every choice of independent unit phases, by the one-variable root bound used above. Any such phase choice gives an isometry. Apply this argument to a product of the required maximal minors, which use no complex conjugation of launch entries. For almost-everywhere statements one can equivalently use the fact that the zeros of a nontrivial real analytic function in local coordinates have measure zero on the connected isometry space. This completes the proof.

Knowing the preparation label at recovery would allow a different inverse for each label. With a hidden label the *same* operation must serve all possibilities. A tiny positive second weight can therefore change the exact feasibility boundary discontinuously. The achievable error at a given finite tolerance need not have that discontinuity. For example, using an exact inverse designed for the dominant component gives a failed or contaminated branch of weight at most the total admixture before conditioning on success.

[The spin calculation](Spin.md) proves both thresholds for an explicit physical walk, without replacing the given launch by a generic one. With $d=2,D=20$ the generic pure threshold is 13, and with $b=2$ the mixed threshold is 6.

[Exact tests on sample dimensions](dimension.txt) supplement the proof. The general polynomial and measure arguments are written mathematics. No priority or physical universality claim is made.
