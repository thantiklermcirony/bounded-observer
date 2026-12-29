# How much interaction can a record require?

**R364 · A sharp finite-dimensional theorem under a specified interface**

[Overview](README.md) · [Protocol](Protocol.md) · [Lean optimization](Action.lean) · [Construction](interaction.py) · [Numbers](interaction.txt)

Suppose two people keep the following private records. Each row repeats.

| Position | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Left | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| Right | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| Together | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 3 |

There is room for a two-state part and a four-state part. One can fit the labels on separate parts. How much of the motion can be assigned to the two parts working on their own? We allow **every** way of drawing the dividing line that respects the labels.

## 1. Statement

Use a fixed unitary and repeated sharp projections on a complex source of dimension at most eight. Given the nine training symbols of A in any phase, ask for the probability of the next $K$ exact laps of eight transitions each. Condition on the specified training record having positive probability. Any source state at that cut is allowed subject to the last symbol.

A compatible tensor split places the first bit on the left and the second on the right as sharp local readings. The four joint projectors are their products. For a source with at least one such split define

```math
\theta(U)=\min_{V=V_L\otimes V_R} 2\arcsin\frac{\|U-V\|_{\rm op}}{2}.
```

Minimize over all compatible identifications and local unitaries, including phases. The minimum exists by compactness for each of finitely many dimension choices. If no split exists use the [separate test](Adversary.md).

**Theorem.** Among compatible sources with $\theta(U)\le q$, for $0\le q\le\pi/4$, the largest possible conditional probability is $M(q)^K$ where

```math
\phi_*=\frac{\pi}{4}-\frac12\arcsin\left(\frac{\cos 2q}{2}\right),\qquad
M(q)=\cos^{12}(\phi_*-q)\sin^4(\phi_*+q).
```

One fixed eight-dimensional apparatus attains the bound at every phase for a given $q$. At zero interaction $M(0)=729/65536$. At $q=\pi/4$ one gets certainty.

## 2. Why the endpoint angle measures action

Use $\hbar=1$. For fixed wires allow $H(t)=L(t)+J(t)$ with $L(t)$ an arbitrary sum of local terms and $J(t)$ unrestricted. Both are Hermitian. Charge $`\int\|J(t)\|_{\rm op}\,dt`$ and allow local control for free. The least possible charge for implementing the tick, also minimizing over **fixed** compatible wires, equals $\theta(U)$.

The evolution from $L$ alone ends at a product $V$. In its interaction picture the residual motion carries each unit vector to $V^\dagger U$ applied to it, with real-sphere speed at most $`\|J(t)\|_{\rm op}`$. Apply this to an eigenvector whose principal phase has maximum absolute value. The spherical distance is that phase magnitude, equal to $`2\arcsin(\|U-V\|_{\rm op}/2)`$. Conversely use a Hermitian logarithm with exactly this norm to implement $V^\dagger U$ and then apply $V$ locally. This proves equality. With physical units the charge is divided by $\hbar$. It bounds the product of duration and a bound on coupling strength. It does not specify dissipation or work.

This comparison lets the controls change within a tick. [The constant-generator analysis](Static.md) treats a more restrictive problem. The record leaves many possible generators even with a chosen time unit.

## 3. Upper bound from the smaller side

Both sides need dimension at least two. Their product is at most eight, so one side has dimension two. Its two bit projectors have rank one. On that side a product tick has stay and flip amplitudes of absolute values $\cos\phi,\sin\phi$ for some common $\phi\in[0,\pi/2]$, by unitarity of a two by two matrix. After a sharp reading the small side has a specified bit for every conditional history.

For any unit vector in that bit, $Uv$ is within real-sphere angle $q$ of $Vv$ for a minimizing product. Distance to the unit sphere in a target subspace is the arccosine of the projection norm. Hence the amplitudes for a requested stay and flip are bounded by

$$
a=\cos(\max(0,\phi-q)),\qquad b=\cos(\max(0,\pi/2-\phi-q)).
$$

These bounds survive mixing. Asking for the other label as well can only lower the success probability. Including the wrap, the left bit stays six times and flips twice. The right bit stays four times and flips four times. The chain rule gives at most $a^{12} b^4$ or $a^8 b^8$ per lap. The balanced product is the geometric mean of the first expression and its reflection under $\phi\mapsto\pi/2-\phi$. It suffices to maximize the first expression.

Moving $\phi$ into $[q,\pi/2-q]$ by clipping never lowers either bound. Write $u=\phi-q$ and $v=\pi/2-\phi-q$. Maximize $\cos^{12} u\cos^4 v$ on $u+v=\pi/2-2q$. The maximum has $3\tan u=\tan v$. For positive total angle this follows from strict concavity of the log on the interior and opposite derivative signs at the ends. At zero total there is one point. The equation gives $\sin(v-u)=\sin(u+v)/2$, hence the stated $`\phi_*`$. The [formal argument](Action.lean) uses a weighted arithmetic–geometric mean inequality and proves both caps, existence and the optimal angle.

## 4. Attainment by one instrument

Take a left bit and a right register $j=0,1,2,3$ displaying $0,0,1,1$. On every tick increment $j$ cyclically. On the left apply a real plane rotation $`R(\phi_*-q)`$ for $j<3$ and $`R(\phi_*+q)`$ for $j=3$, controlled by the old value. Relative to a product with the same shift and rotation $`R(\phi_*)`$, the difference has operator norm $2\sin(q/2)$ because the relative rotations are by $\pm q$ on orthogonal blocks.

Start at an address on A. Each successful step fixes the next address. The right-hand ordered pairs 00, 01, 11, 10 distinguish the phase modulo four. The training probability from that address for its own phase is $M(q)>0$. A uniform mixture also gives every training phase positive probability. Each further lap achieves all six stay and two flip bounds. This proves sharpness with a single time-homogeneous tick. Strict increase of the optimum up to $\pi/4$ follows by shortening the positive angles in the maximizer as their required sum decreases. Consequently this construction has exactly the stated minimum action even after optimizing the split.

The construction uses only rotations, a shift and sharp readings. It has a classical stochastic description on these tested records. The numerical value concerns the specified quantum implementation class. The records alone cannot distinguish the two accounts.

## 5. What one finite run licenses

A useful closed bound is $M(q)^K\le\exp[-6K(\pi/4-q)^2]$. Use $\log\cos u\le-u^2/2$ and minimize $6u^2+2v^2$ with the given sum. For $K=12$ an exact A confirmation rejects the combined alternative “no compatible split, or a compatible tick costing at most $\pi/6$” with conditional false report probability below 0.0073. The sharp value for the latter class is about 0.0065032. The [incompatible bound](Adversary.md) is much smaller. Take the larger of the two for a fixed source.

With at most two failed edges, the tape after the training cut can contain at most one wrong symbol. Two different wrong positions would spoil at least three incident edges, including when the last symbol is involved. All affected edges therefore lie within one lap or across a single seam. A union bound allows 12 choices of one unconstrained lap and 11 of two adjacent unconstrained laps. Conditioning on prior history before each required clean lap gives

$$
\Pr(\text{tolerant A}\mid\text{A training})\le \min(1,12M(q)^{11}+11M(q)^{10}).
$$

The same argument works with $4/27$ for incompatible sources. At $q=\pi/8$ this gives a combined bound below 0.0016. These are two different predeclared decisions. The tolerant bound is conservative. Neither guarantee extends to a hidden time controller, altered log or arbitrary drift. The [check](interaction.py) includes rational bounds for both rounded thresholds and numerical propagation of all 105 readings in 728 cases.

## 6. Relation to earlier work

The use of distance from local gates as a dynamical resource has a substantial history. See [Nielsen and colleagues](https://arxiv.org/abs/quant-ph/0208077). [Vidal, Hammerer and Cirac](https://arxiv.org/abs/quant-ph/0112168) study interaction time with a specified interaction and fast local control. Here the resource is integrated operator norm with unrestricted residual generators. The question is how well a whole class of systems, with the tensor identification also unknown, can imitate a specified future record. No priority claim is needed for this calculation.
