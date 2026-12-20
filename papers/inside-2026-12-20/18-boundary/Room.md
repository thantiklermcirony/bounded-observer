# The least room depends on what the boundary can do

**20 December 2026 · Bounded Observer · Local comparison with the Join drafts**

An inside observer can count whole boundary sites. A different observer can combine the information in those sites before choosing which records to keep. The answers differ even in the same finite web, with the same gap and the same state. There is a third question. How long does it take to attain the smaller answer?

[Square lattice proof](Square.md) · [Finite speed](Locality.md) · [Clock test](Clock.md) · [Direct calculation](square.py)

## 1. What was counted?

The starting point is the local Join draft's function **holes** in **check_kinds.py**, which applies a sign state to the region reached in the earlier *Where the Record Goes* experiment. The pulse history determines the region. A separate single layer of link signs determines the state whose entropy is tested. This distinction matters. The numbers do not describe the state produced by evolving those signs for the entire pulse history.

The draft searches for an assignment of whole strip sites to the inside or outside. That question has an exact solution. It is also possible to solve the larger problem in which any purification is allowed. All entropies here use bits.

| Ticks | Half the mutual information | Least entropy over all purifications | Least entropy over whole sites | Saving from mixing |
|---:|---:|---:|---:|---:|
| 3 | 5.5 | 11 | 12 | 1 |
| 7 | 13 | 26 | 28 | 2 |
| 15 | 28.5 | 57 | 60 | 3 |
| 31 | 60 | 120 | 124 | 4 |
| 63 | 123.5 | 247 | 252 | 5 |
| 127 | 251 | 502 | 508 | 6 |

For $t=2^j-1$ and $j\ge1$, the two minima are
$$
       E_P(A:B)=4t-(j-1),\qquad E_{\rm site}=4t.                           \tag{1}
$$
The saving is exactly $\log_2(t+1)-1$. It grows without bound in larger webs while its fraction of the total tends to zero. The first three examples fit the original periodic grid of side 64. Larger cases require a larger grid. [Square §4](Square.md) proves the unique site optimum. It fills the interior holes and keeps the outer rim outside.

## 2. An exact calculation with no restriction on purifications

For any finite graph state take disjoint sets $A,S,B$ covering the graph, with no link joining $A$ to $B$. Let $P$ and $Q$ be the binary matrices from the strip $S$ to its two neighbours $A$ and $B$. Use $s$ for the string of strip bits. By undoing the internal sign gates on each part and applying the binary Fourier transform on the two sides, the joint pure state can be written as
$$
       2^{-|S|/2}\sum_s |Ps\rangle_A |s\rangle_S |Qs\rangle_B .             \tag{2}
$$
The internal strip gates disappear on taking the partial trace even when we cannot physically undo them. In the square family there are no strip-to-strip links. Thus the two sides alone see a uniform classical distribution over the image of $(P,Q)$. This is a separable state. Its correlations are exact shared records, without distillable entanglement between the two sides.

Let $r_A,r_B,r_{AB}$ denote the ranks of $P,Q$ and their stack. Choose a basis for the intersection of the two row spaces, then extend it separately on each side. The corresponding changes of labels can be made reversible within each side. The list of distinct basis rows is independent, so the resulting records have the form
$$
           A=(z,a),\qquad B=(z,b)
$$
where $z,a,b$ are independent uniform strings. There are $k=r_A+r_B-r_{AB}$ bits in $z$. In particular $I(A:B)=k$.

For a density matrix on $AB$, the entanglement of purification $E_P$ is the infimum of the entropy on $AA'$ over all pure extensions to $AA'BB'$. See [Terhal, Horodecki, Leung and DiVincenzo](https://arxiv.org/abs/quant-ph/0202044). For these records the infimum equals $k$.

* Every pure extension is a coherent sum of the common values $z$. There is zero weight on mismatched values. Tracing out $B B'$ makes the $AA'$ state block diagonal with $2^k$ equal-weight blocks labeled by the readable $z$ in $A$. The block entropy formula gives $k$ plus the average entropy within a block, at least $k$.
* Purify the private random strings locally on their respective sides. Purify the common string by copying it to an extra register on one side in the displayed classical basis. After tracing the extra register, coherences between distinct common values are gone. Across the cut this construction costs exactly $k$.

This proves $E_P=I$ in this class. The common lower bound $I/2$ can be strict by a factor of two. A direct edge between $A$ and $B$ could change this argument. A pure maximally entangled pair across such an edge would instead give $E_P=I/2$. The role of tripartite stabilizer normal forms is discussed in [Bravyi, Fattal and Gottesman](https://arxiv.org/abs/quant-ph/0504208). We use the direct linear-algebra proof to keep the allowed strip operations visible.

## 3. A circuit attaining the smaller value on the original strip

Use the coordinates of Square. The vertices of the strip are its rim $O$ and its interior holes $H$. Every invisible pattern $f\in\ker P$ obeys the rectangle rule
$$
              f(u,v)=f(u,L)+f(L,v)+f(L,L)                                \tag{3}
$$
over the binary field. Here $L=2^{j-1}$, and all three samples are on the rim. Keep the rim coordinates $y=s_O$. For each hole replace the bit with
$$
              x(u,v)=s(u,v)+s(u,L)+s(L,v)+s(L,L).
$$
Applying this operation twice recovers the string. It is a unitary change of basis, implemented by controlled binary additions. Assign $x$ to the inside and $y$ to the outside.

To calculate the cost use the inverse map $s=Jx+Fy$, where $J$ inserts hole values with zero rim and $F$ extrapolates the rim by (3). The restriction of $F$ to the rim is the identity. Because $QJ=0$, the transformed state has label dependence $(PJx+PFy,x)$ inside and $(QFy,y)$ outside. Local reversible changes remove $PJx$ and $QFy$ using the corresponding available registers. The only shared record left is $PFy$. Its entropy is $\mathrm{rank}(PF)$. Every vector of $\ker P$ is in the image of $F$ by (3), so
$$
    \mathrm{rank}(PF)=|O|-\dim\ker P=4\cdot 2^j-(j+3)=4t-(j-1).
$$
No extra degrees of freedom are required at the end. The construction gives the exact global minimum on the available strip. The reversible changes on $A$ and $B$ above only evaluate the entropy. They are unnecessary for preparing the split.

## 4. Which room does the physics allow?

If only the existing nearest-neighbour links strictly within the strip are available, all strip sites are isolated. Products of one-site unitaries followed by assigning each intact site leave the site minimum unchanged. Arbitrary recombination is a stronger capability. [Locality](Locality.md) bounds the time needed even when one allows local auxiliary registers and more general gates.

The web uses addition, four specified neighbours, coherent signs and a discrete clock. No Euclidean length is needed for the calculation. Locality is measured by path length in the supplied web. The square symmetry, update and graph state are still physical assumptions. We have not shown invariance under boosts, an Einstein equation or equality between the derivative of the minimum and energy. The [three-qubit calculation](Clock.md) makes the derivative issue explicit.
