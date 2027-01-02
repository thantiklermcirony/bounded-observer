# How much reference space does a parallel order test need?

**R563 · Finite linear algebra · Written proof for review**  
[Exact finite checks](reference.py) · [Transcript](reference.txt)

Two arbitrary unknown complex $q$-dimensional unitaries $U,V$ are each used once, in parallel, with $q\ge2$. A joint input passes through $U\otimes V\otimes I_h$ and one joint measurement follows. The untouched reference has dimension $h$, including any retained source record. No intermediate gate or control of the order is available. A click must have probability zero on every commuting pair. A **universal** test must also have strictly positive click probability on every noncommuting pair. No uniform positive lower bound is claimed.

| Task | Exact minimum $h$ |
|---|---:|
| Nonzero sensitivity somewhere | $2(q-1)$ |
| Universal, one fixed pure input | $q^2-1$ |
| Universal, arbitrary density matrix, no outside label | $\min(2q,q^2-1)$ |
| Universal, settings selected and supplied externally to both ends | $2(q-1)$ per setting, plus the external record |

The difference between a pure and a mixed input is material. A source may discard its preparation label. The detector still has to be the same for all resulting input components.

## 1. Every click amplitude tests a commutator

Absorb fixed gates into the preparation and measurement. Write the density matrix and the click effect as sums of outer products of possibly unnormalized vectors indexed by $i$ and $j$ respectively. The probability is a sum of squared moduli of amplitudes $f_{ji}(U,V)$, complex bilinear in the two matrices. Thus every amplitude vanishes on all commuting unitaries.

For a single such $f$, fix an arbitrary orthonormal basis. Pairs of diagonal unitaries in it commute and diagonal unitaries linearly span the diagonal algebra. Hence $f(X,X)=f(X,X^2)=0$ for Hermitian $X$ by diagonalization. Both polynomial identities extend to every matrix by taking complex coordinates in a real basis of Hermitian matrices. Polarization gives alternation and

$$
\sum_{\rm cyclic} f(X,YZ+ZY)=0.
$$

Substitute $X=E_{ij},Y=E_{kl},Z=E_{aa}$ to obtain

$$
(\delta_{ka}+\delta_{la}-\delta_{ia}-\delta_{ja})f(E_{ij},E_{kl})
=\delta_{jk} f(E_{il},E_{aa})+\delta_{li} f(E_{kj},E_{aa}).
$$

When $j\ne k$ and $l\ne i$, the value vanishes by choosing $a$ where the multiplicities differ, or by alternation for identical units. When $j=k$ and $i\ne l$, take $a=l$ to get $f(E_{ij},E_{jl})=f(E_{il},E_{ll})$. Alternation handles the other orientation. For reverse pairs $c_{ij}=f(E_{ij},E_{ji})$, the cyclic identity on $E_{ij},E_{jk},E_{ki}$ gives $c_{ij}+c_{jk}+c_{ki}=0$ for distinct indices. Thus $c_{ij}=d_i-d_j$, also for $q=2$. Taking $M_{li}=f(E_{il},E_{ll})$ off diagonal and $M_{ii}=d_i$ proves

```math
f(U,V)=\mathrm{tr}\, M[U,V].
```

Only the class of $M$ modulo scalar matrices matters.

This factorization belongs to the literature on [zero Lie product determined algebras](https://arxiv.org/abs/1610.03638). The finite proof above begins with commuting unitaries. We make no priority claim.

## 2. A rank budget for all amplitudes together

Put $D_M=M\otimes I-I\otimes M$ and let $S$ flip the two tensor factors. The coefficient of $U_{ab}V_{cd}$ in the trace formula is $\delta_{bc}M_{da}-\delta_{da}M_{bc}$. In rows $(a,c)$ and columns $(b,d)$ this is the matrix $D_{M^T} S$. Remove the common input flip, and write $N_{ji}=M_{ji}^T$ where the subscript labels an amplitude. Then the entire block matrix

```math
L=[D_{N_{ji}}]_{j,i}
```

has rank at most $h$. Indeed each coefficient block before removing the flip is the conjugate detector vector reshaped into $q^2$ rows and $h$ columns times the transposed source vector reshaped into $h$ rows and $q^2$ columns. These factors stack vertically and horizontally. Conversely any rank factorization supplies just such detector and source vectors. Normalize the source ensemble by one common positive factor and scale the sum of detector outer products to be at most identity. These scalings preserve every zero. A single block column means a pure input. Universality is equivalent to the absence of a nonzero unitary commutator $C$ satisfying $\mathrm{tr}(N_{ji}C)=0$ for all $j,i$, since transposition preserves the class of commutators by reversing the factors.

For nonscalar $N$ choose $x,Nx$ independent. The images under $D_N$ of $x\otimes\mathbb C^q$ and $\mathbb C^q\otimes x$ each have dimension $q$ by projection modulo $x$ in the corresponding factor. Their intersection lies in $W\otimes W$ for $W=\mathrm{span}(x,Nx)$. Membership of $D_N(x\otimes w)$ there requires $w\in W$, so the intersection has dimension at most two. Thus $`\mathrm{rank}\,D_N\ge2q-2`$. A single matrix unit attains equality as shown in section 4.

A useful obstruction will recur. If the compressions of all the $N$ to some plane lie in a complex space of dimension at most two containing the identity, a nonzero traceless Hermitian matrix on that plane annihilates all of them under the trace pairing. Indeed three real parameters face at most two real constraints. Up to scaling this matrix is a commutator of unitaries. In its eigenbasis use the two Pauli matrices $X,Y$ with $[X,Y]=2iZ$, extending both by identity.

## 3. One pure input requires exactly $q^2-1$

For one block column the common kernel of the $D_N$ identifies, by row-wise vectorization, with

```math
K=\{B: NB=BN^T\ \text{for all }N\}.
```

It is closed under transpose. We show that $\dim K\ge2$ prevents universality. Throughout, unitary changes of basis act by similarity on $N$ and congruence on $B$.

**Skew part.** If $K$ contains a nonzero skew matrix $B$, take a unit vector $e$ with $BB^\dagger e=t^2e$, $t>0$. Then $u=B\bar e/t$ is unit and orthogonal to $e$, and $B\bar u=-te$. This isolates a two-dimensional skew block by unitary congruence. On this plane $NB=BN^T$ forces every compression of $N$ to be scalar. The plane obstruction applies.

**Symmetric part.** Otherwise every $B$ is symmetric. Each image is invariant under every $N$. Let $r$ be the largest rank in $K$. Rank one alone is impossible since two independent symmetric rank-one matrices have a rank-two sum.

If $2\le r\le q-2$, take an image $W$ of dimension $r$. Choose orthonormal $e_1,e_3$ in $W^\perp$ and $e_2,e_4$ in $W$. The commutator of the diagonal signs $(+,-,-,+)$ and the cyclic shift $1\to2\to3\to4\to1$, both extended by identity, only sends $e_1$ to a multiple of $e_2$ and $e_3$ to a multiple of $e_4$. Its trace pairing with every $N$ vanishes by invariance.

There remain $r=q-1$ or $q$. Choose two independent rank-$`r`$ matrices $B,C$ in $K$, perturbing a maximum-rank one along an independent direction by a sufficiently small nonzero amount. For two distinct hyperplane images each $N^\dagger$ preserves the two normal lines. On their span all adjoints are diagonal in the same possibly oblique basis. The plane obstruction applies.

For equal images $W$, the symmetric matrices in an adapted orthonormal basis have only the invertible leading blocks $B_W,C_W$. The relations imply that every $`N|_W`$ commutes with the nonscalar $A=C_W B_W^{-1}$. Choose a unit vector $z$ in $W$ with $`\|Az\|=\|A^\dagger z\|`$ and $Az$ noncollinear with $z$. Indeed an orthonormal Fourier transform of an eigenbasis of the traceless Hermitian matrix $A^\dagger A-AA^\dagger$ gives zero expectation on each basis vector. If all are eigenvectors of $A$, mix two with different eigenvalues.

Write $P=zz^\dagger$, $u=(I-P)Az$, $v=(I-P)A^\dagger z$. The two vectors have the same positive length $t$. Choose a unitary $V$ on $W$ carrying $z$ to $u/t$ and $v/t$ to $z$. These are orthonormal pairs. Then

$$
[I-2P,V]=2(uz^\dagger-zv^\dagger)/t=2[A,P]/t.
$$

Extending the unitaries by identity gives a nonzero commutator annihilated by all $N$ by cyclicity of trace. This completes the obstruction, so universal tests require $\dim K\le1$.

For attainment take a basis of all $N$ preserving the line of the first coordinate. Their $D_N$ annihilate $e_1\otimes e_1$. Their trace annihilator consists of matrices supported on the first row off its diagonal, of rank at most one. A nonzero unitary commutator cannot have rank one since $`[U,V]\,(VU)^\dagger`$ is a determinant-one unitary minus identity. A unitary with all but one eigenvalue equal to one and determinant one is identity. Hence this choice is universal and its rank is exactly $q^2-1$.

## 4. Mixed inputs can lower the cost

For $q\ge3$ suppose $h<2q$. We first identify every nonzero block. The kernel dimension of $D_N$ equals the dimension of the commutant of $N$, since $N^T$ is similar to $N$ by reversing Jordan chains. Write $a_{\lambda,k}$ for the number of Jordan blocks of eigenvalue $\lambda$ of size at least $k$. The commutant dimension is

$$
\sum_{\lambda,k} a_{\lambda,k}^2,\qquad \sum_{\lambda,k} a_{\lambda,k}=q.
$$

Indeed different eigenvalues do not intertwine, and between chains of the same eigenvalue and lengths $m,n$ an intertwiner is determined by the image of a cyclic vector in the kernel of the $`m`$th power of the nilpotent part of the target, of dimension $\min(m,n)$. Count this minimum by levels.

If every count is at most $q-2$, the sum of squares is at most $q(q-2)$, impossible for a block of rank below $2q$. A nonscalar $N$ must therefore have an eigenspace of dimension $q-1$. Subtracting a scalar gives a rank-one matrix $uv^T$ and $`\mathrm{rank}\,D_N=2q-2`$. This rank-one representative is unique for $q\ge3$, as a difference of two rank-one matrices cannot have rank $q$.

**Shared lines.** In a fixed block row $j$ all nonzero representatives have the same column line. Indeed the image of $D_{uv^T}$ lies in

$$
u\otimes\mathbb C^q+\mathbb C^q\otimes u.
$$

For independent $u,u'$ these containers intersect in dimension two, as seen in a basis starting with $u,u'$. The combined image would therefore have dimension at least $4q-6\ge2q$. By transposition the same assertion holds for row lines in a fixed block column $i$. Discarding zero rows and columns we can write the representatives as $c_{ji}u_jv_i^T$.

If all $u_j$ are proportional, a nonzero Pauli commutator supported on the orthogonal complement of that line goes undetected. Likewise if all $v_i$ are proportional, use a plane in the kernel of the common row functional. Thus both families must vary.

Take two independent column directions $u_j,u_k$ and add their block rows. This new row has rank at most $h$ and the same shared-line argument applies to its representatives $(c_{ji}u_j+c_{ki}u_k)v_i^T$. Hence the two coefficient rows are proportional. Comparing with an independent direction handles proportional $u$'s too. All coefficient rows are proportional and there are no zero columns. Absorb the scalar factors into the vectors. Now $`L=[D_{u_jv_i^T}]_{j,i}`$.

**Contradiction.** The action of this block matrix factors through two copies of $\mathbb C^q$. For input tensors $w_i$ form

$$
a=\sum_i(v_i^T\otimes I)w_i,\qquad
b=\sum_i(I\otimes v_i^T)w_i.
$$

The output at $j$ is $u_j\otimes a-b\otimes u_j$. This output map is injective because vanishing forces $a,b$ each proportional to every $u_j$. The input map is surjective, since the transpose kernel would similarly require vectors $c,d$ with $v_i\otimes c+d\otimes v_i=0$ for all $i$. Consequently $L$ has rank $2q$, a contradiction.

For attainment, let $i,j$ range from 1 to $q$ and use $u_j=e_j$, $v_i=e_i$. This same factorization has rank $2q$ and all matrix units are tested. It gives a mixed source with no accessible label and one fixed click effect by section 2. The pure construction also remains available.

Here is the normalized test explicitly. Label a reference basis by a bit and a $q$-valued index. Use the uniform mixture of the $q$ states $\psi_i$ and the projector onto the span of the $q$ states $\phi_j$, where

$$
|\psi_i\rangle=\frac{1}{\sqrt{2q}}\sum_k
\bigl(|k,i\rangle |0,k\rangle+|i,k\rangle |1,k\rangle\bigr),
$$

$$
|\phi_j\rangle=\frac{1}{\sqrt{2q}}\sum_k
\bigl(|j,k\rangle |0,k\rangle-|k,j\rangle |1,k\rangle\bigr).
$$

Each family is orthonormal. Direct contraction gives

```math
\langle\phi_j|(U\otimes V\otimes I)|\psi_i\rangle
=\frac{[U,V]_{ji}}{2q},\qquad
p_{\rm click}=\frac{\|[U,V]\|_F^2}{4q^3}.
```

The detector receives no separate record of the preparation index $i$.

**Two levels.** For $q=2$, $h=2$ would give every nonzero block rank two. Pick a nonzero pivot block in the rank factorization $L_{ji}=Y_j X_i$. The pivot factors have full column and row rank respectively. Hence after removing zero factor rows and columns, every block is nonzero and has rank two. For fixed $i$ their kernels coincide. For fixed $j$ their images coincide. Two nonscalar two-by-two matrices whose $D$'s have equal kernels are proportional modulo scalars. Indeed $x\otimes x$ detects exactly the eigenvectors. Two eigenlines determine diagonal matrices modulo scalars up to scale. For a single eigenline, in a basis starting with that line both matrices are scalar plus a multiple of $E_{12}$. Apply the same reasoning to transposes for equal images. All blocks therefore test one direction and miss a Pauli commutator by the plane obstruction. The pure construction gives $h=3$.

## 5. What a retained choice costs

Any one nonzero matrix unit gives a click for some noncommuting unitaries. For example choose an off-diagonal unit and use a diagonal sign and the swap on its two coordinates. A finite random choice over the $q^2$ units, each with positive probability, is universal if both ends are supplied the setting. Each individual test needs exactly $2(q-1)$ reference dimensions by the preceding rank calculation, also for a matrix unit at $q=2$.

This last protocol assumes an additional setting record with $q^2$ possible values, or $\lceil\log_2(q^2)\rceil$ classical bits in a fixed-length encoding. If carried untouched alongside the per-setting reference, orthogonal setting sectors in that construction have total dimension $`q^2\,2(q-1)`$. This is a cost of that implementation, not a minimum for stored records. Any retained accessible record counted inside $h$ is already covered by the fixed joint measurement model. An independently chosen detector setting with no source correlation can simply be averaged into the effect.

These statements concern ideal zero-error amplitudes and exact parallel access. They supply no positive sensitivity threshold in noise, and do not bound experiments with adaptive gates or sequential queries.
