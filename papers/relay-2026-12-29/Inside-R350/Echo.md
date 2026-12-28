# Two bits predict a change to a whole network

**Daniel John Murray · Bounded Observer · R350 · 29 December 2026 · Research draft**

[PDF](Echo.pdf) · [Guide](README.md) · [Formal checks](Checks.md) · [Earlier restriction](../Tally-R349/Answer.md)

## 1. The question before the change

Take four sites linked in every possible pair. There are six bonds, three of which have been marked. An observer can access the marks without knowing how they share endpoints. How much could that observer know about changing all three weights, before touching the weights themselves?

A spanning tree is a way to connect every vertex without making a loop. Weight each tree by the product of its bond weights and add the results. With all weights equal to one, the sum is 16. Doubling any three weights changes it to 49, 50 or 51.

**Result.** In a specified scalar wave model, one prepared signal can write the exact answer into two initially blank bits. The observer never changes a weight. The same sequence works on every marking. After 108 forward ticks the signal is back at the starting bond, the clock has completed a cycle and the two bits can still be read.

**What changed since R349?** The new operation is a balanced coherent mixing of one accessible bond with one vertex of the same network. Both participate in the propagation. We no longer need a phase plate adjusted to the probability of one particular alternative. We still supply the mixer, synchronization, signs, launch and storage. They are physical assumptions.

A result about an ideal finite apparatus cannot establish that nature has chosen its wave equation. Its value here is that a very specific change in what the observer can do changes what that observer can decide.

## 2. A sign hidden from a single detector

Let $B$ be an oriented incidence matrix with bonds as rows. Put

```math
H=\begin{pmatrix}0&B^\top\\ B&0\end{pmatrix},
\qquad U=e^{-i\pi H/6},\qquad J=U^3=I-H^2/2 .
```

All nonzero singular values of $B$ are two. Hence $J$ is a self-adjoint involution. It acts separately on vertices and bonds at this sampling time. A common phase multiplying every tick can be removed throughout since every path has the same duration.

Let $P$ project onto the three marked bond states and a chosen vertex $h$. Set $F=I-2P$. Wait three ticks, flip all four marked coordinates, wait three more, repeat the flip, then wait three. The word $A=JFJFJ$ obeys $A^2=I$. With $C=PJP$ on the marked space, expansion gives

$$
PAP=4C^3-3C .
$$

On the vertex line $C=-1/2$, so the vertex returns exactly with sign $+1$. On the three bonds $C$ has zero diagonal and off-diagonal entries $-a/2,-b/2,-d/2$, where $a,b,d$ are the three pairwise dot products of the marked incidence rows. Consequently **every** marked bond $e$ has the same return amplitude

$$
c=\langle e|A|e\rangle=-abd .
$$

Reversing any bond orientation changes two factors and leaves the result unchanged. A star has $c=-1$, a triangle has $c=1$, and a path has $c=0$. For a star or triangle, unit norm makes the return exact up to sign. A bare bond detector sees certainty in both cases. The distinction is in the sign relative to the vertex.

## 3. Bringing the reference into the world

Choose any marked bond $e$ and one vertex $h$. The seeds can be adjacent. Use a mixer $M$ acting on this pair as follows, with the identity everywhere else.

```math
M=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
```

Let $Z$ negate the vertex $h$ only. Define $W_+=MAM$ and $W_-=MZAM$. In chronological order, mix, run the nine-tick experiment, optionally reverse the vertex sign, then mix again. Because the two sectors remain separate under $A$,

$$
x_\pm=\langle e|W_\pm|e\rangle=(c\pm1)/2.
$$

For $W_+$ the probabilities are zero for a star, one for a triangle and one quarter for a path. Thus if an independent promise excludes paths, one bit at tick nine suffices. Apply a controlled toggle onto the bit on return and repeat $W_+$ to restore the signal at tick 18. This works because $W_+$ is an involution and neither promised outcome is uncertain. It leaves the bit occupied.

**A control against overclaiming.** A path is an allowed third outcome if the only promise is that three bonds are marked. Copying the ordinary return in that case gives a random bit, and subsequent reversal restores the signal with probability $5/8$. The shortcut is therefore inadequate without the promise.

The distinction also has a directly testable dependence on calibration. Replace the first row of the real mixer by $(\cos\gamma,\sin\gamma)$ and the second by $(\sin\gamma,-\cos\gamma)$. For $W_+$ the triangle is unchanged and the star probability becomes $\sin^2(2\delta)$ for $\gamma=\pi/4+\delta$. This tests only the specified mixer error.

## 4. Two questions without the extra promise

Let $R=I-2|e\rangle\langle e|$. For either choice of $W$ use the 27-tick word

```math
V=W R W^* R W .
```

Its return amplitude is $x(4x^2-3)$ for the real amplitude $x=\langle e|W|e\rangle$. This follows by expanding the two rank-one reflections. At the only possible probabilities $p=x^2$ the new probability is

```math
p(4p-3)^2=
\begin{cases}
0 & p=0,\\
1 & p=1/4\ \text{or}\ p=1.
\end{cases}
```

The path now has a certain answer too. Copy the return bit, then apply $`V^*`$. The bit does not interfere with reversal since the signal before copying lies entirely in one outcome space. Every reverse operation is available in forward time. The mixer is self-inverse, $`J=J^*`$ and each sign flip is its own inverse. Reverse the order within the word. A common phase per tick just accumulates on the entire state.

Run the plus question first and the minus question second, with a separate bit for each. The first bit is untouched by the second sequence. In chronological order the codes are

$$
\text{triangle }10,\qquad \text{star }01,\qquad \text{path }11 .
$$

The code $00$ has probability zero in the ideal model. It is one diagnostic of error. Other errors can give a valid but incorrect code.

The clock, if included, can be a cyclic shift on 108 positions applying the prescribed gates on each transition. This costs $108\cdot10\cdot4=4320$ dimensions including the signal and two bits. Gates at the same clock boundary are composed in order. The construction makes no claim of an optimal duration or of a Hamiltonian implementing these gates at zero time cost.

## 5. What the bits predict

Let $\tau'$ denote the tree sum after doubling the three marked bond weights. At the original weights the vertex Laplacian is four times the identity on the subspace perpendicular to the constant vector. If $B_M$ contains the three marked rows, doubling adds $B_M^\top B_M$ on that subspace. The weighted matrix-tree identity and the determinant lemma give

$$
\tau'=16\det(I+B_M B_M^\top/4).
$$

The matrix inside the determinant has diagonal $3/2$ and off-diagonal entries $a/4,b/4,d/4$. Expansion gives

$$
\tau'=54-\frac32(a^2+b^2+d^2)+\frac12abd.
$$

A star or triangle has three adjacent pairs and a path has two. Thus $a^2+b^2+d^2=2+(abd)^2$. Write $b_+,b_-$ for the actually stored bits. Substitution on $`c=-abd\in\{-1,0,1\}`$ yields

$$
\tau'=51-\frac{c+3c^2}{2}=48+b_++2b_- .
$$

All three values occur. An observer whose final record alone must report the exact value needs at least three perfectly distinguishable record states. Two binary cells suffice. One ternary register has enough labels, but this circuit explicitly uses the two binary cells.

**Independent calculation.** There are four stars, four triangles and twelve paths. The script enumerated the connected three-edge trees and their changed weights. All 20 independent answers matched the formula. It propagated the full signal and two bits for each of three marked starting bonds, four vertices and two common tick phases per marking, for 480 runs. Each recovered the signal and reported the correct value. This is a computational check within the model.

## 6. Why the four-site construction is special

On the complete graph of $n\ge3$ vertices, choose the half period so $J=I-2H^2/n$. With $P$ as before, alternating $m$ copies of $J$ and $m-1$ sign flips for odd $m$ gives compression $T_m(PJP)$ on the marked range, where $T_m(\cos\theta)=\cos(m\theta)$. For an eigenvector $v$ of $PJP$ there, write $Jv=\lambda v+\sqrt{1-\lambda^2}w$ with $w$ a unit vector outside the range. In this pair $J$ is a reflection and $I-2P$ negates $v$ only. Multiplying the two matrices gives the cosine formula. At $\lambda=\pm1$ it follows directly.

Mark every bond in a full star, or all bonds of the clique on the other $n-1$ vertices. The star block has eigenvalues $-1$ and $u=1-2/n$ by its incidence Gram matrix $I+\mathbf1\mathbf1^\top$. The clique block has eigenvalue $-u$ and possibly $1$ by the clique Laplacian. The single marked vertex also has eigenvalue $-u$.

Exact opposite scalar echoes on both whole marked bond spaces under this schedule require $T_m(u)=-1$. Then $2u$ is the sum of a root of unity and its inverse. As a rational algebraic integer it must be integral. But $2u=2-4/n$, so $n=4$. Conversely $m=3$ works for four, as do odd multiples of three.

This selects a graph size for a particular reflection experiment. It gives no derivation of the dimension of spacetime. The mixer, complete graph, uniform rates and known half period are explicit inputs.

**Precedents.** The argument uses [amplitude amplification](https://arxiv.org/abs/quant-ph/0005055) and the familiar [Chebyshev transformation by quantum signal processing](https://arxiv.org/pdf/1806.01838#page=13). The finite example is a research draft. No experimental or priority claim is made.
