# How much room does a history take?

**Daniel John Murray · Bounded Observer · R342 · Paper proof and proposed intervention**

[Guide](README.md) · [Single measurement](Clock.md) · [Restoring a launch](Return.md) · [Run the archive](archive.py) · [Numbers](archive.txt)

Suppose an observer has measured three times. The first two answers must remain available while the third answer is being made. Is it enough for the memory to be right on every tick? Or must it stay right even during the part of the tick in which the device receives the phase?

In a finite model these requirements have different exact costs. Even when all scheduled observations agree, a single intervening measurement can separate the cheapest designs.

## 1. Conditions

Use the [same fixed operation](Clock.md) $V(z)=U(I-Q+zQ)$. Choose $k\ge1$ binary measurements. Each takes $N\ge1$ ticks. The supplied phase can change between measurements. It stays fixed during each measurement. The clock receives no new instructions about the order of the gates.

For each binary string $s$ of length at most $k$, including the empty string, assign a nonzero subspace $S_s$. These spaces are mutually orthogonal. They record the exact history so far, including its length. Assign a unit ready vector $x_s$ to each. For each unfinished $s$ require the following for every phase.

* At launch and all integer times $`j<N`$, $V(z)^j x_s$ lies in $S_s$.
* At $N$ the output lies in the span of $x_{s0},x_{s1}$. These are ready to continue with no extra operation.
* The squared modulus of the first output amplitude has a nonzero harmonic at $N$. For the matching constructions take a common target realized by an $N$-gate qubit schedule. The lower bounds allow the targets to differ.

The model permits coherent superpositions of histories. A projective test can distinguish the full strings. This is an explicit requirement of readable alternatives. It does not imply anyone consulted them, or that their contents were experienced.

We compare two tasks. **Scheduled** requires the preceding conditions only. **Protected** also requires $Q S_s\subseteq S_s$ for every prefix, so applying the phase alone cannot spoil an existing record. Neither task models the physical mechanism of an individual substep.

## 2. Exact dimension

There are $I=2^k-1$ unfinished strings and $J=2^k$ final strings. The minimum dimensions are

$$
D_{\rm scheduled}=(2N-1)I+J=2NI+1,\qquad
D_{\rm protected}=2NI+J.
$$

The difference is exactly one direction per unfinished history. This statement allows a direct sum of history spaces of unequal sizes. Requiring a separate memory factor of fixed size times a separate working factor may cost more.

**Lower bounds.** For an unfinished prefix use the [two extreme paths](Clock.md). The launch and the two lists up to time $N-1$ are $2N-1$ independent directions in $S_s$. The last coefficients lie in the span of the two child lines. Each can involve both children. The zero-return argument applies because the children are orthogonal to the parent. Count at least one direction per leaf.

With protection, both $U^\dagger a_j=(I-Q)a_{j-1}$ and $U^\dagger b_j=Q b_{j-1}$ lie in $S_s$ for $j=1,\ldots,N$, taking $a_0=b_0=x_s$. These $2N$ vectors are independent by the single-measurement argument. [Size342.bank](Size.lean) checks this dimension step for the two paths in a common subspace, here $U S_s$. Summing over orthogonal sectors proves both inequalities.

**Construction with protection.** Give each unfinished prefix $N$ pairs. The first pair contains the ready vector. Put the qubit phase gates on successive pairs and shift each pair ahead after applying its gate. Send the two output coordinates of the last pair to the two child ready directions. Give each leaf one direction. Every assigned image is orthogonal to every other. Complete the isometry arbitrarily on unused inputs to a unitary. The same $Q$ and $U$ work for the entire tree.

**Construction with scheduled readings.** Save the unused direction of each initial pair. Replace it by a distinct leaf direction, available since $J>I$. The leaf is never occupied at an integer time before it is supposed to be. This reuse is possible because only the ready vector of each new pair is needed at launch. The phase substep can now put amplitude into a leaf. The shift takes it to the proper stage before the next reading. One spare input direction completes the unitary. This attains the smaller count.

The [program](archive.py) builds the shift as a permutation and implements a fixed basis change on each launch pair. If that change is $R$ and the shift is $S$, the implemented step $S(I-P+zP)R$ equals $(SR)(I-Q+zQ)$ with $Q=R^\dagger P R$. Thus the phase used in the intervention below is the input-side projection $Q$.

| Answers kept | Scheduled at $N=60$ | Protected at $N=60$ |
|---:|---:|---:|
| 1 | 121 | 122 |
| 2 | 361 | 364 |
| 3 | 841 | 848 |
| 4 | 1801 | 1816 |
| 5 | 3721 | 3752 |

The [80 example devices](archive.txt) use eight archived sequences, five depths and two memory rules. These are checks of the constructions. Perfect preservation of every possible binary string explains the exponential dependence. An observer who keeps summaries, accepts errors or rules out some histories is solving a different problem.

## 3. An unavoidable intervening signal

Assume equality at the smaller dimension. Let $P_{\rm end}$ project onto the sum of the leaf spaces. At the first phase action of any unfinished prefix, set $z=-1$ and interrupt before applying $U$. Test this projection on a separate launch. If $c$ is the magnitude of the terminal top probability coefficient for the next answer, then

```math
\Pr(\text{leaf at interruption})
=\|P_{\rm end}(I-2Q)x_s\|^2\ \ge\ 16c^2 .
```

Under protection this probability is exactly zero. The following proof explains why the lower bound covers **every** machine of the smaller dimension obeying section 1.

The terminal span for $s$ is exactly the pair of child ready lines. Its two extremes are independent. The backwards argument in [section 3 of the clock theorem](Clock.md) therefore works separately for each prefix. The intermediate layers are pairs filling $S_s$ together with the launch line, since every lower dimension bound is saturated. The input pair for $s$ is the preimage under $U$ of its first output layer, and contains $x_s$. Denote the other unit vector of this pair by $y_s$.

Across all prefixes the output pairs are mutually orthogonal. They consist of the intermediate layers and each pair of child ready lines, with each non-root ready line used once. Pull them back by $U$. The preimages are all intermediate layers and all input pairs. Thus every $y_s$ is orthogonal to every launch and intermediate layer of every unfinished string. Since these fill all unfinished sectors, $y_s$ is supported on leaves.

The phase projection has rank one on the input pair. Put $`p=\|Qx_s\|^2`$. The probability in the partner direction after $I-2Q$ is $4p(1-p)$. Also $`\|a_N\|\le\sqrt{1-p}`$ and $`\|b_N\|\le\sqrt p`$ by contraction. For the yes effect $E$ we have $0\le E\le I$. Since the extremes are orthogonal, replacing $E$ by $E-I/2$ in their cross term changes nothing and gives operator norm at most one half. Therefore

$$
c=|\langle a_N,E b_N\rangle|\le \tfrac12\sqrt{p(1-p)}.
$$

This proves the intervention bound. It is sharp for a single launch with phase gates aligned on the two paths and a final equal mixing readout. The leaf test measures a transient occupation. It is not evidence that the device knew a future outcome.

## 4. A numerical test case

Take the 60-tick model fitting [Bao and colleagues' processed scan](https://doi.org/10.1038/s41467-024-53140-5) within three printed error bars at each angle. The [lower certificate](margin.txt) gives $c\ge0.06541990$. The smaller design must put at least **6.8476213%** probability in the leaf sector at the specified interruption. The [particular schedule](archive.txt) gives about **16.54%**. The protected design gives **zero**. These predictions apply to the alternative machines and to a particular physical separation of the phase substep from the shift.

The published data contain no such intervention. It would require certified access to $I-2Q$ before $U$, a calibrated leaf test, and a bound on leakage and measurement error. A response between zero and the predicted minimum could disfavor both ideal descriptions. A positive response on its own does not establish minimal dimension. If only complete ticks are observable, the two constructions can agree throughout the scheduled record.

**Meaning for the programme.** A statement that a memory lasted has to specify when it could be checked. An apparent contradiction between two histories may be resolved by identifying distinct measurement schedules. This calculation does not imply every paradox arises that way, or that nature uses these gates.
