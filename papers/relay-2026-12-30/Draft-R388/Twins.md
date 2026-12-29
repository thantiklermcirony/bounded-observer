# Two clocks can supply each other's comparison

**Daniel John Murray · Bounded Observer · R388 · Written mathematical proof and finite calculations**

[Original ambiguity](../Draft-R387/Boundary.md) · [Calculations](twins.py)

A line and a triangle can agree on every ordinary word reading of one clock, even with the freedom to start on any word. Put a second copy alongside the first. Let the clocks exchange their middle bits twice while running. **An ordinary reading of just the first clock now distinguishes the two cases without a calibrated phase axis.** Even an arbitrary phase error on each exchanged pair of middle bits leaves one test unchanged. An alternative uses one permanent exchange link with no timed pulses.

These conclusions concern the two specified mechanisms. The comparison supplies a particular physical meaning for “the same part of the two clocks”. It would be circular to claim the experiment has derived that identification.

## 1. What the clocks and contact do

Use the three bits of [R387](../Draft-R387/Boundary.md#3-three-switches-and-a-discriminating-observation), in units with $g=\hbar=1$. Each copy has the same fixed generator

$$
H_q=\sqrt3 X_1(1-n_2)+2X_2[n_1(1-n_3)+q(1-n_1)n_3]+\sqrt3 X_3 n_2 .
$$

Here $n_i$ reads the bit and $X_i$ flips it. The line has $q=-1$ and the triangle $q=+1$. The two copies start on legal words. In order of count these are $L_0=000,L_1=100,L_2=110,L_3=111$. Use a contact $S$ exchanging the middle bits, keeping all other bits fixed. It conserves the combined count during an ideal pulse. The free clocks themselves change that count. We do not impose charge conservation on the entire experiment.

The single-clock sign change $D$ on $010,011$ conjugates $H_-$ to $H_+$. Another such conjugation $D'$ changes the signs of $001,101$. Their product is minus one on the four illegal words, a sector preserved by each clock. Diagonal input states, word-controlled memories and diagonal final readings commute with these changes of basis.

Two limitations follow immediately.

* An ordinary comparison confined to the last bit of each copy commutes with $D\otimes D$. One confined to the first bits commutes with $D'\otimes D'$. Repeating either kind alone cannot distinguish the two models, even with a continuous contact. This argument does not cover using both ends together.
* If the middle exchange in the second description is allowed to change into $(D\otimes D)S(D\otimes D)$, every word experiment on the coupled clocks can again agree by conjugation. This modified exchange has a sign depending on the first bits as well as the middle bits. The restriction that the contact physically touches only the specified middle pair matters.

## 2. A phase-insensitive test starting from blank

Start both copies blank. Run them together for $\pi/4$, exchange middle bits, run for $\pi/2$, exchange them again, run for $\pi/4$. Read **whether the first word is 110**. The predicted probabilities are

| Line | Triangle |
|---:|---:|
| $3/16$ | $0$ |

These probabilities hold if each exchange is multiplied by arbitrary phases depending only on its two input middle bits. The two sets of phases can differ. No information about the phase of a local superposition is read out. In the ideal model a single occurrence of 110 excludes the triangle. Fifteen fresh independent runs give a probability $(13/16)^{15}<0.05$ of missing the line. Noise requires a separate allowance.

**Proof.** Write $U_q(t)=\exp(-itH_q)$ and $V_q=U_q\otimes U_q$. Each Hamiltonian has two four-state paths. The legal path has couplings $\sqrt3,2,\sqrt3$ and the illegal path $101,001,011,010$ has couplings $\sqrt3,2q,\sqrt3$. At time $\pi/2$ each path reverses. The phase is $i$ on the legal path and $iq$ on the other. One way to see this is to restrict the sum of three identical single-qubit flips to the symmetric states at each count. It produces the positive path and at $\pi/2$ flips every bit with combined phase $i$. Conjugate the illegal path by $D$ for the other sign. In original word coordinates both reversals send $abc$ to $(1-c)(1-b)(1-a)$. In particular the permutation part commutes with middle exchange and $V_q(\pi)=1$.

For a legal pair of counts $k,l$ just before the first exchange, the number of illegal words just after it is odd exactly when $|k-l|=2$. Indeed the distinct cross-middle pairs $02,03,12,13$ give respectively one, two, zero, one. The second exchange restores legality after the reversal. Write $b(k)=\lfloor k/2\rfloor$. The two phase errors combine into a unit number $f_{b(k),b(l)}$ since the second exchange sees the complemented swapped middle bits. Thus on the legal subspace the whole experiment, with first wait $t$ and last wait $\pi/2-t$, is exactly

```math
V_q(t)^\dagger Z_q V_q(t),\qquad
Z_q(k,l)= f_{b(k),b(l)} q^{\mathbf 1_{\{|k-l|=2\}}}.
```

In this formula $V_q$ is restricted to legal pairs and is the same in both models. If the exchange moments were replaced by operations forced to stay inside the legal span throughout, the sign could never enter.

At $t=\pi/4$, let $U$ be the legal single-clock matrix. In the symmetric three-spin representation its columns for counts zero and two are $(1,-i\sqrt3,-\sqrt3,i)^T/\sqrt8$ and $(-\sqrt3,-i,-1,-i\sqrt3)^T/\sqrt8$. Thus

$$
w_k=\overline{U_{k2}}U_{k0},\qquad
w=\tfrac{\sqrt3}{8}(-1,1,1,-1).
$$

The final unitary on the unobserved second clock does not affect the first reading. For each intermediate second count $l$ sum $\sum_k w_k Z_q(k,l)$. In the triangle the sum vanishes separately in each equal-middle-bit pair. In the line exactly one term changes sign, giving magnitude $\sqrt3/4$ for **every** $l$. Squaring and averaging proves the table. In fact the second clock may start in any legal state independent of the blank first clock. The cancellation still works if the exchanges additionally leave an environment record determined solely by the two middle bits. Replace each phase by the corresponding normalized environment vector in the sum. A record of the outer bits need not preserve this interference.

**Why two pulses?** With only one instantaneous middle contact conserving the two middle bits' total, a final word reading of the first copy alone cannot distinguish the models after any free waits from a common legal preparation. Immediately after contact the only possible illegal first words are $010,101$, coming from $000,111$ respectively. The former requires the second outgoing middle bit to be zero, the latter one. Tracing out the second register therefore removes their mutual coherence. The remaining legal and illegal blocks separately commute with $D$. The free dynamics preserve those blocks and a word read ignores cross-block coherence. This proves minimality for this one-sided read model with one or zero pulses, no ancillary charge carrier and otherwise free evolution. It places no such limit on a joint read, a contact of finite duration or additional resources.

## 3. An ideal one-trial comparison from two legal words

Take exact swaps and permit a joint binary reading of whether both clocks returned to their starting words. Use the waits $t,\pi/2,\pi/2-t$. The triangle always returns. The line returns with probability $(1-2w)^2$, where $w$ is the probability of intermediate counts differing by two in independently evolved copies at time $t$. This follows by taking the starting-state matrix element of the preceding echo.

With two blanks at $t=\pi/4$ this gives $25/64$ versus one. A stronger test starts on $000,110$. Write $p=\sin^2t$, $x=p(1-p)$. The first count distribution is binomial with three trials. The second has probabilities

$$
\big(3p^2(1-p),\ p(2-3p)^2,\ (1-p)(1-3p)^2,\ 3p(1-p)^2\big).
$$

These follow from the same symmetric three-spin rotation. Summing the four ordered pairs of counts that differ by two gives $w=1-10x+38x^2-36x^3$. Thus the line amplitude is $-1+20x-76x^2+72x^3$. It changes from $-1$ at $t=0$ to $3/8$ at $\pi/4$. Choose any intermediate root and the ideal return probabilities are **zero and one**. The simpler setting $t=\pi/12$ gives amplitude $-15/512$, hence probability $225/262144$ against one. This stronger test uses exact exchange phases and a specified second preparation.

An error budget for the pulsed tests is immediate. If each intended evolution time has error at most $\epsilon$ and each exchange has operator-norm error at most $\eta$ from its allowed form, the final state-vector error is at most $18\epsilon+2\eta$ by telescoping, since $`\|H_q\|=3`$. The same number bounds the change of any event probability for normalized states. This does not include preparation errors or detector noise.

## 4. A permanently coupled pair

Remove all pulses. Start on the specified two words, let the time-independent Hamiltonian

$$
G_q=H_q\otimes 1+1\otimes H_q+J S
$$

act for time $T$, then read whether both words match their starting values. The contact is the ordinary exchange since $S=(1+X_AX_B+Y_AY_B+Z_AZ_B)/2$ on the two middle qubits. This identity follows by applying the two sides to the four basis states. It is invariant under a common one-qubit rotation and uses no phase-sensitive detector. It still assumes a common identification of the two qubit spaces. Arbitrary independent exchange-phase errors are covered by section 2 only.

**Any nonzero link can matter.** From $000,110$ the difference of the return probabilities, line minus triangle, begins

$$
P_-(T)-P_+(T)=-\frac{J^4 T^8}{105}+O(T^{10}).
$$

The coefficient can be checked by a short integer recursion. For each sign start at the initial word vector $v_0$, iterate $v_{n+1}=G_q v_n$ and take the initial coordinate $a_n$ of $v_n$. The even derivative at zero of order $k$ is $(-1)^{k/2}\sum_j(-1)^j\binom{k}{j} a_ja_{k-j}$. Odd derivatives vanish by conjugation. The [check](twins.py) computes differences $0,0,0,0,-384J^4$ for $k=0,2,4,6,8$ at the nine integer couplings zero through eight. Each difference has degree at most eight in $J$, so this verifies the identity for every real coupling. For each fixed nonzero coupling sufficiently short times therefore separate the probabilities. The effect is very small there.

**Finite-time choices.** The following settings were selected by numerical search and then enclosed independently by rational arithmetic. Neither is claimed optimal.

| Starting words | $J$ | $T$ | Line return | Triangle return |
|---|---:|---:|---:|---:|
| 000, 110 | $3/2$ | $51/8$ | $(0.021325,0.021326)$ | $(0.482950,0.482951)$ |
| 000, 000 | $17/8$ | $125/8$ | $(0.263891,0.263892)$ | $(0.682463,0.682464)$ |

For the enclosures conjugate $G_q$ to $B^{-1}G_qB$, where $B$ is diagonal with entries $(\sqrt3)^s$ and $s$ is the number of ones on the four outer bits. Outer additions now have weight one and removals weight three. All diagonal return amplitudes are unchanged. Clear the denominator of $J$ for integer recursion and use the Taylor polynomial of the exponential through degrees 200 and 420 respectively. In the original Hermitian representation the amplitude error is bounded by $b=[(6+|J|)T]^{N+1}/(N+1)!$ by the integral remainder and unitarity. Thus $b(2+b)$ suffices for the probability error. The verifier compares the resulting intervals using exact fractions and also performs an ordinary numerical diagonalization.

These static choices require no intervention between preparation and inspection. They assume a known coupling, a read time, a fresh preparation and access to a joint word comparison. They do not supply their own initialized detector or explain how the second clock or the contact arose. The principal gain is that a physically specified exchange between two copies can replace a local phase reference in this example. All values are finite-model predictions. No experiment was run.
