# A map has two calibration scales

**R561 · Written proof and [integrated test](lab.py) · [Results](lab.txt) · [Graph reconstruction](graph.py) · [Output](graph.txt)**

A list of twenty replayable signals carries more information than a single journey. Even for that list, there is a difference between reconstructing incidence up to reversal and determining which way the arrows go. These conclusions assume controllable replay tokens for the **whole** unknown channel, not a coherent selection of a particular matrix representative. No one labels the moves during the subsequent journey.

## The test

Let $V_i=e^{i\epsilon Y_i}$ with four independent traceless generators, $Y_5=0$. Assume the differences of every triangle fail to commute. Work at fixed $q$ with a generic tuple and $\epsilon$ tending to zero. The [dictionary construction](symmetry/Calibration.md) identifies all twenty directed pairs up to a simultaneous permutation using inverse, composition and Bell return tests. In particular it detects a wrong ordering by a residual whose amplitude is of order $\epsilon^2$. Its probability of failing an identity test is of order $\epsilon^4$.

## 1. Why the second power is necessary

Name the tokens temporarily by hidden indices $(i,j)$ for the proof. Compare two possible laboratories with the same visible token names.

| Hidden interpretation | Channel matrix used on the same token |
|---|---|
| Forward, generators $Y_i$, pair $(i,j)$ | $V_i V_j^\dagger$ |
| Reversed, generators $-Y_i$, pair $(j,i)$ | $V_j^\dagger V_i$ |

Both are legitimate unlabelled five-door dictionaries. Their assignments cannot be related by a common relabeling of the five vertices. In the first, all four arrows from $i$ have the same first index. In the second their first indices differ.

Every pair of corresponding channels differs by a commutator. For unitaries close to identity,

```math
 \|V_iV_j^\dagger-V_j^\dagger V_i\|
 \le 2\|V_i-I\|\|V_j^\dagger-I\|
 \le 2\epsilon^2\|Y_i\|\|Y_j\| .
```

On arbitrary inputs with an auxiliary system, the trace distance between the two possible outputs is no larger than that bound by purifying and comparing vectors. Replacing calls one by one gives an upper bound $`2N\epsilon^2\max_i\|Y_i\|^2`$ on the final trace distance of any $N$-query protocol, including adaptive choices of tokens. Thus bounded advantage over guessing between these orientations requires $\Omega(\epsilon^{-2})$ calls. It assumes no independently supplied arrow convention that would already break the ambiguity.

For the upper bound use the coherent power test in [Calibration](symmetry/Calibration.md). There are finitely many membership trials. For a known nondegeneracy floor on the coefficient of the false identity deficit, $O(\epsilon^{-2})$ calls suffice at fixed confidence. The constants are not uniform near a commuting or otherwise degenerate dictionary. This proves the power is sharp on the well-separated family.

## 2. Recovering incidence without arrow orientation costs less

One can keep only inverse pairs and the first-order cancellation pattern. For two distinct tokens with different unordered endpoints, connect them when their first-order difference is the first-order value of another token. Independence of the four generators makes this exactly the condition of **a shared tail or a shared head**. The test uses the product of one inverse, one token and a candidate inverse. A shared endpoint gives a residual $I+O(\epsilon^2)$ while a nonmatch has first-order traceless part bounded away from zero in units of $\epsilon$ for a fixed generic tuple.

A power chosen uniformly up to $C/\epsilon$ leaves the near-identity residual with rejection probability $O(\epsilon^2)$, while a first-order nonmatch has constant average rejection probability for sufficiently large $C$. This is the same geometric-sum bound as for the directed test. Inverses also have only first-order competitors. A fixed number of repetitions suffices at fixed confidence under fixed separation assumptions.

In the resulting undirected graph the maximal cliques of size four are precisely the five rows of common first index and five columns of common second index. Once two vertices agree in a row and have different columns, a third adjacent to both must share that row, and conversely. The graph of intersections of these ten cliques is connected bipartite, with exactly one missing intersection per row. Thus its bipartition identifies rows and columns up to a single global exchange, and the missing intersections match their names. This recovers the dictionary up to simultaneous renaming and reversal. The power $1/\epsilon$ is necessary in the worst case because any two inequivalent permutations of a generic token list still differ by at most $O(\epsilon)$ per query.

## 3. A complete journey after calibration

[lab.py](lab.py) uses the dictionary test, then estimates the response of the [cyclic reader](Carrier.md) using the four recovered reference tokens. The reference is a choice among the learned classes. Probe settings are laboratory conventions, with a separate calibration in a second basis. For a training token $D$, the small phase of each $\langle\psi_a|D|\psi_a\rangle$ relative to the first probe is used as a response column. This is a phase ratio, so an overall phase is irrelevant. It can be obtained from the channel by tomography when necessary. The matrix of four such columns is $\epsilon$ times a full-rank matrix plus $O(\epsilon^2)$ for independent limiting generators.

During the trip the signal enters once per event. The slot permutation is fixed and there is no bank of fresh probes. At the end measure meter coherences relative to the first branch. For a fixed meter size these coherences have nonzero ideal magnitude. Taking arguments on a branch protected from phase wraps and applying $\epsilon$ times the response pseudoinverse yields the signed scaled coordinates. The reconstruction error with exact calibration probabilities is $O(\epsilon+L^{-1})$ on horizons $R\epsilon=O(1)$ for a fixed well-conditioned tuple. The estimate follows from the meter trace distance bound, the Lipschitz bound on argument away from zero and the $O(\epsilon)$ error from linearizing the reference columns. For unscaled coordinates the factor of $\epsilon$ is omitted and the errors can be large.

The [test output](lab.txt) uses 20 shuffled tokens. At 4,096 returns with 64 slots the error norms are 0.001285 in the first order, 0.005433 in reverse order and 0.004936 in a separately calibrated basis, for a true scaled norm of 0.595294. The last experiment compares the two oppositely attributed dictionaries. The normalized single-query gap approaches 1.243 in units of $\epsilon^2$. Repeating a closed three-token product $\lfloor1/\epsilon^2\rfloor$ times gives approximately 0.768 rejection probability in the false orientation and zero in the correct one.

These are exact-probability simulations. Learning all probabilities to the accuracy required for numerical coordinates and measuring the final state can be costly. The incidence query bounds do not include arbitrary-precision tomography. A one-time passage without access to calibration signals does not provide this dictionary.
