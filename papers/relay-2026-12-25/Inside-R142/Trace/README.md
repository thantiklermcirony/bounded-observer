# A finite test for hidden histories

[Overview](../README.md) · [Exact derivatives](check.py) · [646 graphs](check.txt) · [Finite settings](sample.py) · [Precision costs](sample.txt) · [Lean](RouteTest.lean) · [Reports](RouteTest-log.txt)

Can a reader at one origin detect that two routes to the same place leave different records elsewhere? In this transport model it takes at most **$2R-1$ positive times**, where $R$ is the largest number of hops needed to reach a vertex by a shortest path from the origin. The times can be chosen before learning any internal operations or the size of the memory. The worst-case precision cost is severe.

## 1. Contract

Use a finite connected simple graph with at least one edge, root $o$, strictly positive real symmetric hopping coefficients $w_{uv}$ and real site energies $v_u$. For a prescribed static calibration tune the root energy strictly below every other site energy. Subtract that common scalar so $v_o=0$. Divide all energies by the largest row sum $B$ of this shifted matrix. Below we use the normalized entries and time $\tau=Bt/\hbar$. Call the scalar matrix $A$. Let $b>0$ be the smallest positive entry after normalization. These controls and the scalar reference are known.

Give each vertex an internal space of the same finite dimension. Replace a hop from $u$ to $v$ by $w_{uv}U_{vu}$, where the internal operation is unitary and the reverse operation is its adjoint. Keep all on-site terms scalar. Call this Hamiltonian $H$. The bare scalar model uses the identity for every update. There is no prior embedding or spatial dimension. Quantum amplitudes, the graph, positive bare links and scalar on-site energies are inputs. For a fixed unit vector $\xi$ start at $o$ and observe only

```math
P(\tau)=\| (e^{-i\tau H})_{oo}\xi\|^2.
```

The entire internal space at $o$ counts as returned. Use new preparations for different times. This protocol needs a time reference and a reset. It is an outside calibration of a device whose comparison operates without scheduled gates.

**Agreement criterion.** All walks to any common endpoint give the same transported vector on this preparation if and only if the return probability agrees with its scalar counterpart at the settings below. Vector equality includes phase. A purely relative phase can cause a discrepancy without leaving a decodable record. A successful null test only constrains this preparation.

Choose shortest representative paths from $o$ to each vertex, including the empty path to $o$. Denote their transported vectors by $x_u$. Define

```math
\kappa=\max_{u\sim v} \tfrac12\|U_{vu}x_u-x_v\|^2 .
```

The same maximum is obtained by comparing $\xi$ with its transport around the loops consisting of a representative path, an edge and the reversed representative at the other end. Each length is at most $2R+1$. If all fix $\xi$, each hop carries the local representative to the next one. Induction gives agreement on every walk. The isometry taking $|u\rangle$ to $|u\rangle x_u$ then intertwines $A$ with $H$, proving equality of all position statistics. [Lean](RouteTest.lean) checks the finite-loop implication for arbitrary reversible state maps, including arbitrarily long walks.

## 2. The first visible power is sharp

Put $`a_j=(A^j)_{oo}`$, $`y_j=(H^j)_{oo}\xi`$ and

```math
d_j=a_j-\langle\xi,y_j\rangle
=\tfrac12\sum_{\text{closed walks }p,\ |p|=j}w(p)\|U_p\xi-\xi\|^2.
```

The inner product is real by Hermiticity. Here stays carry their site energy and no internal operation. Expand paths, including reversed walks. Nonnegative weights prevent cancellation. In particular $0\le a_j\le1$, and for the representative loop realizing the maximum at some length $m$ we have $d_m\ge b^m\kappa$.

Insert a stay immediately after the first hop of each positive-weight closed walk of positive length. The map is injective because deleting the second step recovers the walk. The first hop leaves the root, so the extra weight is at least $b$. Hence

```math
d_{j+1}\ge b\,d_j\qquad(j\ge1).
```

Let $m$ now be the **shortest** length giving nonzero deficit. It is at least three and at most $2R+1$. For $`j<m`$, $y_j=a_j\xi$. Also $a_1=0$ and $y_1=0$. In the Taylor series for scalar minus measured return probability the first nonzero derivative is

$$
k=m+(m\bmod 2),\qquad D^{(k)}(0)=2(-1)^{k/2}d_k .
$$

At order $m$ the two endpoint terms cancel when $m$ is odd since the deficit is real. At order $m+1$ the products between orders one and $m$ vanish. Every lower-order pair agrees with the scalar reference. The inserted stay forces $d_{m+1}>0$. This proves the derivative test through **$2R+2$**. On bipartite graphs this improves to $2R$ because the shortest offending walk has no stays and is even. That derivative conclusion needs no strict detuning.

### Why detune?

Start with any real zero-diagonal hopping matrix and put a bit flip $X$ on every edge, with initial bit zero. The resulting Hamiltonian is $A\otimes X$. At each site the even contribution is real in the zero sector and the odd contribution is imaginary in the one sector. Their probabilities add just as in the unmarked model. **Every position at every time agrees**, even though an odd cycle writes a perfectly distinguishable bit.

On a unit cycle of odd length $2R+1$, give all sites except the root energy one in unscaled units. The first discrepancy now occurs at exactly $2R+2$. There are two minimal winding walks, each with $2R$ possible interior stays. The derivative has magnitude $8R$. The [exact check](check.txt) includes nine odd cycles and all connected simple edge-labelled graphs on two through four numbered sites with each possible edge absent, plain or flipping.

Complex bare hopping breaks the inference even after detuning. On a triangle make one edge purely imaginary and attach $X$ to that edge only. In the two eigenchannels of $X$ the Hamiltonians are complex conjugates. Their diagonal spectral measures coincide, including with arbitrary real site potentials. The root probability is unchanged, although going once around the triangle flips the bit. The reference here is itself complex. This is why the positive bare reference matters.

## 3. Finite real times, with a precision bound

Write $D(\tau)=\sum c_k\tau^k$, $L=2R+2$, $M=\max_{4\le k\le L}|c_k|$. We include odd powers since an unresolved internal return can have nonzero odd coefficients. All powers below four vanish.

For two moment orders write $Q_{ij}=a_i a_j-\langle y_i,y_j\rangle$. With $e_j=a_j\xi-y_j$, weighted Cauchy gives $`\|e_j\|^2\le 2a_jd_j`$. Expanding the inner product gives

$$
|Q_{ij}|\le(\sqrt{a_i d_j}+\sqrt{a_j d_i})^2\le2(d_i+d_j).
$$

For even $k$ the two endpoint terms in the derivative contribute $2(-1)^{k/2}d_k$. Bound the remaining terms in absolute value and use $y_1=0$ to get

$$
d_k\le k! M/2+2\sum_{i=2}^{k-2}\binom ki d_i\qquad(4\le k\le L,\ k\ \text{even}).
$$

Define $C_2=0$. In increasing even order set $C_k=k!/2+2\sum_{i=2}^{k-2}\binom ki C_i$ and then $C_{k-1}=C_k/b$. The insertion inequality and induction give $d_j\le C_jM$ for $2\le j\le L$. By extending a maximal witness loop to length $L$ with inserted stays,

$$
M\ge\eta\kappa,\qquad\eta=b^L/C_L.
$$

Now control the unknown tail **relative to the actual discrepancy**. A walk of length $j$ transports the initial vector to within $j\sqrt{2\kappa}$ of the representative at its endpoint by telescoping with unitary norm preservation. Thus $d_j\le j^2\kappa$ and the first bound on $Q_{ij}$ yields $|Q_{ij}|\le (i+j)^2\kappa$. It follows that $|c_k|\le2^k k^2\kappa/k!$. At $0\le\tau\le h\le1$ the tail after degree $L$ is at most $45\kappa h^{L+1}$ since $\sum 2^k k^2/k!=6e^2<45$.

Set $N=L-3=2R-1$. Let $V_{jk}=(j/N)^k$ for $1\le j\le N$, $4\le k\le L$. This is an invertible Vandermonde matrix times a positive row factor. Set $`C=\|V^{-1}\|_\infty`$ using the maximum absolute row sum and choose $h=\eta/(90 C)$. We have $C\ge1$ since any column of $V$ has maximum norm one. Thus $`0<h\le1`$. The scaled coefficients $c_k h^k$ have maximum magnitude at least $h^L M$. Apply the inverse to the vector of sampled values minus its Taylor tails. Rearranging yields

```math
\boxed{\max_{1\le j\le N}|D(hj/N)|\ge\frac{\eta h^L}{2C}\,\kappa.}
```

Consequently one exact zero vector of sampled differences forces agreement on every walk for this input. An upper bound on the actual differences instead bounds $\kappa$. Two paths of total length $p$ ending together differ by at most $p\sqrt{2\kappa}$ in vector norm. No useful conclusion about arbitrarily long paths follows from a fixed nonzero error allowance.

**Feasibility.** The [precision table](sample.txt) makes the bad scaling explicit. These sufficient settings can be useless at ordinary precision. The [spectral alternative](../Probe/README.md) has different costs and a stronger control requirement.

## Relation to prior work

[Unitary-labelled graphs](https://arxiv.org/abs/1605.01718) give a change of basis for consistent circuits. [Cavaleri, D’Angeli and Donno](https://arxiv.org/abs/2001.08490) examine balance via the full represented spectrum and closed walks. [Szigeti et al.](https://arxiv.org/abs/1905.03914) analyze short-time quantum walk asymptotics. Here the target is weaker than global balance and the data are restricted. Only one prepared vector and the root position enter. We give the detuning, counterexamples and a dimension-independent finite real-time schedule under stated assumptions. Priority has not been established.
