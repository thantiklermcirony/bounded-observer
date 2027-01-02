# How many spin halves protect a qubit against any two known losses?

**R565 · Written proof and exact finite certificates**  
[Six-spin frame](six.py) · [Frame values](six.txt) · [Eight-spin construction](Eight.md) · [Larger codes](family.py) · [Counts](family.txt)

**The minimum is eight.** Work inside the collective spin-zero subspace of $n$ tensor qubits. Require an isometric encoding of one unrestricted qubit, including superpositions and entanglement with a reference. The lost pair is flagged by location. We allow a different recovery for each pair. The eight-spin code corrects every pair and leaks information to every triple. No proper subset of those eight spins can be in a singlet for any logical state. The [direct sum of doublets](Charge.md) is a different physical model.

## 1. Ruling out six

By the [Knill–Laflamme criterion](https://arxiv.org/abs/quant-ph/9604034) every operator on an erased pair must compress to a scalar on the code. In particular all fifteen swaps must. A count of equations and free parameters cannot prove impossibility. Here is a finite representation followed by a rank argument that works over the complex numbers.

**A frame.** At six spins let the coordinates be the 20 triples in lexicographic order, giving the occupied sites of a computational basis word of weight three. Make six columns by taking the following first halves and appending to each its reversed, negated copy.

~~~text
++---+--++
+-+---+++-
+--++--+-+
-++-+-+--+
-+-+-+++--
--++++--+-
~~~

The entries over the triples containing any specified pair sum to zero in each column. Thus one collective ladder kills it. At zero magnetic number the other ladder has the same squared norm by the commutator. These are singlets. Their Gram matrix is $24I-4\mathbf1\mathbf1^T$. The dimension of the singlet sector is $\binom63-\binom62=5$, by subtracting the weight-one magnetic multiplicity from the weight-zero multiplicity. Thus dividing the frame by $\sqrt{24}$ identifies the zero-sum hyperplane of $\mathbb C^6$ isometrically with the entire singlet sector.

Swap two physical site labels in each triple and negate. This permutes the six columns as a perfect matching. The fifteen physical swaps give all fifteen different matchings. The [full table](six.txt) can be verified just by permuting the entries of the six strings. Consequently all matching permutation matrices must compress to scalars as well.

**The obstruction.** Write the two orthonormal logical columns on the hyperplane as six rows $v_i\in\mathbb C^{1\times 2}$, with $\sum_i v_i=0$. For any four distinct indices, subtract the matchings joining $ac,bd$ and $ad,bc$ with the unused pair identical. The resulting compression is

$$
p^\dagger q+q^\dagger p,\qquad p=v_a-v_b,\quad q=v_c-v_d .
$$

If $p\ne0$, choose a logical basis with $p=(u,0)$ and $u>0$. The bottom right entry vanishes. A scalar compression must therefore be zero. The top right entry then forces $q_2=0$ and the first diagonal entry forces $q_1$ purely imaginary. Thus every difference outside the chosen pair lies in the complex line of $p$.

If two disjoint nonzero differences exist, their directions coincide. The two complementary sets of four rows each lie on parallel affine lines sharing the two unused rows. The lines therefore coincide. If there is a nonzero difference but no disjoint nonzero pair, the other four rows coincide. At least one of the original pair must equal that common row, since otherwise pairing them with two different outside rows gives disjoint nonzero differences. In every case all rows lie on one affine line or are identical. Their average is zero, so the rank is at most one. This contradicts the isometry.

Odd numbers of spin halves have no spin-zero sector. A working code at two or four sites could be padded with disjoint fixed singlets to obtain one at six. For a single loss in the original block, a decoder can always discard another known site to use a two-loss recovery. This excludes all smaller sizes.

## 2. Attainment and an observer test

The [eight-site proof](Eight.md) constructs a code, gives integer checks of all 28 pair channels and computes every triple. A reader testing only the two real logical basis states would see identical triple states. For the two phase superpositions $(u\pm iv)/\sqrt2$, every triple has trace distance $\sqrt5/7$. With equal priors an optimal two-outcome detector succeeds with probability $(1+\sqrt5/7)/2$ by measuring the positive spectral subspace of the state difference. With only two sites its best probability is $1/2$ for any equally likely logical pair. This supplies an experimental distinction inside a specified encoding.

## 3. Three erasures with an increasing number of logical qubits

There is also a family protecting every three known losses without any prescribed spatial graph. Take an odd prime $p$, $n=p+1$ sites labelled by residues and infinity, and all permutations

$$
x\mapsto a+bx,\qquad x\mapsto a+b/(x-c),\qquad b\ne0.
$$

Use the usual assignment of poles to infinity. These are the invertible fractional linear maps. They form a group of size $N=n(n-1)(n-2)$. A nonidentity element fixes at most two sites by the quadratic equation for a fixed point, including the affine case. Hence the orbit of any ordered triple has size $N$, the total number of ordered triples. Take the singlet vectors fixed **pointwise** by this group as the code.

By collective rotations a single Pauli has zero compression and two on distinct sites give a multiple of $\delta_{ab}$. By site transitivity on ordered pairs and total spin zero, this multiple is $-I/(n-1)$ on the logical space. Three on distinct sites give an alternating tensor in the Pauli indices. Indeed half turns force each of the three Cartesian indices to occur exactly once, and quarter turns give the sign of a transposition. But swapping two sites while fixing the third leaves the compression unchanged. Hence the three-site term is zero. Products on up to three sites span each erased algebra. This proves distance at least four whenever the dimension is at least two. It also gives $P J_S^2 P=3s(n-s)P/[4(n-1)]$ for subsets of size $s$, excluding proper singlet blocks.

**Dimension.** For a permutation $\pi$ with cycle lengths $l_j$, the trace on words of weight $h$ is the number of fixed subsets, $[x^h]\prod_j(1+x^{l_j})$. Taking the difference at $h=n/2$ and $h-1$ gives the singlet trace since each positive spin contributes the same permutation representation at both magnetic numbers. Average this difference over the group to get the dimension $K$. [Enumeration](family.txt) gives $K=2$ at twelve sites, $11$ at twenty, and $41$ at twenty-four. It also gives zero at fourteen and eighteen sites for this specific construction.

For every nonidentity element there are at most $n/2+1$ cycles, so the absolute trace difference is at most $2^{n/2+1}$. The identity contributes the Catalan number $C_{n/2}=\binom n{n/2}/(n/2+1)$. Therefore

$$
\left|K-\frac{C_{n/2}}{N}\right|\le 2^{n/2+1},\qquad
\log_2 K=n-\tfrac92\log_2 n+O(1)
$$

for large sizes in the family, using Stirling's formula. The fraction of qubits available for logical information tends to one with a **fixed** guarantee of three erased sites. This makes no claim about a nonzero fraction of lost sites, efficient decoding or an evolution that prepares the states. The group constraint is an additional global design choice.

## 4. Implication for the proposed gravity argument

Protection alone cannot require local singlet blocks. It leaves the choice of spatial neighbors unresolved. The [entropy and matching tests](Shapes.md) separate what would suffice to count boundary representations from what would supply distances or equations of motion. These are written results for independent review. No claim of priority is made. For a related approach using collective protection and an additional coding layer see [Lidar, Bacon and Whaley](https://arxiv.org/abs/quant-ph/9809081).
