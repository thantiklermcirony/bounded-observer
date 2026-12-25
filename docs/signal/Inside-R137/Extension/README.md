[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R137/Extension/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Fine motion with a finite observer

**Daniel John Murray · R137 · Energy range and resolution**

[Exact calculations](../../../../papers/signal-2026-12-25/Inside-R137/Extension/check.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R137/Extension/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R137/Extension/Grid.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R137/Extension/Grid-log.txt) · [Direction test](../Directions/README.md)

A factor of two is a large change. It gives no basis for assuming that small motions of any chosen size are available. There is a way to approach them using a second repeating pattern. It requires finer and finer resources.

## 1. How a second factor could arise

Keep $A=x+y$, $C=z+w$ and $B=z+y$ from the upper case. Suppose the apparatus can also reach $B$ by a ladder of $g-1$ captures of $x$ starting from $A$, or $g-1$ captures of $w$ from $C$. Each step has two inputs and a separate accessible outgoing intermediate. Here $g\ge2$ is an integer. Summing along either route gives

$$
B=gx+y=z+gw=z+y,\qquad z=gx,\quad y=gw.
$$

**Grid.factor** proves this for a finite ladder. The graph for $g=2$ is exactly the upper case of the [classification](../Rank/README.md). Existence of $g=3$ is an **extra physical premise**. The script reconstructs the two free readings for each factor from 2 through 10. An intermediate with the same profile as an existing label can be reused if it supports the same reactions. Graph equality of records alone cannot manufacture those reactions.

## 2. Small net change with bounded excursions

Take the boost coordinate $s$ to be the ratio of the right reading to its initial value. The left ratio is $1/s$. If both factors can be repeated and reversed on the same branch, use the recipe

```math
s_0=1,\qquad s_{k+1}=\begin{cases}2s_k&s_k\le1,\\s_k/3&s_k>1.\end{cases}
```

Every endpoint satisfies $`1/3<s_k\le2`$. The endpoint energy in rest units is $(s_k+1/s_k)/2$, at most $5/3$. The intermediate upper parents also stay bounded. In units where each rest portion is one, a doubling uses energy $2s+1/s\le5$ on $`1/3<s\le1`$, and a reversed tripling uses $s+3/s\le5$ on $`1<s\le2`$. Intermediate captures lie below the top. This bounds the charges of an individual intermediate. It excludes the price of replenishing and recording the launches.

In log coordinates this is rotation by $\log 2$ on an interval of length $\log 6$ with the ends identified. No nonempty word of this recipe returns exactly since $2^a=3^b$ would require $a=b=0$. For $n\ge3$, two of the first $n+1$ points have ordinary gap at most $\log(6)/n$. The difference equals a shorter positive iteration count modulo the interval length, in one order or the other. Its magnitude is less than $\log 2$, so the unique representative of that iteration in $(-\log 3,\log 2]$ is already that small. The first step suffices for $n=1,2$. Thus some nonempty prefix of length at most $n$ has

$$
0<|\log s|\le\log(6)/n .
$$

With unrestricted composition and inversion, arbitrarily small steps can approximate any fixed log gain by rounding to a multiple of such a step. Obtaining a law on **all** real motions also requires identification of the labels and continuity or another completion principle. A finite machine has no such obligation.

## 3. What precision buys

Assume a common energy unit $\delta$ such that every individual packet reading is an integer multiple of it. Let a balanced rest preparation carry $N$ units **on each side**. For gain $p/q$ in lowest terms, the endpoint portions in these units are $r=Np/q$ and $l=Nq/p$. The divisibilities imply $p q\mid N$. Write $N=p q k$. Then

$$
r=p^2k,\qquad l=q^2 k,\qquad K/\delta=r+l-2N=k(p-q)^2 .
$$

This is sharp. Set $k=1$. For the sequence above the numerator and denominator are $2^a,3^b$, where $a,b$ count the doublings and reversed triplings. The minimum $N=2^a3^b$ also pays for the **resolution** of every earlier endpoint and intermediate since all their denominators divide it. These are integer charge levels. Their bit length is the length of an ordinary binary integer representation, with no entropy interpretation assumed.

| Prefix | Doubles | Reverse triples | Kinetic energy / rest energy | Bits for the minimum $N$ |
|---:|---:|---:|---:|---:|
| 5 | 3 | 2 | 0.00694444 | 7 |
| 13 | 8 | 5 | 0.00135835 | 16 |
| 31 | 19 | 12 | 0.00009182 | 39 |
| 137 | 84 | 53 | 0.00000218 | 169 |
| 791 | 485 | 306 | 0.0000005225 | 970 |

At fixed $N$ every nontrivial step costs at least one energy unit above rest. A gain $(q+1)/q$ attains that limit when $N=q(q+1)$ if those larger ladders exist. They trade resolution for potentially much larger intermediate energies. No universal quantum of energy is being proposed. This budget concerns a chosen representational grid. A device describing algebraic numbers symbolically or using analogue readings has a different resource model.

The finite refinement route puts pressure on the independent [several-direction test](../Directions/README.md). Some of its discrepancies enter at fourth order in a small launch. Reaching smaller settings without a corresponding improvement in resolution need not make them easier to see.
