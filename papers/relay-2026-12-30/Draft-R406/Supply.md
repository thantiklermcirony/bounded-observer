# How many times can an isolated device give away a singlet?

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Finite resource calculation**

[The first pair](../Draft-R405/Release.md) · [What comes back](Return.md) · [Checks](supply.py) · [Transcript](supply.txt)

A successful two-output trial can look as if the device turned complete disorder into a perfect pair for free. Repeat it **without resetting the memory**. In a four-dimensional reversible device the next unconditioned pair must now look almost completely mixed if the first was nearly a singlet. Even the entire future sequence, however long, has a joint bound.

## One successful emission consumes the local resource

Use the experiment of [Return](Return.md), with independent maximally mixed inputs and memory dimension four. No other hidden degrees can enter. Trace out prior outputs and references and make no selections based on them. Let $\sigma$ be the state of the first two outputs and memory. By unitarity,
$$
 0\le\sigma\le I/4,
$$
because the two initial qubits together were $I/4$. The unnormalized singlet block $A=\langle\psi|\sigma|\psi\rangle$ on memory is at most $I_4/4$ and has trace $p$, the first singlet probability. Let $B\ge0$ be the sum of the three diagonal triplet blocks. The new memory is $A+B$, and

```math
 \tfrac12\|A+B-I_4/4\|_1\le
 \tfrac12(\mathrm{tr}\,B+\mathrm{tr}(I_4/4-A))=1-p.
```

With maximally mixed memory and any number of additional independent mixed inputs, the whole state remains maximally mixed under **any** closed unitary. Tensoring with the fresh inputs, evolving unitarily and discarding the memory cannot increase trace distance. Thus for every $n\ge1$, with $\tau_n$ the next $n$ outputs alone,

```math
 \boxed{\tfrac12\|\tau_n-I/2^n\|_1\le1-p.}
```

No independence of output pairs or repetition of the same gate was used. For $p\ge0.999$ **every later pair**, without selection, has singlet probability between 0.249 and 0.251. The entire distribution of any measurement on the later outputs has total variation distance at most 0.001 from its distribution on a completely mixed sequence.

There is no conflict with the [return guarantee](Return.md). Inputs one and two were halves of independent Bell pairs. Recovering their entanglement requires comparing with the retained reference halves. The statement here is about the later outputs alone. Including earlier records, changing the later inputs, feedback, external cooling or conditioning on a measurement changes the problem.

## An exact capacity for any number of pairs

Now allow arbitrary finite memory dimension $D$ and starting state $\rho$ of rank $r$. Feed $N$ fresh independent mixed pairs with no reset. For any event $\mathcal E$ defined by their singlet versus triplet outcomes let

```math
 L=\sum_{w\in\mathcal E}3^{\#\mathrm{triplets}(w)}.
```

The corresponding projection on the outputs has rank $L$. The full input state is $I/4^N\otimes\rho$. The event including the final memory has rank $LD$. Diagonalize the input state. The diagonal of the pulled-back event is between zero and one and sums to $LD$. Its weighted sum is bounded by putting all this weight on the largest eigenvalues. Thus

```math
 \Pr(\mathcal E)\le \sum_{j=1}^{LD}\lambda_j^\downarrow(I/4^N\otimes\rho)
 \le\min(1,D\|\rho\|_{\rm op} L/4^N).
```

This applies to correlations across a long record even when a binomial model of the outputs would fail. For at least $k$ successes take $L=\sum_{j=k}^N\binom Nj3^{N-j}$. The rank bound need not be attainable under causal restrictions for an arbitrary event.

**Perfect first $N$ pairs.** This event has $L=1$ and can occur with certainty only if $D\ge4^N r$. The requirement is sharp for a suitable prepared memory. Use a shift with $2N$ qubit slots initially loaded with $N$ consecutive singlets and an independent rank-$`r`$ spectator. Use the same unitary on every call. It releases the slots in order and stores the incoming qubits. Tensor with the spectator and, if needed, extend by identity on unused dimensions. The entire initial memory support can be relabelled this way for a given rank-$`r`$ state. The construction specifies the apparatus in accordance with the preparation.

For a pure initial memory and $D=4^k$ with $`k<N`$, a $2k$-slot shift attains the all-success bound $4^{k-N}$. After the first $k$ successes the remaining outputs are the independent mixed inputs. This includes a trivial device for $k=0$. An assured supply of one further perfect pair costs two more bits of available memory capacity in this model. The statement is about Hilbert-space size, and gives no universal heat or work per bit without a physical preparation model.

## Average cost and a long-run limitation

Use natural logarithms and von Neumann entropy $S$. Write $p_i$ for each unconditioned singlet rate and $\rho_f$ for final memory. The total entropy remains $N\ln4+S(\rho)$. By subadditivity, the sum of the output pair entropies plus $S(\rho_f)$ is at least this large. For a given $p_i$ a pair has entropy at most $H_2(p_i)+(1-p_i)\ln 3$, by dephasing between the two sectors and maximizing entropy within each. Consequently

```math
 \sum_{i=1}^N\!\left[p_i\ln(4p_i)+(1-p_i)\ln\!\frac{4(1-p_i)}3\right]
 \le S(\rho_f)-S(\rho)\le\ln D-S(\rho).
```

Use the continuous endpoint conventions. Each summand is nonnegative and vanishes only at $p_i=1/4$, by strict convexity and its stationary point there. At fixed finite $D$ an infinite stream satisfies $p_i\to1/4$. For the prepared shift above every inequality is tight once all stored singlets have been given out and the spectator is uniform.

This is an accounting result with a clear failure condition. A device that sustains the excess needs some premise to change. Test whether the inputs really are independent and mixed, whether a reset, unused reservoir or access to earlier records is supplying purity, and whether all relevant degrees have been counted. A larger theory must explain how such resources are generated, moved and restored. Bounded observation by itself supplies none of them.
