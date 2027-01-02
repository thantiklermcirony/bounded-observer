# Six switches, one temperature, two different answers

**Daniel John Murray · Bounded Observer R585 · Finite proposal and ideal circuit replay**  
[Calculation](switches.py) · [Results](switches.txt) · [QASM](joined.qasm) · [Aer replay](joined.py) · [Output](joined.txt) · [Lean](Switches.lean) · [Proof log](Switches-log.txt)

Can every laboratory agree about temperature, pass every test for extractable work it can perform alone, and still lower the energy by joining two switches? **Yes.** The same six switches admit another preparation at that temperature in which the very same operation raises the energy. Measurements made separately can predict the sign of the joint effect.

Work here means mean energy lost by the system under an externally controlled cycle with the same Hamiltonian at both ends. Preparing specimens, controlling gates and making records have separate costs. These are ideal calculations and simulations.

## 1. The same six switches

Take one qubit on each of the six edges of four labelled vertices. This specifies interactions without lengths, angles or an embedding. Put

$$
 B_v=\prod_{e\ni v} Z_e,\quad H=-J\sum_{v=1}^4 B_v,\quad J>0,\qquad \hbar=1.
$$

Each edge occurs twice, so $\prod B_v=I$. Each of the eight allowed sign patterns has eight edge strings. Choose the three edges among vertices 1, 2, 3 arbitrarily. The first three signs then determine the edges to vertex 4.

Use diagonal preparations uniform on the eight strings giving each pattern. These are probabilities **for each individual pattern**. Set $\beta=(\log2)/(2J)$.

| Negative signs | Number of patterns | Energy | L | G |
|---|---:|---:|---:|---:|
| 0 | 1 | $-4J$ | 139/200 | 16/41 |
| 2 | 6 | 0 | 5/200 | 4/41 |
| 4 | 1 | $+4J$ | 31/200 | 1/41 |

G is global Gibbs. L is faithful and stationary too. It has more all-negative patterns than patterns with a specified pair negative. This is exploitable.

## 2. Why one switch cannot do the work

At edge $e=12$, write $B_1=Z_e a$, $B_2=Z_e b$ with exterior signs $a,b$. The only active energy is $-J Z_e(a+b)$. All exterior bits stay fixed in a port cycle. The rest of the energy commutes with its controls and evolution. The port can learn the conditional field $a+b$ by waiting but cannot distinguish exterior strings with the same field.

In L, the probabilities of $B_1,B_2$ being both plus, both minus or different are $18/25,9/50,1/10$. Even conditioning on $Z_e$ preserves them since flipping a triangle containing $e$ preserves all four signs and reverses $Z_e$. In either nonzero field the conditional port populations have ratio $4:1=e^{4\beta J}:1$ in favor of lower energy. In zero field they are equal.

For any number of independent copies, condition on each copy's field. The joint active state is Gibbs for the sum of the active energies. Free evolution and joint port gates preserve the field labels. No such cycle lowers mean energy by the ordering of Gibbs populations. This applies even if different copies use different edges. It also applies to G. Each copy keeps its selected edge.

The temperature agrees but the field frequencies differ. Read $X_e$, wait $\pi/(4J)$ and read $X_e$ again. Only nonzero fields reverse the reading. The chance of a change is **9/10 in L and 25/41 in G**.

With fresh independent trials, at least 34 changes in 43 trials chooses L against G. False positive and miss probabilities are below 0.937% and 0.869%. Allowing one percentage point absolute error in each change probability, at least 40 changes out of 51 keeps both errors below 0.944%. These tests compare two named preparations. Other preparations could match either reading.

## 3. Two switches suffice

Let $a=12$ and $b=23$ now denote controlled edges. Flip edge $a$ when $B_3=-1$. This changes $B_1,B_2$ together and preserves $B_3,B_4$. Only the all-negative pattern and the pattern with 3 and 4 negative exchange populations of distinct energies. For an arbitrary input, even with coherences, the work operator is

$$
 H-U^\dagger H U=-J(B_1+B_2)(1-B_3).
$$

In L the cycle releases $4J(31-5)/200=13J/25$. In G it costs $12J/41$.

Let $W=e^{-i\pi H/(8J)}$ and $C$ be a controlled NOT from $a$ to $b$. In time order apply the following.

1. Hadamard on $a$, then $C$.
2. Wait $W$, apply $X_a$, wait $W$, apply $X_a$.
3. Apply $C$, apply $e^{-i\pi Z_a/4}$, then Hadamard on $a$.

The middle sequence cancels $B_1,B_2$ and adds $B_3,B_4$, producing $e^{i\pi(B_3+B_4)/4}$. The controlled NOT turns $B_3$ into $Z_aB_3$ and leaves $B_4$ alone. After the phase correction and Hadamards the relevant factor is $e^{i\pi X_a(B_3-1)/4}$. The spectator phase commutes with $H$. Thus the required permutation is realized up to phases. No adjacent pair of controls can change the sign at the fourth vertex. Within $B_4=-1$ the lowest energy has three slots and the highest one. Swapping the misplaced extreme with one of the three achieves optimal ordering. Within $B_4=+1$ ordering already holds. This proves optimality for adjacent controls on one copy of L.

The [script](switches.py) tests all 24 vertex assignments and the full operator. The [QASM replay](joined.py) tests one assignment before and after compiler round trip, then simulates the two density matrices. Gates on all six wires emulate the free drift. Physical use with just two controls requires that drift to be supplied by the device.

## 4. Predict the joint result without trusting the preparation

On each fresh trial choose one of two arms by a fair random bit and produce a sign $Y$.

* **Change.** Choose edge 13 or 23 with equal probabilities. Perform the two $X$ readings of section 2. Score $+1$ for disagreement and $-1$ otherwise.
* **Kick.** At edge 12 choose a fair sign $s$. Apply $e^{-is\pi X_{12}/4}$, wait $\pi/(8J)$ and measure $X_{12}$ with output $x$. Score $sx$.

For edge $ij$, $X_{ij}(t)X_{ij}=e^{-2iJt(B_i+B_j)}$. The mean product of sequential projective readings is the expectation of the half anticommutator. At the first delay its negative equals $B_iB_j$. Averaging the signed kick gives the expectation of $i[X_{12},X_{12}(t)]/2=-(B_1+B_2)/2$ at the second delay. Therefore

$$
 \boxed{\mathbb E Y=\frac{\langle H-U^\dagger H U\rangle}{4J},\quad
 \Pr(Y=1)=\frac12+\frac{\langle H-U^\dagger H U\rangle}{8J}.}
$$

The null of **no positive work for this cycle** gives probability at most $1/2$, while L gives $113/200$. Any third state with positive work is a valid positive for this test.

| Absolute binary trial error | Trials | Reject at or above | False rejection below | Miss for L below |
|---|---:|---:|---:|---:|
| 0 | 1,400 | 746 | 0.750% | 0.719% |
| 1% | 3,000 | 1,598 | 0.683% | 0.664% |

These are fixed final looks with independent identically prepared trials. The script uses rational binomial tails. The error allowance concerns the entire success probability. The identity predicts the ideal joint cycle given calibrated dynamics and controls. Its implementation needs its own error and controller accounting.

See [laboratory size](Reach.md) for the ambiguity at larger sizes and [the locality condition](Balance.md) under which it goes away.
