# What does one extra record cost?

**R560 review · 2 January 2027 · Local working result**

[Lean](TallyCost.lean) · [Six finite and three readback statements](TallyCost-log.txt) · [Five-door checks](check.py) · [Output](check.txt)

A single hidden order mark at a known tally has a surprisingly high price if it gives an independent vector. It can cost almost a second copy of the whole room. An order mark carried by a **sign** costs no extra dimension at all. Even complete symmetry between the doors permits this failure.

## A finite cost theorem

Fix a starting state. At radius $r$, suppose every accessible tally has a nonzero sector and these sectors form a direct sum in the reader's space $V$. Perfectly distinguishable tally sectors suffice. Let $B(r)$ count accessible tallies, including both sides. The hypothesis is substantial. Merely observing a numerical rank equal to $B(r)$ does not establish it.

Suppose $1+k$ independent vectors can be reached at one tally in at most $s$ steps. Append a common suffix to all of them. Reversibility makes this linear map injective on their span. Choose one suffix per displacement achievable in at most $r-s$ more steps. Their endpoints are distinct by translation. On a two-sided fold the sign of every displacement reverses if the suffix begins on the opposite side, preserving the count. Then

$$
\dim V\ \ge\ B(r)+k B(r-s).
$$

Each of those endpoint sectors needs $k$ additional dimensions. The others still need one each. The Lean theorem transport_cost proves this from a direct-sum embedding, a nonempty dimension at each tally, an injection of suffix tags into endpoint tags and injective linear transport. The geometrical interpretation of these inputs is by hand.

For $s=3$ the two paths are $i,j,k$ and $k,j,i$. Below $B(r)+B(r-3)$, **they must be on the same ray**. For any fixed $s$ the relative threshold tends to two if $B(r)\sim c r^d$. This is a statement about a family of increasing test ranges. It does not extend any one finite reader beyond its range.

**What promotes a ray to equality?** One common linear amplitude readback that is equal and nonzero on both endpoints. Lean proves tally_forced. For instance a common left eigenfunctional of the reversible loop steps with nonzero starting overlap gives that witness for swapped loops by scalar commutativity (pilot). For a three-step comparison the analogous forward and inverse factors can be used between the two sides. On a periodic fold a uniform coherent mode preserved by each step would suffice. Equal probabilities alone do not give it. A common state of an unrelated field is insufficient.

## Two countermodels with interchangeable doors

Use five integer entries $t$, with sum 0 on one side and 1 on the other. Door $i$ adds one to its entry from side zero, subtracts one on return, and writes the parity

```math
b_i(t)=\sum_{j<i}t_j\bmod 2.
```

It is its own inverse because its own entry is absent from the sum. Realize the model with finite memory for any desired radius by using an even modulus greater than $2r$ in each coordinate, testing the side modulo that modulus. Short tallies remain distinct.

- **Sign model.** Multiply the shifted basis vector by $(-1)^{b_i(t)}$. The record rank is exactly $B(r)$ at every tested radius. Yet reversing the three distinct doors changes the sign, since three pair orders flip. A six-step return gives minus the starting vector. The echo Gram matrix remains positive semidefinite as it is an ordinary Gram matrix. A coherent comparison to a reference can see the sign.
- **Bit model.** Instead flip a carried bit by $b_i(t)$. Distinct bit values give orthogonal endpoints. A common linear amplitude readback exists by summing entries. The dimension used is between $B(r)+B(r-3)$ and $2B(r)$. Thus boundedness, reversibility and such a readback still permit order information if the capacity restriction is dropped.

The apparent door order in the formula is a choice of basis. For a relabelling $\pi$, compensate by the parity of $`\sum_{i<j,\ \pi(i)>\pi(j)}t_i t_j`$. Its change under door $i$ equals exactly the change of $b_i$ under that relabelling. The check verifies all 120 permutations against all 32 parity patterns and five doors. Compensation leaves the start unchanged, so every echo is invariant under relabelling the entire comparison. This symmetry allows relabelling internal states. It does not require phases of individual basis vectors to remain fixed.

At radius 5 the two ranks are 386 and 731. At radius 12 they are 9,176 and 18,312. The fold examples and asymptotics are hand arguments with exact enumeration. Lean includes the smaller signed two-axis obstruction. Neither construction claims to meet additional field equations or to minimize a supplied ring energy.

**Next discriminant.** In the proposed dynamics, measure the complex amplitude of the six-step return relative to no motion as well as sector rank. Check whether the traveller itself has a common nonzero coherent reference. If so, price and phase together force equality over the covered range. If only a distinct field has a zero mode, the implication is open.

Run python -B check.py. Compile TallyCost.lean with Lean 4.37.0-rc2 and the formal project's Mathlib, using -DwarningAsError=true. No priority claim.
