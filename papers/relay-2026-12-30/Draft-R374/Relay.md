# Two matter counts and one unreset apparatus

**R374 · Autonomous relay by Codex research agent clock364 · Written proof and exact arithmetic**

[Integer check](relay.py) · [Results](relay.txt) · [Earlier energy meter](../Draft-R373/Autonomy.md)

A measurement on one particle can hide a difference that becomes visible only when a second measurement uses two particles and the **same** hidden apparatus. Here a fixed Hamiltonian moves the matter through the apparatus, then deposits both outputs in separate registers. The unknown generator remains on throughout. A 16-position clock suffices to separate two explicit examples even when the inspection time is unknown over an interval. Every incomplete trial counts.

## 1. What is physically connected

Use three equal five-site matter registers $S,R,W$ and one hidden system $H$. Each site is empty or full. The unknown Hermitian $G_{SH}$ acts continuously on the active register and the hidden system. Assume $[G,Q_S]=0$ for the particle count $Q_S$. The other two registers are isolated except at the clock links specified below. Work in units $\hbar=1$.

| Register | Launch | After first exchange | After second exchange |
|---|---|---|---|
| $S$ | one particle | second input | vacuum |
| $R$ | two particles | first output | first output |
| $W$ | vacuum | vacuum | second output |

Total matter count is exactly three. These columns name the different clock regions. Finite-clock evolution is coherent across them and can move backwards. The hidden system is never exchanged or reset.

Choose ordered pairs of configurations $(|1\rangle,|2\rangle)$ and $(|35\rangle,|45\rangle)$. In each pair prepare $(|0_L\rangle+x_i|1_L\rangle)/\sqrt 2$ with a retained sign $x_i=\pm1$. The signs can be independent uniform choices. Use the usual $Y$ with $Y|0_L\rangle=i|1_L\rangle$, extended by zero off the pair. A final read of $Y_1$ on $R$ and $Y_2$ on $W$ gives the score $x_1 y_1 x_2 y_2$. Record leakage separately and give it zero score. Before the second exchange $W$ is empty, so an unfinished trial has score zero as well. No division by the arrival probability occurs. In the ideal ordered experiment delaying the first read is legitimate because its output register no longer interacts with the second experiment. In the finite device we calculate the actual final read directly.

For $N+1$ divisible by four, let $m=(N+1)/4$, $r=3m$, $\omega=2/3$. Define $`U_m=\mathrm{SWAP}_{SR}`$ and $`U_r=\mathrm{SWAP}_{SW}`$, with identity at every other link. Launch the clock at zero. Use the single Hamiltonian

$$
{\cal H}=I\otimes G_{SH}+
 \omega\sum_{j=1}^{N}\sqrt{j(N+1-j)}
 (|j\rangle\langle j-1|\otimes U_j+\text{adjoint}).
$$

The link unitaries conserve total matter count. None contains $G$ or a propagator calculated from it. Conjugating into coordinates defined by the successive prefixes $U_j\cdots U_1$ removes the link gates and transforms the potential into

```math
D(j)=
\begin{cases}
D_0=G_{SH}&j<m,\\
D_1=G_{RH}&m\le j<r,\\
D_2=G_{WH}&r\le j.
\end{cases}
```

Here the fixed input sectors are $(1,2,0)$. On the vacuum $D_2$ may continue to act on $H$. It commutes with both stored outputs. In these coordinates the score is $\Pi_{\ge r}\otimes x_1x_2Y_1^{S}Y_2^{R}$ and the completion observable is $\Pi_{\ge r}\otimes I$. No classical switch is applied. The last paragraph of section 4 accounts for timing and control.

## 2. A finite separation that does not require a tracial hidden state

Write $a=n_1-n_2$, $b=n_3-n_4$, $Q=\sum_i n_i$ and

$$
G=(2-Q)(a\Gamma_1+b\Gamma_2)+(Q-1)(a\Gamma_3+b\Gamma_4).
$$

On two hidden qubits use the pairwise anticommuting Pauli strings $(ZI,YZ,YX,XI)$. Call this the orthogonal model. In the folded model replace $(\Gamma_3,\Gamma_4)$ with $(\Gamma_2,-\Gamma_1)$. Each fixed-count pair is still anticommuting. The chosen inputs reduce the two active interactions to $Z_1 J,Z_2 K$, with $J=ZI$ and $K=XI$ or $-ZI$. The vacuum interaction vanishes. In the ideal experiment two waits of $\pi/4$ give signed correlation $`\mathrm{Re}\,\mathrm{Tr}(\rho_H KJ)`$, hence zero or $-1$. This follows by expanding the two controlled rotations using $J^2=K^2=I$. In particular a tracial hidden state works.

**Finite clock result.** For $N=15$ and every inspection time in $[2,2.3]$, every initial hidden state independent of the matter preparations gives the following outward-rounded bounds.

| Model | Completion | Mean score, including failures |
|---|---:|---:|
| Orthogonal | $[0.967304,0.993823]$ | exactly $0$ |
| Folded | $[0.967923,0.994065]$ | $[-0.918598,-0.903810]$ |

Here is a certificate for the bounds. In the two logical $Z$ bases write $u,v=\pm1$. Let $B_{uv}(j)$ be the hidden operator transferring position zero to $j$ with potentials $uJ,vK,0$ in the three regions. At each completed $j$ the two operators whose hidden expectations give probability and signed score are

```math
P_j=\tfrac14\sum_{u,v}B_{uv}^\dagger B_{uv},\qquad
F_j=-\tfrac14\sum_{u,v}uv\, B_{uv}^\dagger B_{-u,-v}.
```

Indeed $Y_1Y_2$ reverses both signs with coefficient $-uv$. The input signs cancel with the recorded weights, so either value of each input sign gives the same result here.

* In the orthogonal case write $B_{uv}=A I+uB J+v C K+uv D JK$. Every term in the propagator series reaching $j$ uses a number of hops of parity $j$. Thus $A,D$ have a common real or imaginary phase class and $B,C$ the opposite class. In $F_j$ the cross terms from $A,D$ cancel since $JK$ is anti-Hermitian. Those from $B,C$ cancel since $KJ=-JK$. This proves **zero for all times**. Also $P_j=(|A|^2+|B|^2+|C|^2+|D|^2)I$.
* In the folded case restrict first to $J=+1$. Put $f=B_{++},h=B_{+-}$. Flipping both input signs negates the potential, so $B_{-u,-v}=(-1)^j\overline{B_{uv}}$ by hop parity. Thus $P_j=(|f|^2+|h|^2)/2$ and $F_j=(-1)^j\mathrm{Re}(h^2-f^2)/2$. Passing to $J=-1$ merely reindexes the sums. Both operators are scalar on the full hidden space.

The script uses only integers and rational numbers. Divide the amplitude at $j$ by $\sqrt{\binom Nj}$. In these coordinates $3{\cal H}$ in the prefix frame has off-diagonal action $`2j\,z_{j-1}+2(N-j)z_{j+1}`$ and diagonal action $3D(j)z_j$. All coefficients in the basis above are integers. Restore $\binom Nj$ when forming each quadratic expression. The clock norm is $N\omega=10$ by the symmetric spin representation, and the potential norm is one on the reached subspace. The degree-120 Taylor polynomial on $[2,2.3]$ therefore has vector error at most $(11\cdot2.3)^{121}/121!<10^{-20}$ by the integral remainder for unitary evolution. This estimate applies in the original normalized coordinates. An observable of norm at most one changes by at most $\epsilon(2+\epsilon)$ for vector error $\epsilon$.

For both observables only the link entering position 12 contributes to the Hamiltonian commutator. Its norm is at most $\omega\sqrt{12\cdot4}<5$. Thus the expectation has derivative of magnitude at most five. The script checks a mesh of spacing $1/400$ and pads by $5/800$ plus the vector error allowance. This covers the continuous interval between checks.

**Reuse across trials.** The scalar identities allow any conditional hidden state after previous trials. Fresh product preparations of matter and clock are still required, and the inspection time must be chosen without using current outcome information. With the same model throughout, each conditional mean is zero or at most $-0.90$, even if the hidden state carries past information. Classify as folded below sample mean $-0.45$. The one-sided bounded-difference bound for scores in $[-1,1]$ gives either error at most $\exp(-46\cdot0.45^2/2)<0.01$ after 46 launches. No independence of hidden states is used. This is a decision between these two models only.

## 3. A general error bound with hopping allowed

For general $G$ the independent sign preparation and zero leakage score remain meaningful. The same device approximates two successive waits even if the dynamics leave either chosen configuration pair. The following bound compares **bounded mean scores** to the ideal experiment. It does not assert an exact two-step channel for a finite clock.

Let $C$ be the bare path clock. Its position distribution launched from zero is binomial with parameters $N,p(s)=\sin^2(\omega s)$, since it is the symmetric restriction of $\omega\sum_{i=1}^N X_i$. Put

```math
t_1=\pi/4,\quad t_2=\pi/2,\quad T=3\pi/4,\quad
\Delta_i=D_i-D_{i-1},\quad d=\sum_{i=1}^2\|\Delta_i\|,\quad B=\max_i\|D_i\|
```

where $B$ includes $D_0$. Compare with the product evolution of $C$ and a data generator that changes from $D_0$ to $D_1$ to $D_2$ at $t_1,t_2$. This time-dependent evolution is used only for the error estimate. Given $`t_2<t\le T`$, put $\ell=t-t_2$ and

```math
k=\frac{d\sqrt{2\pi}}{\omega\sqrt N},\qquad
b_*=\frac{d}{N\omega^2}
 \left(2B+\frac{4\omega}{\sqrt3}+
            \frac{e^{-N\omega^2\ell^2}}{2\ell}\right).
```

For a score of norm at most one on the two outputs, extended by zero on incomplete trials, the absolute mean error is bounded by

```math
\boxed{2b_*+2k^2+\left(k+e^{-N\omega^2\ell^2/2}\right)^2.}
```

The last term alone bounds the unfinished probability. For fixed positive timing margin this is $O(1/N)$. The constants are conservative. The small device above is certified directly.

**Proof.** Let $q_i(s)$ be the bare probability to be beyond threshold $m_i=m,r$ minus the ideal step at $t_i$. Its absolute value is the probability on the wrong side. With $c_i=m_i/(N+1)=p(t_i)$, the binomial tail bound gives

$$
 |q_i(s)|\le e^{-N D_{\rm KL}(c_i\Vert p(s))}
 \le \cos^{2N}(\omega(s-t_i))
 \le e^{-N\omega^2(s-t_i)^2}.
$$

The thresholds straddle $Nc_i$ since $`m_i-1<Nc_i<m_i`$. The first estimate follows by optimizing the exponential moment of a binomial. For the second, Jensen applied to the square root likelihood ratio gives $D_{\rm KL}(c\Vert p)\ge -2\log(\sqrt{cp}+\sqrt{(1-c)(1-p)})$. At the endpoints use limits. A further exact identity is crucial,

```math
\int_0^T q_i(s)p'(s)\,ds=0.
```

Indeed every binomial mass integrates to $1/(N+1)$ over $p\in[0,1]$, and the ideal step integrates to $1-c_i$.

In the comparison interaction picture let $A(s)$ be the residual generator and $P$ project onto initial clock position zero with arbitrary data. The residual is a sum of two differences between a moving clock projection and its ideal step, each tensored with the interaction-picture $\Delta_i(s)$. Hence $`\int_0^t\|A(s)P\|ds\le\sum_i\|\Delta_i\|\int_0^t\sqrt{|q_i(s)|}\,ds\le k`$. Its compression is $\sum_i q_i(s)\Delta_i(s)$. To bound the integral of this compression over $[0,T]$, subtract $p'(s)\Delta_i(t_i)/p'(t_i)$ inside each weighted integral using the identity above. Since $\Delta_i(s)$ has Lipschitz constant $`2B\|\Delta_i\|`$, $|p''|\le2\omega^2$ and $p'(t_i)=\sqrt3\omega/2$, the integrated norm is bounded by $d(2B+4\omega/\sqrt3)/(N\omega^2)$. Here $\int_{\mathbb R}|z|e^{-N\omega^2 z^2}dz=1/(N\omega^2)$. Removing the tail from $t$ to $T$ adds at most $d e^{-N\omega^2\ell^2}/(2N\omega^2\ell)$. Thus $`\|\int_0^t PA(s)P\,ds\|\le b_*`$.

For the interaction-picture propagator $U$, Duhamel gives $`\|(U-I)P\|\le k`$. The two-sided expansion has second-order remainder

```math
-\int_{0<u<s<t} A(s)U(s,u)A(u)\,du\,ds.
```

After compression its norm is at most $k^2/2$ by unitarity. Thus $`\|P(U-I)P\|\le b_*+k^2/2`$. A data-only observable in this picture commutes with $P$. Expanding its expectation into the two linear terms and the quadratic term gives $`2b_*+2k^2`$. The actual incomplete amplitude is bounded by the ideal incomplete amplitude plus $k$. Suppressing the score there costs at most its probability. This proves the bound also for mixed inputs by purification.

## 4. What the device costs

The 16-position clock starts localized, requiring four bits of entropy deficit relative to its maximally mixed state. With recorded input signs, the conditional matter preparations are pure within a $5\cdot10\cdot1$ dimensional sector, costing $\log_2 50$ further bits relative to the uniform state in that sector. Restricting to those register counts is itself a preparation choice. The whole three-particle sector of the fifteen sites has dimension $\binom{15}{3}=455$. The two stored matter registers serve as quantum memory. The signs, recording and retention of final readings, and fresh preparations for repetitions are separate resources. These deficits are state counts, without an assumed work conversion law.

The clock term has norm $N\omega$ and largest hopping amplitude $\omega(N+1)/2$. The threshold links exchange whole registers. They are local along the clock path but require many-body control of the matter. No decomposition into two-site couplings is assumed. Larger clocks at fixed wait times require proportionally larger couplings. The construction needs matched registers, known logical bases, isolated storage and a generator that acts only at the active port. Matter count is conserved. Conservation of an independently specified bare energy would require a separate commutation check.

The only external times are the launch and inspection. No intermediate intervention sets either wait. The result needs a bounded inspection window and no assertion of irreversible storage follows. A sufficiently late inspection can encounter the clock returning and undoing the records. The certificate checks a mathematical device, without hardware data or a Lean formalization.
