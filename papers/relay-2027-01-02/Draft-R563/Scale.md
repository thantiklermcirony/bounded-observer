# A growing stack escapes scalar collapse

Local mathematical review · Written mathematics · 2 January 2027

The proposed mass scaling diagram described in [the companion analysis](Phase.md) changes the determinant. This matters even for the leading power. I obtain an escape result for the **whole** open stack in [R560](../Draft-R560/Microscopic.md) and a logarithmic collision in the proposed massless proxy. Neither determines the physical dimension or establishes an unbroken internal gauge sector.

## 1. Whole-stack theorem

Use precisely R560, with $r=5$, $b=1/2$, spin size two, one copy of the whole determinant, fixed $q\ge3$, $V_5=I$, product Haar measure and the full six-step action. Set $L/\log_2\beta\to\alpha$. **For every such fixed $q$, $\alpha=1/10$ makes the probability of a fixed open neighborhood of the entire scalar locus tend to zero.** For $q=3$ even $\alpha=41/1000$ works. The residual scale $2^{-L}$ is $\beta^{-\alpha+o(1)}$. R560 proves collapse for $L=o(\log\beta)$, so logarithmic growth suffices to change that conclusion. These are sufficient rates. For three colors [the sharper calculation](Threshold.md) identifies the selected phase and characterizes its critical coefficient. The general case remains open.

The proof uses the [direct matrix](../Draft-R560/reference/stack_holds_it.py) and [sector decomposition](../Draft-R560/Crossover.md). All constants below may depend on fixed $q$. Write $w=|\det W_L|$, $Z(A)=\int_A e^{-\beta S} w$. Natural logarithms are used in exponents.

### Upper bound throughout a fixed scalar neighborhood

At scalar relative doors the two site eigenvalues of $B$ are $b=1/2$, $h=10.5$, each repeated $2q^2$ times, and $C=0$. There are two hands, so $\dim W_L=8Lq^2$. For this bound only, close the shift into a cyclic unitary at scalar doors, giving a comparison matrix $P_L$. Its smallest singular value is at least $1/2$ by Fourier diagonalization, and

$$
|\det P_L|=|(1-b^L)(h^L-1)|^{4q^2}\le h^{4Lq^2}.
$$

Returning to open ends changes rank by at most $8q^2$ and norm by at most one. If every $V_i$ lies within operator distance $\delta$ of some scalar unitary, the additional change $E$ has norm $O(\delta)$ uniformly in $L$, since link terms repeat on the layer diagonal. For sufficiently small $\delta$, $P_L+E$ has inverse norm at most four and determinant modulus at most $|\det P_L|\exp(O(\delta L))$. Restoring the rank correction multiplies this upper bound by at most $5^{8q^2}$ by factoring out $P_L+E$. Thus even near arbitrarily slow collisions the scalar neighborhood $A_\delta$ satisfies

$$
 Z(A_\delta)\ \le\ C\beta^{-(q^2-1)}h^{4Lq^2}\exp(C\delta L).
$$

Here the pure-ring integral bound follows from R560 §3 and [Austing and Wheater](https://arxiv.org/abs/hep-th/0101071). This argument never assumes a uniform inverse for the **open** scalar matrix.

### A competing patch

Partition the $q$ colors as equally as possible into $k=\min(5,q)$ groups $n_a$, indexed by $a=0,\ldots,k-1$. Put $M=\sum n_a^2$, $t=q^2-M$. For $\omega=e^{2\pi i/5}$ take $V_j$ equal to $\omega^{aj}I_{n_a}$ on group $a$, $j=1,\dots,4$. Include $V_5=I$. Allow the four phases of each group to vary in small fixed neighborhoods and allow the joint orthogonal subspaces to rotate. There are $M$ ordered within-group sectors and $t$ ordered cross-group sectors.

* Within a group each determinant is exactly $(bh)^{4L}=5.25^{4L}$. At the center of the patch every cross-group phase sum vanishes by the fifth-root identity. In such a sector $B=5.5I_4$. Let $H=(5.5I_L-S_{\rm open})\otimes I_4$ and $J=I_L\otimes C$. The sector matrix has rows of blocks $(H,J)$ and $(-J^\dagger,H^\dagger)$. Since $H$ commutes with $J$, its determinant is $\det(H^\dagger H+J^\dagger J)\ge|\det H|^2=5.5^{8L}$. Its Hermitian part is at least $4.5I$. All nearby cross sectors therefore have bounded inverse and lose at most $\exp(-C\epsilon L)$ in the product lower bound for phase width $\epsilon$.
* A local tube has $4(M-k)$ traceless within-group coordinates of width $\beta^{-1/4}$ and $3t$ transverse cross-group coordinates of width $\beta^{-1/2}$. To see the dimensions, diagonalize the **group subspaces** of $V_1$ using its separated arcs. Their common rotation uses $t$ coordinates. In that frame $V_1$ is block diagonal and the other three links each have $t$ off-block coordinates. All four links have block phases and traceless block coordinates. The dimensions sum to $t+4k+4(M-k)+3t=4q^2$. The chart has smooth positive density on a sufficiently small patch by spectral projection and local group coordinates. Every ring commutator is $O(\beta^{-1/2})$ by expansion, since block scalars commute with within-group terms and products of two such deviations are already of that order. Thus $\beta S$ is bounded above.
* On the central group-scalar manifold the inverse has norm at most $C2^L$ from the triangular geometric series on the within-group sectors. The tube changes the matrix in norm by $O(\beta^{-1/4})$. For $\alpha<1/4$, the log determinant loss is $O(L2^L\beta^{-1/4})=o(1)$ by factoring out the unperturbed matrix. This includes every hand and every diagonal sector.

Consequently

$$
 Z({\rm tube})\ \ge\ c\beta^{-(M-k)-3t/2}
 (5.25)^{4LM}(5.5)^{8Lt}\exp(-C\epsilon L-o(1)).
$$

### Compare powers

Put $A=4t\log(121/21)-4q^2\log2$ and $B=t/2+1-k$. The log ratio of tube to scalar neighborhood is bounded below by

$$
 LA-B\log\beta-O((\delta+\epsilon)L)-O(1).
$$

Hence any $0<\alpha<1/4$ with $\alpha A>B\log2$ works, by choosing fixed small widths after establishing the strict margin. At $\alpha=1/10$, $`A-10B\log2=3.5393365\ldots\,t-4q^2\log2+10(k-1)\log2`$. For $q\ge5$, balanced sizes give $t\ge4q^2/5-6/5$, leaving a positive coefficient $0.05888\ldots$ on $q^2$ and a positive constant. Direct substitution gives positivity at $q=3,4$. For $q=3$, $A=17.07713609\ldots$, $B=1$, so $A-(1000/41)\log2=0.17110729\ldots>0$.

This last example lies below either proposed heavy-regime boundary $1/12$ or $1/24$ for one or two Weyl species. It refutes **transferring** that chart to the whole stack using residual mass alone. The extensive bulk determinant remains in R560. Dividing out that determinant, keeping only the ends, or replacing the operator by an adjoint Weyl matrix specifies a different ensemble. Escape from simultaneous scalar collapse allows partial clustering and does not establish an extended room.

## 2. A marginal collision in the replacement model

For the proposed massless four-dimensional Weyl proxy at $q=3$, $N_W=2$, the partitions $(3)$ and $(2,1)$ both cost $\beta^{-16}$ by direct substitution. The full integral has a **lower bound $c\beta^{-16}\log\beta$** already near the scalar chart. A constant times $\beta^{-16}$ misses an entire range of scales.

In traceless Hermitian variables rescale $H=\beta^{-1/4}Y$. The four-matrix volume costs $\beta^{-8}$ and the squared modulus of the $16$-dimensional Weyl determinant costs another $\beta^{-8}$. Write $A=\mathrm{diag}(1,1,-2)$, $B=\mathrm{diag}(1,-1,0)$, $X_{ij}=E_{ij}+E_{ji}$, $Y_{ij}=i(E_{ji}-E_{ij})$. A shell around

$$
 (RA,\ X_{12}+X_{13}/R,\ Y_{12}+Y_{13}/R,\ B)
$$

has bounded commutators. Choose the first matrix's isolated eigenspace as the rotating frame. Four orbit directions contribute $R^4$ by the spectral gaps. Four relative block centers vary by order $R$ each, twelve internal traceless two-by-two coordinates by small constants, and the remaining twelve off-block directions by order $1/R$. A fixed fractional shell thus has volume comparable to $R^{-4}$.

For $D=\sum_{\mu=0}^3 \sigma_\mu\otimes [Y_\mu,\cdot]$ with $(\sigma_\mu)=(I,i\sigma_x,i\sigma_y,i\sigma_z)$, multiply rows and columns by $R^{3/2}$ on the relative center, one on the internal block and $R^{-1/2}$ on the off-block. The scaled determinant is $R^{-2}\det D$. The off-block limit has eigenvalues $\pm3$. The internal block is $i$ times spin coupling with eigenvalues $2,-4$ before the factor $i$. The center Schur complement is $`[i\sigma_x,i\sigma_y]\,i=2\sigma_z`$, since the projection of $[X_{13},Y_{13}]$ onto $A$ is $iA$. Thus the limiting determinant modulus is $`3^8\,2^4\,4^2\,4=6718464`$. Direct numerical evaluation gave $6740883.77,6718687.95,6718466.24,6718464.02$ for $R=10,100,1000,10000$. Continuity gives a uniform lower bound on small fractional patches. For the compact sine derivative the scaled operator correction is $O(\beta^{-1/2}R^6)$ by Taylor expansion, uniformly small for $R\le\beta^{1/24}$. Scalar phase factors cancel there. Haar density stays bounded below. Exponential commutators are bounded by the Lie-algebra commutator by twice integrating unitary conjugation. Each disjoint dyadic shell therefore contributes at least a constant times $\beta^{-16}$, proving the logarithmic lower bound.

For one Weyl power the corresponding continuum convergence is closely related to [Austing and Wheater's supersymmetric matrix integral](https://arxiv.org/abs/hep-th/0103159). A second power changes the tail. Also the sine derivative has extra zero modes whenever all phase differences are in $`\{0,\pi\}`$, so distinct clusters alone do not imply intercluster invertibility. Neither issue proves or disproves the proposed even-$`q`$ doublet dominance. That claim still needs a global upper bound over all collision scales for its chosen measure.
