# What must an observer keep?

**A single-copy test for [the grouped stream](RESOLUTION.md) · 20 December 2026**

[Illustrated guide](What-a-Record-Must-Keep.pdf) · [Exact calculation and trial scorer](memory.py) · [Synthetic checks](memory.txt) · [Selected algebra](Resolution.lean)

A recorder receives two qubits once. After the recorder has finished, a reader asks **one** question. It can ask which half of the ring the particle occupies now, or which half it would occupy after a chosen number of updates. How small can the stored record be while preserving all these binary probabilities?

| Allowed record | Question family | Result for this experiment |
|---|---|---|
| Classical result of any measurement | Present and all forecasts | Best worst-case probability error $(3-\sqrt7)/8$, about 4.43 percentage points |
| One qubit alone | Present and first forecast | Exact |
| One qubit alone | Present and all forecasts | Worst-case probability error at least 5.27 percentage points |
| One three-level quantum system, a qutrit | Present and all forecasts | Exact. This is the least possible dimension with no side record. |
| One qubit plus one shared fair random bit | Present and all forecasts | Exact |

The classical register may be arbitrarily large. The bare qubit has no accompanying classical memory. These are different resources. The qubit lower bound need not be optimal. All error comparisons are between probabilities under a single strategy, maximized over unknown input states and allowed queries. They concern exact single-copy storage. Multiple copies, a known preparation or information leaked to the reader change the task.

**Origin of the test.** The fine motion is the same simple random shift as in [the gas](Streams.md). We add a coherent change of basis. This step and the quantum measurement rules are explicit inputs. The result concerns how much of a quantum preparation must survive in a bounded observer. It does not derive the quantum formalism from boundedness.

For context, [Bluhm, Rauber and Wolf](https://arxiv.org/abs/1708.04898) study compression preserving selected statistics. Their setting permits a classical side register. Here we count it separately and allow the reader to implement the requested binary measurement directly. Joint measurements of qubit observables are treated by [Busch and Heinosaari](https://arxiv.org/abs/0706.1415). The arguments below specify the exact task and give direct certificates. No claim of priority is made.

## Setting and exact checks

Prepare one arbitrary state of two qubits with no label retained by the
device. Apply one fixed channel to its memory before learning the single
query. The readout for each query is a binary measurement on that memory.
Outputs are reported as signs. A uniform error $e$ in the probability of
the positive sign corresponds to an operator-norm error at most $2e$ in
the sign observable. No other record or shared random seed is available.

In the standard order 00, 01, 10, 11, a fair random cyclic decrement acts
on a diagonal sign observable as $Pf(j)=(f(j)+f(j-1))/2$ modulo four.
Tracing out a fresh fair coherent control gives the same channel.
Direct expansion gives $P^2(ZI)=-ZZ/2$ and $P^2(ZZ)=ZI/2$.
Applying the two Hadamards once, before those ticks, the first three
queries are $A=ZI$, $B=-XX/2$, $C=-XI/4$ with $P^4$ multiplying
successive pairs after query zero by $-1/4$. In this note juxtaposition
of Pauli letters denotes a tensor product.

Everything is block diagonal in the $X$ basis of the second qubit.
In block $h=\pm1$ the three observables are $Z,-hX/2,-X/4$.
For just $A,B$, dephase the blocks, apply $Z$ on block minus and keep
only the first qubit. Read $Z,-X/2$ from it.

For all queries use one Kraus operator per block. It maps $|0,h\rangle$
to a common memory state $|0\rangle$ and $|1,h\rangle$ to $|h\rangle$,
annihilating the other block. Their adjoint-products sum to the identity.
In the ordered basis $0,+,-$, the first sign is diagonal $(1,-1,-1)$.
The second and third have only the two arrows between 0 and $h$ and
their adjoints, with weights $-h/2$ and $-1/4$ respectively. Their norms
are $1/\sqrt2$ and $1/(2\sqrt2)$, so they give valid binary measurements.
Pullback is exactly the stated three observables. Scaling the last two
readouts supplies the later queries.

As a check, the two states $(|00\rangle\pm|11\rangle)/\sqrt2$ agree on every computational-basis probability, and on the full individual state of each qubit. Their first forecast probabilities are $1/4$ and $3/4$. This is an example of a phase missed by a particular measurement. The test below needs only product inputs.

**Why a bare qubit fails exactly.** An exact sharp present reading forces the encoded states of $|0,h\rangle$ and $|1,h\rangle$ onto orthogonal memory eigenvectors for eigenvalues $+1,-1$. These eigenvectors are fixed independently of $h$. Every Kraus operator on each input sector therefore maps its two basis vectors into the respective memory lines. Pullback multiplies the 01 entry of every query by a common complex factor for that sector. The matrix of 01 entries, with rows indexed by $h$ and columns by forecasts, has rank at most one. The required rows $(-1/2,-1/4)$ and $(1/2,-1/4)$ are independent. This excludes dimension two, and the explicit qutrit construction attains three.

**Why one shared bit changes that answer.** In one branch keep the qubit for $A,B$ above. In the other keep qubit one unchanged. Both give the sharp present sign. For $B$ return the $-X$ sign in the first branch and a fair sign in the other. For $C$ use a fair sign in the first branch and a sign of mean $-X/2$ in the other. Equiprobable branches recover $B,C$. The later forecasts follow by attenuation. The choice is independent of the input but must be available to the reader. A common clock or a known sequence of alternating encoders could supply this extra information.

## A directly measurable obstruction for a qubit

Choose the 12 inputs made by the two possible $h$ values and the six
Pauli eigenstates on qubit one. Denote by $d_{P,h}(O)$ half the difference
of mean **signs** on the plus and minus eigenstates of $P$ for query $O$.
The complex statistic $D_h(O)=d_{X,h}(O)-i d_{Y,h}(O)$ is precisely the
01 entry of the corresponding pulled-back sign in the $h$ block. Define

```math
r=\min_h d_{Z,h}(A),\qquad s=\max_h |D_h(A)|,\qquad
E=\max_h\max\{|D_h(B)+h/2|, |D_h(C)+1/4|\}.
```

For any bare qubit memory, if $r>0$ then

```math
\boxed{E+\max\{s/r,\sqrt{s^2+(1-r)^2/4}\}\ \ge\ 1/\sqrt{20}.}
```

**Proof.** Diagonalize the memory sign $A'=a_0 I+aZ$ with $`0<a\le1`$.
In block $h$ let $\Phi_h$ be the qubit encoding and $p_h,q_h$ the
probabilities that inputs 0,1 land in the *opposite* diagonal states
of this memory basis. Then $a(1-p_h-q_h)=d_{Z,h}(A)\ge r$, so $a\ge r$.
Write the 01 entry of $`\Phi_h^*(|0\rangle\langle1|)`$ as $\alpha_h$,
that of $`\Phi_h^*(|1\rangle\langle0|)`$ as $\beta_h$, and that of
$`\Phi_h^*(Z)`$ as $z_h$. By the Kraus expansion and Cauchy–Schwarz,

$$
|\beta_h|\le\sqrt{p_h q_h}\le(1-r/a)/2,\qquad
|z_h|=|D_h(A)|/a\le s/a .
$$

For $O=B,C$, let $b_O$ be the 01 entry and $v_O$ half the diagonal
difference of the corresponding memory sign. Its contraction norm
implies $|b_O|^2+v_O^2\le1$. The adjoint is unital, so

$$
D_h(O)=\alpha_h b_O+\beta_h\overline{b_O}+z_h v_O .
$$

The last two terms together have magnitude at most
$\sqrt{(s/a)^2+(1-r/a)^2/4}$. This is a convex function of $1/a$
on $[1,1/r]$ because it is a norm of an affine function. Its maximum
is bounded by the larger of its endpoint values. Thus the target rows
$(-h/2,-1/4)$ are within the left side of the boxed bound entrywise of
the rank-at-most-one matrix $\alpha_h b_O$.

For any such matrix take a right null vector $(u,v)$ over the complex
numbers with $|u|+|v|=1$. If the entrywise distance is $d$, applying
the target rows to that vector and averaging their squared magnitudes
gives $d^2\ge |u|^2/4+|v|^2/16\ge1/20$. This proves the bound.

For the score $`\delta=\max\{1-r,s,E\}`$ the bound implies
$\delta\ge1-2/\sqrt5$. Indeed, below that threshold $r>2/\sqrt5$,
so the left side is at most $(1+\sqrt5/2)\delta<1/\sqrt{20}$.
Since a uniform probability error over **all** states implies each
of $1-r,s,E$ is at most $2e$, this proves

$$
e_{\rm qubit}\ \ge\ (1-2/\sqrt5)/2 = 0.0527864\ldots .
$$

This is a lower bound, with no optimality claim. For error bounds only
on the 12 tested states, use $1-r\le2e$ and $s,E\le2\sqrt2 e$ instead.
The score itself can be evaluated without such a conversion. For finite
samples, a simultaneous lower confidence bound on $r$ and upper bounds
on $s,E$ give a conservative exclusion test.

## Arbitrarily large classical memory

All readouts of a classical record admit a joint measurement. In block
$h=+$ relabel $B$ with the opposite sign. A joint four-outcome measurement
with outcomes $z,x=\pm1$ has effects $M_{zx}=t_{zx}(I+\vec v_{zx}\cdot
\vec\sigma)$ with $|\vec v_{zx}|\le1$, $t_{zx}\ge0$ and $\sum t_{zx}=1$.
Its two desired Pauli contrasts form the vector
$\sum t_{zx}(zv_{zx,Z},xv_{zx,X})$, of norm at most one. Thus for small
uniform probability error $e$ the necessary bound is

$$
(1-2e)^2+(1/2-2e)^2\le1,\qquad e\ge(3-\sqrt7)/8 .
$$

For equality, dephase the second qubit in the $h$ basis. Measure the
first with effects $(I+z(1-2e)Z+x(1/2-2e)X)/4$ at the threshold.
Retain $(h,z,x)$ and return signs of means $z,-hx,-x/2$ for $A,B,C$.
The third observable has sign error $e$, so its probability error is
$e/2$. The later queries are attenuated. The sharp classical optimum
is about 0.04428 in probability, strictly smaller than the lower bound
for a bare qubit. These are different memory budgets.

## A finite trial with a decision rule

**Before taking data.** Trust and calibrate the state source and basis conventions. The encoder receives one unlabelled two-qubit state. The observer keeps a fixed register. Choose just one query after encoding. Fresh randomness for the reader is allowed. For a bare-memory claim exclude other inputs to the reader, including retained environmental systems, the run number, a branch flag, shared randomness, correlations between trials and the preparation label. The encoder and decoder must be fixed and independent of assignment. A test of these predictions under trusted preparations cannot alone certify that a laboratory has excluded side information.

Use the twelve product preparations specified above. For each sector and each sign of the first qubit's X and Y axes, test all three queries. For its two Z states test A only. That makes **28 settings**. The ideal targets for $r,s,E$ are $1,0,0$. Define the score as the largest of $1-r,s,E$. Precommit to accepting evidence against both stated smaller alternatives only if a simultaneous upper confidence bound on the score is below **0.08**.

* For a classical record, that score would require the two contrasts in the plus sector to be at least 0.92 and 0.42. Their squared sum is 1.0228, outside the unit disk.
* For a bare qubit the simpler bound $E+(1-r)/2+s/r$ already suffices. It is below 0.207 at the cutoff, less than $1/\sqrt{20}$. The proof follows by bounding the two error terms in the rank argument separately.
* A qutrit, the original system and a qubit with a shared random bit can all achieve zero ideal score. Success distinguishes a class of memory restrictions. It does not uniquely identify the device.

**Scoring.** Use a fixed number of independent, identically distributed trials in each setting, no stopping on the result, and report every trial or specify losses in the model before collection. The [CSV example](synthetic-memory.csv) contains ideal expected frequencies written as counts. It is synthetic. The columns h, axis, sign, query, plus and trials encode the second qubit's X sign, first qubit's axis and sign, question, number of positive answers and total answers. Run `python -B memory.py synthetic-memory.csv` or substitute a file with actual counts. Never combine demonstration counts with observations.

Using [Hoeffding's inequality for independent bounded observations](https://www.stat.cmu.edu/~arinaldo/Teaching/36709/S19/Scribed_Lectures/Jan29_Tudor.pdf) and the union bound, use $u=\sqrt{\log(56/0.01)/(2N)}$, where $N$ is the smallest trial count per setting. With at least 99% simultaneous coverage, errors in the 28 observed frequencies are at most $u$. The contrast error is at most $2u$ and complex off-diagonal error at most $2\sqrt{2}u$. The [scorer](memory.py) inflates the respective score components accordingly. An upper bound at or above 0.08 is inconclusive. This calculation gives no allowance for systematic preparation errors or time drift. They need their own bounds. No hardware run is reported.

## Verification scope

[Resolution.lean](Resolution.lean) verifies the two-step sign cycle, the rank-one contradiction after factorization, the classical disk calculation, and numerical exclusion margins. The channel and finite-statistic arguments are written proofs. [memory.py](memory.py) checks full operator identities using fractions in two bases, 24 forecast times, the shared-bit construction and the analysis on positive and negative controls. [Replay log](memory.txt).
