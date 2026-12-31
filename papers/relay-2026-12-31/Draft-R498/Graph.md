# How a finite reference hides the first orders of its disturbance

**R498 · [Claims and notation](Power.md) · [Small example](Small.md) · [Graph test](graph.py) · [Local channels](local.py)**

The proof has two parts. Local corrections in a collection of qubits produce a reference whose change is unusually small. A finite register supplies these corrections with the energies they need by loading on some calls and spending on others. The input to the resulting device is always a single qutrit.

## 1. Directed votes

Use $n$ vertices. Each consults three other vertices, allowing repeated votes. The closure of a set adds any vertex with at least two votes pointing into it until the set stops growing. Monotonicity gives the same least closed superset in any order. A star consists of a vertex and its consultees.

We need a graph where, inside the closure of any union of at most $M$ stars, **every nonempty subset contains a vertex with at most one vote pointing into that subset**.

Take two sides of size $N=2^{20}M$ each. Choose three independent uniform permutations from the left to the right and another three independently in reverse. Each vertex votes along its outgoing arcs. Count multiplicities and both directions. With positive probability every set of $1\le w\le 16M$ vertices has fewer than $3w/2$ internal arcs. Indeed for a fixed set choose $\lceil 3w/2\rceil$ proposed internal arcs from its $3w$ outgoing slots in at most $2^{3w}$ ways. The probability all their ends lie inside is at most $(w/N)^{\lceil3w/2\rceil}$ by sampling without replacement within each permutation and independence across permutations. Summing over sets bounds the probability of failure at size $w$ by
$$
 (2\mathrm eN/w)^w 2^{3w}(w/N)^{3w/2}
 = (16\mathrm e\sqrt{w/N})^w < (1/4)^w.
$$
The sum is below one. Fix such a graph. Starting with $m$ vertices, $1\le m\le4M$, reaching $4m$ by single additions would create at least $6m$ internal arcs, impossible. The empty set stays empty. In each nonempty subset of each such closure the mean internal outdegree is below $3/2$, proving the required property.

For specific smaller witnesses, label the vertices cyclically. At each vertex consult the three offsets $(1,5,28)$ modulo 33 for $M=2$, or $(33,2,47)$ modulo 80 for $M=3$. The [enumeration](graph.txt) anchors one star at zero by translation, closes the union and repeatedly deletes vertices with at most one remaining vote inside. Exhaustion proves the property because any subset with minimum internal outdegree two would survive. Smaller unions are covered by inclusion. The general proof above is independent of this computation.

## 2. A trial

Place a qubit at each vertex with energies 0 and 1. Call this system the core. Write $|A\rangle$ for the product of Pauli $X$ eigenstates having minus signs exactly on $A$, and $C_0$ for the all-plus projector. Write $Z$ for the tensor product of computational Pauli $Z$ on a star. It reverses all its signs.

At vertex $v$ define

```math
 E_+=|+\rangle\langle-|_v\,P_{\text{majority plus}},\qquad
 E_-=|-\rangle\langle+|_v\,P_{\text{majority minus}}.
```

The projectors test the three votes in the $X$ basis. Choose a vertex uniformly and then one of three operators uniformly,
$$
 X_v,\quad L_e=(E_++E_-)/\sqrt2,\quad L_o=(E_+-E_-)/\sqrt2.
$$
Conjugation by $Z$ exchanges $E_\pm$, so the three operators have respectively odd, even and odd parity under this conjugation. We describe the trial first on input $|a\rangle$ and three buffered copies of $|a\rangle$ in compressed form. All branch choices are recorded in discarded degenerate flags.

### Correction branches

The joint even signal and buffer state is a superposition $\sum_{j=0}^4\sqrt{p_j}|u_j\rangle$ with $p_j=\binom4j/16$. Each $|u_j\rangle$ is its normalized component at energy $2j$. Take $b=4$ for $L_e$ and $b=5$ for $L_o$. For computational words $z,z'$ on the star, let $|z|$ be Hamming weight. Set
$$
 K|u_j,z\rangle=p_j^{-1/2}
 \sum_{2j+|z|=b+|z'|} L_{z'z}|b,z'\rangle .
$$
The ket $|b\rangle$ here is an output label at energy $b$, carried by discarded systems. We can put the output signal in its ground state on both correction branches, routing all residual energy to the environment. On the orthogonal complement set $K=0$. Untouched qubits are implicit. For every nonzero entry, parity makes $b+|z'|-|z|$ even and in $[0,8]$. For odd differences the maximum magnitude is three. Thus the success operator on the prepared input acts exactly as $L$ on the core.

Set $s=t^2$. Use success $tK$ and failure $`F=(I-sK^*K)^{1/2}`$ in orthogonal flags. This is an isometry for all sufficiently small $t$. The operator $K$ preserves energy and $F$ commutes with input energy. The failure output retains its energy labels in discarded systems. Odd signal input $|1\rangle$ instead passes unchanged with a separate flag, leaving the core unchanged.

### Extraction branch

For $X_v$ leave the buffer untouched. The success operator before multiplication by $t$ maps $|u,z\rangle$ to $\sqrt2|1,1-z\rangle$ if $u=2-2z$ and to zero otherwise, for $u=0,2$ and $z=0,1$. It preserves energy and on the prepared signal acts as $X_v$. Use the same formula for $F$. Here success and failure use the **same** flag, being orthogonal already by signal energy. Odd signal input passes unchanged with a separate flag. This is again an energy-preserving isometry. These definitions on the occupied inputs extend by a flagged identity on unused invariant subspaces. All environmental labels can be given the displayed energies, with stationary blank inputs and no coherent external source.

## 3. The core channel

On the even preparation discard all systems except the core, obtaining $T_s$. Cross terms disappear because the two branches have orthogonal flags or orthogonal signal energies. For each choice the expectation of $`K^*K`$ against the prepared input is $`L^*L`$. Expanding the positive square root therefore gives an analytic expansion

```math
 (T_s-I)/s=G_0+sG_1+\cdots,\qquad
 G_0=\mathrm{mean}_L\mathcal L_L,\qquad
 \mathcal L_L(c)=LcL^*-(L^*Lc+cL^*L)/2 .
```

Every coefficient has trace-zero output and preserves Hermiticity. Each is a sum of maps supported on individual stars. This locality follows because only one star is addressed per trial. The two correction dissipators sum to $\mathcal L_{E_+}+\mathcal L_{E_-}$.

Let $V_j$ be the span of $|A\rangle\langle B|$ with $A\cup B$ inside the closure of a union of at most $j$ stars. The generator $G_0$ preserves $V_j$. Its jumps correct a disagreeing sign, and a new minus needs two negative votes. Its anticommutators and the $X_v$ conjugations act diagonally on these matrix units. For $i\ge1$, $G_i V_j\subseteq V_{j+1}$ when $`j<M`$, since adding the active star to the seed covers every possible new sign. In particular $G_0 C_0=0$.

On the trace-zero part of $V_j$, $G_0$ is invertible for $j\le M$.

* On the diagonal it is a Markov generator with absorbing empty set. Every allowed nonempty configuration has a sequence of removals leading to empty by section 1. After any fixed positive time every column of the transition matrix gives the empty state positive mass, with positive minimum by finiteness. Subtract that common mass from each column. This leaves the action on zero-sum vectors unchanged and gives strict contraction in the sum norm. Hence there is no nonzero zero-sum stationary vector.
* Off diagonal, a common jump requires the same update on both sides and preserves the nonempty symmetric difference. For each correction the jump coefficient is at most the average of the two exit rates subtracted on the diagonal of the generator matrix. Conjugation by $X_v$ minus identity subtracts two before normalization whenever the two signs differ at $v$. This gives strict column diagonal dominance, hence invertibility by applying the maximum-component argument to the transpose.

## 4. A positive reference

Recursively solve for Hermitian trace-zero $C_j\in V_j$ by
$$
 G_0 C_j=-\sum_{i=1}^j G_i C_{j-i},\qquad 1\le j\le M .
$$
Each right side is trace zero in $V_j$. The polynomial $D_s=\sum_{j=0}^M s^j C_j$ satisfies

```math
 \|D_s-C_0\|_1=O(s),\qquad \|T_s(D_s)-D_s\|_1=O(s^{M+2}).
```

We need no positivity of $D_s$. Take $J=\lceil s^{-M-1}\rceil$ and prepare the density matrix
$$
 c_s=J^{-1}\sum_{j=0}^{J-1}T_s^j(C_0).
$$
Trace-norm contraction on Hermitian matrices gives $`\|T_s^j(C_0)-D_s\|_1\le\|C_0-D_s\|_1+j\|T_s(D_s)-D_s\|_1`$. This is $O(s)$ through $j=J$. Hence $c_s=C_0+O(s)$ and the endpoint difference itself is $O(s)$. Telescoping gives the extra factor of $s$,

```math
 \|T_s(c_s)-c_s\|_1=J^{-1}\|T_s^J(C_0)-C_0\|_1=O(s^{M+2}).
```

The average defines the supplied initial state. There is no extra physical sequence of inputs during a trial, and no register of size $J$ inside the device.

## 5. Load with one qutrit per call

The buffer is the direct sum of four sectors indexed by $j=0,1,2,3$. Sector $j$ has $j+1$ basis labels of energies $2i$ for $0\le i\le j$. In it use

```math
 |b_j\rangle=\sum_{i=0}^j \sqrt{\binom ji/2^j}\,|j,i\rangle.
```

At $j<3$ test signal parity. On even input transfer $|b_j\rangle|a\rangle$ to $|b_{j+1}\rangle$ and output a ground-state signal. This preserves energy sector probabilities by the binomial identity. In each energy sector map the normalized prepared component to the corresponding new label. Extend on its orthogonal complement using unused environmental flags. On odd input leave the buffer unchanged and discard the input. Both cases leave the core alone. In the binary experiment report a fair coin here.

At $j=3$ run the trial above and reset the buffer to $|b_0\rangle$, transferring discarded energy into the environment. A sector measurement at the start is invariant. Use a classical mixture of the four prepared sectors independent of $c_s$. If the even probability is $p$, choose weights
$$
 (\pi_0,\pi_1,\pi_2,\pi_3)=(1,1,1,p)/(3+p).
$$
Indeed each of the first three moves up with probability $p$ and the last always resets. The distribution is stationary. At reset the outgoing core averaged over inputs is $(1-p)c_s+pT_s(c_s)$. For the sign messages this holds separately on each because even and odd input flags are orthogonal before readout. Ignoring an answer after measuring discarded systems does not change this marginal. The full reference error is exactly $`\pi_3p\,\|T_s(c_s)-c_s\|_1/2`$. Its dimension is $10\cdot2^n$.

## 6. Observe the signal or a binary record

For the signal experiment $p=1$. Only the extraction branch at $j=3$ contributes to the $1,0$ entry. Its success amplitude is $tX_v$ and its failure amplitude at zero is $(I+O(s))/\sqrt2$. Since $\mathrm{Tr}(X_v c_s)=1+O(s)$, multiplying by $\pi_3/3=1/12$ proves (1).

For the binary experiment $p=1/2$. On the extraction branch at signal energy one, measure the even-success and odd-identity flags in their sum and difference basis. These have the same energy. On everything else toss a fair coin. The positive-outcome contribution from the sum flag alone is
$$
 (1+t^2)/4 \ \pm\ (t/2)\mathrm{Tr}(X_v c_s)
$$
on the two inputs. The remaining coin probabilities agree. Multiplying the difference by $\pi_3/3=1/21$ gives (2). The procedure controls a marginal only. The observed answer and reference can be correlated.
