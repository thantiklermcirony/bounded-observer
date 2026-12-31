# A correct label after the guess changes the rate

**Daniel John Murray · R495 · 31 December 2026 · Written proof**

[Guide](README.md) · [Accuracy certificate](Certificate.md) · [The hidden-label control](../Draft-R494/Turns.md) · [Conserving device](device.py)

## The timing is the experiment

Keep [the four-site clock](../Draft-R493/Qubit.md), independent equiprobable signs and a single persistent qubit of fixed gap. Each turn uses a fresh signal, fresh stationary resources and a time-translation covariant instrument with invariant classical outputs. The reader commits its guess and irreversibly discards the current signal and every ancillary quantum system. Only the reference qubit and the classical record remain. **Only then** supply the correct sign as an ordinary classical bit, before the next signal. The bit has a degenerate Hamiltonian and carries no coherent phase reference by itself. The reader may use it in the next control. No return constraint is imposed.

Score each guess by $xy$ for true sign $x$ and answer $y$, with values in $`\{-1,1\}`$. The expected fraction correct equals one half plus half the mean score. A wrong guess cannot be revised. Future signs are independent of the history.

With labels hidden the [best average accuracy](../Draft-R494/Rate.md) tends to $1/2$. With the timing above, the optimal long-run expected accuracy lies strictly between **68.88208% and 68.88216%**. The proof is a finite optimization followed by a [rational inequality check](Certificate.md). This is a comparison of physical information available to a device within a model. It is not a measured human learning rate.

## Exact decision equation

Set $p=(5-\sqrt5)/10,\ q=1-p$, $c=\sqrt{pq}=1/\sqrt5$, $w(s)=2\sqrt{s(1-s)}$, where $s$ is the lower-level probability of a pure unit-gap qubit. Write

```math
 A_P=Ps+(1-P)(1-s),\qquad
 (\mathcal B f)(s)=\frac12\sum_{P\in\{p,q\}}\max_{0\le d\le c w(s)}
\left[d+\sum_{\sigma=\pm1}\frac{1+\sigma d}{2}
 f\left(\frac{A_P}{1+\sigma d}\right)\right].
```

The exact optimal sum at gap one from this state is $U_N(s)$, with $U_0=0$ and $U_N=\mathcal B U_{N-1}$. The best choice of initial state and gap for every horizon is the balanced pure state at gap one.

## Reduction to a single real variable

1. A phase on a known qubit can be removed by a diagonal unitary. A diagonal filter permits arbitrary splitting of a pure state at $s$ into a classical ensemble of pure states at $s_i$ with $\sum_i\pi_i s_i=s$. The Kraus operators are $\mathrm{diag}(\sqrt{\pi_i s_i/s},\sqrt{\pi_i(1-s_i)/(1-s)})$, with endpoints trivial. They are allowed using a degenerate flag. Thus each pure-state value is concave in $s$, by running continuation strategies separately. Symmetry under $s\leftrightarrow1-s$ follows inductively from the equation below, exchanging $P=p,q$. The value on mixed states is bounded by the average pure-state values in any decomposition, by linearity for each fixed strategy. In particular it cannot exceed the balanced pure optimum.

2. One can measure which of the signal energy pairs $`\{0,1\}`$ and $`\{\sqrt5,1+\sqrt5\}`$ occurred, with no loss even for later decisions. The possible joint input energies are the translates of $`\{0,1,2\}`$ by $0$ and $\sqrt5$. No cross difference between these lists is $0$ or $\pm1$, so cross terms vanish from every conditional output qubit by energy conservation and invariant readout. A stationary ancilla can first be resolved into a classical mixture of pure energy vectors for the upper bound. Each signal pair has probability $1/2$, and within it the state is $(\sqrt P,x\sqrt Q)$, $Q=1-P$. With the signal first and qubit second, the four amplitudes in order $00,01,10,11$ are
$$
 a=\sqrt{Ps},\quad b=\sqrt{P(1-s)},\quad x f=x\sqrt{Qs},\quad x h=x\sqrt{Q(1-s)}.
$$
Only the matched middle two states can interfere in the guess probabilities, so the pair contrast is $d\le2bf=cw(s)$ by the contraction bound. Nonnegative $d$ suffices by relabeling guesses.

3. For an upper bound refine the invariant readout on the discarded systems into rank-one energy-resolved effects. Such a fine graining is available by keeping the entire dilation and choosing a basis in each degenerate eigenspace, also revealing any stationary mixture label. Given true sign and refined outcome the qubit is pure. Its two amplitudes arise from adjacent total energies, so at most one comes from an extreme energy $0$ or $2$ and the other comes from the middle energy $1$. Singletons may have a zero partner. Write the corresponding masses as $u_b$ (extreme) and $v_{x,b}$ (middle). The extreme mass is independent of $x$ and $\sum_b u_b=a^2+h^2=A_P$. By symmetry of the continuation value, take the extreme population $u_b/(u_b+v_{x,b})$ as its argument, whichever level is extreme. Group outcomes by $\sigma=xy$. Each group has probability $(1+\sigma d)/2$. Its total prior-weighted extreme mass is $A_P/2$ because each outcome enters that group for exactly one of the two signs. Jensen applied in each group gives the decision equation as an upper bound. This is an induction from the symmetric constant $U_0$.

4. The upper bound is achievable for every allowed $d$. Choose $\theta$ with $2bf\cos\theta=d$ (arbitrary at $bf=0$). Use the matched orthonormal basis $m_y=(|01\rangle+y e^{i\theta}|10\rangle)/\sqrt2$. For four degenerate classical flags $|y,\ell\rangle$, $\ell=0,2$, use the conserving isometry

```math
\begin{split}
 |00\rangle&\mapsto |00\rangle\sum_y |y,0\rangle/\sqrt2,\\
 |11\rangle&\mapsto |11\rangle\sum_y |y,2\rangle/\sqrt2,\\
 m_y&\mapsto (a|01\rangle|y,0\rangle+h|10\rangle|y,2\rangle)/\sqrt{A_P}.
\end{split}
```

The columns are orthonormal in each total energy. Read both flags, guess $y$, discard the signal. For each flag the signal is fixed, so the qubit is pure given $x$. Its extreme population equals $A_P/(1+xy d)$ on every positive-probability branch. The flag probabilities summed over $\ell$ are $(1+xy d)/2$. Correct known phases diagonally once $x$ arrives and use the continuation at the actual population, invoking symmetry only for equality of values. No energy-changing swap is assumed. The recurrence follows, with continuity by compact maximization after writing $d=t c w(s)$, $0\le t\le1$. Symmetry follows by exchanging $P,Q$, completing the induction.


## Why the long-run rate exists

Let $M_N=U_N(1/2)$ and $m_N=U_N(0)$. These are the maximum and minimum by symmetry and concavity. The operator $\mathcal B$ preserves order and shifts by constants. Thus $M_{n+k}\le M_n+M_k$ and $m_{n+k}\ge m_n+m_k$. Moreover $m_N=U_{N-1}(p)\ge 2p M_{N-1}+(1-2p)m_{N-1}$ by concavity, and $M_N\le c+M_{N-1}$. Since $1-2p=c$, induction gives $M_N-m_N\le c/(1-c)$. Splitting a long horizon into blocks plus a remainder now gives
$$
 \gamma=\lim M_N/N=\inf_{N\ge1} M_N/N=\sup_{N\ge1} m_N/N,\qquad
 \gamma N\le M_N\le\gamma N+\frac c{1-c}.
$$

## Why other spacings cannot win

The [certificate](Certificate.md) shows $\gamma>0.3776416$. Even with a history of true signs, any current sign is still fair and independent. The [single-use comparison](../Draft-R493/Qubit.md) bounds the contrast at either alternative useful gap by $q/2<0.362$. All other gaps give zero. Hence $M_N\ge N\gamma$ proves global optimality of gap one at every horizon. The following separate analytical argument also suffices to establish this spacing comparison without the numerical certificate.

For the lower bound always use $d=cw(s)$. The resulting conditional expectation of the next $w$ is

```math
 J(s)=\sum_{P=p,q}\sqrt{A_P}\max\{\sqrt{P(1-s)},\sqrt{(1-P)s}\}.
```

Indeed in each pair the two terms use $\sqrt{1\pm d-A_P}=|b\pm f|$. Put $\eta=41/100$. The function $(c-\eta)w(s)+\eta J(s)$ is symmetric and concave on each of $[1/2,q]$ and $[q,1]$, since on each interval the maximum has fixed choices and the geometric mean of two nonnegative affine functions is concave. At $1/2,q,1$ its values respectively are
$$
c-\eta+\eta\sqrt q,\qquad 2c(c-\eta)+\eta(q\sqrt{2/5}+\sqrt3/5),\qquad 2c\eta.
$$
All exceed $0.3629$ (use $`0.447213<c<0.447214`$, $\sqrt{2/5}>0.632455$, $\sqrt3>1.73205$). Thus current contrast plus $\eta E[w'-w]$ exceeds $0.3629$ uniformly. Telescope from the balanced qubit, whose initial $w=1$ is maximal. This proves the rate bound and the same strict finite-horizon lower bound $0.3629N$. At either other useful gap the R493 one-pair bound on every current contrast is at most $q/2<0.362$, even with past labels. All other gaps have zero contrast. Therefore gap one is globally optimal.

