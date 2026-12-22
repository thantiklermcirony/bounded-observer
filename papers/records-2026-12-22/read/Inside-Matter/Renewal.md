[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Renewal.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One pair can be used again

[Joint theorem](../../collection/Inside-Matter/Matter.lean#L68) · [One recovery step](../../collection/Inside-Matter/Reuse.lean#L60) · [Any finite record](../../collection/Inside-Matter/Stream.lean#L74) · [Exact decision sums](../../collection/Inside-Matter/renewal.py) · [Results](../../collection/Inside-Matter/renewal.txt)

The [first calibration plan](Calibration.md) asks for 442 independent readings. That need not mean preparing 442 independent pairs. **One reference pair and an incoming carrier are enough in the ideal model.** The same three modes are interrogated in alternating combinations. If the incoming carrier itself belongs to a second neutral pair, its partner can stay untouched.

The crucial quantity is whether each answer **agrees with the previous answer**. The raw answers are correlated. The agreement bits have exactly the product law of independent trials of probability $p=1/n^2$. The source can then be restored, including correlations with systems outside the apparatus.

This uses the alternating projection method of [Farhi et al., p. 8](https://arxiv.org/pdf/0912.3823#page=8), including their use of consecutive outcomes. The two-round mean is a known recurrence result, also related to [Sinkovicz et al.](https://arxiv.org/abs/1411.0568). Our application uses the algebra of two singlet projectors to verify the same overlap on every incoming state, connects it to the exchange count, and accounts for both a finite decision memory and a hard restoration deadline. No priority claim is made for the sampling method.

## 1. What to do

Place all three modes at one site. Use carrier 1, conjugate 2, and carrier 3. Initialize 2 and 3 together in a pure singlet independent of everything else. The first carrier can be part of an unknown entangled state.

1. The starting answer for pair 23 is yes. Test pair 12, then 23, then 12 and so on, alternating. Each question has only two outcomes. Preserve all coherence inside each answer subspace.
2. Add one to a counter whenever the current answer agrees with the last. **Both yes–yes and no–no count.** The first yes counts because the initial answer is known.
3. After 442 questions, freeze the count. If the last answer was yes, the apparatus is restored. Otherwise continue asking 12 then 23 until 23 says yes or 37 additional rounds are exhausted. These extra answers do not enter the count.
4. If restoration did not finish, report a timeout and count it as a failed run. Otherwise choose four colours for 0–36 agreements, three for 37–62, two for 63–442. This decision assumes those three alternatives exhaust the choices.

The worst case is **516 binary measurements**. For all three counts the probability of either an incorrect answer or a timeout is below 5% under the ideal model. Systematic noise must be assessed separately. A lab that is only interested in the dimension can read the original count even on timeout, retaining the timeout flag.

## 2. Why the old state survives

Let $X$ be a matrix of arbitrary incoming amplitudes, including spectator rows and coherent columns. Suppress the spectator indices. With $a=1/n$, define

$$
U_{ijk}=\delta_{jk}X_i/\sqrt n,\qquad
V_{ijk}=\delta_{ij}X_k/\sqrt n,\qquad
D=V-aU .
$$

The operator $A$ tests the original pair 23 and $B$ tests pair 12. Each is a rank-one singlet projection on the indicated pair and identity elsewhere. In the full Hilbert space it need not be rank one. Orthogonal mode labels are assumed. Applying the pair contractions gives

$$
AU=U,\quad AV=aU,\quad BU=aV,\quad BV=V,\qquad
D^\dagger D=(1-a^2)X^\dagger X .
$$

Here $U^\dagger U=V^\dagger V=X^\dagger X$. After each measurement rename carriers 1 and 3 to keep the previous test in the 23 position. This exchange in the formulas changes coordinates. It requires no physical swap.

| Previous answer and unnormalized state | Next yes after relabelling | Next no after relabelling |
|---|---|---|
| Yes, $U$ | $aU$ | $D$ |
| No, $D$ | $(1-a^2)U$ | $-aD$ |

Every output is one of two states times a scalar. The table preserves every column of $X$ together. For either input the squared norm fraction for repeating the previous answer is $a^2$. In particular, after any even number of questions the state on an original-pair yes equals the entire initial state up to a scalar. The fourth untouched particle, if present, recovers its original correlations. For input mixtures use a purification.

For $w$ an arbitrary finite sequence of agreement bits, let $Y_w$ be the actual product of the associated unnormalized projections, including the coordinate renamings. [Stream.stream](../../collection/Inside-Matter/Stream.lean#L74) proves

```math
Y_w^\dagger Y_w=p^{\#1(w)}(1-p)^{\#0(w)}X^\dagger X.
```

Lean defines the scalar product recursively and proves the Gram identity by induction. This is stronger than fitting a one-step marginal. It gives the probability of every finite history at once under the projective measurement rule. A valid test for $n=1$ always returns yes. All waiting-time formulas below assume $n>1$.

## 3. Deadlines change the answer

Write $r=2p(1-p)$. A round of $B,A$ changes the current original-pair answer precisely when the two agreement bits differ. This has probability $r$. Starting from no, the number of rounds until restoration is geometric with parameter $r$.

If we reset after every single first reading, the number of rounds $T$ including the first obeys

$$
\Pr(T>L)=r(1-r)^{L-1}\quad(L\ge1),\qquad \mathbb E T=2 .
$$

The conditional means are $1+1/(2p)$ given a first yes and $1+1/[2(1-p)]$ given a first no. Among trials still unfinished after any positive round limit, **exactly half** began with yes. Thus discarding slow trials would reduce the apparent probability to $(p-\Pr(T>L)/2)/(1-\Pr(T>L))$. This explains why resetting after every trial requires care. For 442 individually restored trials, the number of first-round failures is binomial with parameters $442,r$. A separate stream of 678 retries has binomially distributed successes with parameters $678,r$. The event of overtime is precisely the first count exceeding the second. The [exact check](../../collection/Inside-Matter/renewal.txt) gives a conservative joint error below 5% for all three alternatives at 1,120 rounds.

**The shorter plan uses the recovery answers as data.** Let $K$ count the agreements in the first 442 measurements. It is binomial with parameters $442,p$. The number of changes is $442-K$. At that even endpoint the original pair is restored exactly when $K$ is even. Let $G_n$ be the correct count interval. With $m$ extra rounds the exact probability of a wrong answer or a timeout is

$$
\Pr(K\notin G_n)+(1-r)^m\Pr(K\in G_n,\ K\ \text{odd}).
$$

This adds disjoint errors. The two failure mechanisms are dependent. [Integer arithmetic](../../collection/Inside-Matter/renewal.py) gives the following percentages rounded upward at $m=37$.

| Colours | Count error | Extra loss to timeout on correct counts | Total error at most |
|---:|---:|---:|---:|
| 2 | 0.00000112% | 0.00000141% | 0.00000252% |
| 3 | 4.875643% | 0.013850% | 4.889493% |
| 4 | 4.512281% | 0.470077% | 4.982358% |

With 36 extra rounds four colours give more than 5.04% error. This shows minimality of 37 for this fixed prefix, decision rule and restoration policy. A different statistical design can have a different cost.

## 4. What can spoil it?

**A measurement of the same first probability can destroy the entire stream.** Keep the same singlet and nonsinglet probabilities, but on a crossed failure replace the measured pair by the normalized maximally mixed state on its nonsinglet subspace, breaking correlations to the remaining modes. This channel respects a common colour rotation. Its single-carrier marginal is $I/n$. The original-pair test now gives yes with probability $p$ even after a crossed failure. Its conditional agreement rate on that branch is $1-p$. With the successful branch left ideal, the second agreement has probability $p^2+(1-p)^2$, which is $65/81$ for three colours instead of $1/9$. A comparison of the two conditional match frequencies is an accessible control.

There is little systematic-error allowance in the 516-question guarantee. If the actual conditional answer law at each history deviates by at most $\epsilon$ in total variation from the ideal transition, a stepwise coupling bounds any event's shift by $516\epsilon$. With the four-colour margin, even $\epsilon=10^{-6}$ per question is too large for that conservative guarantee. This comparison controls the reported outcomes. To guarantee the quantum state is also restored under noisy dynamics one needs a separate state fidelity or channel bound. Detector false positives and leakage are outside the ideal proof.

## 5. What is consumed?

A reversible counter fed the agreement bits needs [443 states](Counter.md) for the exact decision rule. Computing agreements from raw results also requires access to the preceding answer. A simple implementation keeps the raw answer tape and uses it as read-only control. It can reserve 516 bit positions, plus a counter, an end flag and a scheduler. The exact lower bound for the threshold counter need not apply to a reader allowed to revisit those raw bits. The tape cannot be omitted from resource accounting merely because only one count is displayed.

For $N$ uncensored questions the full answer record has Shannon entropy $N h_2(p)$ bits. The raw sequence and its agreement bits are related by a bijection given the initial yes. Here $h_2$ is binary entropy. With restoration after each individual reading, the complete uncapped record has entropy $4h_2(p)$ per restored reading by the conditional entropy chain rule and the mean of four questions. These are record entropies. They are not automatically heat costs.

**The reference is renewable in the specified measurement model.** The record space and a physical mechanism able to make repeatable projections still have to be supplied. This leaves a sharply specified thermodynamic question. How can the same dynamics stabilize useful records, recycle the remaining workspace and pay for fresh low-entropy resources?
