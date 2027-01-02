# What a minimal record must remember

**R558 · Finite theorem · Daniel John Murray · 1 January 2027**

A van can take different roads to one depot. Can a display reveal where it started while leaving no trace of its route? Yes. With exactly enough display states for the starting places, the absence of route information becomes compulsory under the assumptions below.

[Lean solution](Meter.lean) · [Walk definitions](Latch.lean) · [Formal targets](Questions.in) · [Checks](controls.py) · [Use on a changing ring](Receiver.md)

## One outlet, many sources

Let $A$ be a finite set of sites, $H_{xy}\ge0$ the directed edge weights, and $B$ a finite register. A positive edge updates the register by a deterministic map $g_{xy}:B\to B$. Even erasing updates are allowed. A walk has weight the product of its edge weights. A zero-step walk stays in place with unit weight. Every ordered pair can be joined by some positive walk of length at most $r$.

Each possible input $i\in I$ starts at $s_i$ with the same blank $b$. At one common port $o$, a fixed decoder $d:B\to I$ sees only the register. No clock, path or other side information is available there.

**Finite test.** Suppose every positive walk from every $s_i$ to $o$ of at most $2r+1$ steps decodes to $i$. Then

1. $|B|\ge |I|$.
2. At equality there is a bijection $E_x:I\to B$ at each site with $E_{s_i}(i)=b$, $d(E_o(i))=i$ and, on each positive edge,
$$
g_{xy}=E_y\circ E_x^{-1}.
$$
3. Consequently the decoder works at every order. Every closed walk acts identically on the register. For each fixed input the endpoint determines the register uniquely.

Conversely such a family passes every test by cancellation. The bound concerns register symbols. It gives no lower bound for arbitrary quantum codes with interference. We have no sharpness claim for the testing length here.

### Proof

Pick one path of length at most $r$ from each input to each $x$ and call its output $E_x(i)$. If two inputs can leave the same symbol at $x$ within $r+1$ steps, append the same positive suffix of at most $r$ steps from there to $o$. Determinism gives the same final answer. The test forces the inputs to agree. Thus the selected symbols are distinct at each site.

At equality all symbols are used. Any arrival within $r+1$ steps therefore has to carry the selected symbol for its own source. This includes the zero-step blank and every selected path extended by one edge. That proves the initial and edge identities. Apply the test at the port for the final identity. Induction proves the result for all walks.

See disjoint, alphabet, rigid and all_orders in Lean. The proof uses positivity of sums of walk weights. Here that is equivalent to existence of a positive walk. [The control](controls.txt) enumerates 135,184 directed bit-update tables on four small graphs with specified starts and decoder. Seven pass. Every passing table uses only permutations. This count depends on the examples.

## Writing a record without recording the route

In any additive abelian group, choose a site function $f$ and update on each edge by

$$
b\longmapsto b+f(x)-f(y).
$$

From $s$ to $x$ every route writes $b+f(s)-f(x)$. The Lean statements undo, compose, transport and receiver allow arbitrary real weights. If $f$ vanishes on the entire output region, a blank arriving there reads $f(s)$. A constant around closed walks can therefore encode a nonconstant function of the source. R557 asked whether two routes from the *same* source leave different memories.

For symmetric $H$ and mutually inverse updates on reverse edges the lifted matrix is self-adjoint. From one fixed starting site, the order-$`n`$ matrix element with the correct label equals the bare matrix element of $H^n$, and all other labels vanish. Summing the exponential series gives the same result for continuous time. Position probabilities agree with the bare ones. Ignoring the register can still change spatial coherences. Superpositions of inputs require their own analysis. The forward identity extends to countable bounded-degree graphs with bounded weights by expansion at each finite order and norm convergence.

In a finite self-adjoint realization, if the probability of any wrong label at the common port is zero on an open time interval, each wrong amplitude vanishes there. Analyticity makes all its Taylor coefficients zero. With nonnegative path weights that rules out *each* wrong walk. A cancellation among signed walks can invalidate this inference. A finite number of noisy samples cannot certify exact vanishing.

Changes of labels at vertices and cancellation on cycles are standard in gain graphs. See [Zaslavsky, Biased graphs I](https://people.math.binghamton.edu/zaslav/Tpapers/bg1.jctb1989.pdf). The derivation here starts with a finite test at a common port and a saturated alphabet. The ring uses a whole output region on which the same answer is available. No priority claim is made.

[Back to the guide](README.md)
