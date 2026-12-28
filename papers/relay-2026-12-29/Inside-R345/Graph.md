# Which networks can write a local record?

**Daniel John Murray · Bounded Observer · R345 · Classification under one kind of exchange**

[Guide](README.md) · [Chain detail](Line.md) · [Four-site fork](Fork.md) · [An internal clock](Clock.md) · [Exact checks](graph.py)

## 1. A law and an operational question

A finite connected simple graph specifies which pairs of identical two-level sites may interact. On an edge the sole gate fixes $00,11$ and acts on $01,10$ by

```math
G=\frac{1}{\sqrt2}\begin{pmatrix}1&i\\i&1\end{pmatrix}.
```

This is a square root of iSWAP. The choice of edge and order is a fixed finite list independent of the input bit. No intermediate measurements, rotations, extra registers, or gates controlled by the bit are supplied. The list is a resource. All operations conserve total occupation. They conserve the bare energy if each excitation has the same fixed cost. Preparing and timing the contacts is a further physical problem.

Initially site $D$ holds an unknown bit $b$ in the occupation basis. All other sites have the same fixed fully separable state for both inputs. At the end $D$ must still read $b$ and a different site must read $b$ or $1-b$ with the convention fixed in advance. The goal is perfection on both inputs. We may choose the blank state and the output site. No requirement is made about intermediate values of $D$.

**Theorem.** Such a record is possible exactly when the graph has a vertex of degree at least three or is an even cycle. On every successful graph a single occupied blank with the remaining blanks empty suffices. With every blank empty no graph works. On the excluded graphs, if the blank is diagonal in the occupation basis, the larger joint failure probability is at least one half for every word.

The test copies an orthogonal label. A superposition can become entangled with the other sites. There is no cloning of arbitrary quantum states. All claims concern the specified local output. A joint readout or pre-existing entanglement can change the conclusion.

## 2. Why a path or an odd cycle cannot do it

Order the sites along the chain or around the ring. In the one-particle sector a complete word gives a unitary $U$. For $k$ excitations identify a string with the wedge of its occupied basis vectors in increasing order. On adjacent sites the wedge action is the physical gate. Vacancies are unchanged, one particle rotates, and double occupancy contributes the determinant 1. On the seam of a ring a moving particle crosses $k-1$ other particles in the ordering. Therefore the physical $k$-particle word is the exterior power of the one-particle word with the seam hopping multiplied by $(-1)^{k-1}$ on every seam encounter.

On an odd ring let $J_{jj}=(-1)^j$ starting with index 0. The seam-modified one-particle gate in even sectors equals $J\overline GJ$ in the full one-particle space. Complex conjugation reverses every hopping sign and $J$ restores every sign except the seam. The product gives $J\overline UJ$. On the path there is no seam. The proof still works with arbitrary real exchange angles and no site fields.

Consequently for **each basis input** with occupied set $S$, its final occupation distribution is the determinant distribution built from the same $U$, even when comparing different particle numbers. The conjugation and diagonal signs do not affect any squared minor. In particular

$$
p_z(S)=\sum_{j\in S}|U_{zj}|^2.
$$

This is the diagonal of the projector onto the occupied output columns. Equivalently, removing the particle at $z$ from the wedge leaves an orthogonal sum with those coefficients. For vacuum the sum is empty. With $S$ the occupied blank sites, changing $b$ adds just the column $D$. Thus the increase at every site is nonnegative and the increases sum to one. Exact copying would require two unit increases. A complementary read would require a negative increase.

For the stronger joint bound use the following direct argument. Let $K$ be the compression to the two read sites of the projection onto the occupied blank columns. Let $v$ be the restriction of column $D$ to them. Then $0\le K\le K+vv^\dagger\le I$. The probability of two ones in either input is the determinant of its two-site compression, by summing squared two-row minors over occupied column pairs. For a direct record the joint success probabilities are

$$
P_0=\det(I-K),\qquad P_1=\det(K+vv^\dagger).
$$

Let the eigenvalues of $K$ be $a\le b'$. The smaller eigenvalue after the update is at most $b'$ by testing a unit vector orthogonal to $v$. The larger is at most 1. Thus $P_1\le b'$ and $P_0\le1-b'$. For a complementary record, the output alone gives $P_0+P_1\le1$ by monotonicity. Mixtures of diagonal blanks preserve the bound. Tracing out idle spectators cannot turn the stipulated pair of simultaneous readings into a perfect record.

To extend exact impossibility to a separable blank, decompose it into pure product terms. A zero failure probability forces each positive term to have zero failure on both inputs. A pure product has a **unique** least-occupation string of nonzero amplitude. All sites capable of zero choose zero and every other site must be full. The two inputs use the same least blank string. Occupation-preserving evolution and the final success projectors keep distinct total sectors orthogonal. Perfection would require perfection on these two least-occupation inputs, which was just excluded. The quantitative half bound used a diagonal blank and need not extend to coherent products. [Line.md](Line.md) gives the sharper dependence on coherence and the reading allowed.

## 3. Why a fork suffices

At a vertex with three neighbors ignore all other edges and use the [eight gates](Fork.md) on this star. Its central site starts occupied, one leaf contains the data, the other leaves are empty. The final data and one other leaf both read $b$, and the center reads $1-b$. For an assigned site elsewhere, occupation permutations can route it to the required position and back. Each adjacent permutation is $G^2$ up to phases on strings. On the chosen basis inputs these are harmless. Blank and output labels follow the same routing. This establishes existence without claiming the shortest word on every graph.

## 4. An even loop is enough without a fork

Label sites $0,\ldots,n-1$ cyclically. Put the occupied blank at $p=0$, the data at any interior site $1\le D\le n-2$, and let $q=n-1$ be empty. Apply $G$ on the direct edge $p,q$. On the other path carry the $p$ label to $n-2$ using $n-2$ successive full exchanges $G^2$. Call the resulting operation $V$. Apply $G$ between $n-2$ and $q$, then undo $V$ using $G^6$ per reversed full exchange. These are the only operations.

Just before applying $V$ the two branches have the extra excitation at $p$ and $q$. During routing the first branch acquires $i^{n-2-b}$ and the second $i^b$. This follows by counting encounters with unequal bits. Both branches place the data in the same displaced position. Undoing the route restores that position even when the travelling label changed. The probability of finding the extra excitation at $q$ is

```math
\frac{1+\mathrm{Re}\, i^{n-2-2b}}{2}.
```

For even $n$ the two values are 0 and 1 in one order or the other. Both $p$ and $q$ carry complementary records and $D$ is restored. For odd $n$ both values are one half. [Integer propagation](graph.txt) checks the words and their phases. The general proof comes from the two paths.

Every connected graph of maximum degree at most two is a path or a cycle, including the singleton as a degenerate path. This exhausts the cases. With vacuum blanks the zero input forces direct reading, and the one input cannot supply the two final occupations. Hence one extra excitation is also the minimum for occupation-string blanks.

## 5. What this classifies

[Brod and Childs](https://arxiv.org/abs/1308.1463) distinguish computational universality on branching graphs from simulability on paths and cycles. Here the task is a single occupation record with a specified blank and fixed pulse. Even cycles can pass it although a circuit of this type on a cycle is classically simulable. This is a different criterion. [The fixed continuous-time problem](Static.md) also has a different answer. In particular, coupling every edge continuously with the same positive strength on an even ring never gives a perfect record at a finite time under that paper's assumptions.

A contact graph specifies allowed interactions. This calculation uses no embedding, coordinates, lengths or spacetime metric. It does assume the site factors, occupation basis, reversible exchange, initial resources and allowed schedules. It cannot derive those assumptions from finite observation alone.
