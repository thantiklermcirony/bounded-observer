# A finite observer can keep the charged tape at the optimal rate

**Bounded Observer R585 · A bounded-order autonomous construction and clock-time lower bound**  
[Reserve and record theorem](History.md) · [Fresh-channel requirement](Supply.md) · [Unknown instrument](Autonomy.md) · [Checks](tape.py) · [Transcript](tape.txt)

A reversible machine faces a problem when a battery fills. Finishing with a full battery does not say whether it was full already. Keeping a new bit about every refill could change the memory law. We solve the problem by recording only the times when credit actually spilled. At break-even these times are sparse enough to make the extra register asymptotically negligible.

The result concerns the charged tape of [History](History.md) with $M$ integer, $p=3/4$, bill 3 and rebate 4. As in [R584](../Draft-R584/Pressure.md), tune the original overhead to approximately $0.78473128$ and rescale the credit unit so the efficient three-level contact has exactly these values. Let the initially empty tape have $L\sim\ell M^2$ cells and the initially full write source have $Q\sim q M^2$ cells for fixed $\ell,q>0$. One time-independent Hamiltonian on

$$
 L+Q+o(M^2)
$$

qubits reproduces the ordinary service and attains the best limiting expected number of attempts divided by $M^2$,

$$
 \boxed{F(\min(\ell,q/p)).}
$$

Every term involves at most a fixed number of qubits, independently of $M$. Every qubit has the same positive bare excitation energy. The Hamiltonian conserves total excitation and also conserves the combined credit of the two meters. The observation is a single final read of the tape. No branch is discarded, even if extra storage fills early. The occupied subspace has a bounded interaction energy range in fixed units. The time to read a tape of this size is of order $M^2$, and a matching order lower bound holds at bounded interaction range and order as specified in section 5.

This is a finite construction for a known instrument and an explicitly chosen service. The list of couplings can be large, and the number of neighbors of a site need not be bounded. The term order bound does not establish spatial locality.

## 1. Why the extra record is small

Without an extra safety stop, the rule is to continue until the first of reserve below three, exhausted source or filled tape. A success from a full reserve spills exactly one credit. Every other transition spills none. Let $B$ be the number of spills up to this stop, and $N$ the number of attempts. Then

$$
 R_N=M+\sum_{i\le N}(4X_i-3)-B,\qquad \mathbb E B=M-\mathbb E R_N\le M .
$$

Here $N\le L$ and $X_i$ has conditional mean $3/4$ on a paid step. Allocate $K=\lceil M^{7/6}\rceil$ time entries and add the rule **stop once the last entry is filled**. This changes a run only with probability at most $M/K$. In a common coupling the expected loss is at most $LM/K=o(M^2)$. The cap therefore preserves the [optimal limit](History.md) and counts every stopped attempt honestly.

## 2. Physical registers

Use a unary digit to mean a row of qubits with exactly one excitation at the indicated value. Represent times up to $6L$ with three such digits in radix $\lceil(6L+1)^{1/3}\rceil$. Testing a particular number requires testing three occupied sites, one in each row. Changing it to a specified new number needs at most six sites. An upper bound test on the digit value is implemented by a sum over the allowed values. On the encoded subspace exactly one summand selects a given value.

* Tape bits are initially zero. The source contains $Q$ ones initially. With $s$ remaining it has the first $s$ bits occupied and the rest empty. This is a thermometer encoding. The source is allowed only this pattern at the end of a step, so its **available side information** is at most $\log(Q+1)$ nats.
* Reserve and supplier use thermometer rows of lengths $M$ and $M+4$. Initially their values are $M$ and 4. Whenever one pays, the other receives. The sum is $M+4$.
* The spill stack holds $K$ times, each initially zero. Its height $h$ is a unary digit with $K+1$ positions. The times in use are strictly increasing. The remaining slots are blank.
* The current length $N_{\rm cur}$ and a program cursor each use three unary digits. The length starts at zero. It advances only on real attempts. The cursor advances even after the machine has halted on a branch.
* A switch, a three-level ladder and its three-level purifying partner use one qubit and two short thermometer rows. Initially the switch is empty and the two ladder values are 0 and 2.

In addition to tape and source the cell count is
$O(M+K+K L^{1/3}+L^{1/3})=O(M^{11/6})=o(M^2)$.
All digit rows contribute their required excitations to the initial stock. All ancillary memory outside tape and source has log dimension $o(M^2)$, including the entire spill stack. The time labels allow constant term order at the price of many address-dependent couplings.

## 3. Reversible links for a known service

Read the current length together with the tape. At the final tick, distinct prefixes have orthogonal records. The length can also be reconstructed from a padded tape by replaying the public stopping rule. There are three forward links for tape position $i$, $1\le i\le L$. At a completed prefix of length $i-1$, continue if the reserve is at least three, the source is nonempty and the stack is not full. If a branch has stopped, leave its registers unchanged through all further links. The prefix length and the meter tests distinguish these cases. Each link is specified on the relevant states together with its reverse.

**Pay and prepare.** Assign zero on inputs of length at least $i$. The inactive identity branches all have length below $i$. On the active inputs set the length to $i$. Transfer three credits from reserve to supplier. Move one source excitation to the switch. Rotate the pair of ladders from their starting vector to
$\sum_{j=0}^2 \sqrt{\pi_j}|j,2-j\rangle$
with $\pi_j\propto 2^{-j}$. This is a fixed charge-two rotation. The effective hidden preparation of the active ladder is exactly the required mixed state. On inactive branches length is less than $i$, so the reverse move cannot mistake a new preparation for an already halted branch.

**Wait.** Conditional on length $i$, apply the efficient ladder wait unitary on switch and active ladder. This is a charge-conserving operation on five qubits at most. At this program position the two outcomes are represented by orthogonal normalized vectors $\phi_0,\phi_1$ of switch and the two ladders, both at total charge three, with amplitudes $\sqrt{1-p},\sqrt p$. Include any phases in the vectors. Here 1 means an emptied switch. The partner was untouched during the wait.

**Settle.** Conditional on length $i$, the outgoing matrix element from $\phi_x$ restores the switch and both ladders to their initial values, writes $x$ into blank tape position $i$, and returns the borrowed excitation to the source if $x=0$. If $x=1$, pay back four credits or three if the original reserve was full. In the latter case push $i$ onto the stack. Paying the smaller amount is the simultaneous rebate and spill. In all cases the final credit is exactly $\min(M,R-3+4x)$.

The reverse link is single valued on the reached basis labels. The tape bit specifies the outcome. On failure the prior reserve is the new reserve plus three. On success it is the new reserve minus one unless the stack top equals $i$. With that mark the prior reserve was full and the reverse pops the stack. Restoring the prior source amount is equally determined. In particular **an ordinary unmarked success must test that the current stack is empty or its top is strictly less than $i$**. Without this guard a reverse link from a marked success could invent another predecessor. Both the new length and this top test are part of the matrix elements. Old halted branches remain distinguishable by length less than $i$.

For precision, on a legal earlier prefix the first two links take its basis vector to the specified prepared and then evolved vector. The settlement link acts on the two mutually orthogonal outcome components. For a given prefix their two images are distinct. Different earlier prefixes remain distinct because previous tape cells are untouched and the meter reversal is unique. The adjoint of the settlement link on the coherent sum of its children therefore returns exactly the evolved parent. This is sufficient for a reversible history path. The link need not be a unitary on all unrelated register values.

### How each link is made from bounded-order terms

For each possible value of a meter or address needed in a move, include one elementary matrix element implementing that case. The following guard prescription specifies its action in **both** directions. On a thermometer row, the value $s$ is certified by the occupied cell $s$ and empty cell $s+1$ with endpoint omissions. For a change $s\to s'$ include in the support the changed cells and the two boundary tests for **each** of $s,s'$. Put the outer product of the corresponding local output and input bit patterns on that support, and identity elsewhere. A legal input must match $s$ and a legal output must match $s'$. Since all changes are by at most four units this uses at most eight cells per row. On digits use the outer product changing the specified unary position, or its occupation projection if unchanged. Tape writes require only the indicated blank cell. The stack tests inspect the top, the next blank if pushing, and their height. Tests of inequalities are disjoint sums over legal values, never an operation controlled on a macroscopic string of digits.

Thus at most three thermometer rows, two stack times, height, length, cursor, one tape cell and five instrument cells occur in any summand. Even counting their upper bounds separately gives at most $24+12+2+6+6+1+5=56$ sites. The number 56 is a convenient upper bound. There is no claim of optimal order. All unused branches can be projected on disjoint cases including the length and inactivity tests. Every summand conserves charge on its own support, including on arbitrary states outside the intended encoding. Only the legal input and reverse guards are required to preserve the reached computation.

## 4. One static Hamiltonian, one reading window

Use $J=6L$ links, the first $3L$ as above and the rest identity on the data. Let $V_j$ denote the data transition on link $j$, and $|j\rangle$ the three-digit cursor encoding. The corresponding cursor transition is implemented locally on those digits by the same prescription. With $\hbar=1$, choose $T=J$ in fixed time units and use

$$
 H=H_{\rm bare}+H_{\rm path},\qquad
 H_{\rm path}=\frac{\pi}{2T}\sum_{j=1}^J\sqrt{j(J+1-j)}
 \left(|j\rangle\langle j-1|\otimes V_j+\text{adjoint}\right).
$$

Here $H_{\rm bare}$ is the sum of the one-cell excitation energies. It commutes with the path term. The active initial encoding has fixed total bare energy, so this part adds a common phase.

The sector of correctly encoded digits, thermometer rows and instrument levels with cursor between zero and $J$ is invariant. On this sector every $V_j$ is a contraction. One can set undefined cases to zero. For example the prepare link acts only on the ready instrument and specified meter inputs, and settlement only on the two stated vectors. Tests outside these cases need no other transition. The local guards ensure that adjoints from well-formed output rows also return well-formed rows. Tests on unchanged top entries and blank pushed cells ensure the reverse has at most one matching case even if past data are inconsistent. Thus one may use this larger sector without restricting to a particular coherent trajectory.

In that sector,
$`\|H_{\rm path}\|\le\pi J/(2T)`$.
Indeed bound its quadratic form on a vector with components $\psi_j$ by the scalar chain with components $`\|\psi_j\|`$ and the same nonnegative hopping coefficients. The scalar chain equals the restriction of $\pi\sum_{k=1}^J X_k/(2T)$ to the symmetric subspace of $J$ qubits in their weight basis. This follows by counting the single-bit flips between consecutive weights. The bound applies to the legal sector. It is not a uniform norm bound across badly encoded digit rows or multiple simultaneously selected addresses.

Starting at zero, let $\psi_0$ be the specified input and $\psi_j=V_j\psi_{j-1}$. The reverse uniqueness in section 3 gives $V_j^\dagger\psi_j=\psi_{j-1}$. The span of $|j\rangle\psi_j$ is therefore an exact scalar chain. At time $t$ the cursor has law
$\mathrm{Bin}(J,\sin^2(\pi t/(2T)))$
by the symmetric spin representation. At $T$ it is at $J$ with certainty. For **every** $3T/4\le t\le T$, the chance of cursor position below $J/2$ is bounded by $e^{-J/4}$. Indeed the mean fraction is at least $\sin^2(3\pi/8)=1/2+1/(2\sqrt2)$ and the bounded-difference estimate of [Supply](Supply.md) applies. The data state is identical on all completed positions. Ignoring the cursor when reading the tape thus costs total variation at most $e^{-J/4}$ without discarding unfinished runs.

This is the same spin-transfer principle used in [Autonomy](Autonomy.md), with a different purpose. That work keeps an unknown device physically active and bounds the effects of intervening through its port. Here we compile a **known** wait matrix into a link. The machine computes the specified ordinary history in real time. The program positions are not a calibrated sequence of free physical waits on an unknown interior.

## 5. The duration cannot have a smaller order under the stated resource bounds

Consider any Hamiltonian with a part commuting with the number $Z_{\rm tape}$ of occupied tape cells and an interaction $V$ of norm at most $v$. Assume the restriction used for the norm is invariant under both parts and under tape phases. Suppose every term in the interaction acts on at most $k$ tape cells. Then
$e^{i\theta Z_{\rm tape}}V e^{-i\theta Z_{\rm tape}}$
is a trigonometric polynomial with frequencies between $-k$ and $k$. This remains true on the indicated invariant sector. Each coefficient has norm at most $v$ by its Fourier integral. Differentiate at zero to get

```math
 \left|\frac{d}{dt}\langle Z_{\rm tape}\rangle\right|
 \le\|[Z_{\rm tape},V]\|\le k(k+1)v .
```

The charged output has mean $p\mathbb E N=\Theta(M^2)$ by conditional expectation and the positive limit in section 1. A vanishing total variation error changes the mean by $o(L)$. The tape starts empty. Consequently fixed $k$ and fixed $v$ require time $\Omega(M^2)$. The construction uses at most one changed tape cell per term and has $v\le\pi/2$ on its well-formed sector, so its duration has the matching order. This bound charges the **combined** interaction norm on the relevant sector. A bound on each individual coupling alone would not suffice.

## 6. What this settles

In this model an initially prepared supply, credit meter, clock, known interaction and memory can coexist under one finite autonomous Hamiltonian. The record remains readable within an interval, the expected number of writes is counted, and a reversible implementation can pay for exceptional spill events with asymptotically negligible extra cells. The controller uses a pure source and blank tape, an explicit large list of couplings, coherent access to the partner of the ladder, and supplied prices. Neither this state nor its history is required to satisfy global passivity. This leaves open the physical origin and refilling of the stock, robustness to local errors, low vertex degree, and any reason nature should choose this construction. The lower bound concerns a physical tape holding one excitation per success. It places no corresponding speed limit on keeping a much smaller summary.

## 7. Controls

The [script](tape.py) tests both directions of the thermometer guards, finite branch trees, and the height and energy identities in exact rational arithmetic. It directly diagonalizes a small branching cursor with all positions allowed to write, checking the coherent amplitudes in probability and the inspection bound. A separate reserve recurrence uses a **smaller** safety stack $K=M$ to make the losses from hitting a finite cap visible. The comparison uses enough source cells to avoid a separate source stop. At $M=72$ this smaller stack fills on about 29.7% of trials. The proof of negligible loss requires a superlinear stack, as in section 1. The tests do not construct the exponentially large full register Hamiltonian.
