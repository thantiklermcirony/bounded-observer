# Why a fixed closed reader eventually fails

**R561 · Written proof for independent review**  
[Construction with growing memory](Carrier.md) · [Resolution bound for unlimited memory](limits/Resolution.md)

This result allows the reader to intervene **at every move**. The cost is the total dimension of the coherent system present during the journey, including the probe, controls that keep information, and any environments. The proof permits different preprogrammed controls at every time. A deterministic timetable independent of the moves is free for this lower bound. There is no hidden source of fresh randomness. Any seed selecting different controls across runs must be included in the total coherent dimension, unless the route test is required conditional on that seed.

## 1. The comparison

Let $q$ be fixed and let the four traceless Hermitian matrices $Y_i$ generate $\mathfrak{su}(q)$ after multiplication by $i$. Put $Y_5=0$. The argument allows matrices depending on $R$ and converging to this quadruple. At each of $R$ steps use the current unlabelled channel once,

$$
 U_{ij}=\exp(i\epsilon Y_i)\exp(-i\epsilon Y_j),
 \quad i\ne j,\qquad R\epsilon\longrightarrow T\in(0,\infty).
$$

The move contributes $e_i-e_j$ to its tally with $e_5=0$. The instrument has fixed total dimension $D=q d$. One query acts as $U_{ij}\otimes I_d$. All intervening gates are lossless unitaries independent of the actual move. Arbitrary calibration, a mixed initial state, entangled probe and a final measurement are allowed. An instrument using measurements along the way is covered if all its processing can be kept coherently inside the same bound. Resetting from an unlimited environment would evade the hypothesis.

For an output event let $p_R(w)$ be its probability. Let $\eta_R$ be the greatest absolute difference of these probabilities among words of the same length $R$ and the same tally. Let $\Delta_R$ be the greatest difference on any two words of length $R$.

**Theorem.** If $\eta_R\to0$, then $\Delta_R\to0$. The same implication holds for total variation of a classical readout or trace distance of a designated output register, by choosing a separating event or effect along any contrary subsequence.

Thus dimensions tending to infinity are necessary for a stable nonzero distinction and vanishing worst-case route dependence on this horizon. The [cyclic construction](Carrier.md) shows that arbitrarily slow divergence suffices for selected alternatives. The theorem concerns vanishing error. A large fixed memory can meet a fixed nonzero tolerance.

## 2. Equal mean tallies at small signal

For two realizable tallies $a,b$ write $\ell(a)$ for their return norm, half the sum of absolute entries after restoring the fifth coordinate. If $\ell(a),\ell(b)\le R/4$ and $R$ is large, there exist words of length $R$ with these tallies differing in at most $m=\max(2,\ell(b-a))$ positions. Use a common prefix of length $R-m$ reaching $a$, then suffixes of length $m$ with tallies zero and $b-a$. One can pad each nonempty path one move at a time by splitting a move through a third door. A nonempty zero word begins with two inverse moves.

Replacing one query changes any probability by at most $C\epsilon$ by a unitary norm bound and telescoping. Therefore any two words with the above tallies differ in output probability by at most

$$
 2\eta_R+C\epsilon\max(2,\ell(b-a)).
$$

In particular take any two ensembles with independent choices of the moves at the separate slots. Assume the two mean tallies differ by $o(R)$ and have norms at most $R/8$. Their expected output probabilities differ by $o(1)$ when $\eta_R\to0$. Indeed, each ensemble has mean absolute fluctuations $O(\sqrt R)$ in its four counts by bounded increments. The probability of leaving the $R/4$ region vanishes. Apply the last bound to two independent draws. No unphysical idle move is required.

## 3. Remove the fixed gates from view

Move the known interleaving unitaries into a final effect and conjugations of each query. The query at slot $k$ now acts by

```math
 \mathrm{Ad}_{F_k^\dagger (U_{ij}\otimes I_d) F_k}
  = I + \epsilon\,\mathcal L_{F_k,ij}+O(\epsilon^2),
 \quad \mathcal L_{F,ij}(x)=[F^\dagger((iY_i-iY_j)\otimes I_d)F,x].
```

The estimates are uniform by finite dimension and bounded generators. Use the current generators in each expansion and the limiting generators in limits below.

Suppose a subsequence has a visible output difference. Pass to a subsequence with fixed dimension and convergent initial states and final effects, with limits $\rho$ and $M$. The empirical measures of $F_k$ converge weakly along a further subsequence by compactness. Choose a frame $F$ in their limiting support. Every fixed open ball of radius $\delta>0$ around $F$ contains at least $c_\delta R$ slots for large $R$, with $c_\delta>0$. They need not be consecutive.

Take the baseline slot distribution to be a fair choice of one fixed move or its reverse. Its mean tally is zero and its mean channel is $I+O(\epsilon^2)$ in every frame. The baseline expected response tends to $p_0=\mathrm{tr}(M\rho)$.

For an arbitrary deterministic sequence of words $w_R$ pass to a further subsequence on which the normalized tally converges to $v$. Replace each slot independently by the baseline unless the original move is used with probability $z$. Let $f_R(z)$ be the resulting expected response. It is a polynomial via the product of the averaged channels. On every complex disk $|z|\le B$, submultiplicativity bounds that product by

$$
 \exp(C R\epsilon^2+C B R\epsilon).
$$

Use, for example, the induced Hilbert–Schmidt norm. In particular the polynomials form a locally bounded normal family. The small real values of $z$ probe equal mean tallies. The value at one recovers the original word.

## 4. Concentrate a weak test in one frame

Choose any fixed finite ordered list of moves $a_l$ and positive real weights $t_l$. Negative durations can always be represented by reversing a move. Write $\nu=\sum_l t_l(e_{i_l}-e_{j_l})$. Partition selected slots near $F$ chronologically into as many groups as there are list entries, with each group size $m_l$ at least a fixed positive fraction of $R$ for this $\delta$ and list. In group $l$ use $a_l$ with probability $zRt_l/m_l$, otherwise the baseline. Outside the groups use only baseline. These prescriptions are physical on a nonempty interval of small positive $z$, although the interval may depend on $\delta$. The mean tally is exactly $zR\nu$.

Let $g_{R,\delta}(z)$ be this expected response. The product bound for complex arguments is now $\exp(CR\epsilon^2+CB R\epsilon\sum t_l)$ since the probabilities sum in absolute value over each group to $|z|Rt_l$. In particular it is uniform even when $c_\delta$ is small.

If $\nu=v$, section 2 implies $g_{R,\delta}(z)-f_R(z)\to0$ on a fixed real interval near zero for this $\delta$. If $\nu=0$, the same comparison holds with the baseline response. In either case it holds also at $z=1$. To see this, take any convergent-on-compacts subsequence of the difference polynomials. By the identity theorem its limit is zero. Local boundedness guarantees such a further subsequence from every subsequence, by Cauchy estimates and compactness. No experiment uses a probability above one. Polynomial continuation is a proof about the expected functions, with no claim of statistical stability under noisy extrapolation.

At $z=1$ the selected product differs in the limit by at most $C_{\rm list}\delta$ from the product obtained by using $F$ at every selected slot. Indeed the first-order generators are Lipschitz in $F$ and the integrated coefficient is bounded by $R\epsilon\sum t_l$. The product of norms remains bounded as above. The summed second-order remainder is $O(R\epsilon^2(1+\sum t_l))$. With the common frame, each group's product tends to $\exp(Tt_l\mathcal L_{F,a_l})$ by the exponential limit, because $m_l\to\infty$ for fixed $\delta$. Baseline slots contribute vanishing error even between selected slots. Multiplication follows the time order of the list.

Consequently, sending $\delta\downarrow0$ **after** the subsequence limit, the response of this ordered common-frame product equals $p_0$ for every zero-tally list. For a list of tally $v$ its response agrees with every subsequential limit of $p_R(w_R)$. This comparison is valid for each fixed list without a uniform positive lower bound on $c_\delta$.

## 5. Why no signal survives

Let $G$ be generated by the single-door flows $\exp(itY_i)$ with real $t$. Its closure is $SU(q)$ since the generated Lie algebra is $\mathfrak{su}(q)$. The closure of the subgroup generated by commutators of elements of $G$ is also $SU(q)$. For example it contains commutators of arbitrary group elements by continuity, and its Lie algebra contains every bracket by differentiating commutator curves. The off-diagonal matrix planes and diagonal differences are spanned by such brackets.

A commutator of two words and every finite product of such commutators has zero signed duration in each door, using reversed words for inverses. The moves through door 5 alone realize all those flows in the common frame, with the constant $T$ absorbed into the durations. Section 4 therefore makes the continuous function

```math
 U\ \longmapsto\
 \mathrm{tr}\!\left(M\mathrm{Ad}_{F^\dagger(U\otimes I_d)F}(\rho)\right)
```

constant on $SU(q)$. Now choose any list with the required tally $v$, for instance positive or negative moves relative to door 5. The comparison in section 4 gives $p_R(w_R)\to p_0$. The same argument for both words witnessing a separation, along a common subsequence, is a contradiction.

At fixed $q\ge3$ the [R560 microscopic argument](../Draft-R560/Microscopic.md) gives an absolutely continuous limiting distribution of rescaled matrices with generation almost surely. The deterministic theorem applies on convergent sequences with a generating limit. For convergence in probability, select a compact subset of the open generating set with arbitrarily high mass, as in the [earlier decoder proof](../Draft-R560/Readout.md), and argue by subsequences. The short horizon and bounded total coherent dimension matter. The proof gives no optimal rate of memory growth and no bound on readers with uncounted dissipative sinks.

## What changes if random controls come free?

Draw an independent random diagonal sign matrix at every slot. Conjugate the query by that known sign matrix and then forget the draw. Averaging the commutator generator removes every off-diagonal entry of $Y_i-Y_j$ in the chosen basis. The resulting first-order diagonal generators commute. The averaged product of the independent channels therefore differs from the unitary channel of $`\exp(i\epsilon\sum n_i\mathrm{diag}\,Y_i)`$ by $O(R\epsilon^2)$ uniformly in the word, by telescoping. Choose a basis diagonalizing a nonscalar generator, an input superposition of two unequal eigenvectors, and compare small opposite nonzero scaled tallies against door 5. The two relative phases can be made distinct with a fixed nonzero limiting separation in a suitable measurement. Padding with inverse pairs permits the fixed length up to rounding. Hence an unlimited source of unrecorded independent signs really can evade the closed-reader conclusion. Averages with this resource are different from a worst-route guarantee conditional on each random seed.
