# A quantum return test that survives hidden memory

**R574 · Conditional operator theorem and explicit controls**  
[Independent calculations](quantum.py) · [Transcript](quantum.txt)

A measured quantum system can give exactly the reversible walk needed for the four-bit experiment. It can also produce the same frequencies of single steps, pass every comparison of a word with its reverse, and give a different result on that experiment. What matters is which information about the previous step survives inside the instrument.

The stronger result below is that **the finite return-moment calculation can survive even when the site record has memory**. The relevant count is then bounded by the dimension of a space of matrices. Returns reveal only the part accessible from the port. The probability of reaching a marker has an independent upper bound from one-step data.

## 1. What the quantum premise supplies

Use the finite matrices, adjoints and trace of [the One Law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/THE_ONE_LAW.md). We additionally specify a preparation, available gates, projective instruments with the Born probabilities and a sampling clock. A representation theorem alone supplies no specific gate, reset or assignment of geometric volumes to quantum sectors.

Split the Hilbert space into site sectors $i$ of ranks $n_i$, with identities $I_i$. Measure the site at each tick. Within site $i$, with probability $\delta_i$ also measure a fixed orthonormal basis and discard its label. With probability $1-\delta_i$ retain the coherence in that sector. In matrix form the extra channel is

$$
 C_i X=(1-\delta_i)X+\delta_i\mathrm{diag}(X).
$$

At the distinguished port $o$ instead restore the state $I_o/n_o$ upon every visit. This is automatic for rank one. It makes successive excursions independent when the instruments have fresh randomness. Include holds at the port as immediate returns. Different branches have no direct transition between them.

First take the fixed step $U=U^\dagger=U^{-1}$. Such a step is the unit-time evolution with Hamiltonian $\pi(I-U)/2$ in suitable units. Another allowed experiment uses *any* unitary $U$ and chooses $U$ or $U^\dagger$ by an independent fair bit at **each** tick, unobserved. Holding one choice for a whole run changes the experiment.

## 2. Why the return law still has positive spectral weights

Work on the real Hilbert space of block Hermitian matrices with inner product $\langle X,Y\rangle=\sum_i\mathrm{tr}(X_iY_i)$. Let $Q_i$ retain just block $i$. The measured unitary before the extra channel acts by

```math
 (A X)_j=\sum_i U_{ji}X_i U_{ji}^\dagger .
```

In the randomized experiment average this operator with its adjoint. In either case $A$ is self-adjoint, preserves positive matrices and the identity, and is a contraction by unitary invariance and orthogonal projection onto blocks. Put $C=\bigoplus_i C_i$ with $C_o X=\mathrm{tr}(X) I_o/n_o$. Its positive square root $R$ fixes diagonal entries and multiplies off-diagonal entries by $\sqrt{1-\delta_i}$ within each ordinary block. At $o$ it is the reset itself. Thus

$$
 K=RAR
$$

is a self-adjoint contraction preserving positive matrices and the identity. Its eigenvalues may be negative.

The physical update is $CA$. In every measured word split $C=RR$. All site filters commute with $R$. The initial normalized sector identity and the final trace are unchanged by $R$. Moving the end factors out gives exactly the word probabilities computed with $K$ between site filters. In particular, from the fully mixed equilibrium each word and its reverse have identical probabilities by self-adjointness. The stationary one-step data are

$$
 \pi_i=\frac{n_i}{\sum_j n_j},\qquad
 P_{ij}=\frac{\langle I_j,K I_i\rangle}{n_i},\qquad
 c_{ij}=n_iP_{ij}=n_jP_{ji}.
$$

They are independent of the extra dephasing. This need not be a Markov description of longer histories.

**Return theorem.** For one branch $b$, write $I_b=\sum_{i\in b} I_i$, $Q_b=\sum_{i\in b}Q_i$ and $T=Q_b K Q_b$ restricted to that branch. Set

$$
 h=I_b/\sqrt{n_o},\qquad
 f=Q_b K I_o/\sqrt{n_o}=(1-T)h .
$$

The last equality is conservation of the identity and separation of branches. Starting at $o$, the probability of first entering this branch and the probability of first returning through it at tick $k+2$ are respectively

$$
 a=\langle h,f\rangle,\qquad D_k=\langle f,T^k f\rangle,\qquad k\ge0.
$$

These formulas follow by inserting the branch filter on every intermediate tick. For each eigenvalue $\lambda$ of $T$ put $`\omega_\lambda=\|\mathrm{Proj}_\lambda h\|^2`$ and $\beta_\lambda=1-\lambda$. Hence

$$
 a=\sum_\lambda\beta_\lambda\omega_\lambda,\qquad
 D_k=\sum_\lambda\beta_\lambda^2\lambda^k\omega_\lambda .
$$

There is no contributing atom at $-1$, since the sum of the even return probabilities is finite and their spectral terms are nonnegative. An atom at $+1$ contributes to neither observation. Summing the geometric series and its derivative gives

```math
 \sum_{k\ge0}D_k=a,\qquad
 \boxed{\sum_{k\ge0}(k+1)D_k
   =\frac{\sum_{i\in b} n_i}{n_o}-\|\mathrm{Proj}_{1}h\|^2 .}
```

The second quantity is the expected number of off-port ticks in this branch per trial, including trials entering a different branch. A component at eigenvalue one is called dark here because it cannot be counted from these returns.

For $a>0$ use atoms $z=a\beta_\lambda$ of mass $\nu_\lambda=\beta_\lambda\omega_\lambda/a$ whenever this is positive. These give a probability law on $(0,2a]$ with at most

$$
 N_b=\sum_{i\in b} n_i^2
$$

atoms, since a complex Hermitian block of size $n_i$ has real dimension $n_i^2$. The bound can use $n_i$ instead of $n_i^2$ on a fully dephased block by restricting to the range of $R$. Directly,

$$
 J_0=1,\qquad
 J_j=a^j\sum_{k=0}^{j-1}(-1)^k {j-1\choose k}D_k
 =\sum_\lambda\nu_\lambda z_\lambda^j,\qquad
 M_{\rm accessible}=a^2\sum_\lambda\nu_\lambda/z_\lambda .
$$

Thus the finite moment argument applies with this bound. Moments through degree $2N_b-1$ suffice by the Vandermonde matrix on the union of two candidate supports. They require exact returns through tick $2N_b$ and the entry probability. This gives no uniform finite-sample precision.

**A dark sector made barely visible.** A rank-one port exchanges with the normalized uniform vector of an $m$-dimensional branch, leaving its orthogonal complement fixed. At $\delta=0$ the first return is certain on tick two. For $\delta>0$ put $`a_*=\delta(1-1/m)`$ and $`b_*=\delta/m`$. Then

```math
 D_0=1-a_*,\qquad D_k=a_* b_*(1-b_*)^{k-1}\quad(k\ge1).
```

Indeed a missed return leaves the uniform mixed state on the orthogonal complement before extra dephasing. Its diagonal is $I/m$, giving the repeated chance $`b_*`$. The mean off-port time changes from one to $m$ while the total variation distance of the entire return laws is only $`a_*`$. This is consistent with the role of accessible dimension in [quantum recurrence](https://arxiv.org/abs/1411.0568) and [generalized Kac identities](https://arxiv.org/abs/1510.09031).

## 3. A bound on marker success and a physical intervention

Let $M$ be a set of marker sites, $I_M$ its sector identity, and $H$ all sites except $o$ and $M$. The probability of hitting $M$ before returning to $o$ is

$$
 \boxed{\displaystyle
 p_M=\frac1{n_o}\min_{X_o=0,\ X_i=I_i\ (i\in M)}
       \langle X,(1-K)X\rangle .}
$$

To prove it, set $X_H=\sum_{j\ge0}K_H^j Q_H K I_M$ for the compression $K_H$ to $H$. The partial sums increase in positive matrix order and are bounded above by $I_H$ by conservation, so they converge. This is the sum over histories first hitting a marker. With the prescribed boundary values, $(1-K)X$ vanishes on $H$. The form is nonnegative, so $X$ minimizes it. Pairing against the total identity shows that its energy is $\langle I_o,KX\rangle$, which divided by $n_o$ counts exactly those histories including a direct hit.

Restrict the trial matrices to $X_i=u_i I_i$. Their energy is $`\sum_{i<j}c_{ij}(u_i-u_j)^2`$. The ordinary network conductance divided by $n_o$ is therefore an **upper bound**. It is attained precisely when a minimizing scalar trial also solves the matrix equation on the interior.

In fact increasing any interior $\delta_i$ cannot decrease $p_M$. Write $Y=RX$. The energy to minimize becomes

```math
 \tfrac12\|UY-YU\|_{\rm HS}^2+
 \sum_{i\in H}\frac{\delta_i}{1-\delta_i}
 \|Y_i-\mathrm{diag}(Y_i)\|_{\rm HS}^2 .
```

Use the block diagonal embedding for $Y$. The first term equals $\langle Y,(1-A)Y\rangle$ by expanding the square. The rest equals $`\|X\|^2-\|Y\|^2`$ after minimizing over preimages with the fixed boundary. At $\delta_i=1$ constrain $Y_i$ to be diagonal. Thus changing only the hidden readout can move a hitting probability while the measured pair frequencies stay fixed.

For the separate complex involution in [the checks](quantum.txt), direct first-hit sums at $\delta=0,1/2,1$ gave $0.4135434,0.4247505,0.4293430$. The scalar upper bound was $0.4300437$. Full dephasing in an arbitrary basis need not saturate the bound.

## 4. A finite unitary that does give a reversible site walk

Let $c_{ij}=c_{ji}$ be nonnegative integer channel counts on a connected graph and $n_i=\sum_j c_{ij}$. A diagonal count means that many holding channels. Pair each outgoing channel with its reciprocal by a swap $S$, fixing holding channels. Let $V$ be the direct sum of the discrete Fourier matrices of the sites and set $U=V^\dagger S V$. This unitary is its own adjoint.

After measuring the full basis and forgetting the channel label, every possible basis state at $i$ puts exactly $c_{ij}/n_i$ of its probability at $j$. Indeed $V$ spreads it evenly over the $n_i$ channels, $S$ routes them, and the final $V^\dagger$ preserves the norm in each sector. The site path is exactly Markov for every history. Even the port needs only full dephasing here. This realizes any rational reversible transition law by clearing the denominators of its stationary flows. An irreducible rational transition matrix has rational stationary probabilities by linear elimination. In contrast a single rank-one sector per site with unitary evolution gives a doubly stochastic law and therefore uniform stationary weights when irreducible.

**Why the hidden measurement matters.** With site projection alone at $j$, consider a fully mixed equilibrium arrival $i\to j$. Let $B=U_{ji}$ and $F=\mathrm{tr}(BB^\dagger)>0$ for a fixed involution. The observed one-step reverse chance is $P_{ji}=F/n_j$. Conditional on the preceding arrival, the immediate reverse chance is $\mathrm{tr}[(BB^\dagger)^2]/F$. Its ratio to $P_{ji}$ is at least $n_j/\min(n_i,n_j)$ by the rank bound and Cauchy–Schwarz. Unequal ranks force extra reversals in one orientation under pure site projections. This obstruction uses the involution.

For the Fourier swap, keep $\delta_o=1$ and $0<\delta_j\le1$ elsewhere. The exact site law given arrival $i\to j$ is

```math
 \Pr(k\mid i,j,\text{earlier history})
 =(1-\delta_j)\mathbf1_{\{k=i\}}+\delta_j P_{jk}.
```

Without the extra measurement the arrived state is in the sector of channels just swapped from $i$, expressed in the rotated basis. The next involution sends it back to $i$ with certainty. With full dephasing every basis label gives the same probabilities. Thus three-time frequencies identify $\delta_j$ whenever some incoming neighbor has $P_{ji}<1$.

**Classical equivalence for every word.** Define the channel mixing matrix $`C'_j=(1-\delta_j)I+\delta_j\mathbf1\mathbf1^\top/n_j`$. The row walk $C'S$ on channels has the above site law. Its block square root $R'$ replaces $1-\delta_j$ by $\sqrt{1-\delta_j}$ and is nonnegative and doubly stochastic. The walk $R'SR'$ is symmetric and stochastic. Site filters commute with $R'$, and uniform initial blocks and final sums are unchanged by it. Hence every equilibrium site word, or word starting at the mixed port, has exactly the same probability in this classical reversible realization. A passive site record cannot distinguish these two implementations.

## 5. The hidden correction and two failed controls

The hitting calculation in this special model has an exact scalar replacement. Set $\delta_i=1$ at absorbing boundaries for this calculation and use

$$
 \widetilde c_{ij}=\frac{c_{ij}}{\delta_i^{-1}+\delta_j^{-1}-1}\qquad(i\ne j).
$$

Indeed let $h(i,j)$ be the chance of success after arrival from $i$ at $j$, and $v_j=\sum_k P_{jk}h(j,k)$ in the interior, with boundary values zero and one. The equation $h(i,j)=(1-\delta_j)h(j,i)+\delta_j v_j$ holds also at absorption. Solve the pair in opposite directions to obtain

$$
 \delta_i[h(i,j)-v_i]=
 \frac{v_j-v_i}{\delta_i^{-1}+\delta_j^{-1}-1}.
$$

Summing with weights $c_{ij}$ gives the harmonic equation with $\widetilde c$. At the port the outgoing current divided by the **original** $n_o$ gives the success probability. The time spent off-port still measures the original masses when all $\delta_j>0$. The directed-edge chain is irreducible since a fresh random step is always possible. Its stationary weights on directed pairs are $c_{ij}/\sum n_k$ by direct summation. The fully dephased port regenerates the site law, giving mean visits $n_j/n_o$ per excursion.

* **A four-bit failure, 20 states.** Take $c_{ox}=1,c_{xx}=2,c_{oa}=c_{ay}=4$ and no other contacts except reciprocals. Mark $x$ and $y$ in the two arms. The stationary mass ratio $r=(n_a+n_y)/n_x=4$ stays fixed. Set only $\delta_a=\delta$ below one. Successful excursions favor $y$ over $x$ by odds $t=2\delta$. With independent stationary off-port branch comparisons and independent successful excursions, the R573 directed mean $(r-1)(t^2-r)/[(1+r)^2(1+t)^2]$ changes from zero at full dephasing to $-9/100$ at $\delta=1/2$. Even the stationary site transition table stays the same.
* **A three-tick failure, 44 states.** Use $c_{ox}=1,c_{oy}=4$ and holds $5,1,28$ at $o,x,y$. With common arm dephasing $\delta$, the immediate return chance after entry to $i$ is $1-\delta+\delta P_{io}$. Write $a_i=P_{oi}$. The product of the two signed branch choices on paths $o,i,o,j$, zero on other paths, has mean $(1-\delta)(a_y-a_x)^2$ since $a_xP_{xo}=a_yP_{yo}$. This gives zero then $9/200$ for the same two settings. The markers are now the first sites, so the longer marker odds still pass.

**An explicit geometric control.** Attach two cubic grids of side $L$ to the port, each with its own integer $L$. Give every site $2d$ unit channels along the signed axes. Reflect missing directions as holds except for the entry face whose missing inward channels lead to the port. Mark the opposite layer. The arm mass is $2dL^d$. Under full measurement the hit potential at layer $j$ is $j/L$, by the nearest-neighbor equation and reflecting sides. Thus the current is $L^{d-1}/L$. The two ratios realize the R573 powers exactly. For length two versus one the [rational checks](quantum.txt) give the directed means $-28/729,0,992/88209$ in dimensions three, four and five. Here dimension and the unit contacts were built into the apparatus.

## 6. What a fresh thermal copy can supply

For any finite transition matrix $P$ the map $|i,0\rangle\mapsto\sum_j\sqrt{P_{ij}}|j,i\rangle$ is an isometry on the input subspace and extends to a unitary. Measuring the first register and replacing the second by a fresh blank realizes $P$. It uses preparation and reset.

For reversible $P$ with arbitrary strictly positive stationary weights $\pi_i$, an alternative uses one fresh Gibbs copy per step. Choose $\beta>0$ and $E_i=-\log(\pi_i)/\beta$. For every unordered pair $i\ne j$ apply on $|i,j\rangle,|j,i\rangle$ the real involution

```math
 \begin{pmatrix}\sqrt{1-q_{ij}}&\sqrt{q_{ij}}\\
 \sqrt{q_{ij}}&-\sqrt{1-q_{ij}}\end{pmatrix},
 \qquad q_{ij}=\lambda P_{ij}/\pi_j .
```

Fix equal pairs. Detailed balance makes $q_{ij}=q_{ji}$. Choose $0<\lambda\le1$ small enough for all $q_{ij}\le1$. Each block preserves total energy. With a fresh copy in $`\gamma=\mathrm{diag}\,\pi`$, the system moves by $(1-\lambda)I+\lambda P$ exactly. The common slowdown preserves stationary masses and scales all off-diagonal conductances equally, so the two branch odds are unchanged. Tick distributions must use the slowed law.

The Heisenberg step also obeys the one-step GNS balance identity. Embedding $X\mapsto X\otimes I$ is isometric in $\langle X,Y\rangle_\gamma=\mathrm{tr}(\gamma X^\dagger Y)$ with joint weight $\gamma\otimes\gamma$. Its adjoint takes the bath expectation. Conjugation by this involution is self-adjoint for the joint weight because it commutes with that weight. Its compression is therefore self-adjoint. For prior context see [open quantum walks, §6](https://arxiv.org/abs/1402.3253), [elementary thermal operations](https://arxiv.org/abs/1607.00394) and [GNS detailed balance](https://arxiv.org/abs/1810.00906). This construction assigns the energies and exchanges. Equilibrium alone does not select them.

Run `python quantum.py` with NumPy and assertions enabled. The script compares density matrices with exact directed recurrences and the hidden classical model, checks 24 exact hitting problems, and checks the Gibbs construction on all matrix units. The results concern a specified measurement schedule. Replenishing apparatus states, equating stationary masses with physical volumes and identifying a gravitational coupling remain separate physical questions.
