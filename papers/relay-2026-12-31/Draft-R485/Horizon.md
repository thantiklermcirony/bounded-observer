# How long can a finite environment imitate fresh noise?

**Daniel John Murray · R485 · Written theorem, Lean bounds and model checks**

[Fixed-table question](Main.md) · [Late examples](delay.py) · [Results](delay.txt) · [Proof scope](Kernels.md)

Two theories fit every observation so far. Each says that a box has a finite register and an unchanging law, yet the register may remember previous visits. How many consecutive calls must one compare before agreement holds forever?

## 1. Exact horizon

Each button applies its own fixed quantum channel on one $D$-level carrier and the box's persistent register. The latter starts each experiment in its specified state, initially uncorrelated with the laboratory. Only the register persists internally. Distinct external carriers serve successive input and output slots. Writing a channel on the $t$ slots leaves all time ports open. It determines every adaptive experiment as well, by contracting these ports with the laboratory operations one branch at a time. Repeated use of one carrier without intervening access is a much smaller collection of observations.

Assume compatible port identifications between boxes. Denote their hidden Hilbert dimension bounds by $h_1,h_2$, and put $d_i=h_i^2$. The least uniform number of serial calls **within each history** that guarantees equality of the processes from equality at and below that length is

```math
 \begin{array}{c|c}
 \text{premises}&\text{length}\\\hline
 \text{general quantum channels}&d_1+d_2-1\\
 \text{common adjoint relations in section 4}&
         \min(d_1+d_2-1,\,2\min(d_1,d_2)).
 \end{array}
```

These are worst-case lengths for $D\ge2$, attained already with a qubit port and one button. For fresh noise, take $h_2=1$. The answers become $h_1^2$ and at most two. For an ordinary classical register with $q$ distinguishable states use $d=q$ in place of $h^2$. Mixed classical and quantum comparisons also work. These bounds count how deep each uninterrupted history must go. They do not count shots, parallel slots or total work.

## 2. Reading equality without preparing a direction

Fix a classical button sequence $w$ of length $t$. Let $\Phi_w,\Psi_w$ be the two channels with open slots and use **independent runs**, allowing local storage. Prepare one pair of independent fully mixed carriers per time. Measure each pair's swap sign, send one member through each history, then measure the sign on the corresponding outputs. Use the product of all signs.

The signed input is the full swap divided by $D^{2t}$. Expanding the swap in matrix units shows that the mean is
$$
 D^{-2t}\sum_{ij}\mathrm{Tr}
       \left[\Phi_w(E_{ij})^\dagger\Psi_w(E_{ij})\right]
   =\mathrm{Tr}(J_\Phi J_\Psi),
$$
where $J$ denotes the Choi matrix normalized to trace one for the whole sequence. This identity allows memory during either run. Independence *between* the runs is essential. Use the three comparisons with pairs of types $(\Phi,\Phi),(\Phi,\Psi),(\Psi,\Psi)$ and coefficients $1,-2,1$ to obtain $`\|J_\Phi-J_\Psi\|_2^2`$. Randomizing these terms proportionally to their absolute coefficients gives a score of magnitude four. The laboratory needs no calibrated internal direction. To test fresh noise against a given box, implement the comparison process using independently restarted one-button runs. It is the product of that box's true first-call channels.

One full-support randomization over button words of the single maximum length suffices in expectation. Each squared distance is nonnegative. Shorter words follow by padding them at the end with any calls and discarding the appended outputs. Thus a single scalar equality implies all the required table equalities. [Pairing.lean](Pairing.lean) verifies the real sum of squares and the propagation of equality, given tables containing the short coefficients. For example, one can tabulate all shorter words directly in the Hermitian bases below, padding unused coordinate positions with zeros. Passing from a single length to shorter words by discarding outputs is a separate written step. This gives no uniform stability under finite shot noise. Without an independent start or a duplicate, section 2 need not be implementable. See [the continuing sign test](Main.md) for a genuinely different question accessible on one running apparatus.

## 3. Why the finite length suffices

Choose a Hermitian orthonormal basis of carrier matrices for the analysis. The basis never enters the swap protocol. A letter $x$ now specifies the classical button and one input and one output basis index. Taking that coefficient of the joint channel gives a real linear map $T_x$ on hidden Hermitian matrices. Every matrix coefficient of the open process has the form
$$
            o(T_{x_t}\cdots T_{x_1}v)
$$
where $v$ is the initial density and $o$ is trace. This linear state space has dimension $h^2$. For classical memory only diagonal coordinates are needed.

Run two representations as a direct sum starting at $(v_1,v_2)$ and read the difference of the two traces. Starting at dimension one, the span reached by words of length at most $j$ grows strictly until it stops. One equality with the next span makes it invariant under every letter. Hence the span at $d_1+d_2-1$ contains all later vectors. If the readout vanishes on these short words it vanishes forever. [Span.lean](Span.lean) formalizes this argument. The convention in the code lists the latest letter first.

Linear representation methods have substantial precedents in [equivalence of sequential quantum circuits](https://arxiv.org/abs/1811.07722) and [learning finitely correlated states](https://arxiv.org/abs/2312.07516). The open-slot comparison is related to the [operational Markov condition](https://arxiv.org/abs/1801.09811). Here the lower examples and the access conditions matter as much as the dimension count.

## 4. What a genuine reverse buys

Assume each hidden coefficient representation has a positive definite real inner product, with $o(z)=\langle v,z\rangle$, and the same reversal of letters $`x\mapsto x^*`$ in both, with $`T_{x^*}=T_x^\dagger`$. A sufficient case uses maximally mixed hidden states, the scaled Hilbert–Schmidt product $h\mathrm{Tr}(X Y)$ on Hermitian matrices, and available adjoints of the joint channels with input and output indices interchanged. A weighted version is given in [Stationary](Stationary.md). Stationarity of the starting state or reversal symmetry of observed frequencies alone does not assert this relation.

Order the representations so $d_1\le d_2$. Agreement through $2d_1$ implies equal Gram matrices for the two reachable families of words of length at most $d_1$, since an inner product reads one word followed by a reversed word. In the paired span at that length, projection onto the smaller space is injective. A linear combination vanishing in that space has squared norm zero in the other. Thus the joint span at $d_1$ has dimension at most $d_1$. It had to stop growing by the preceding step. This proves the second bound together with section 3. [Mirror.lean](Mirror.lean) checks this argument.

Against a memoryless reference the first and second moments suffice. Every one-letter state splits into a part along the initial vector and a perpendicular remainder. The experiment with its reverse reads the squared norm, so equality with the memoryless prediction forces the remainder to vanish. This is a precise condition under which a short return comparison rules out a long hidden history.

## 5. Devices that attain the bounds

Here is a single construction for every pair of dimensions. Let $p=d_1-1$ and $q=d_2-1$ count available hidden directions perpendicular to the initial vector. For the general bound use them all. For the adjoint bound with $p\le q$, keep $p$ and $\min(q,p+1)$ and leave the other directions unused. In this section $p,q$ denote the retained counts. Set $N=p+q$. The desired first difference is at $N+1$. If $N=0$, two distinct visible unitary involutions already disagree at one call.

Work on the real Hermitian matrix space with orthonormal first vector $I/\sqrt h$ and $d-1$ traceless orthonormal vectors. For classical memory use the normalized constant vector and perpendicular coordinates. In either case start uniformly mixed and read total trace, so the first coordinate input and output factors cancel. For a sign $`s\in\{-1,1\}`$ use the hidden instrument

```math
         M_s=\frac12
              \begin{pmatrix}1 & s b^\top\\s a & C\end{pmatrix},
```

with unused coordinates zero. Here $a,b$ are small real vectors and $C$ is small real diagonal. This notation is the matrix of a linear map on Hermitian operators, extended complex linearly. At zero perturbation each sign is half the completely depolarizing map. Its Choi matrix is strictly positive. Thus sufficiently small perturbations make both maps completely positive. In the classical version all entries in the physical basis start strictly positive. The sum is unital, trace preserving and self-adjoint, leaving the uniform hidden state stationary. A fresh qubit undergoes identity or $Z$ according to the emitted sign. The joint channel is the sum of these carrier conjugations tensored with the corresponding $M_s$. It is unital and trace preserving. The sign itself need not be accessible.

For a sign word, expand the product of the displayed matrices from the top coordinate back to itself. After removing $2^{-t}$ the term staying on top throughout is one. Each excursion leaving it at position $i$ and returning at $j>i$ contributes

```math
               s_i s_j\,b^\top C^{j-i-1}a .
```

Sum products over all collections of disjoint closed intervals of positions, including the empty collection. This expansion is also invariant under reversal of the observed sign string.

### Matching until the very last call

For $j=0,\ldots,N-1$ put $w_j=(-1)^j\binom{N-1}{j}$. The finite difference of a polynomial yields

```math
 \sum_j w_j j^k=0\quad (0\le k<N-1),\qquad
 \sum_j w_j j^{N-1}=(-1)^{N-1}(N-1)! .
```

Assign $p$ indices to the first device, $q$ to the second. Put $C_{jj}=\epsilon j$. Choose $a_j b_j=\epsilon^2 w_j$ in the first and $a_j b_j=-\epsilon^2 w_j$ in the second. Either choice can be realized with $a_j=\epsilon$ and a suitable signed $b_j$. The perturbation $\epsilon>0$ is common and sufficiently small. Thus the two excursion sequences first differ at $k=N-1$ by a nonzero signed multiple of $\epsilon^{N+1}$.

All sign probabilities agree through length $N$. At length $N+1$ only the full interval can give the first difference. The sign-word probability difference is exactly
$$
          2^{-(N+1)}s_1s_{N+1}(-1)^{N-1}(N-1)!\epsilon^{N+1}.
$$
The endpoint swap score is the probability of equal signs for identity and $Z$ on a qubit. Its difference is half the signed coefficient after removing $2^{-(N+1)}$. For $D>2$ use a single-level sign flip. The same score difference acquires a positive multiplier $1-(1-2/D)^2$. The distinguishing measurement therefore exists under the stated swap controls. No shorter experiment even with arbitrary interventions separates the sign laws.

For the sharper adjoint bound the retained counts differ by at most one. Assign the alternating weights by sign, flipping **all** weights if necessary so the first device gets the $p$ positive ones. Now choose $a_j=b_j=\epsilon\sqrt{|w_j|}$ in both. The instrument branches are self-adjoint, as are the two visible conjugations. The shared reversal assumption is met. The overall gap may change sign but has the same magnitude. In contrast, for unbalanced counts the general construction can have self-adjoint *averaged* hidden dynamics and a reversible observed sequence while violating the common adjoint condition. These weaker properties alone cannot justify the shorter test.

## 6. Even all uninterrupted word channels can miss it

In the general construction with $N\ge1$, one can replace the two qubit actions by channels measuring $X$ and preparing a $Z$ eigenstate with the measured sign multiplied by $s$. They are unital. Each maps the $X$ component to $sZ$ and kills $Y,Z$. Every single call averaged over signs is completely depolarizing. Every two consecutive calls on the same qubit, without intervention, already depolarize for **each** sign pair. Thus all nonempty uninterrupted word channels agree at every length. Separate the first and last carriers instead. Their conditional swap score is $(1+s_1s_t)/4$, by the trace pairing of the two superoperators in the Pauli basis. This still sees the first difference. [Stationary](Stationary.md) gives a stronger example concerning exact communication rates.

[The tests](delay.py) check the finite difference identities and horizon counts, explicitly propagate sign probabilities, test physical Choi positivity in small dimensions and compare the endpoint signals. The coefficients may be extremely small. An exact length bound does not give a useful finite-shot guarantee by itself.
