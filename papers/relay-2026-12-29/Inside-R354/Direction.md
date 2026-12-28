# What happens if the clock actually moves the web?

**R354 working calculation · 29 December 2026 · Local**

[Exact four-dimensional examples](direction.py) · [Output](direction.txt) · [Five scalar lemmas in Lean](Direction.lean) · [Axiom report](Direction-log.txt)

The preceding clock calculation kept the web stationary. Ignoring the clock left every population unchanged. This note puts both clock outputs to work. No sample is discarded.

## Which configuration is tested?

Let sites of this calculation denote whole configurations. Associate to each a positive clock-return probability $L_i\le1$. Supply a connected proposal matrix $Q$ reversible relative to positive baseline weights $r_i$. When at $i$, propose $j$ using $Q$. On return move to $j$, otherwise stay at $i$. The only difference between two mechanisms is the site tested.

| Clock queried | Probability of moving from $i$ to $j$, for $j\ne i$ | Stationary weights |
|---|---|---|
| Proposed destination | $Q_{ij}L_j$ | $r_i L_i$ |
| Present position | $Q_{ij}L_i$ | $r_i / L_i$ |

The first equilibrium flux is proportional to $r_iQ_{ij}L_iL_j$. The second is proportional to $r_iQ_{ij}$. Each equals the reverse flux by the baseline condition. Connectivity gives uniqueness. Convergence also requires aperiodicity. The second mechanism favours the configurations that are hardest to leave. A clock that returns more often on one kind of geometry has no preferred sign of response on its own.

**What is forced by one binary query?** Assume the decision rule is fixed, has no other access to the two unknown likelihoods, and uses at most one classical return test on either endpoint. It can randomize which endpoint and the decision after either outcome. Its move probability has the form $a(x,y)=a_0+b x+c y$ with $x=L_i,y=L_j$. Reversibility for every positive likelihood assignment relative to $r_i L_i$ requires

```math
x\,a(x,y)=y\,a(y,x).
```

Thus $(x-y)(a_0+b(x+y))=0$ throughout the unit square, forcing $a_0=b=0$. Only a scaled destination check survives with $0\le c\le1$. For inverse weighting the equation is $`y\,a(x,y)=x\,a(y,x)`$, forcing $a_0=c=0$. These statements concern a universal rule with the same coefficients in both directions. Which distribution should be stationary is still a premise. Compare the standard [detailed balance construction](https://arxiv.org/pdf/1706.01629#page=18).

## An actual reversible step

For two configurations propose the other one. Give the observer a two-state flag initialized at zero. On each configuration $i$ rotate the flag with first column $(\sqrt{1-z_i},\sqrt{z_i})$ and second column $(-\sqrt{z_i},\sqrt{1-z_i})$. Here $z_i$ is the queried likelihood. Exchange the configurations on flag one. Both operations are unitary. Retain both flag values. The output populations obey the table, including for a coherent input since the two paths to each final configuration have orthogonal flags. A clock can supply this action without knowing either likelihood numerically. Initialize its register in the clock superposition, apply the phase of the queried configuration, and exchange the two configurations only on projection into the original clock ray. The conditional exchange is itself a unitary, the sum of exchange on that ray and identity on the complement. The ray has population equal to the squared return amplitude. An untouched complement of any dimension is allowed. For the destination version, sandwich the phase query between two unconditional exchanges to query the other configuration and restore the label before using the result. Both versions can use the same return interaction. This construction charges controlled phase access and one fresh prepared clock per independent step.

For $L_0=1,L_1=16/25$ and equal starting populations, the destination rule moves the first population to $17/25$. The departure rule gives $8/25$. With a fresh initialized flag per step, the long-run first populations are $25/41$ and $16/41$ respectively. The deviation from equilibrium is multiplied by $1-L_0-L_1$ per step.

**The cost matters.** Reuse the very same flag coherently and the destination rule's second population at site zero is $481/1250$ instead of $353/625$. Start the joint system maximally mixed and every unitary leaves it so. Supplying direction and fresh low-entropy degrees of freedom is substantial input. Reproducing the sign through feedback does not derive it.

## An exact bound on reuse

Allow any one time-independent unitary on the full $D$-dimensional apparatus, a fixed initial density operator and a fixed effect, without intermediate resets or external readings. The probability at step $n$ is a linear combination of at most $D(D-1)+1$ distinct phases to the power $n$, by diagonalizing the unitary. To reproduce $`p_*+c\lambda^n`$ with $c\ne0$ and $0<|\lambda|<1$ exactly from step zero through step $T$, the difference is a sum over at most $D(D-1)+2$ bases including $1$ and $\lambda$. The coefficient of $\lambda$ cannot cancel, since no phase equals it. The first as many samples as distinct bases determine all coefficients by Vandermonde invertibility. Consequently

$$
T\le D(D-1).
$$

This bound concerns exact populations. Approximate relaxation and the stronger cost of generating the full sequence of records are different questions. An autonomous finite implementation that writes records internally still counts all their dimensions in $D$.

The direction test and the rank bound identify the next issue. Can a physical symmetry, energy constraint or operational record requirement force one sign and pay for the accepted and rejected histories under the same motion? No necessity of that kind has been established here.

The Lean file covers the two affine characterizations, target flux and scalar relaxation. The reversible implementation and finite dimension bound are proofs on paper. The [unitary checks](direction.py) use rational amplitudes and no physical data. This is a working note outside the sealed R353 edition.
