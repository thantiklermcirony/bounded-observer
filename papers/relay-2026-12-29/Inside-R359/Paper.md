# When independent answers require interaction

**Daniel John Murray · Bounded Observer · R359 · 29 December 2026**

[Illustrated edition](Contact.pdf) · [Main argument](Contact.md) · [Full resource limits](Ceiling.md) · [Experimental designs](Trial.md) · [Guide](README.md)

## 1. Two laboratories agree

Imagine trying to learn whether two measuring devices worked separately. You can compare their records as often as you like. For every choice of settings, the chance of seeing two positive answers is exactly the product of the two individual chances.

**Could an interaction have been necessary?** In one finite quantum model, the answer is yes. We derive a case where independent answers require a common physical operation. We also derive a way of exposing it. Replace the shared supply with a uniform one, leaving the machinery untouched.

The predicted effect is large enough to count. On a particular pair of routes, the chance that both devices match their assigned signs rises above the product of the separate chances by $11/192$.

This is a conditional theorem and a proposal for an experiment. The instrument must meet a strict limit on its largest population, and every state of its supply must have some weight. No laboratory observations are reported. The question matters because an observer inside a physical world must use other physical systems to check its conclusions.

## 2. What the experiment supplies

Run two copies of the following experiment. In each copy choose which of two senders will reach which of two readers. Each sender has four buttons that prepare fixed, unknown qubit states. The chosen reader has three fixed binary questions. Pick the question after the signal arrives. The questions are sharp and pairwise anticommute.

The columns for the four buttons are $(+,+,+)$, $(+,-,-)$, $(-,+,-)$ and $(-,-,+)$, one sign for each question. Three routes ask for that same table. The fourth reverses its first row. For each assigned sign the desired probability of a match is

```math
p_*=\frac12+\frac{5}{12\sqrt3}.
```

Each receiver contains copies of two opposite conventions for the three questions. A quarter of the copies reverse one axis. Writing the three questions as Pauli matrices turns this into a choice between two opposite conventions for a quantum measurement. No spatial direction is supplied.

The signal states are products across the two experiments. One joint operation may depend on the chosen routes. A local reduced channel is fixed for its own route regardless of the other input or route. There is no selection on success and no additional label enters the link. The final measurements are local. These restrictions give mathematical force to saying that the same instruments were used.

## 3. Two different limits on the same supply

Let $\tau$ be the state of a register prepared before the routes are chosen. The delivery operation may append independent uniform registers, act unitarily and discard systems. It cannot draw on another clean memory. The qubit preparations and blank records are separately supplied.

For $d$ available directions compare the largest population to the smallest and to the average. Write

$$
K=\lambda_{\max}/\lambda_{\min},\qquad D=d\lambda_{\max}.
$$

With only the first restriction, the least ratio allowing the required local tables is 33. Visible independence needs at least 81. With only the second, the least peak allowing those tables is 8. Visible independence needs a peak of at least $77/9$. These are separate optimizations. A state minimizing one resource may need more of the other.

**Why a limit at all?** A reversal on just one of four links cannot be eliminated by renaming the ends. Changing a local convention affects two signs. At least one route on each square has to use the minority convention especially heavily. The proof compares the directions physically available to those the observed answers require.

## 4. How a rare event hides a dependence

Follow one forced route at each position. In one attaining example the supply allocates probability $77/144$ to both favourable sectors, $33/144$ to each of the two ways of reaching just one, and $1/144$ to neither. Spread the population evenly inside each class. All sixteen label pairs are occupied. The peak relative to the mean is $77/9$ and the ratio is 693.

On a favourable copy, deliver the sign pattern at full strength. On an unfavourable copy, normally flip one axis chosen uniformly. If **both** copies are unfavourable, invert all three axes on both. The opposite convention makes these rotations physically possible.

Use the scores $1,0,-2$ for the three responses. The match probability at score $X$ is $1/2+(1+2X)/(6\sqrt3)$. In this example each mean score is $3/4$. The product mean is

$$
\mathbb E[XY]=\frac{77+4}{144}=\left(\frac34\right)^2.
$$

The visible binary answers are independent on every pair of settings, even though the favourable sectors remain correlated. The other route pairs can use independent responses with the same reduced channels.

## 5. What every successful construction shares

A proof must cover every permitted apparatus. The full derivation is in the accompanying notes Joint, Ceiling and Contact. Here is its central step.

Use a mathematical probe that purifies each mixed qubit with a reference. On the two forced routes the three anticommuting questions yield a score operator on each side. Its possible values are $1,-1$ in a favourable sector and $0,-2$ in the other. Let $F,F'$ be the two favourable flags. A check of the sixteen joint cases gives

$$
\Delta=9FF'+4-4(X+Y)-5XY\ge0.
$$

The local tables require mean scores at least $3/4$. Independent answers make the product mean equal the product of the means, by a linear change of coordinates. The double favourable sector uses one sixteenth of the directions. At peak cap $77/9$ its probability is at most $77/144$. Substitution forces $\mathbb E\Delta=0$. It also forces the chosen sources into regular tetrahedral frames.

The four surviving cases can be checked by inserting all sixteen possible pairs of flag and score values. Only four score pairs survive. This conclusion is common to all the allowed implementations at this boundary, even though their internal mechanisms may differ.

## 6. Change just one thing

Assume all directions in the original supply have positive population. It then contains a positive multiple of the uniform state. Since $\Delta$ is nonnegative, it must still have zero mean when the entire supply is replaced by that uniform state.

On the mixed probes every direction of the hardware is now equally populated. The four surviving events have probabilities proportional to their dimensions. The means become $-7/8$ and the product mean becomes $37/16$. The calibrated tetrahedral frames turn these statements into a prediction for ordinary matching answers using independent uniform settings.

$$
p=\frac12-\frac1{8\sqrt3},\qquad
\Pr(\text{both match})=p^2+\frac{11}{192}.
$$

Two separate operations acting on the now independent uniform resources cannot do this. Their input histories must overlap somewhere during the operation. The argument does not identify a direction of signalling.

**A failed extension.** A supply with empty directions can instead prearrange which reader inverts. Twelve labels on each side suffice in a counterexample. It gives exactly the same original answers with separate operations. Uniform replacement then gives zero covariance.

## 7. How much interaction?

Divide all the hardware into two parts. Each signal starts on the same side as its own reader. Put every mediator on one side or the other. Split the Hamiltonian into two local generators and a term $J(t)$ containing the remaining interactions.

Comparing the actual evolution with the evolution after removing $J$ gives a dimensionless lower bound at the exact boundary,

```math
\int \|J(t)\|_{\rm op}\,dt/\hbar
\ \ge\ \arccos((\sqrt5-1)/2).
```

The proof compares the overlap of the two evolutions separately in each output sector. Different sectors require incompatible choices by any pair of separate controls. The golden ratio enters through the elementary inequality $c^2+c\le1$ for a cosine. We do not know that the bound can be attained.

A separate calculation includes a finite clock, a battery and blank records. The very same total energy distribution and battery history can accompany distinct correlations. The energy levels alone do not specify how states inside them are used. The machine eventually unwrites its answers. An indefinitely renewing observer remains to be explained.

## 8. A test with a stopping rule

Run all sixteen route pairs after uniform replacement. On each pair make 1,200 blocks of two launches. Choose labels and questions independently and uniformly. In each block multiply the change in the first match bit by the change in the second. Repeated coordinated changes count positively.

The accompanying protocol fixes a decision before data collection. Under its low-correlation null the false rejection probability is at most 0.4 percent. With the exact predicted law and fresh repetitions, the chance of missing the effect is below 0.141 percent. These bounds exclude the separate work of certifying the original apparatus and its resource limits.

**What this would settle.** A successful intervention can challenge a specified account of how two instruments work. It cannot establish a unique mechanism or validate a theory of everything. We still have to derive why nature supplies these kinds of systems and interactions.

[1] G. Gour et al., [The resource theory of informational nonequilibrium in thermodynamics](https://arxiv.org/abs/1309.6586). Background on the allowed operations.

[2] D. J. Murray, Bounded Observer R358 and R359. The supplied notes include the assumptions, derivations, counterexamples, code and Lean checks. AI-assisted research draft. Independent review pending.
