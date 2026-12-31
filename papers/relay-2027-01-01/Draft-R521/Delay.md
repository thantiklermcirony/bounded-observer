# A device that waits until the last possible trial

**R521 · Matching lower bound**  
[Repeatability theorem](Repeat.md) · [Lean recurrence](Delay.lean) · [Exact arithmetic](delay.py) · [Output](delay.txt)

For every $r\ge2$ a stationary device of predictive rank $r$ agrees with a mixture of two iid sign laws on **all** words of length at most $r$. At length $r+1$ the law is incompatible with any iid mixture. For $r=d^2$ the device can be implemented mathematically by a quantum instrument with $d$ levels of memory. This is a construction, not a measurement on hardware.

## Mechanism

Use a real coordinate basis $e_0,\dots,e_{r-1}$. Start at $e_0$, read out by $e_0^\top$. With $`0<g<1`$ define two linear maps

```math
N e_0=e_0,\quad N e_j=g e_{j+1}\ (1\le j<r-1),\quad N e_{r-1}=0,
```

```math
M e_0=g e_1,\qquad M e_j=g^{r-j} e_0\ (1\le j<r).
```

For sign $s=\pm1$ apply $T_s=(N+sM)/2$. The total $N$ fixes the state and preserves the readout. Physical positivity for specific $g$ is proved below. To compute the expected product of signs at a selected set of positions, apply $M$ at those positions and $N$ elsewhere. This follows from $T_+-T_-=M$ and $T_++T_-=N$.

Read selected positions in consecutive pairs. The first sign sends the state to $g e_1$. After a separation of $j$ trials, the second sign returns $g^j e_j$ to $g^r e_0$ if $`1\le j<r`$. A separation of $r$ or more loses it. An unpaired sign ends on a contrast with zero readout. Therefore every odd moment vanishes, and every even moment on at most $r$ trials is $(g^r)^{k/2}$ for $k$ selected signs. [Delay.lean](Delay.lean) proves equality of the two recurrences for **every** short Boolean mask and the first endpoint failure.

These are precisely the moments from choosing one of the two mean signs $\pm\sqrt{g^r}$ with equal probability and drawing iid signs thereafter. The moments determine word probabilities by expanding $\prod_i[(1+s_i X_i)/2]$.

At length $r+1$ only the moment selecting the two endpoints alone changes. Every other paired separation is shorter. Thus the static probability minus the device probability of a word $s$ is $s_1s_{r+1}g^r/2^{r+1}$. The total variation is $g^r/2$. Under any iid mixture, sign correlation between different positions is independent of their separation. The device violates precisely this condition at the new lag.

**Rank.** Starting with $M$ and applying zero to $r-2$ copies of $N$ spans all contrasts, while the initial state gives $e_0$. On the other side $e_0^\top M N^j$, $0\le j\le r-2$, form a triangular family after reversing the contrast columns, with nonzero diagonal. Add the initial readout. Both families are combinations of words, giving rank $r$.

## Physical realizations

Take $g=1/(4r)$. For a classical realization rotate $e_0$ to the normalized all-ones vector. The unperturbed $e_0 e_0^\top$ has every entry $1/r$. The perturbations $N-e_0 e_0^\top$ and $M$ have operator norms at most $g$ and $g/\sqrt{1-g^2}$, respectively. Their sum is smaller than $1/r$. The two branches are positive entrywise and their sum is column stochastic. The normalized state and readout become ordinary uniform preparation and summation by inverse scalar rescalings.

For $r=d^2$, take an orthonormal Hermitian matrix basis with $e_0=I/\sqrt d$ and extend the linear maps complex linearly. The starting state is $I/d$ and the readout is trace, again by inverse rescalings. The Choi matrix of $e_0 e_0^\top$ is $I\otimes I/d$. The perturbation of either unhalved branch has Choi operator norm at most its Frobenius norm, unchanged by reshuffling the superoperator in an orthonormal basis. The nonzero coordinates of the two perturbations are disjoint. The squared norm is

$$
(r-2)g^2+g^2+\sum_{j=1}^{r-1}g^{2j} < (r+1)g^2 < 1/d^2 .
$$

Both branches are completely positive and their sum preserves trace. The comparison device stores a two-valued classical setting, also possible with $d\ge2$. Either device can ignore external inputs and emit only orthogonal sign flags. No processing of those flags or adaptive choice of input distinguishes equal short transcript laws. Access to the internal memory would change the problem.

## A one-qubit example

Take $r=4$, use the normalized Pauli basis $I,X,Y,Z$ in that order and increase $g$ to $1/3$. In input-first convention the Choi matrices are

```math
4J_s=I\otimes I+g(X\otimes Y-Y\otimes Z)
+s\{g I\otimes X+(g^3X-g^2Y+gZ)\otimes I\}.
```

The sign of $Y$ on the input leg reflects transposition. The leading principal minors of $J_-$ are $1/6,1/48,157/34992,44569/136048896$. Those of $J_+$ are $1/3,5/48,871/69984,44569/136048896$. They are positive. [The script](delay.py) computes them with scaled Gaussian integers and verifies all basis actions and trace preservation.

| Probability endpoints agree | Four trials | Five trials |
|---|---:|---:|
| Static mixture of mean signs $\pm 1/9$ | $41/81$ | $41/81$ |
| Delayed device | $41/81$ | $1/2$ |

For these two simple hypotheses the endpoint agreement flag preserves the entire TV distance on five trials. With equal priors the best single-block success probability is $163/324$. The midpoint rule on independent five-trial blocks has error at most $\exp(-B/(2\cdot162^2))$ per hypothesis by the bounded-variable inequality. Thus 157,240 blocks suffice for 5% per side. This conservative sufficient budget applies only to these two specified laws.

**What breaks without a bound.** Given any proposed finite horizon choose $r$ at least that large. A two-setting model and a changing device agree on all its data. Unlimited independent restarts do not supply a missing long record. This is the obstruction to inferring stable dynamics solely from a bounded observer's successful short comparisons.
