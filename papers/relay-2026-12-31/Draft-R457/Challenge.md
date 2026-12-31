# Tests that can catch a local source

[Guide](README.md) · [Disjoint regions](Guard.md) · [General bound](Main.md)

## A single visible discrepancy

Launch 100000 independently maximally mixed qubits and at most 20000 other qubits in any joint state independent of them. Use two layers of disjoint nearest-neighbour pair gates on an open line. Aim for independent answers with high probability $3/4$. The following simple calculation ignores the sharper disjoint-region method so a reader can check the argument in a few steps.

1. Take disjoint hulls of 60 successive output ports. At least $\lfloor100000/60\rfloor-\lfloor20000/14\rfloor=238$ contain at most 13 private qubits. Choose any 238 such hulls by layout alone.
2. On each, ask whether exactly 52 of its 60 answers are high. The ideal probability is $\binom{60}{52}3^{52}/4^{60}$. The probability of at least one hit in the 238 blocks is at least 0.94913293.
3. A depth-two circuit reaches at most four additional sites per interval in total. Its chance of a hit in one block is at most $\binom{60}{52}2^{17-60}$. The union bound gives at most 0.06922981 for any hit, even with correlated storage.
4. Subtracting before rounding gives total variation at least **0.87990313**. The two printed bounds alone imply 0.87990312.

[Exact fractions](rare.txt) include an all-high test with lower separation and enumerated controls. The [conditional certificate](Guard.md) gives a much stronger result for the same budget using more blocks, a different event for each storage size, and the layout. These events test the **joint** law. They require no assumption about how likely a particular observer thinks a rare answer should be.

## Time and storage rates

![Two lower bounds and the unrestricted rate](Time.svg)

Use $u=t_N/\log_2 N$ and express rates in bits. The disjoint bound $r$ solves $r=D_{1+1/(2ur)}/\log 2$ when $u>0$. The [numerical calculation](rates.py) finds the root by bisection and checks it against the tilted law and a grid of 10001 candidate types. At $u=1$ the answer is about 0.359113. This is a necessary asymptotic rate. The [construction](Tile.md) reaches the zero-ratio limit 0.584963. At unlimited time the rate from [R455](../Draft-R455/Stream.md) is 0.188722.

## Why a Hamiltonian is different

[The boundary proof](Boundary.md) works with eigenvalues and remains valid when the dynamics have no strict light cone. [The single-bond simulation](boundary.py) checks the attaining qubit state, qudit examples and optimized Hamiltonians for 720 random states. It optimizes the derivative by taking the sign of the two-site Hermitian functional. It never assumes a whole evolution can maintain this speed.

A second control, [light.py](light.py), compares a full line with evolution restricted to the interval supporting an observable $O$ enlarged by $R$ sites on each side. Let $s$ be the number of sides still open to a cut after enlargement. In operator norm the error at time $T$ is at most

```math
 \|O\|\min\{2,\ s(2JT)^{R+1}/(R+1)!\}.
```

To see this, Duhamel's formula compares the two evolutions by integrating commutators of each deleted boundary bond with the restricted evolution. For a right cut subtract, in its commutator, the restricted evolution with only the outermost right site removed. That observable commutes with the right cut. Its difference costs another integral with one cut one site closer to the support. Continue until a boundary touches the original support, then use the elementary commutator bound $`2J\|O\|`$. The time-ordered simplex gives the factorial. Repeat independently on the left. Arbitrary on-site terms stay inside the respective propagators. The norm cap follows from unitarity.

The [control transcript](light.txt) includes short chains, time-dependent pulses and strong fields. At small time the shortest paths come close to the stated coefficient. A separate pulse sequence reaches the trivial cap of two. Even very small additive errors can obscure rare events. The continuous proof uses a multiplicative probability bound instead.

The current tests are mathematical and numerical. The launch state, locality, number of private qubits, timing and output distribution would each require separate checks on hardware.
