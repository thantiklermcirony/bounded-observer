# How large must the observer's apparatus be by a deadline?

**Daniel John Murray · The Bounded Observer · R334 · Fixed commands · Written argument**

[Previous study](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/relay-2026-12-28c/Inside-R333/Kernel.md) · [Reproduction](deadline334.py) · [Saved output](deadline334.txt)

R333 shows why a fixed finite device cannot carry out certain scale commands forever. But an observer only has a finite time to test it. Does the obstruction tell us anything about a finite trial?

**The precision requirement changes the answer.** For the three angular commands below, an exact apparatus needs Hilbert space dimension of order $T$ to work through tick $T$. At fixed positive per-outcome probability error below two thirds, the minimum dimension is of order $\log T$. Both rates allow arbitrary fixed unitaries for the commands. This measures dimension. The number of qubits to encode that dimension scales as its logarithm. The precision of controls and physical effort of preparing them are separate resources.

## One common experiment

Start with equal readings. Command $i$ scales the other two by $q>1$ at every step. Run just one command repeatedly, with a single endpoint observation at a freely chosen integer time $0\le t\le T$. Its target probability is

$$
p_t=\frac2\pi\arctan\frac{q^t}{\sqrt{1+2q^t}},\qquad
\delta_t=1-p_t\le C q^{-t/2},\qquad C=2\sqrt3/\pi .
$$

Indeed $\delta_t=(2/\pi)\arctan(\sqrt{1+2q^t}/q^t)$. Both other outcomes have target $\delta_t/2$. Every trial starts from the same density matrix $\rho$. There is a common three-outcome measurement with effects $E_i$. The only subsequent operation is repetition of the fixed command unitary $U_i$. No measurement takes place in the middle. Let $d(T,\varepsilon)$ be the least complex dimension realizing all these probabilities within absolute error $\varepsilon$ simultaneously. Only constant-command histories are required. [Arbitrary switching](Switch.md) changes the answer. See also [joint accuracy costs](Rates.md).

## Exact operation needs a linearly growing dimension

For any one command abbreviate $U=U_i$, $Q=I-E_i$ and set

$$
a_j=\mathrm{Tr}(\rho Q U^j),\qquad j\in\mathbb Z.
$$

The Hilbert–Schmidt inner product of $Q^{1/2}\rho^{1/2}$ and $Q^{1/2}U^j\rho^{1/2}$ is $a_j$. Thus $a_0=2/3$ under exact operation. For every integer $j$, $|a_j|\le1$. For $`0<j\le T`$ we have the stronger bound $`|a_j|\le\sqrt C\,q^{-j/4}`$. We need no data from negative times.

Choose an integer stride $s\ge1$ with $4q^{-s/4}\le1/8$. Put $N=1+\lfloor T/s\rfloor$ and form the complex matrix

```math
B_{ij}=4^{j-i}a_{s(j-i)},\qquad 0\le i,j<N.
```

The strictly lower part of each row has absolute sum below $1/3$ and the strictly upper part has sum at most $\sqrt C/7$. These total less than $2/3$. By strict diagonal dominance $B$ has rank $N$. But each distinct eigenvalue of $U$ contributes at most one outer product to $B$, by spectral decomposition. Hence $d\ge N$. This argument includes mixed initial states, with no dimension penalty for purification.

Conversely take one common launch basis vector and $T$ private basis vectors per command. The corresponding unitary cycles through that command's chain and the launch, fixing the other chains. Assign the diagonal measurement probabilities on each vector to the prescribed values at the corresponding time. The launch uses thirds. This gives dimension $1+3T$. The construction preloads the answer table.

## Fixed positive tolerance needs logarithmic dimension

Fix $0<\varepsilon<2/3$. Choose the command whose launch probability is at most one third. Put $g=2/3-\varepsilon$. Choose an integer $L\ge1$ with $`\delta_L<g/2`$ and integer $b>8\pi/g$. Every time from $L$ through $T$ the command probability must exceed its initial value by more than $g/2$.

Look at the eigenphases of $U^{kL}$ for $0\le k\le\lfloor T/L\rfloor$. Divide the unit circle into $b$ equal arcs per eigenvalue. If the number of sampled powers exceeds $b^d$, two powers fall in the same box. Their time difference $j$ then satisfies $L\le j\le T$ and $`\|U^j-I\|_{\rm op}\le2\pi/b`$. The change in any effect probability is at most twice this norm by expanding the difference of conjugates. That contradicts the required gap. Therefore

$$
d\ge \log_b(1+\lfloor T/L\rfloor).
$$

### A clock that forgets the precise late time

Choose an integer $K\ge1$ with $\delta_{K+1}\le\varepsilon/2$ and take $T>K$. Set

```math
\eta=\min\left\{\frac1{2K},\sqrt{\frac{\varepsilon}{4(K+1)}}\right\},\qquad
D=\left\lceil4\eta^{-2}\log(8T)\right\rceil .
```

Choose $D$ independent uniform phases on the circle. Let $U$ be diagonal with these eigenvalues and $\psi$ the flat unit vector. With positive probability $|\langle\psi,U^j\psi\rangle|\le\eta$ for every $1\le j\le T$. Indeed a failure at any one time forces a real or imaginary average above $\eta/\sqrt2$ in absolute value. Hoeffding and a union bound give failure probability at most $4T\exp(-D\eta^2/4)\le1/2$. Fix one successful draw. No random commands or fresh phases are needed thereafter.

Orthogonalize $\psi,U\psi,\ldots,U^K\psi$ in that order. For any subset of these vectors the least Gram eigenvalue is at least $1-K\eta\ge1/2$. At early time $t$ the squared projection onto the preceding span is at most $2t\eta^2$, by multiplying the overlap vector by the inverse Gram matrix in its quadratic form. The rest lies on the new orthogonal vector. At late times $`K<t\le T`$ the squared projection onto the entire early span is at most $2(K+1)\eta^2\le\varepsilon/2$ by the same argument.

Use three copies of this clock, identifying only their launch vector and making their remaining directions mutually orthogonal. Extend each command by identity outside its own copy. In the orthogonalized basis give the launch equal thirds, each early vector its target distribution, and the complement within that copy certainty for its command. These prescriptions define one diagonal measurement for all three commands. Early errors are bounded by the mass on previous vectors. Late errors are at most the early mass plus $\delta_t$. Both bounds are at most $\varepsilon$. The dimension is $1+3(D-1)$. This proves the upper rate. A fixed projective readout can replace the three effects by the isometry $v\mapsto\sum_i\sqrt{E_i}v\otimes e_i$ and conjugating each command onto its image, extending by identity. This changes dimension by at most a factor three.

For $\varepsilon\ge2/3$, the one-dimensional constant display suffices with general effects. At $T\le K$ the exact construction suffices. The constants in the logarithmic construction are deliberately loose.

## What would defeat the inference?

The two rates concern output probabilities at an endpoint. They do not certify that the device is computing angles, retaining a record at every step or deriving its Hamiltonian from the return law. A device programmed to forget late times wins because the required outputs themselves stop distinguishing late times at fixed precision. Requiring the observer to answer a later question about *which* late time occurred changes the task. For equiprobable times, a separate decoder correctly identifying one of $T$ states with mean probability $p$ needs $d\ge pT$, since $`\sum_t\mathrm{Tr}(F_t\rho_t)\le\sum_t\mathrm{Tr}\,F_t=d`$. A witness able to preserve the time can be much more expensive than the display.

This is a written argument with numerical checks. No Lean certification, optimized constants, claim of priority or physical measurement is made.

## A numerical check

In the supplied simulation with $q=16$, an allowed error of 0.12 and 32,768 ticks, the construction uses 3,328 dimensions for one command and 9,982 for the three sharing a launch. The largest observed per-outcome error across the entire horizon is about 0.05588. This is an example, with no claim of optimal constants. The explicit exact table would use 98,305 dimensions. That comparison concerns two constructions. It would take a much tighter lower bound to certify the finite-size optimum.

The script checks five exact examples by testing a positive contraction with the target diagonal on a cycle, and five approximate designs by generating the phases once per design and testing all integer times. It simulates one sector, with the other two obtained by relabelling. Run **python -B deadline334.py** with NumPy. Python 3.11.9 and NumPy 2.3.3 were used for the saved output. Floating-point rounding can vary. The rates follow from the written bounds above.

### Related work

The finite-time lower bound at fixed tolerance uses the same phase recurrence idea as [Gupta and Short on finite quantum recurrence](https://arxiv.org/abs/2604.14995). For the broader setting of economical quantum automata see [Ambainis and Freivalds](https://arxiv.org/abs/quant-ph/9802062). The target profile, one launch for three commands and the exact versus approximate comparison define the specific question here.
