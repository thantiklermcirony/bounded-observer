[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R136/Packets/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Where the affine law comes from

**Daniel John Murray · Bounded Observer R136 · Calibration and finite resources**

[Lean](../../../../papers/signal-2026-12-25/Inside-R136/Packets/Packets.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R136/Packets/Packets-log.txt) · [Finite machine](../../../../papers/signal-2026-12-25/Inside-R136/Packets/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R136/Packets/check.txt) · [Core theorem](../Shared/README.md)

The experiment needs two kinds of agreement. A measuring instrument has to add the amounts in separate packets. A change of motion must carry a whole material reaction to another physical reaction whose **total compensating transfers** transform by the same calibrated rule. The first does not ensure the second.

## What to compare

Choose two independent standards spanning the two recorded charges. A packet stack of size $n$ has reading $n$ times the unit reading if the empty stack reads zero and each of the $n$ actual additions increases the reading by one unit reading. This follows by induction (**Packets.pile**). Establish the same comparisons in the second preparation. Check addition of unlike standards and cancellation of outgoing copies separately. This supplies a linear map $F$ on the **tested combinations**. It gives no general rule for unobserved frequencies, real multiples or saturated inputs.

Here is one optional check on undirected leakage. In two directional coordinates measure nonnegative forward and backward packet matrices

```math
G=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad
H=\begin{pmatrix}e&f\\g&h\end{pmatrix},\qquad e,h>0.
```

Send each single standard through both comparisons. If the returned amount on the wrong channel is at most $\eta$, then $b\le\eta/e$, $c\le\eta/h$ by nonnegativity (**Packets.leakage**). Exact return precludes mixing. Labels must be oriented consistently. Without that choice a swap is possible. This is the two-channel form of a [standard nonnegative inverse result](https://aquila.usm.edu/fac_pubs/19923/). It concerns readout comparisons. Converting real packets requires paying for their charge differences.

For the body, make a graph of accepted preparations. For an edge $i,j$ let $w$ be the measured difference in everything else, including the radiation, supports, drives, memory and batteries, with sign chosen so that

```math
z_i=z_j+w,\qquad z'_i=z'_j+F w .
```

Here $z$ and $z'$ are two independently reconstructed body tables. Check the second equality by measuring the transformed reaction. Inferring $w$ or $Fw$ from the desired conclusion defeats the experiment. Conservation alone would only give an unknown $w'$ in place of $Fw$.

Subtract. The vector $`z'_i-Fz_i`$ is identical on the two ends of every accepted edge. If all tested inputs connect to the original rest label with $z_0=0$, a spanning tree suffices for

```math
z'_i=Fz_i+z'_0 .
```

These are **Packets.edge**, **tree** and **affine**. In a disconnected table the same proof permits a different offset in each component. A path with $h$ edges each in error by at most $\epsilon$ can hide $h\epsilon$ at its end. Reserve extra edges to check the tree and extra inputs to test the next transition. If the state variables forget a change in the apparatus that modifies the next gain, the graph does not compose.

## The distinction that can defeat the proposal

A passive readout reassigns numbers to one physical experiment. An active change prepares another body state in the same laboratory. To use the rest tests the *same physical operation* must take the corresponding inputs to those new states. Carrying an observer's measuring convention along need not manufacture that operation. A fixed motor impulse, for instance, can change the internal state. The kinetic minimum must be independently established on the branch. The support may spend energy, and its changes must be observed even though the endpoint inequality is on the body.

For approximate comparisons, bound the amplification of each forward **and inverse** step in a declared norm by $A\ge1$, initial error by $u$ and each additional residual by $e$. Iteration of $r_{k+1}\le A r_k+e$ gives $r_n\le A^n u+n A^n e$ (**Packets.repeated**, a loose bound). A sharper geometric sum is available. For the maximum component norm, the sum of two component errors costs up to twice this value. Include uncertain energy zeros, transforms and inverse starting conditions before using the four-reading tolerance.

## A bounded realization and its first failure

This is a construction, with the target spectrum put in deliberately. Take 41 body labels $(i,j)$ with $|i|+|j|\le4$, $x=2^i3^j$, $m=6^4$. Give the body two nonnegative integer charges $(mx,m/x)$. Its kinetic energy is their sum minus $2m$. One reserve for each direction carries the complement up to $81m$. Thus the charges of the complete sector are constant and the minimum of the body is at $x=1$.

A factor 2 increases $i$ by one on each horizontal row and wraps its last point to its first. A factor 3 acts on $j$ in the same way. Reverse moves run the respective cycles backwards. The reserves pay every difference including at the wrap. Each map permutes the entire chosen charge sector, so extending linearly gives a unitary. One can act as the identity on other sectors. This construction does not supply locality, rates or a physical interaction. The [resonance model](../Apparatus/README.md) explores those questions separately.

* All 100 interior transitions perform exactly the advertised directional changes. The 256 four-step sequences from rest and every prefix have the predicted charges.
* On the fifth step, 124 of 1,024 sequences disagree. For example, a fifth doubling asks for a half-integer left charge. The finite machine wraps instead, even while both total charges remain exact.
* No invertible machine on a finite set of positive labels can multiply every label by the same fixed $a>1$. Apply it to the maximum. For $a<1$ use the minimum. The example permits arbitrary good finite tests by enlarging its depth, using $m=6^H$ and budget $3^H m$ at depth $H$.
* For each move the interior has a 24-edge tree. All 96 difference comparisons pass. Removing a single edge allows a unit shift on three output labels while every retained tree comparison still passes. An additional crossing edge would expose it.

A finite comparison can certify a relation on a measured patch. Deciding whether a deeper patch uses the same mechanism is a separate physical question.
