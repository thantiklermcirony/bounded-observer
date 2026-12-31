# Can a leaked route pass a late coherence check?

**Bounded Observer R551 · Proposed experiment**

[Circuit and probability checks](check.py) · [Replay](check.txt)

A control can report the parity of two private route bits if someone has copied them. Turning the bits into qubits suggests a check. After routing, randomly ask for the parity report or measure the qubits in the complementary basis. The honest control also learns parity, so the raw check penalizes the very effect we want. A second pass on opposite routes fixes this problem for a quarter turn. The two passes use only forward pulses.

The test below can reject the hypothesis that **in every launch at least one of the two gate pairs commutes**, even if the choice of station changes from launch to launch. It tolerates arbitrary prior leakage into the reporting apparatus. Its critical assumption is a trusted, isolated second pass. All numbers are predictions for a proposed experiment.

## A balanced version of the R550 active run

Call the two qubit selectors $A,B$ and the travelling qubit $C$. At each station let $j=0,1$ be the local selector value and $c=0,1$ the control value. Use two targets $L,R$ and a pair of repeatable unitaries $U,V$. The unitaries may differ between stations. Perform these operations coherently, with no intermediate readout.

1. Apply $V$ on $R$ between two swaps of $L,R$ controlled by $c$.
2. Apply $U$ on $L$ between two swaps controlled by $j$.
3. Apply $V$ on $L$ between two swaps controlled by $c$.
4. Apply $U$ on $R$ between two swaps controlled by $j$.

The last pulse is extra. It balances the calls on the targets by putting $U$ on the other wire. At fixed $j$ it acts identically on both control arms, so it leaves the R550 control overlap unchanged. Write $H=UV$, $K=VU$, with the right factor acting first. The passage $F$ is block diagonal in $j,c$ with blocks

| $j$ | $c=0$ | $c=1$ |
|---|---|---|
| $0$ | $K\otimes H$ | $H\otimes H$ |
| $1$ | $H\otimes H$ | $H\otimes K$ |

For commuting gates all four blocks are identical. Without the extra pulse a commuting pair could still write the route on an accessible target. For instance, with $V=I$, $U=X$ and targets initially $|00\rangle$, the original active run puts a single excitation on the selected wire.

The **echo** $W$ repeats the balanced passage with $1-j$ in place of $j$ at each station. Reverse the conditions on the two selector-controlled swap pairs. Keep the original control conditions. Reuse the same targets, selectors and control. A passage costs two calls each of $U,V$ and eight controlled swaps per station. The echo repeats this cost. No inverse gate or controlled version of an unknown gate is needed.

## The late choice and the boundary of trust

After one passage through both stations, hold all registers and draw a fresh independent random mode. Condition throughout on earlier launches and any current classical setting fixed before the draw. At this cut the joint state $\rho$ on $A,B,E$ is arbitrary. Here $E$ includes $C$, all the targets, and any other registers, even a quantum record leaked earlier.

* With probability $2/5$, obtain a binary meter sign $m$ from $E$ alone. Commit the sign before the trusted selector readout can reach the meter. Read $Z_A,Z_B$ and score $-Z_A Z_B m$.
* With probability $3/5$, apply the isolated echo $W$ and read both $X_A,X_B$. Score one of the two signs chosen uniformly by an independent coin. The other sign is available as a diagnostic.

A plus sign succeeds. Count every launch, including missing reports as failures. Each selector uses the same trusted qubit and orientation for the $Z$ read, the echo routing and the $X$ read. The meter can know it is on a parity run. Its input must be limited to $E$ from the cut, with no further access to the selectors. A binary measurement on this input has a Hermitian sign operator $M$ with $`\|M\|\le1`$.

On the test branch, the trusted operation consists exactly of the two specified echo circuits on their named wires, with identities on all other registers. No restoration of an unspecified device state is allowed. In particular there is no wire to undo an illicit copy. The gate settings must be fixed before the draw and the same as those under investigation. The inequality mechanically constrains the gates used in the echo. Applying it to the first passage requires independent assurance that these are the same operations. The test does not establish this repeatability condition.

## What the two scores can reach

On the common cut state define

$$
 P=-Z_A Z_B M,\qquad T_J=W^\dagger X_J W,\qquad
 D=\langle P\rangle,\qquad x_J=\langle T_J\rangle
 \quad(J=A,B).
$$

For a commuting pair at station $J$, $T_J=X_J$. The other station's passage acts trivially on $J$. Since $`\{P,X_J\}=0`$, $P^2\le I$ and $X_J^2=I$, squaring $\alpha P+\beta X_J$ gives

$$
 D^2+x_J^2\le1.
$$

Indeed every real linear combination of these two means is bounded by the Euclidean length of its coefficients. Without the echo the same disk would hold for **every** gate pair by anticommutation at the cut. An honest perfect parity report would force both raw complementary means to vanish.

Let $J$ denote any commuting station in this launch. The other tested sign has mean at most one. Thus the mean score satisfies

$$
 {2\over5}D+{3\over10}(x_A+x_B)
 \ \le\ {3\over10}+\sqrt{(2/5)^2+(3/10)^2}={4\over5}.
$$

The success ceiling is **$9/10$**. It survives mixtures over the choice of $J$. Averaging first and then assuming one specific station always commuted would require an extra assumption. With a general parity probability $p$, the same score argument gives $(1-p)/2+\sqrt{p^2+(1-p)^2/4}$, minimized at $p=2/5$.

The bound is attained. Set the first station's gates to identities and prepare $A$ in $(3|0\rangle+|1\rangle)/\sqrt{10}$. Set the second station to the quarter turn below and initialize $B,C$ in $|+\rangle$. At fixed second selector sign $s_B=(-1)^B$, the outgoing control has relative phase $i s_B$. A meter $M=-Y_C$ is allowed in the adversarial class. Then $D=4/5$, $x_A=3/5$, $x_B=1$. A fair hidden flip of the first selector's computational probabilities together with the meter sign also makes the first selector's marginal $Z$ distribution fair.

## An honest signal

At both stations use the existing four-level example

$$
 U=\mathrm{diag}(1,i,-1,-i),\qquad V|r\rangle=|r+1\bmod4\rangle .
$$

Here $H=iK$. Start $A,B,C$ in independent $|+\rangle$ states and use the R550 independent maximally mixed targets. More generally when $H=\xi K$ for a unit phase $\xi$, the table factors as

$$
 F(j,c)=\xi^{1+(j\mathbin{\mathrm{xor}}c)}(K\otimes K),\qquad
 F(1-j,c)F(j,c)=\xi^3(K^2\otimes K^2).
$$

The echo after the first passage therefore restores the selectors exactly. For $\xi=i$ the control's relative phase after the first passage at both stations is $-s_A s_B$. The honest meter $X_C$ gives a perfect parity score, and each echo sign is plus. All added routing operations and the honest readouts are real. The unknown gates themselves supply the quarter turns.

## A finite decision with a margin

The following stronger null permits nearly commuting pairs. In each launch suppose at least one station $J$ has

```math
 \Delta_J=\min_{t\in\mathbb R}\|K^\dagger H-tI\|_{\rm op}\le1/10 .
```

This includes $`\|UV-VU\|_{\rm op}\le1/10`$ and also covers anticommuting pairs. For a minimizing $t$, $`\|T_J-tX_J\|\le\Delta_J`$. To see this, the two echo circuits commute since they are diagonal in $C$ with disjoint local wires. Only the local circuit remains in $T_J$. At each fixed $c$ the off-diagonal selector block is the adjoint of one row of the table times the other, with the rows reversed for the echo. This gives $K^\dagger H$ or its adjoint on one wire and identity on the other. Subtracting $tI$ from that block proves the claim.

Consequently $`\|\{P,T_J\}\|\le 2\Delta_J`$. Squaring $(2/5)P+(3/10)T_J$ as before bounds the success probability by

$$
 {13\over20}+{1\over2}\sqrt{1/4+(6/25)\Delta_J}.
$$

Allow an independently justified additive $0.01$ error in the conditional success probability per launch, covering the combined effect of the switch, echo, isolation and readout errors. This is a design assumption. For example an operational distance bound on the implemented two-outcome trial, uniform over the state including its side information, suffices. A failure rate measured only on one calibration input would be insufficient. The rounded upper bound under the enlarged null is $0.922$.

**Fix 80 launches in advance. Reject at 78 or more successes.** The probability of this event under the enlarged null is at most

$$
 \sum_{k=0}^2 {80\choose k}(1-p)^k p^{80-k}
 \quad\text{at }p=0.922,\quad\text{less than }0.04583.
$$

For a source whose conditional success probability is at least $0.99$ on every launch, the same expression at $p=0.99$ gives power above $0.95344$. Conditional bounds suffice. Represent each success by comparing a fresh uniform number to its probability given the earlier outcomes. Comparing those same numbers to the fixed bound gives a pathwise binomial comparison. The argument permits memory across launches and requires the stated conditional guarantees. Do not stop early or select a promising subset.

## Failure cases and scope

* **Erasing the leak.** Take identity gates, $A,B$ initially plus, and copy their parity by two controlled flips into a bit initially zero. A meter reading the negative of this bit's $Z$ sign scores perfectly on parity runs. The prescribed echo leaves both $X$ means zero, for overall success $0.7$. Reversing the illicit flips as well would yield success one. Trusting a command called “undo everything” would destroy the test.
* **Early mode leakage.** If the source knows the mode, it can make the parity copy only for parity runs. Even identities can then pass perfectly. Giving the meter fresh selector data after the cut also defeats the bound.
* **Interpreting a pass.** The unrestricted meter permits an all-real example with success one. At both stations use three levels, $`U=(0\,1)`$ and $`V=(1\,2)`$ as permutations. Start $C$ at zero, every target at zero and both selectors plus. In the zero arm the left target becomes $2$ for selector zero and $1$ for selector one. A meter on the two left targets can report the negative parity sign perfectly. The echo restores both selectors since $K=H^{-1}$, so either order on the left gives identity and the right sees $H^2$. The normalized imaginary trace is zero. The stronger R550 phase interpretation needs its own input, readout and bypass assumptions.

The decision rejects a specified gate model under the trusted echo and timing conditions. It cannot by itself certify an imaginary direction, prove the absence of leakage, or validate the routing hardware. The accompanying script enumerates the ideal four-level basis inputs and checks the boundary example, two failure cases and both binomial tails.
