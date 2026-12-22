[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Resource.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How a reversible reader can keep writing

**Bounded Observer · 20 December 2026 · Finite resource theorems and an autonomous construction**

One local bit can steer a passing signal over and over without being reset. The hard question is which bit it must represent. The parity of every request seen so far can be maintained forever. The most recent request is harder. With the input lane kept intact, a closed finite writer that has no other outlet eventually runs out of distinct states.

An extra moving lane changes the answer. In the example below, every site can keep the latest bit forever, using one stationary bit and a passing copy of its previous value. Both incoming streams at one site can look individually fair and independent over time. Their **relative timing** pays for the record. On a ring, the errors seen at just one site reveal whether the entire network had the necessary correlations.

[Exact checks](../../collection/The-Ninth-Tick/resource.py) · [Formal steps](../../collection/The-Ninth-Tick/Resource.lean)

## 1. Three questions about the same gate

A request bit $W_t$ passes a stored bit $M_{t-1}$. Before the next propagation, let

$$
M_t=M_{t-1}\oplus W_t .
$$

XOR is addition modulo two. A later operation can depend on $M_t$ without changing its classical value. We stipulate that the decision can read the updated mark, with no direct access to the passing request or the old mark unless declared. The score is assigned by an outside calculation. A transition that sends the answer elsewhere and uses that answer later must include the returning channel in its resources.

* **A single persistent setting.** A selected delay can be written once and left in place by sending zeros thereafter. A carrier that benefits from that setting can remain dependent on it for many ticks. This alone requires no repeated supply of unpredictable new settings.
* **A cumulative setting.** From $M_0=0$ the mark gives the parity of all requests so far, exactly and indefinitely. If the requests are independent fair bits, each successive parity is itself fresh and fair conditional on previous parities.
* **The latest setting.** With the same start and the same fair input, using $M_t$ to predict $W_t$ succeeds at the first turn and has optimal probability $1/2$ at every later turn. The old parity is an independent fair mask. Giving the reader $M_{t-1}$ as well restores certainty. That extra access is consequential.

These are three different physical tasks. If the signal reacts to a setting before the next overwrite, the model applies to a stored delay. If a live input can steer propagation directly, no intervening record is required by the raw task alone.

**Intervention.** Between the update and use, swap the mark with an independent fair bit. Keep the old value sealed in the outgoing register. This operation is reversible. On the parity task a single swap creates a fair offset that persists forever under common future inputs. The probability of all subsequent decisions being correct is exactly $1/2$ over any positive horizon. Repeating with independent replacements at each of $T$ uses gives $2^{-T}$. Multiplying one-turn probabilities for the single intervention would give the wrong persistence result. A one-time swap with an independent fair bit is marginally matched on this fair task. In another task the relevant intervention might have to preserve the conditional distribution given an accessible context.

## 2. A reversible network that really can keep the latest bit

Here is a variant of the single XOR gate. It supplies a second moving lane. Each site $x$ has bits $W_x,F_x,M_x$. The request $W$ and auxiliary $F$ move one site right per tick. The stationary register is $M$. Throughout this section time starts at zero. At every site compute

$$
B_x=W_x\oplus M_x\oplus F_x,\qquad D_x=M_x.
$$

The action reads $B_x$. Set $`M'_x=B_x`$, $`W'_{x+1}=W_x`$, $`F'_{x+1}=D_x`$. Undo the shifts, recover $M_x=D_x$, then recover $F_x=B_x\oplus W_x\oplus D_x$. Thus the entire update is local, reversible, autonomous and translation invariant. The action may control a reversible downstream step provided that step leaves these tracks unchanged.

**Exact operating condition.** On a line or ring the relation

$$
\boxed{M_x=F_x=W_{x+1}\quad\text{for every }x}
$$

is invariant. Indeed $B_x=W_x$, and $`F'_x=M_{x-1}=W_x=W'_{x+1}`$. Hence every site reads its current request exactly after every update. On an infinite line choose the initial $W_x$ independently and fairly. Each site then faces an unending sequence of independent fair requests. Its incoming auxiliary stream is also individually independent and fair over time. It equals the one-tick lag of that request stream once past the first use. The old mark and the incoming auxiliary agree, making their XOR a clean zero. No new resets or selectors occur. The preparation already carries the required correlations. A finite ring repeats the request sequence after a circuit.

**A converse observable from one site.** Define two mismatches

$$
e_x=M_x\oplus F_x,\qquad h_x=M_{x-1}\oplus W_x .
$$

The first is exactly the error $B_x\oplus W_x$. Direct substitution gives

```math
e'_x=e_x\oplus h_x,\qquad h'_x=e_{x-1}.
```

Therefore

$$
h_x(0)=e_x(1)\oplus e_x(0),\qquad
e_{x-1}(t)=e_x(t+2)\oplus e_x(t+1).
$$

On a ring of length $L$, take just the first $2L$ errors at a single site. Recover its initial pair from the first two errors. The second equation supplies $2L-2$ errors at its upstream neighbour. Continue until all $L$ initial pairs are recovered. For fixed $W$, the $2L$ initial mismatch bits are arbitrary and determine $M,F$ uniquely. The map to the $2L$ observed errors is thus a bijection.

It follows that **$2L$ correct readings in a row at one site certify indefinite correct operation everywhere**, starting at that window, under this fixed noiseless rule. No shorter window suffices for a worst-case certificate, since some trace starts with $2L-1$ zeros followed by a one. The mismatch update is itself invertible, so an initially defective ring cannot eventually enter perfect operation. This is a sharp test of a prepared constraint, with no mechanism for attracting arbitrary states to that constraint.

With $M,F$ initially independent uniform strings independent of $W$, for any request configuration,

$$
\Pr(\text{all correct at one site for }T\text{ uses}\mid W)
 =2^{-\min(T,2L)} .
$$

The probability stops decreasing at the fraction of initially perfect preparations. Counting the unrestricted configurations gives $2^{3L}$, and the perfect sector contains $2^L$. Its uniform ensemble has $2L$ fewer bits of joint uncertainty. On the infinite line any finite error prefix is fair under independent tracks by taking a sufficiently long ring with the same upstream neighbourhood. This makes the chance of perpetual perfect recall zero under that preparation. An error trace requires the evaluator to know both the request and the mark. A reader confined to the mark alone cannot perform this certification.

## 3. Where the old records go

Consider a finite horizon $T$. The general classical writer keeps a state $M$ with $m$ values. It receives a raw bit $W_t$ on a lane that leaves unchanged, and optional auxiliary input $F_t$. At fixed request and external settings the map

$$
(M_{t-1},F_t)\ \longleftrightarrow\ (M_t,D_t)
$$

is a bijection. $D_t$ is outgoing and inaccessible. An empty wire has a single possible value. Give the reader a declared side record $Z$, possibly only a time-dependent part of it. Collect all such parts in $Z$ for the accounting. The guess is $a_t(M_t,Z)$ and $E_t=W_t\oplus a_t(M_t,Z)$. The rule and time schedule are known. Internal history used for control belongs in $M$ or $Z$. Write $W,F,D,E$ for entire tapes.

For every fixed $Z$ the following map is a bijection on full alphabets,

$$
\boxed{(M_0,W,F)\ \longleftrightarrow\ (M_T,E,D).}
$$

Given the right side, read the last guess, XOR the last error to obtain $W_T$, and invert that update with $D_T$. Repeat backwards. This proof works for any correlations on the inputs. It needs no statistical independence. It is a change of variables in the analyst's description. No physical copy of the error tape is supplied to the writer. The general motivation for retaining histories in reversible computation goes back to [Bennett's original construction](https://www.cs.princeton.edu/courses/archive/fall04/cos576/papers/bennett73.html).

In Shannon bits the exact balance and a consequence are

```math
\begin{aligned}
H(W\mid Z)+H(M_0,F\mid W,Z)&=H(M_T,E,D\mid Z),\\
H(W\mid Z)-T h_2(\bar p)&\le
 \log_2 m+H(D\mid Z)-H(M_0,F\mid W,Z),
\end{aligned}
```

where $\bar p$ is the mean error probability. Use the chain rule, the state count and $H(E\mid Z)\le\sum_t H(E_t)\le T h_2(\bar p)$ by concavity of binary entropy. The first line counts joint uncertainty, avoiding a separate charge for each correlated dump. The second line can overestimate usable capacity by ignoring output correlations. If auxiliary and dump alphabets together admit $b$ bits each, $H(D\mid Z)\le b$. An independent uniform auxiliary fills those $b$ bits on input. A blank input can instead make them available. In §2 the auxiliary tape at one site carries the old marks and is highly predictable given the requests and initial memory.

A swap with $F_t$ exports $D_t=M_{t-1}$ and imports $F_t$. Since a uniform replacement itself brings one bit of entropy, it does not automatically supply one clean bit of capacity to store something else. With a blank the same swap exports the old bit and frees the local register. If the dump is retained locally for possible later use, include it in the state count. If later operations return a compressed record, count the returning access. These are statements about information, with no bath, temperature, heat, work or biological maintenance model.

**No auxiliary wire.** At fixed $Z$ and fixed initial state, at most

$$
m\sum_{j=0}^k {T\choose j}
$$

raw request histories can incur at most $k$ errors. For each possible final state and error string the reverse map allows at most one raw history. Thus for perfect recall on every binary string one needs $m\ge2^T$. Equality is attainable over that horizon with $T$ zero bits. Rotate a circular buffer by one and XOR the new request into the newly exposed position. Read that position. Each incoming position is blank for the first circuit. The same constant rule continues to run afterwards but has lost that guarantee. For independent fair requests with no initial information and $T$ large, the entropy bound forces the mean advantage over guessing to vanish at fixed $m$.

## 4. Exactly which tasks permit unlimited use without an outlet?

Take a deterministic task specifying the desired output $f(v)$ after each finite request string $v$, including a start value. Assume a fixed initial state, all strings possible, no side tape and a stationary readout. Each request symbol must act by a permutation on the finite state space when the request leaves unchanged and no other wire is available. This is the complete reversible automaton setting, also called a [group automaton](https://arxiv.org/pdf/1308.4260#page=8).

Group histories by the equivalence

$$
v\sim w\quad\Longleftrightarrow\quad f(vs)=f(ws)
\text{ for every continuation }s\text{ including the empty one}.
$$

Exact operation forever is possible **if and only if** there are finitely many classes and appending each individual symbol permutes these classes. The smallest number of states is the number of classes.

Indeed histories reaching the same state must be equivalent. On the reachable states any symbol acts injectively into a finite set, hence onto. The map from those states to history classes is surjective and respects each symbol. The induced map on classes must therefore also be onto, hence a permutation. Conversely store the class and apply its symbol permutations. Output its common current value. If no output is required at the start, one can choose the start value.

Parity has two classes, with one symbol interchanging them. The last-bit task has distinct classes for histories ending in zero and one. Appending a fixed bit merges them, so unlimited exact operation fails. If permission is given to replace the request on its own passing wire, simply exchange that wire with the mark. The previous mark now leaves on the wire. This changes a premise that was doing real work.

## 5. A sharp probability bound, including coherent memory

A classical correlation can pay for an apparently clean lane. Could coherent processing of completely uncontrolled auxiliary inputs do the same? The following bound covers a specific class of quantum instruments. We keep classical requests. The output at each comparison is one classical guess.

Condition on an external classical setting $Z=z$. The whole initial workspace, including memory and all scheduled incoming auxiliary systems, has dimension $d$. Keep discarded systems in that description as untouched output factors. The initial state may depend arbitrarily on the request word. Form the block diagonal state

```math
\Omega_z=\bigoplus_{w\in\{0,1\}^T}
      \Pr(W=w\mid z)\,\rho_{w,z}.
```

Each step may apply a unitary controlled by the current request. It then uses a two-outcome readout on the workspace, independent of the raw request once that unitary has acted. The sum of the readout maps must preserve the identity as well as the trace. Projective measurements with their projected states satisfy both requirements. More generally the pre-read channel for each bit can also be unital and trace preserving. All internal control, including history that affects later steps, must fit this description. One must verify these assumptions at fixed $z$. A later postselection changing the instrument cannot simply be treated as pre-existing side information.

Let $\lambda_1\ge\lambda_2\ge\cdots$ be the eigenvalues of $\Omega_z$, including zeros. For any set $\mathcal B$ of error strings,

$$
\boxed{\Pr(E\in\mathcal B\mid z)\le\sum_{i=1}^{d|\mathcal B|}\lambda_i.}
$$

**Proof.** Test the instrument mathematically on a uniform request tape and maximally mixed workspace. At the start of a step, conditional on any past error string, suppose the workspace is maximally mixed. Either bit-controlled unitary preserves it. For a specified next error, averaging over the fresh fair bit pairs that error once with each possible guess. The sum of the two readout maps sends identity to identity. Hence the unnormalised post-step state for that error is one half the previous mixed state. Induction gives probability $2^{-T}$ for each error string under this reference preparation.

In an eigenbasis respecting the classical blocks, let $Q_{ie}$ be the probability of error string $e$ for basis input $i$. The row sums equal one. The preceding uniform test shows the column sums equal $d$. Therefore $q_i=\sum_{e\in\mathcal B}Q_{ie}$ lies in $[0,1]$ and sums to $d|\mathcal B|$. Linearity gives event probability $\sum_i\lambda_i q_i$. Filling the largest weights first maximizes the sum, as claimed. The reference preparation establishes the column sums even when the actual request and input states are strongly correlated.

The vector containing $d$ equal copies of every $\Pr(e\mid z)/d$ is a doubly stochastic transform of the spectrum, with entries in its transformation matrix $Q_{ie}/d$. Concavity of $-x\log_2 x$ gives

$$
H(E\mid Z)\ge \sum_z \Pr(z)S(\Omega_z)-\log_2 d .
$$

For independent fair requests and a workspace state $\rho$ independent of them, $S(\Omega)=T+S(\rho)$. Thus $T[1-h_2(\bar p)]\le\log_2 d-S(\rho)$. A fully mixed workspace makes every error string equiprobable. This framework does not allow a free reset via a hidden nonunital readout, nor does it cover a controller that sees the current request directly in choosing the guess. For an outgoing coherent carrier used as a clean workspace, count its preparation or prove the induced instrument has the stipulated properties.

**All error thresholds at once.** Suppose the initial memory is uniform on $m$ states, independent of fair requests and of $T$ independent auxiliary bits with $\Pr(F_t=1)=p\le1/2$. Here $d=m2^T$. Each auxiliary string of probability $a$ contributes $d$ eigenvalues $a/d$ to $\Omega$. Largest probabilities correspond to fewest ones. Taking the error set with at most $k$ ones gives

$$
\Pr\left(\sum_t E_t\le k\right)
\le\sum_{j=0}^k {T\choose j}p^j(1-p)^{T-j}.
$$

The same constant classical rule attains equality at every threshold with one memory bit,

$$
M_t=W_t\oplus F_t,\qquad D_t=M_{t-1}.
$$

It is reversible with the passing request unchanged and gives exactly $E_t=F_t$. Thus a task that fails at the first wrong decision has survival at most $(1-p)^T$ under these assumptions. The mean error is at least $p$. At $p=1/4$, even the optimum survives eight uses with probability $6561/65536$. An initially known memory instead supplies additional capacity, governed by its actual spectrum.

**Same marginals, radically different life.** Replace the independent auxiliary bits by $T$ copies of one unknown fair bit $c$. Use two initially independent uniform memory bits $R,B$. Set

$$
R'=F,\qquad B'=W\oplus R\oplus F,\qquad D=B .
$$

Read $B'$. The inverse recovers $F=R'$, $R=W\oplus B'\oplus R'$ and $B=D$. Only the first error can be nonzero, with probability $1/2$. Perfect-run probability $1/2$ at every horizon attains the spectral bound since the auxiliary ensemble has exactly two equally likely words. With independent fair auxiliaries the optimum instead falls as $2^{-T}$. This example exploits correlations within a tape. Section 2 exploits correlations between two travelling tapes. Either can be missed by testing single-bit frequencies.

## 6. Scope of the checks

The standard-library script enumerates all 2,304 one-bit controllers made from two permutations on four states and one of four binary readouts. It checks 294,912 three-use histories, their inverses and all error thresholds. It also checks every initial configuration of the autonomous rings through six sites, 299,592 cases, along with the parity intervention, correlated auxiliaries and a coherent three-use example. The latter uses exact integer amplitudes with common denominators, entangled basis preparations, controlled rotations and projective readout. All 256 error events are checked under a nonproduct request and workspace ensemble.

The Lean file constructs the finite history equivalence and checks sixteen theorems including the state-count implication, the permutation quotient, the two mismatch recurrences, upstream reconstruction, preservation of the operating constraint and a weighted-sum inequality. The quantum instrument and entropy proofs are written arguments. The script tests ideal models. There is no claim of laboratory verification, spontaneous preparation of the operating correlations, a universal cost in energy, or a deduction of subjective experience.
