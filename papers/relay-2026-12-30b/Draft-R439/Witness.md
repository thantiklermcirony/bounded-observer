# One examiner forces the memory rate

**Daniel John Murray · Bounded Observer R439 · 30 December 2026 · Written proof for review**

[Main theorem](Main.md) · [Finite inequalities in Lean](Collision.lean) · [Calculation](bins.py) · [Transcript](bins.txt)

The examiner can have a single fixed control law and a pure starting state. Its final question may depend on the simulator being tested. The distinction matters because the error in [Main](Main.md) is a supremum over all final binary effects.

## A small example

Prepare $\ell$ qubits in $|+\rangle^{\otimes\ell}$ and rotate the ring by one place before each visit to the noisy port. Let the reference noise choose $I$ or $Z$ fairly and independently on every visit. By tick $n\ge\ell$ every site has been visited. Its final $X$ sign is the parity of a nonempty set of fair independent bits. The sets for distinct sites are disjoint, so the ideal state is $I/2^\ell$.

A simulator with private dimension $m$ and initial rank $r$ leaves an examiner state of rank at most $mr$. Indeed the joint state still has rank $r$ after unitary evolution. Tracing over the private space takes each pure component to rank at most $m$. Let $P$ project onto the support of the simulator's examiner state. That event has probability one under the simulator and at most $mr/2^\ell$ under the ideal law. Thus
$$
 \epsilon\ge 1-\frac{mr}{2^\ell}.
$$
With eight examiner qubits and a four-dimensional private register, even the largest allowed rank $r=4$ gives error at least $15/16$. A pure private launch gives at least $63/64$. The ring needs no additional clock. The support test can be chosen separately for each proposed replacement.

## An examiner for arbitrary Pauli weights

Fix horizon $n$, dimension rate $b\ge0$ and Pauli distribution $p$. Use
$$
 L=4\cdot2^{\lfloor bn\rfloor}
$$
orthogonal labels. The two low bits label the Bell basis $(P_j\otimes I)|\Phi\rangle$, with $P_0,P_1,P_2,P_3=I,X,Z,Y$ and $|\Phi\rangle=(|00\rangle+|11\rangle)/\sqrt2$. The first qubit is the port. The remaining label bits are an ordinary register. Acting on the port by $P_j$ changes the label $y$ to $y\oplus j$ up to a phase, where $\oplus$ denotes bitwise exclusive or.

Start in label zero and clock position zero. For a fixed list of permutations $\pi_1,\ldots,\pi_n$ the same examiner unitary acts before each noise application by
$$
 |c,y\rangle\longmapsto |(c+1)\bmod n,\ \pi_{c+1}(y)\rangle .
$$
This is a bijection of an orthonormal basis. The clock is part of the examiner, whose full dimension is $nL$ and whose upper log rate is $b$. The permutation list is encoded in that one unitary. The model charges no extra resource for its description or synthesis.

For a Pauli history $x=(x_1,\ldots,x_n)$ let $f(x)$ be the final label given by $y_0=0$ and $y_j=\pi_j(y_{j-1})\oplus x_j$. Its probability is $w_x=\prod_j p_{x_j}$. The reference is a classical mixture of error histories, so their individual phases cancel in the density matrix. The ideal final state $\rho_n$ is diagonal on $|0,y\rangle$ with weights $\sum_{x:f(x)=y}w_x$.

## Why distinct histories rarely share a label

Choose the permutations independently and uniformly for the design calculation. For $x\ne z$ let $j$ be their last differing position. Condition on all earlier permutations. If the incoming labels coincide, the distinct errors at $j$ separate them. If the incoming labels differ, their images under $\pi_j$ are a uniform ordered pair of distinct labels. Given the first image, just one of the other $L-1$ possibilities equals it exclusive-or $x_j\oplus z_j$. All subsequent updates are the same bijections for the two histories. Hence
$$
 \Pr[f(x)=f(z)]\le \frac{1}{L-1}.
$$

Fix a threshold $\lambda\ge0$. Keep the light histories $w_x\le\lambda$, denote their mass by $u$ and their final label weights by $z_y$. Expanding the square and averaging gives
$$
 \mathbb E\sum_y z_y^2
 \le \sum_{\rm light} w_x^2+
 \frac{u^2-\sum_{\rm light} w_x^2}{L-1}
 \le \lambda+\frac1{L-1}.
$$
Choose one list attaining at most this last bound. No further random choice of permutations is made. [Collision.lean](Collision.lean) checks the finite averaging implication from a supplied pairwise collision bound and the following scalar capture inequality.

For any orthogonal projection $P$ of rank at most $k$ on the **entire** examiner, let $v_y=\langle0,y|P|0,y\rangle$. Even if $P$ mixes clock positions, $0\le v_y\le1$ and $\sum_y v_y\le k$. The heavy part has mass $1-u$. Cauchy–Schwarz yields
$$
 \mathrm{Tr}(P\rho_n)
 \le 1-u+\sum_y v_y z_y
 \le 1-u+\sqrt{k\left(\lambda+\frac1{L-1}\right)}. \tag{1}
$$
This bound holds simultaneously for every projection and rank with the chosen list.

## A finite bound from a probability table

Let $0\le\epsilon<1$, $0<\eta<1-\epsilon$, and let $K$ be the least number of complete histories with combined probability at least $1-\epsilon-\eta$. Set $\lambda=1/K$. Fewer than $K$ histories can have weight strictly above $\lambda$, so their total mass is below $1-\epsilon-\eta$. Thus $u>\epsilon+\eta$.

For an examiner constructed with this threshold, a replacement attaining error at most $\epsilon$ must give its own output support ideal probability at least $1-\epsilon$. Applying (1) with $k=mr$ gives the necessary bound
$$
 \boxed{\displaystyle mr\ge\frac{\eta^2}{1/K+1/(L-1)} .}
$$
The list may depend on the threshold. It is fixed before seeing the replacement.

## A single sequence for the asymptotic converse

Put $H=H(p)$ and $R=\min(b,H)$. Use the single threshold sequence
$$
 \lambda_n=2^{-n(H-n^{-1/4})}.
$$
On the positive support of $p$, the random variable $-\log_2 p_X$ has finite variance $V$. A heavy history has sample mean below $H-n^{-1/4}$. The weak law in its Chebyshev form gives $1-u\le V/\sqrt n$. For every fixed $\delta>0$ and every $k\le 2^{n(R-\delta)}$,
$$
 k\lambda_n\le 2^{-n\delta+n^{3/4}},
 \qquad \frac{k}{L-1}\le 2^{-n\delta},
$$
using $L-1\ge2^{bn}$. Both bounds vanish. Consequently (1) gives vanishing ideal mass on **every** such support. The same examiner sequence works for all $\delta$ and all simulator proposals. If the simulator's private dimension times initial rank falls below this threshold on a subsequence, the support test has error tending to one there. [Main](Main.md) applies this conclusion also to the large eigenvalues of a nonuniform private launch.

## Reproducible checks

[The calculation](bins.py) uses the nonuniform law $(0.4,0.3,0.2,0.1)$, enumerates all histories in each fixture and exhausts the small permutation ensembles directly or by equal-multiplicity classes. It also applies the actual complex Bell operations with a cyclic clock. The full and light spectra agree with the label counts. In [the recorded example](bins.txt) with 128 labels and six visits, the 16 largest eigenvalues capture $0.176390$. The omitted mass $0.823610$ exceeds the lower bounds $0.225263$ from (1) and $0.379395$ from the realized light collision sum. The finite script calls the label count $d$ and the tested projection rank $r$. Here they are $L$ and $k$.
