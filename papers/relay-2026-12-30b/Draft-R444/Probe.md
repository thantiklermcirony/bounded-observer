# Can a second visit undo the first phase change?

**Daniel John Murray · Bounded Observer R444 · 30 December 2026 · Proposed test for review**

[Main result](Main.md) · [Equal survival and internal readout in R443](../Draft-R443/Inside.md)

One visit can look identical whether a device draws a fresh random sign or keeps using the same one. Two visits can tell those models apart. The difficulty is that a warning might be more likely in state one than in state zero. Send each alternative through both states, in opposite orders. They then have equal chances of completing the test.

## A fixed control and one final event

At a fixed horizon $N\ge2$ write $p_i=2^{-d_i/N}$ for the probability of staying quiet on input bit $i$. On visit $j$, given a classical sign $`s_j\in\{+1,-1\}`$, the quiet operation has matrix

$$
 K_j=\mathrm{diag}(\sqrt{p_0},s_j\sqrt{p_1}).
$$

Assume the sign pair is drawn independently of the input, the survival factors are the same on both visits for every sign, and no other system records which alternative passed on a quiet run. A warning freezes the run. The signs may be correlated with each other.

Use a path qubit and a port qubit, in that order. Prepare $(|01\rangle+|10\rangle)/\sqrt2$. Apply the **same port flip** before each visit. The two port histories are now $01$ and $10$. On the quiet branch the final unnormalized state is

```math
 \sqrt{q/2}\,(s_2|01\rangle+s_1|10\rangle),\qquad q=p_0p_1.
```

Count a hit if both visits stayed quiet and the two qubits give opposite outcomes when measured in the $X$ basis. Count every launch in the denominator. The hit probability is

$$
 P_-=\frac q2(1-C),\qquad C=\mathbb E[s_1s_2].
$$

Indeed equal signs give equal readings and opposite signs give opposite readings. The path label is optional. Starting the port alone in $|+\rangle$ and using the same two flips gives the same formula for quiet and port minus.

## Which claim is tested?

With common mean $\mu$, independent draws give $P_-=q(1-\mu^2)/2$. Reusing one draw gives zero. Fair draws give a gap $q/2$. If a fraction $\lambda$ of trials reuse a sign and the others draw independently, the gap above zero is multiplied by $1-\lambda$. Inferring this fraction requires that particular mixture and $|\mu|<1$.

More generally, knowing both means $\mu_1,\mu_2$ and $C$ fixes the joint binary law. The probability of signs $a,b$ is $(1+a\mu_1+b\mu_2+abC)/4$, by expanding their two indicators. Within this model independence is equivalent to $C=\mu_1\mu_2$. A shared drift can also produce correlation. The test alone cannot identify a storage mechanism, establish independence over longer runs or measure the private entropy in the main theorem.

## Calibration and finite trials

Measure quiet survival separately on the two basis histories. If their probabilities are $q_{01},q_{10}$, the same amplitude calculation gives

$$
 P_-=\frac{(\sqrt{q_{01}}-\sqrt{q_{10}})^2}{4}
       +\frac{\sqrt{q_{01}q_{10}}}{2}(1-C).
$$

An imbalance can therefore produce hits even under exact reuse. This correction assumes fixed amplitudes apart from the signs. Independently check the pulse timing, relative phase, contrast, warning flag and readout with known equal and opposite signs. Calibrate each sign mean in its own time slot with the other sign bypassed and timing unchanged, provided bypass preserves the marginal law. Randomly interleave the controls and candidate runs. Sign-dependent loss, changes caused by bypass or unrecorded path leakage require a new model.

For ideal independent trials with fresh launches, one hit excludes perfect reuse. With fair independent signs and $q=1/2$, the probability of missing every hit in 11 trials is $(3/4)^{11}<0.043$.

For a calibrated test allowing imperfections, fix bounds $P_-\le u$ under reuse and $P_-\ge v>u$ under fresh draws before scoring separate trials. Decide at the midpoint. With $T$ independent trials of one fixed law, either error probability is at most $1/[T(v-u)^2]$. The sample mean has variance at most $1/(4T)$ and an error requires a deviation of at least $(v-u)/2$. Add the failure probability of the calibration bounds. If the intervals overlap, this guarantee supplies no decision.
