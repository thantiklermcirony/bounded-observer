# Can the readers check a shared turn without borrowing a quarter turn?

**Daniel John Murray · Bounded Observer R550 · Prospective experiment**

[Circuit and probability checks](lab.py) · [Transcript](lab.txt)

Two laboratories receive the same travelling control bit. Each has two operations already available on its own targets. Can they learn whether those operations give them a common convention for the sign of an imaginary trace? An external phase on the control could give a perfect reading on a simple two-loop test. Here the laboratories secretly exchange which target receives an operation. The circuit on the control stays the same.

The design uses real control gates and a binary measurement. There is a sharp four-level threshold for excluding a split into distinct real tables under the R548 assumptions. There is also a test of an unfamiliar operation after the reference has been chosen. **All numbers below are calculated for proposed experiments. No measurements have been made.**

## 1. An operation made by changing order

At one station take existing unitary operations $A,B$ on $d$ levels. The proposed reference is the relative operation
$$
 Q=(BA)^\dagger AB,\qquad z=\mathrm{Tr}(Q)/d=a+ib .
$$
Replacing either gate by any scalar phase times itself leaves $Q$ unchanged. The circuit never asks for a calibrated controlled version of $A$ or $B$, or their inverses. It tests a relative action between interferometer arms. To deliver $Q$ as an operation on an arbitrary input one would also need to undo the common left factor $BA$, for example with genuine inverse gates.

Use two targets $L,R$ and a spare $P$. The two targets are independently maximally mixed. Prepare the spare independently in any state. One control qubit travels through the two stations without being read in between. The following sequence is fixed at each station.

1. Apply $B$ to $R$ between two controlled swaps of $L,R$. Each swap acts on control value one.
2. Apply $A$ to a wire selected by a private classical choice. Use ordinary wire swaps before and after a fixed gate port if necessary.
3. Apply $B$ to $L$ between the same two controlled swaps.

Operators in the table below act from right to left. The spare sees identity unless indicated.

| Middle wire | Control zero on $L,R$ | Control one on $L,R$ | Normalized overlap |
|---|---|---|---|
| $L$, sign $s=+1$ | $BA\otimes B$ | $AB\otimes B$ | $z$ |
| $R$, sign $s=-1$ | $B\otimes AB$ | $B\otimes BA$ | $\bar z$ |
| $P$, bypass | $B\otimes B$ | $B\otimes B$ | $1$ |

On bypass the spare receives $A$ in both arms. In each row take the trace of the adjoint of the zero arm times the one arm against the input state. This gives the last column. The overlap across both stations is the product of their overlaps, conditional on the setting shared in that launch. The target input must factor across stations as well. Correlated hidden registers outside this model can invalidate the product.

The total cost per trial is one coherent control, four mixed targets, two spares, eight controlled swaps, two calls of $A$ and four of $B$ across the stations, plus routing, preparation, transport, readout and random choices. The letters can denote different local operations at the two stations. A dimension statement below counts the levels of one target, including any memory accessible to its named operations. It excludes the extra apparatus explicitly listed here.

## 2. A real sign that rejects a fixed phase trick

Start ideally with $|+\rangle$ and read $X$. Choose a fair branch for each trial.

* **Bypass.** Both stations put $A$ on their spares. Keep the readout sign.
* **Active.** Each station chooses $s_j=\pm1$ independently and uniformly. Multiply the readout sign by $-s_1s_2$.

On **both** branches, just before readout, independently choose $f=\pm1$ fairly. For $f=-1$ apply the real sign change $\mathrm{diag}(1,-1)$ to the control. Multiply the reported sign by $f$ as well. Count a final positive sign as success.

Allow the entering control state $\rho$ and effective readout observable $M$, a Hermitian contraction, to be unknown. They may depend on a hidden setting $t$ and on previous trials. They must be independent of the fresh choices conditional on this information. For arm overlap $w$, averaging over $f$ removes the diagonal terms and gives mean
$$
 \mathrm{Re}(\eta w),\qquad \eta=2\rho_{10}M_{01},\qquad |\eta|\le1 .
$$
Indeed the outgoing $10$ entry is $\rho_{10}w$ before the sign change. Common arm phases and loss of visibility can be included in $\eta$ if the same factor applies to every route. The sign change itself and the coherent routing are trusted operations up to the allowance below.

In setting $t$ write $u_t=b_{1t}b_{2t}$ for the product of the imaginary parts of the two normalized traces. On the active branch
$$
 E_{s_1,s_2}\big[-s_1s_2(a_{1t}+is_1b_{1t})(a_{2t}+is_2b_{2t})\big]=u_t .
$$
Thus the mean final sign is $\mathrm{Re}(\eta)(1+u_t)/2$. Since $-1\le u_t\le1$, it follows that
$$
 \boxed{\quad P(\text{success})\le (3+E u_t)/4.\quad}
$$
The ideal control attains equality. A fixed control phase cannot improve the bound. Without bypass, a control read with its sign reversed could make opposite local turns look aligned.

For example, putting a quarter turn on the control at each station makes a pair of identity paths look like a minus sign. Here, with commuting target operations, $u_t=0$ and even the best route-independent controller succeeds at most three times in four in expectation. Arbitrary gates that are real matrices up to scalar phases in a common basis at each station have the same ceiling. A high score requires an imaginary contribution from the targets under the stated routing assumptions.

**What alignment means.** Define $\ell=1-Eu_t$. In any launch with $u_t>1-\delta$ for $0<\delta<1$, the two imaginary parts have the same sign $\sigma$, and each exceeds $1-\delta$ in magnitude. Then

```math
 \frac{1}{d}\|Q_j-i\sigma I\|_F^2=2(1-|b_{jt}|)<2\delta .
```

The fraction outside this guarantee is at most $\ell/\delta$ by Markov's inequality. No absolute sign convention has been established. In particular a joint conjugation of both devices is undetectable.

The R549 defect on two separate copies of the same local word is $\epsilon_j=E[1+a_{jt}^2-b_{jt}^2]$. Since $a_{jt}^2+b_{jt}^2\le1$ and $b_{1t}^2+b_{2t}^2\ge2u_t$, the average $(\epsilon_1+\epsilon_2)/2$ is at most $2\ell$. If both stations test the same word on copies of the same setting, each defect is at most $2\ell$.

## 3. A four-level decision

Assume now that the two orders are built from words in **one** R548 table at $d=4$. In each launch the same component acts on independent targets. This requires the common real singleton readings for all words in the joint alphabet. The score bound in section 2 by itself does not imply this assumption.

If a component is reducible, its unitary gates preserve an orthogonal block decomposition. On each block the determinant of a commutator $Q_j$ is one. Blocks of size one and two have real trace. On a three-dimensional block the imaginary trace has absolute value at most $3\sqrt3/2$. Indeed its eigenangles can be written $x,y,-x-y$ modulo $2\pi$. At an extremum of $\sin x+\sin y-\sin(x+y)$ on the torus, $\cos x=\cos y=\cos(x+y)$. If $x=-y$ modulo $2\pi$ the sum vanishes. Otherwise $x=y$ and $\cos x=\cos 2x$ gives the stated bound. Thus every reducible four-level component obeys
$$
 |b_{jt}|\le 3\sqrt3/8,\qquad u_t\le27/64 .
$$

**If $E u_t>27/64$, a single real table suffices for every bag.** At least one active component is irreducible. For any other component, doubling it by its conjugate gives the same complex trace on every word as doubling this irreducible. As in R548, equality of such traces gives unitary equivalence. The trace on $`g^*h`$ identifies the spans of the image matrices isometrically, preserving multiplication, star and trace. Traces of minimal projections in the resulting matrix blocks give the multiplicities. Consequently the other component must be the same irreducible or its conjugate. They give identical real tables.

The threshold is attained by an actual mixture. Use the three-level clock $Z=\mathrm{diag}(1,\omega,\omega^2)$ and cyclic shift $X$ from the R544 examples, with $\omega=e^{2\pi i/3}$ and $ZX=\omega XZ$. Add an unused fourth level. Both stations take $A=Z\oplus1,B=X\oplus1$, so $Q=\omega I_3\oplus1$. Let another label act by $I_3\oplus i$ or $I_3\oplus(-i)$ with equal probability. On the last level the two branches are conjugates, and on the first three levels they are identical. All words have common real traces. Yet the pair of $Q$ and the other label distinguishes the two component tables. The mixture is genuine and gives $u_t=27/64$.

## 4. Using the turn on an unfamiliar operation

For a positive example use a four-level clock and cyclic shift with $A=\mathrm{diag}(1,i,-1,-i)$ and $B|j\rangle=|j+1\bmod4\rangle$. Then $AB=iBA$ and $Q=iI_4$. Both stations using this pair give $u_t=1$. These matrices specify a constructed example. If an external phase standard was used to synthesize the clock, the experiment only verifies the supplied relation. A test of an internally available reference must use previously available operations, freeze the words before validation and account for how they were obtained.

Keep station one unchanged. At station two substitute a different pair of existing operations giving relative word $H$. Use the same sign experiment. In the example, take the three-level controls with a spare fourth level from section 3. Then $`\mathrm{Im}\,\mathrm{Tr}\,H/4=3\sqrt3/8`$, and the ideal success probability is $3/4+3\sqrt3/32$. Exchanging $A$ and $B$ at station two replaces $H$ by $H^\dagger$ and flips the sign of the imaginary trace. The measurement never requires a control prepared or read along an imaginary axis.

When the four-level decision has established one table under its premises, orient that table by $b_1>0$. The decision requires $b_1\ne0$. A second success probability above $3/4$ then forces a **positive** imaginary trace of $H$ in this convention. It is essential that the candidate and the held-out words belong to the same joint table throughout. Introducing a separate, unverified phase on the readout of $H$ would change the claim.

## 5. A finite prospective protocol

Predeclare the hypotheses, settings and sample sizes. Use an independently justified allowance of $0.005$ in absolute **whole-trial success probability** conditional on the previous records. This must cover the residual errors beyond the common $\eta$ model, including imperfect routing, state preparation, sign flips, leakage and erasures. Count missing readouts as failures. The following is one design.

| Stage | Trials | Pass condition | False pass below | Ideal-model power above with allowance |
|---|---:|---|---:|---:|
| Four-level reference | 48 | At least 46 successes | 0.02833 | 0.9981 |
| Held-out sign | 128 | At least 110 successes | 0.00274 | 0.9729 |

For the first stage the null is $Eu_t\le27/64$, so use the binomial upper tail at $(3+27/64)/4+0.005$. For the second it is $Eu_t\le0$ on the new pair, so use $0.755$. For power use the two explicit ideal success probabilities minus $0.005$. The lower bounds on power apply to the examples with an ideal common controller apart from the allowance. Arbitrarily poor visibility can make a good device fail. The tails remain conservative with conditional probability bounds at every trial by coupling each success to an independent uniform number. For interpreting the tests as statements about one population, assume stable component weights and operations independent of the upcoming settings.

**A negative control.** Run 64 further active trials, keeping both private wire choices and all control pulses. At one station divert both $B$ pulses to the spare by ordinary wire exchanges outside the controlled swaps, leaving the middle gate in place. Both arms now apply the same unitary at that station. The corrected active sign has mean zero because its secret sign is independent of the other overlap. Require 17 through 47 successes. With the same allowance the chance of vetoing a valid setup is below 0.000108. A phase on the control that follows both private signs and forces the desired active result even on these trials would fail this check.

Require all three stages. By the union bound the chance of falsely certifying either conclusion is below 0.0311. The chance of passing all stages for the specified examples exceeds 0.9709. All 240 trials can be randomly interleaved with the counts fixed. These are error rates for stated alternatives and assumptions, not posterior probabilities.

For a more stringent alignment target, a separate design uses 1,600 trials and requires at least 1,586 successes. Under $\ell\ge0.075$ the false pass probability is below 0.04660. Power for the ideal aligned example with the same allowance exceeds 0.9829. Rejecting that null puts the average R549 defect below 0.15 at the stated error rate. This quantitative test needs no four-level assumption.

**Limits of the control.** A controller able to learn both private bits, recognize the test stage and write the answer can counterfeit the entire transcript, including the veto check. No tests of these signs alone certify the absence of that channel. The fixed gate schedule, inaccessible route choices, equal target preparations and systematic error budget need physical justification. The proposal tests a relative phase generated by existing operations under those controls. It does not derive complex dynamics from real gates, recover an absolute orientation, or exclude hidden variation that leaves the table unchanged.

Run **python -B lab.py** with Python 3.11 and assertions enabled. The offline checks use the standard library. The probabilities describe proposed trials only.
