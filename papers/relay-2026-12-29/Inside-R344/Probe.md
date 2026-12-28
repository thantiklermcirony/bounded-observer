# One pointer can find what all the wiring misses

**Daniel John Murray · Bounded Observer · R344 · A measurement theorem under explicit controls**

[Guide](README.md) · [All wirings](Rewire.md) · [Unknown step](Ticks.md) · [Noise](Robust.md) · [Reproduction](Checks.md)

A curve can require entanglement without locating it. Even [rewiring any number of copies](Rewire.md) cannot always tell whether the two banks are entangled in the input or the yes measurement. What extra interaction is sufficient?

**A single coherent two-state pointer, reused on fresh launches, suffices in the model below.** The pointer can visit one spin at a time. Neither a measurement of the population of a whole bank nor substitution of a specially prepared state is necessary. The method estimates an ensemble property. It gives no answer from a single shot.

## 1. The question and its assumptions

Use [the R343 conditional result](../Inside-R343/Depth.md). A fixed state $\rho$ occupies two banks of $N=60$ two-level spins. Their occupation counts are $H_S,H_R$. The reader has a binary yes effect $0\le E\le I$ commuting with $T=H_S+H_R$. The input, intervention and reader have no side channel. Applying the phase on the signal bank gives

$$
p(\phi)=\mathrm{tr}(E e^{i\phi H_S}\rho e^{-i\phi H_S})
       =\sum_{k=-N}^N c_k e^{ik\phi}.
$$

We require a fit to all [122 processed observations](../Inside-R341/Bao60.csv) within three printed bars per row. This is a deterministic retrospective tolerance without an assigned confidence level. See [sources and limitations](../Inside-R341/Sources.md). The [previous certificate](../Inside-R343/depth.txt) gives $|c_N|\ge0.06541990$ and $c_0\le0.20191930$. The inference is about ideal devices obeying the model. It does not determine what operations took place inside the published experiment.

Write $O,F$ for all zero and all one, $A$ for full signal and empty reference, and $B$ for its reverse. Use $r_X=\rho_{XX}$ and $d_X=r_X E_{XX}$. The product studied in [the four-launch test](../Inside-R343/Locate.md) is

$$
P=r_O r_F E_{AA} E_{BB}.
$$

If $\rho$ has positive partial transpose across the two banks then $P>0.004279$. If $E$ does then $P<0.001264$. Every separable positive operator passes the partial transpose test. Thus $P\le0.001264$ requires a nonseparable input, $P\ge0.004279$ requires a nonseparable yes effect, and strictly intermediate values require both. A conclusion about one leaves the other open.

## 2. One interaction and two choices of sign

Use a neutral pointer with orthogonal states $|0\rangle,|1\rangle$, initially in the equal superposition. Neutral means that its two states carry the same counted charge. Let $Z$ multiply the states by $+1,-1$ respectively. For spin occupation $n_i$ the only required pointer–spin gate has the form

$$
V_i=\exp(i\theta Z\otimes n_i).
$$

All these gates commute and preserve every occupation. One pass over the two banks generates $e^{i\theta Z\otimes T}$. Exchanging the two pointer states immediately before and after the reference bank reverses the sign of its coupling, giving the same expression with $D=H_S-H_R$. Each pass can be repeated $j$ times, giving the accumulated angle $t=j\theta$. A stop, a return journey and skipping sites are resources if the pointer moves. The number of interactions with data is $2Nj$ in this serial implementation. An ancilla connected simultaneously to every site is a different physical assumption.

Both signs can also be built into one fixed generator with a stationary mode register, a projector $M$ selecting the difference mode, and a coupling rate $\gamma$,

$$
K=-\hbar\gamma Z\otimes
   [ I\otimes H_S+(I-2M)\otimes H_R ].
$$

The order of factors is pointer, mode, data. Holding the mode in either basis state produces the required branches after the same interval, with $\theta=\gamma\tau$. This gives an existence construction. Its collective couplings, matched rates, neutral superposition, fresh inputs, independent reader and ability to read the pointer are substantial assumptions. Mode selection is an additional physical bit in that implementation. Count conservation alone supplies none of them.

## 3. The readings

For $G=T$ or $D$ the two paths are $U=e^{itG}$ and $V=e^{-itG}$. At recombination the joint probability for pointer sign $\pm$ and reader yes is

$$
\mathrm{tr}(E C_\pm \rho C_\pm^\dagger),\qquad C_\pm=(U\pm V)/2.
$$

Subtract the two probabilities. Repeat on a new launch with $V$ replaced by $iV$ at recombination. The two differences give the real and imaginary parts of

$$
f_G(t)=\mathrm{tr}(E U\rho V^\dagger)
      =\mathrm{tr}(E e^{itG}\rho e^{itG}).
$$

The equal signs of the two exponents are essential. They arise because the second branch is adjointed. The relatively rotated pointer is a control inside the apparatus. Summing over both reader outcomes replaces $E$ with $I$ and gives $g_G(t)=\mathrm{tr}(\rho e^{2itG})$. All trials contribute, including no outcomes. [Coherent.lean](Coherent.lean) verifies the matrix identities for Hermitian input and effect.

There is also an ordinary reading of the same device. Resolve the two branches directly in difference mode. Since $D=2H_S-T$ and $[T,E]=0$, twice the joint probability of the positive branch and yes is $p(2t)$, and twice the corresponding negative-branch probability is $p(-2t)$. Both signs of the scan are available without turning back time.

## 4. Six numbers determine the answer

Express the records in harmonics of $2t$. If basis string $x$ has signal and reference counts $s_x,r_x^{\rm count}$, write $D_x=s_x-r_x^{\rm count}$. In $f_D$ the summand indexed by $x,y$ is $E_{yx}\rho_{xy}\exp(it(D_x+D_y))$. A nonzero summand requires equal total counts, so $D_x+D_y$ is even. Its half lies between $-N$ and $N$. Equality at either end requires $x=y=A$ or $x=y=B$. The same index argument for $g_G$ uses only diagonal entries.

| Recorded function | Orders present at most | Needed orders | Coefficients |
|---|---|---|---|
| $g_T$ | $0,\ldots,2N$ | $0,2N$ | $r_O,r_F$ |
| $g_D$ | $-N,\ldots,N$ | $N,-N$ | $r_A,r_B$ |
| $f_D$ | $-N,\ldots,N$ | $N,-N$ | $d_A,d_B$ |

For calibrated $t_j=\pi j/(2N+1)$ the discrete Fourier average at each required order extracts its coefficient exactly. Differences of any two orders in a row have magnitude below $2N+1$. Thus 121 distinct settings suffice. [Filter.lean](Filter.lean) gives the finite geometric sum and endpoint rules. For a shifted order in the interior of a full period the geometric sum vanishes. Negative differences use conjugation. The measured coefficient identification above is a paper step.

Positivity and the extreme entry identity give $|c_N|=|E_{BA}\rho_{AB}|\le\sqrt{r_A r_B}/2$. This makes the division safe in exact arithmetic and supplies a quantitative denominator bound. Therefore

$$
P=\frac{r_O r_F d_A d_B}{r_A r_B}.
$$

The [unknown-step argument](Ticks.md) recovers the same numbers even when the observer has no angular label for a tick. The [finite-error design](Robust.md) avoids directly dividing noisy estimates.

## 5. Why it works

In a definite phase rotation followed by an ordinary reading, the phase on a population cancels. The intact bank in the [wiring example](Rewire.md) retains exactly that cancellation. An interference term between opposite rotations gives a population of charge $q$ the factor $e^{2itq}$. Different populations can now be told apart using their phase. The exact algebraic boundary on a two-string block is in [Rewire.lean](Rewire.lean). This is a statement about an extra observable interaction. It is not a distinction between observers who are clever and observers who are not.

For the two examples in the new wiring proof, [direct matrix propagation](flag.txt) gives $P$ about 0.00550891 for device I and zero for device II. Their ordinary joint wiring distributions nevertheless coincide. The earlier [two-copy exchange](../Two-copies-R343/Pair.md) used trusted nondestructive counting instead. No physical trial of either test has been performed.

## Background and scope

Coherent probes have a long history. [Ekert and colleagues](https://arxiv.org/abs/quant-ph/0203016) used controlled operations to estimate state functionals. [Wei and Liu](https://arxiv.org/abs/1206.2077) studied a probe spin encoding a many-body response. [Peng and colleagues](https://arxiv.org/abs/1403.5383) reported a related experiment. [Gate set tomography](https://arxiv.org/abs/2009.07301) treats the broader problem of what observed probabilities determine when preparation and measurement are both uncertain. No claim of priority is made for those methods. The task here is the particular separation between all the allowed wirings and identification by a specified physical pointer.
