# Two finite tests of repeated use

**Daniel John Murray · Bounded Observer R455 · 30 December 2026 · Supplement**

[Energy argument](Main.md) · [Optimal rates](Stream.md) · [Small quantum bank](bank.py) · [Exact block checks](blocks.py)

## 1 · A bank with a visible failure mode

Supply $N$ independent uniform qubits with levels $0,\Delta$. A transition from the low to high state succeeds with probability $r$ when energy is available. This section labels the **high** state by 1. In Main the state favoured by decay was labelled 0. The comparison is a change of names. For $r=1-e^{-1}$ the ideal output has high-state probability $(1+r)/2$.

Give the bank basis states indexed by binary strings $s$ of length at most $N$ with at most $L$ ones, $0\le L\le N$. Its free energy levels are $`\Delta(L-|s|_1)`$. Start at the empty word. For each nonterminal word with remaining capacity, prescribe the same two columns of a unitary
$$
 |1,s\rangle\mapsto|1,s0\rangle,\qquad
 |0,s\rangle\mapsto\sqrt{1-r}|0,s0\rangle+\sqrt r|1,s1\rangle .
$$
At capacity omit the last branch and copy either input to the same port state with a zero appended. Distinct columns are orthonormal and preserve total energy. Complete within energy blocks. A Hermitian logarithm of this unitary gives an interaction of norm at most $\pi$ commuting with the free motion. Including the free evolution adds energy-block phases. The occupation statistics here are unaffected.

For a fixed input word, different transfer histories have orthogonal bank words. After tracing out the bank the output is diagonal. Distinct fresh inputs are mixed classically. Couple the finite and ideal runs by using the same attempted transfers. If $X$ is binomial with parameters $N,r/2$, the actual gain is $`\Delta\,\mathbb E[\min(X,L)]`$ in expectation. The total variation error of the **joint output** is at most $\Pr(X>L)$. The words can hide a missed transfer because a high output may also come from an already high input. The upper bound need not be tight.

Choosing $L=\min(N,\lceil Nr/2+N^{3/4}\rceil)$ drives the error to zero by Chebyshev's inequality. The source spends at most $L\Delta$, matching the leading gain. Its string register can be expensive. [Stream](Stream.md) avoids the cost of retaining every transfer history.

The [dense calculation](bank.txt) keeps all output systems and purifies the uniform inputs. It checks the full joint state against an independent probability recursion, including every prefix. At $N=5,L=2,r=1-e^{-1}$, the distance was 0.1426951 against a tail bound of 0.1849666 at both gaps 3.75 and 101.25. The mean energy transferred was 5.080884 and 137.183868 respectively. Large rows in the transcript use binomial formulas only.

## 2 · Count all states of a reversible converter

The [block script](blocks.py) uses unbiased inputs and a target with high probability $3/4$, unit gap. In the small check it rounds the full block distribution to a denominator $2^b$. Two conversions use separate rank registers, each with one designated blank. An energy counter starts at $2b$ with levels 0 through $4b$, sufficient for two arbitrary blocks. Every partial map is completed by matching spare states of equal energy.

A cyclic counter controls all swaps and conversions. The test enumerates the full one-step permutation of port, buffer, battery, counter and both rank registers, including unreachable inputs. At $b=4$ this covers 163,200 states. The outgoing initial block is omitted from the probability comparison and a fixed initial buffer is used in this test. The next two output blocks are checked against the exact product of rounded laws across all pairs of incoming words. [Transcript](blocks.txt).

For larger $b$, words with equal numbers of high outcomes are grouped. There is no exponentially large device simulation. The counts, rounding, discarded probability and resulting one-block total variation are evaluated by integer arithmetic. In this check both the uniform and target word counts may deviate from their respective means by at most $\lfloor b^{3/4}/2\rfloor$. This enforces both energy and information concentration for the chosen binary law. A single integer battery coordinate suffices. The initial ideal block and its purification are included in the cost formula. The reported total variation ceiling uses the sum of the input-tail and actual rounded-block errors across the $b-1$ conversions.

For $b=256$, $N=65{,}536$, the conservative ceiling is about 0.0136. The log dimension per output is 0.393617 bits and the initial energy allowance is 0.501953 gaps per output. The limiting values are about 0.188722 bits and 0.25 gaps. These are mathematical resource estimates. They do not specify a feasible gate count or an experimental design.
