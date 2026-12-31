# What can counterfeit a finer clock?

**R522 · Constructions and controls**  
[Proof](Root.md) · [Numerical replay](witness.py) · [Output](witness.txt)

## A clock with a hidden counter

Let the number of divisions be $N=nr$ where $n$ is a power of three and $r$ is coprime to three. Choose $`e\in\{1,2\}`$ with $er=1\pmod3$. In a partner basis labeled $0,\ldots,n-1$, advance the label by one cyclically on every call. On wrapping only, perform the original clock step $A^e$ on the active factor. This is one fixed unitary on the entire space, including superpositions of counter positions.

After $n$ calls every initial label has wrapped once, so $G^n=A^e\otimes I$. After $N$ calls $G^N=A\otimes I$. The tetrahedral operations and this advance generate only a finite group. Each word permutes the counter labels and places a finite group element on each route. There are at most $n!|T|^n$ such operators for the chosen finite lift $T$.

Repeat the construction in blocks to make any multiple of $n$ finite. If $m$ is not a multiple, add $m\bmod n$ one-dimensional partner blocks, each with an ordinary qubit root. The finite blocks cannot carry a nontrivial connected rotation group. By [the theorem](Root.md) every remaining dimension is forced into the continuous part. The bound is sharp.

| Divisions $N$ | Minimum partner levels for a wholly finite implementation | Consequence with two partner levels |
|---:|---:|---|
| 2 | 1 | The old inverse already works |
| 3 | 3 | All active rotations in closure |
| 5 | 1 | The old inverse already works |
| 6 | 3 | All active rotations in closure |
| 9 | 9 | All active rotations in closure |
| 12 | 3 | All active rotations in closure |
| 27 | 27 | All active rotations in closure |

A finer-looking subdivision can be easier to imitate. Divisibility by the period matters. If the controlled system contains a partner with only powers of two as its **total** dimension, a completely finite explanation is impossible for $3\mid N$. But a large such system can still contain a three-dimensional reducing sector. One must distinguish excluding a wholly finite explanation from controlling the entire active factor.

## A clock with no counter

Let $G$ be the ordinary $40^\circ$ rotation about $(1,1,1)/\sqrt3$, with the identity on the partner. Its cube is the original $120^\circ$ step up to phase. The group with the original half-turns approximates every active rotation. Here are explicit words for three targets.

Use 0 for $G$, 1, 2, 3 for its conjugates by $X,Y,Z$ respectively, and 4 through 7 for the inverses in the same order. Read matrix products from left to right on the page, applying the rightmost factor first. Each inverse is the eighth positive power up to phase. Count the extra half-turns and calls when implementing these compressed words.

| Target in the active qubit | Word | Operator distance after sign choice |
|---|---|---:|
| $45^\circ$ turn around $Z$ | 034743054760 | 0.000431 |
| Half-turn exchanging $X$ and $Z$ | 016507050635 | 0.002742 or less |
| 1.4 radians around $(1,2,3)/\sqrt{14}$ | 203430507636 | 0.001002 or less |

The words came from matching two lists of six-letter products. [The script](witness.py) multiplies the matrices again without needing the search. These are floating-point examples for this choice of root only. The theorem covers nonfactorizing roots as well.

## Independent algebra check

In the counter example, use the original single advance with its wrap action $A^e$. The partner blocks differ at one entry by $z_e=\omega^e-1$ and their $`n`$th powers differ by $z_e I$. The program cancels this scalar for the unpowered construction and checks the reduced identity using the resulting single matrix unit and the cyclic shift $R$. This is a direct check with a possibly different primitive cube root. The general proof uses $G^r$ to remove the coprime part. That power typically has more than one wrap entry.

The script also ignores this construction and searches all nilpotent block patterns of sizes at most $n$ in dimensions one through nine, for $n=3,9$. For each pattern set $R$ to one plus the Jordan matrix. Solve

$$
\sum_{j=0}^{n-1}R^j B R^{n-1-j}=I
$$

as an ordinary linear system over the field of three elements. Of 148 patterns, four admit a solution. Each consists solely of full blocks. The proof for arbitrary powers and dimensions is in [the main paper](Root.md). The computation is separate evidence about the algebra, without physical observations.
