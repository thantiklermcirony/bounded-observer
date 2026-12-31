# How much of an unknown trip can three carriers forget?

**Daniel John Murray · Bounded Observer · R481 · 31 December 2026 · Written proof with selected Lean theorems**

[Main paper](Main.md) · [Forward experiment and sharp example](Trial.md) · [Direct calculation](six.py) · [Output](six.txt) · [Formal scope](README.md)

## 1. Start with the return law

Suppose histories form a monoid with reversal $`a\mapsto a^*`$, and complex returns $W$ satisfy the programme's [exchange positivity law](https://github.com/thantiklermcirony/bounded-observer/blob/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). By the finite reconstruction theorem there is a unital matrix representation with ordinary trace $W$, taking reversal to conjugate transpose. Write $D=W(1)$, a whole number. Take $D\ge2$. Three histories $a,b,c$ obey $`a^*a=aa^*=1`$ and the analogous equations for $b,c$, so their matrices $A,B,C$ are unitary.

We add explicit implementation premises. Three addressable carriers can undergo the tensor product $V=A\otimes B\otimes C$, and a reader can prepare, exchange and measure them coherently. We specify the coding and reading operations below. A positivity constraint on exchange experiments alone supplies no machine that performs them. No coordinates for physical space, preferred basis for the carriers, elapsed times or ordering of the three paths by length are required.

Define the relative histories

```math
 x=a^*b,\qquad y=b^*c,\qquad z=c^*a.
```

They close in one order, $xyz=1$. In the other order $xzy$ need not close. For the fixed memory below, with escape from the code counted as failure, the entanglement fidelity $F$ is
$$
\boxed{6(D^3-D)F=D^3-5D+DS+2T-K,}
$$
where

```math
 S=|W(x)|^2+|W(y)|^2+|W(z)|^2,\quad
 T=\mathrm{Re}[W(x)W(y)W(z)],\quad K=\mathrm{Re}\, W(xzy).
```

In particular, words of length at most **six** in the three specified histories and their reverses suffice. [A pair of models](Trial.md) agrees on the entire table through length five and gives different fidelities. This is a statement about single-carrier trace queries. The joint measurement uses each forward operation once per trial and reads a different kind of record.

## 2. The memory

Let $R$ send a tensor of three vectors in order $(1,2,3)$ to $(3,1,2)$ and let $S_{ij}$ exchange two slots. Put
$$
 P=(2I-R-R^\dagger)/3,\qquad r=D(D^2-1)/3 .
$$
This is the projector onto the two nontrivial eigenvalues of $R$. Its trace is $2r$ since $`\mathrm{Tr}\,R=\mathrm{Tr}\,R^2=D`$. A transposition interchanges the two equally sized eigenspaces. Choosing a basis in one and its exchanged basis in the other gives
$$
 P\mathcal H\simeq\mathbb C^2\otimes\mathbb C^r .
$$
The permutations act by the standard two-dimensional representation on the first factor and leave the second alone. For example a cycle has opposite third-root phases and one swap interchanges their labels. These generate the full two-by-two matrix algebra. In any such identification use an arbitrary qubit on the first factor and the maximally mixed state $I_r/r$ on the second. At readout test $P$. On passing, discard the second factor. On failing, output an orthogonal erasure flag. There is no correction tailored to the particular paths. The score is the overlap with a normalized Bell pair after this channel acts on one half. The erasure contributes zero. This is an unconditional score for this fixed protocol.

When all three histories have the same matrix up to individual scalar phases, the entire operation commutes with every permutation. On $P$ it acts only on the second factor, protecting the qubit even if the common motion is unknown and noncommuting at successive steps. The multiplicity construction is established quantum information theory. See [exchange-only control](https://arxiv.org/abs/quant-ph/0005116), [three-qubit experiments](https://arxiv.org/abs/quant-ph/0210057), [collective rotations of qudits](https://arxiv.org/abs/1306.0981) and [imperfect correlations in a diffusion model](https://arxiv.org/abs/quant-ph/0703193). The question here is how to compute the damage from arbitrary specified relative histories using the original return function.

A preparation check is possible. From the maximally mixed triple the probability of entering $P$ is $2(1-D^{-2})/3$. From three identical independent copies of a state $\rho$ it is $`2(1-\mathrm{Tr}\,\rho^3)/3`$ by contracting the cycle. Identical pure copies never enter this sector. A successful test still requires the ability to write the desired logical state. The formula for general mismatches uses the stated maximally mixed second factor.

## 3. From the Bell score to six permutations

For each permutation let $U_\pi$ act on slots and put
$$
 \mathcal A(V)=\frac16\sum_\pi U_\pi V U_\pi^\dagger .
$$
On $P$, the average keeps the identity part on the qubit and sends the traceless part to zero. One can first average over the three rotations in the cycle basis, then over a swap. There are no blocks from $P$ to its complement after averaging, since a commuting map preserves the eigenspaces of $R$. Therefore

```math
 \mathcal A(V)P=I_2\otimes\frac{\mathrm{Tr}_2(PVP)}2
```

on the code, where $`\mathrm{Tr}_2`$ traces the two-dimensional factor. If $V_{\mu\nu}$ are the two-by-two blocks between the $r$ hidden basis states, the successful Kraus matrices are $V_{\mu\nu}/\sqrt r$. Contracting a Bell pair gives

```math
 F=\frac{1}{4r}\sum_{\mu,\nu}|\mathrm{Tr}\,V_{\mu\nu}|^2
   =\frac{\|\mathcal A(V)P\|_{\rm HS}^2}{2r}
   =\frac{1}{12r}\sum_\pi\mathrm{Re}\,\mathrm{Tr}
      (P V^\dagger U_\pi V U_\pi^\dagger).
```

The final step uses orthogonal projection under the ordinary Hilbert–Schmidt inner product and commutation of $P$ with the permutations.

For any three matrices $X,Y,Z$ the cycle trace identity gives

```math
 3\mathrm{Tr}(P(X\otimes Y\otimes Z))
   =2\mathrm{Tr}\,X\mathrm{Tr}\,Y\mathrm{Tr}\,Z
     -\mathrm{Tr}(XYZ)-\mathrm{Tr}(XZY).
```

In each summand $V^\dagger U_\pi VU_\pi^\dagger$ is a tensor of three relative matrices. The identity contributes $2D^3-2D$ on this scale. A swap contributes $2D|W(x)|^2-2D$ or its counterpart. The two cycles have equal real contributions $2T-D-K$ since $xyz=1$. Summing and dividing by $36r=12(D^3-D)$ proves the boxed identity.

The [Lean derivation](Exchange.lean) uses [matrix indices](Cycle.lean) and [the original reconstruction theorem](Return.lean) to prove this six-term trace sum from the law. The identification of that sum with a physical Bell experiment uses the written argument above.

## 4. Exactly what is lost

Define $G_{ij}=\mathrm{Tr}(A_i^\dagger A_j)/D$ for $(A_1,A_2,A_3)=(A,B,C)$, and

```math
 L=\sum_{i<j}(1-|G_{ij}|^2),\quad
 U=A^\dagger B,\quad H=A^\dagger C,\quad
 J=\frac{1}{2D}\|UH-HU\|_{\rm HS}^2 .
```

The Gram matrix $G$ is positive semidefinite. Its determinant is $1-S/D^2+2T/D^3$. The reverse loop is $UH^\dagger U^\dagger H$, hence $J=1-K/D$ by expanding the squared norm and cycling the trace. This is precisely the two-operator cost in [R472](../Draft-R472/Loops.md) for the two relative transports. Thus
$$
 \boxed{6(D^2-1)(1-F)=2D^2 L-D^2\det G-J.}
$$
Holding all three pair returns fixed, the commutator term has a **minus** sign in the loss. The terms cannot be assigned independently. A claim that noncommutation always adds damage would give the wrong order for the two test devices.

Here is a useful estimate using just the pair returns,
$$
 D^2 L\ \le\ 6(D^2-1)(1-F)\ \le\ 2D^2 L .
$$
To prove it, take the unit vector $VP/\sqrt{2r}$ in matrix space under conjugation by slot permutations. The trivial component has squared norm $F$. Let $a,b$ be the squared norms of the sign and standard components. Then $F+a+b=1$. The average of the three swap actions has eigenvalues $1,-1,0$ on these three types, respectively. This also follows by adding the six terms of the trivial and alternating projectors with opposite signs. Its expectation is $F-a$ and by the three swap contractions is $1-D^2 L/[3(D^2-1)]$. Consequently
$$
    D^2 L/[3(D^2-1)]=2a+b,\qquad
    a=\frac{D^2\det G+J}{6(D^2-1)} .
$$
Both bounds follow from $a,b\ge0$. Equality $F=1$ holds precisely when every $|G_{ij}|=1$, hence exactly for histories equal up to scalar phases by equality in Cauchy–Schwarz. The upper loss bound is attained if two arms agree. In this case the determinant and commutator both vanish. This gives a useful null test.

**Meaning for a finite web.** Assign reversible transports to the edges of a connected graph with common dimension. Compare triples of paths with common endpoints, allowing a repeated arm. For a path between different vertices, close it by the same reference return at the destination for all arms. This changes none of the relative matrices. Perfect preservation on every such triple holds exactly when every closed path acts as a scalar. Indeed compare a loop with two stationary paths for necessity, and use the loop formed from any two paths for sufficiency. Choosing a spanning tree then sets every edge to a scalar in the transported bases. Residual scalar phases around cycles can remain. The test detects projective path dependence, and is blind to these central phases. It does not derive an Einstein metric, a gauge group or a law of motion.

[Forward measurement](Trial.md) · [Formal scope and reproduction](README.md)
