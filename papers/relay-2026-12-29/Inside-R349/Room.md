# What changes when the observer keeps the answer?

[Guide](README.md) · [Original network test](Local.md) · [Simulation](room.py) · [Output](room.txt) · [Earlier clock](../Inside-R345/Clock.md)

After seven ticks the pointer has the answer. After 24 the clock is home. Does the apparatus regain its starting state if someone keeps a copy?

## A finite apparatus

Use the two scalar wave devices of [the network test](Local.md) and choose zero common phase. The ten-dimensional step satisfies $U^6=I$. A clock has 24 positions, a pointer has two and a notebook has two. Prepare clock zero, signal on $e$ and both bits blank. The total dimension is 960. Use one fixed unitary

$$
T=\sum_{t=1}^{24}|t\bmod24\rangle\langle t-1|\otimes G_t(U\otimes I_4).
$$

Each block is unitary and different blocks have different destinations. Thus the whole device is unitary. Each step moves the physical signal once. The clock chooses an operation **after** that step. No branch bypasses $U$. The same schedule applies to both possible wirings.

| Arrival | Operation |
|---|---|
| 2, 5 | Flip $f$ and then $g$, respectively. |
| 7 | Toggle the pointer if the signal is at $e$. Optionally copy the pointer into the notebook by controlled bit flip. |
| 13 | Toggle the pointer again at $e$. |
| 17, 20 | Flip $g$ and then $f$, respectively. |
| All other arrivals | Let the signal move with no intervention. |

The test word is $W=U^2R_gU^3R_fU^2$. The pointer is readable from arrivals 7 through 12. Between 7 and 13 the signal completes a period, so the second toggle uncomputes the pointer. The last eleven steps give $`U^4R_fU^3R_gU^4=W^*`$. This uses forward propagation and periodicity. The notebook, if used, still contains the result at arrival 24.

## An exact cost for this way of returning home

Let $P=|e\rangle\langle e|$ and $`p=\|PW e\|^2`$. Suppose any intervening interaction with the pointer leaves normalized notebook states $r_0,r_1$ on the two branches and leaves the pointer intact. After undoing the test the signal and notebook are in

```math
W^*(I-P)We\otimes r_0+W^*PWe\otimes r_1 .
```

Projecting the signal back onto $e$ leaves $(1-p)r_0+p r_1$. Hence

```math
p_{\rm ready}=1-p(1-p)\|r_1-r_0\|^2 .
```

This identity relates a retained distinction to the probability of reusing the signal by this specific reversal. It also detects phase kicks when the two states differ only by phase. With $`0<p<1`$ a perfect return needs identical branch vectors, including phase. An orthogonal record gives $p^2+(1-p)^2$.

| Marked bonds | Probability of a yes | No retained distinction | Readable bit retained |
|---|---:|---:|---:|
| Star | 81/1024 | 1 | 0.85431099 |
| Triangle | 729/1024 | 1 | 0.58981514 |

The last column is the probability of finding the **signal** ready. The notebook is occupied. Consecutive passes through this same apparatus cannot simply be counted as independent copies of the seven-tick test. An independent launch needs another preparation or a justified reset.

One can swap a fresh prepared signal into the apparatus and move the previous state elsewhere. A separate controller could also apply branch-dependent corrections. The identity does not forbid those alternatives. It accounts for this reversal with the notebook left untouched. Reading the pointer by an additional observer during the cycle also counts as a record interaction.

## What was supplied

The clock is internal to the fixed step. The ordered program, synchronized start, known period, coherent interactions, initial projectors and blank storage are built in. Selecting this one ready vector by filtering the normalized trace of the whole room succeeds with probability $1/960$ if that filter is available. A clock label alone does not prepare the signal. Exact independence, repeated blank preparation and the origin of the physical step remain open. This example specifies a unitary circuit and no energy or locality model for its implementation.

The simulation evolves the full clock and two bits, checks the pointer and notebook at every arrival, and tests both wirings with both copy settings. The same script separately checks the two-circuit lower bound and quarter-turn test from [the paper](Port.md).
