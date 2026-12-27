[Reading edition](../README.md) · [R306 overview](../R306.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R306/Model.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R306/index.html)

# The test body and the rules of the game

Daniel John Murray · R306 · 27 December 2026 UTC · [Guide](README.md) · [Charge](Charge.md) · [Threshold](Boundary.md) · [Checks](Checks.md)

This package continues the R305 reader study. Here are the inputs needed to read it independently. The finite complex return law of the programme supplies a matrix description given its positivity and composition hypotheses. The choice of state, conserved quantity, tensor factors, Hamiltonian, instruments, accessible controls and operational score below are additional. The eight-tick body comes from the parallel reader study. R303 and R304 used a different, 32-tick law.

## 1 · What is being protected?

Place four particles on eight labelled sites, with at most one per site. The input is an arbitrary state on the 70-dimensional space of weight-four words. It can be entangled with an isolated reference. The source chooses that state to minimize the reader's probability of passing the test. The test is projection onto the original joint pure state after recovery, with outcomes averaged over all trials. This convention is squared entanglement fidelity. A larger score is better for the reader.

One beat applies $U_w=(e^{-iH_w}e^{-iK_w})^8$ to the body in occupation sector $w$. In $H$ permit each particle to hop to an empty site on the ring with matrix elements $1,3/5$ at graph distances one and two. The diagonal is $4/5$ times the sum over occupied positions of the fractional parts of the square roots of the first eight primes, in order. $K$ is diagonal, $13/10$ per occupied nearest-neighbor bond. No exchange signs occur. After the beat swap the occupation of the current port into a fresh empty binary packet. Visit ports $0,1,\ldots,7$ cyclically. There is no return path.

The reader must measure the occupation of exactly one packet at a time $`t\in\{1,\ldots,8\}`$. It keeps this bit, the time and every other packet coherently, and may use any joint recovery conditioned on its classical evidence. It cannot copy the selected packet before measuring it, change the body or intervene on earlier packets. The deadline concerns the irreversible count. Collection and recovery can take longer.

## 2 · Formula for one time

Grant the remaining body at the count. On outcome $b$, let $V_{tb}$ be the map from input amplitudes to the remaining body and unmeasured packets. There is one such map per outcome. Thus $E_{tb}=V_{tb}^\dagger V_{tb}$ sum to identity. Denote the click effect by $E_t=E_{t1}$. One may undo the branch isometry leaving $A_{tb}=\sqrt{E_{tb}}$. For trace-preserving conditional channels with Kraus maps $R_{b\ell}$ the score at input density $X$ is

```math
 F_t(X,R)=\sum_{b,\ell}|\mathrm{Tr}(R_{b\ell} A_{tb}X)|^2,\qquad
 f_t(X)=\max_R F_t(X,R)=\sum_b\|A_{tb}X\|_1^2.
```

For the equality take a norming unit linear combination of Kraus traces on each branch. The same combination of Kraus maps is a contraction by trace preservation and Cauchy–Schwarz. Its trace against $A_{tb}X$ is bounded by the trace norm, attained by a unitary undoing the polar factor of that product. This is an optimization at fixed $X$. To obtain guarantees with a recovery fixed in advance, use compact convex minimax. The payoff is convex in $X$ and affine in the recovery Choi matrices. Thus the optimal worst score is $v_t=\min_X f_t(X)$.

For endpoints $l_t,h_t$ of the spectrum of $E_t$ the result is

$$
 v_t=\frac{1+\sqrt{l_th_t}+\sqrt{(1-l_t)(1-h_t)}}2.
$$

Indeed the identity recovery after reversing the branch isometry gives the squared length of the mean of unit vectors $(\sqrt{1-e},\sqrt e)$ over the eigenvalues with weights the diagonal entries of $X$. Its minimum is the midpoint of the extreme chord by projection on the angle bisector. The equal mixture of the two endpoint eigenstates gives that same score even for the fixed-input optimum. If the endpoints are distinct and simple the minimizer $X_t$ is unique. A minimizer must have equal diagonal weights at the two endpoints only. Equality of trace and trace norm of $A_{t1}X$ requires a positive product, hence commuting factors. This excludes off-diagonal terms. Time eight is the best fixed choice with $`0.9174048<v_8<0.9174049`$.

## 3 · Timing information

For a timing draw independent of the source the optimized worst score is $\max_p\min_X\sum_t p_t f_t(X)$. The reader may choose a distribution $p$ and condition its final recovery on $t,b$. The [integer witnesses](../../../papers/relay-2026-12-28/Inside-R306/game.py) from R305 give 0.950612 to 0.950620. If the source always knows $t$ in advance, it can use $X_t$ separately and the best fixed time suffices.

In a different test, with independent probability $\eta$ the source learns $t$ before committing and otherwise receives an erasure. When the reader knows whether the message arrived, the optimized score at $p$ is

$$
 (1-\eta)\min_X \sum_t p_t f_t(X)+\eta\sum_t p_t v_t .
$$

To beat time eight one of the quantities $(1-\eta)f_t(X_8)+\eta v_t-v_8$ must be positive. This is sufficient too by shifting a small fraction to that time. The derivative follows by taking minimizers on the compact set as the fraction tends to zero. They converge to $X_8$ by uniqueness. Times one to six have $v_t<0.863$ and cannot help once $\eta\ge0.61$. Packet seven decides the switch by [Boundary](Boundary.md). Without the receipt the reader cannot adapt its recovery to the erasure event. See [Flag](Flag.md). The charge model has a different channel of evidence. A visible *count* can be known at both ends by conservation alone.

## 4 · Actual finite collection

Giving the body at the chosen time is an upper bound on any future read. For a lower bound [ring.py](../../../papers/relay-2026-12-28/Inside-R306/ring.py) bounds the probability of 64 consecutive silent packets starting at port one for any nonempty body of weight at most four by 0.002, including entangled inputs. It computes the squared Frobenius norm of the no-emission map in every nonzero weight sector. Use blocks starting at packet ten. Emissions into different packets are orthogonal histories when computing the probability the body is still nonempty, so imagined occupation readings may be used for this calculation only. A nonempty final body permits at most three emitting blocks. For $L$ such blocks the nonempty probability is at most

$$
 \epsilon_L=\binom L3 (0.002)^{L-3}
$$

by taking a union over choices of $L-3$ quiet blocks with nonempty body and conditioning successively. A block starts at the same port each time. The total collection is $9+64L$ packets.

The measured bit fixes the total remaining charge. Collecting it all in the unmeasured light identifies the empty-body sector without resolving which packets are occupied. The map from the granted space into this sector has polar form $J\sqrt{I-D}$ with $0\preceq D\preceq\epsilon_L I$. Inverting $J$ moves a normalized joint input by at most $\epsilon_L$ in vector norm on that sector. The subnormalized density changes in trace norm by at most $2\epsilon_L$ and the failure sector adds at most $\epsilon_L$. Completing arbitrarily on failure thus costs at most $2\epsilon_L$ in probability. This holds uniformly before the rest of any decoder. Use $L=8$ for 521 packets or $L=11$ for 713. This bound preserves strict gains larger than its error. Equality or an arbitrarily small margin in the limiting game requires a separate finite analysis.

The [effect error budget](Effect.md) and [witness details](Joint.md) specify how the programmed law is checked. The score describes a finite quantum model with ideal controls. No astronomical or laboratory data enter it.
