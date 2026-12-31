# Where the 191 comparisons went

**Bounded Observer R526 · From the R525 probability calculation to a coherent control**  
[Overview](README.md) · [Matrix and count checks](Checks.md) · [Separated tests](Trial.md)

In R525 a worst-case change $\tau$ in a reused mark produced a score tolerance $191\tau/(20q)$, where $q$ is the probability of a start. Here the integer **191** acquires an operational meaning. The proof can be written as 191 pairs of occurrences of the same branch with opposite signs. A comparison of the complete list can detect discrepancies hidden by the final score.

## 1. The instructions for the device

The two-bit game wins when $a\oplus b=xy$. Set $H=|\Phi^+\rangle\langle\Phi^+|$ for $|\Phi^+\rangle=(|00\rangle+|11\rangle)/\sqrt2$. Use Alice's $Z,X$ and Bob's $(3Z\pm4X)/5$. For each question pair, write $P_{ab|xy}$ for the product projector onto their two answers and $J_{ab|xy}=P_{ab|xy}H$. The eight losing branches have $J^\dagger J=jH/20$, four with $j=1$ and four with $j=2$. Put $`R_j=\sqrt{j/20}\,H`$ and $`C_j=I-H+\sqrt{1-j/20}\,H`$.

| Family | Entries of a row | Copies of each row | Signs |
|---|---|---|---|
| Four games | Four $J$ for the given questions, plus $C_{20}$ | 5 | + on losses, zero otherwise |
| Eight loss rows $G$ | One losing $J$, its $C_j$ | 5 | Both − |
| Six references $B$ | $R_j,C_j$ for $j=1,2,4,8,16,20$ | 20, 30, 15, 6, 3, 3 | Both + except zero on $R_{20}$ |
| Five triples $T$ | $R_i,R_k,C_{i+k}$ for $(1,1),(2,2),(4,4),(8,8),(16,4)$ | 10, 15, 6, 3, 3 | All − |

Each row obeys $\sum K^\dagger K=I$. Give each occurrence its own label, even within a repeated row. Match identical branch names of opposite sign one to one and exchange them. Leave the zeros fixed. The 174 rows have 445 labels, with 191 exchanges and 63 fixed labels. [The direct check](menu.py) also compares the actual matrices.

The counts come from cancellation. With $x,y,z,w,v,t$ denoting reference weights in order, the identity

$$
20x+20y-3t=10(2x-y)+15(2y-z)+6(2z-w)+3(2w-v)+3(v+z-t)
$$

gives the triple multiplicities. Each negative complement requires a positive reference partner. Conversely start with $k$ copies of every game and each loss row. Complement and reference matching force triple counts $2k,3k,6k/5,3k/5,3k/5$. Thus five is the smallest positive integer choice in this replication scheme. [Menu.counts](Menu.lean) checks the minimum. Other designs are possible.

## 2. Read the whole proof as one comparison

For the designed source use the isometry

$$
\psi\longmapsto\frac1{\sqrt{174}}\sum_i|i\rangle_A|i\rangle_B K_i\psi.
$$

This requires coherent control of the rows and all auxiliary tags. The two output labels represent copies of basis values. The map does not clone an arbitrary state. Send one register to each reader and perform [the exchange experiment](Tag.md) with the prescribed permutation. Input selection at this stage concerns the comparison settings. It does not independently choose the original game questions.

For any observed setting-zero distribution, let $l$ be the probability of a game loss, $a$ of a valid game, $h$ of reference $R_{20}$, and use $P(G),P(B),P(T)$ for the probabilities of the respective row families. All are unconditional masses, including their row frequencies. Set

$$
r=P(G)-P(B)+P(T)+h .
$$

The signed mean is $l-r$. Because every exchange reverses the sign, the scalar comparison theorem gives

```math
|l-r|\le\sum_{\{i,k\}}|p_i-p_k|\le C_L .
```

This does not use Born probabilities. If $a>0$,

$$
\left|1-\frac l a-\frac{17}{20}\right|
\le\frac{C_L+|r-3a/20|}{a}.
$$

The row frequencies and valid-start mass are necessary inputs. With reference values $P(G)=40/174,P(B)=77/174,P(T)=37/174,h=3q/174,a=20q/174$ the second error vanishes. A score at most $3/4$ then requires $C_L\ge q/87$. If each matched difference were at most $\tau/174$, summing 191 terms gives exactly the R525 tolerance. An actual statistical test must account for uncertainty in the measured inputs. These formulas apply to population probabilities.

## 3. Three worlds with the same displayed score

All three synthetic controls have game score $17/20$ and zero signed mean. Quantum theory gives the following infima for the sum of mismatch probabilities over the chain.

| Change | Endpoint total variation | Infimum |
|---|---:|---:|
| Same branch vectors | 0 | 0 |
| Exchange Bob's 3 and 4 in game rows alone | $2q/174$ | $`2\sqrt{29}\,q/(5\cdot174)`$ |
| Keep perfect outside copies of the ideal occurrence labels | 0 | $154/174$ |

The swap changes the two settings' loss profiles in opposite directions. The perfect copies leave every original probability unchanged. They remove the ability to bring the comparison cost close to zero. [Checks and finite lengths](Checks.md) give the details. These differences are already ordinary quantum predictions. An expensive coherent realization would first need separate tests of visibility, isolation and accidental records.

**Boundary.** A run of this device cannot certify that a separate Bell apparatus implements the same operations. The original game questions here belong to a coherent source. They are not free late inputs to the separated readers. A [shared irreversible tree](Order.md) and a [shared first branch](Dilation.md) have different limitations. For an actual separated experiment use [the randomized comparison](Trial.md) and preserve all eight labels. This matters even if the final score looks perfect.
