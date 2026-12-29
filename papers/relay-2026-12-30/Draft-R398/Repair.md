# A finite observer that needs its record to repair itself

**Daniel John Murray · Bounded Observer R398 · 30 December 2026 · Main construction**

[Price theorem](Price.md) · [Persistence obstruction](Stay.md) · [Four-state transfer](Four.md) · [Calculation](repair.py) · [Log](repair.txt)

Consider a device carrying an unknown qubit. An incoming bit tells it which of two events is about to happen to that qubit. One event flips the qubit. The other leaves it alone. The bit disappears from the input. The device must retain the information and use it to recover its original quantum state, including entanglement with a reference. In the successful experiment the entire evolution after launch uses one constant Hamiltonian. No one outside asks for readings, supplies a sequence of gates or performs the recovery.

This construction answers a functional question. Can a record of an earlier event be necessary to preserve the information carried by its own physical system? It supplies the event law, the physical degrees of freedom and the target of preservation. It does not deduce life, metabolism, a spontaneous origin of the apparatus, or subjective experience. A recovery of a quantum state is a precise but limited meaning of preservation.

## 1. Why this task already contains a clock

Let $L\ge3$ and $T>0$. Let $P_0,P_1$ be the two orthogonal launch subspaces of dimension $d$, one for each event. Write $U=e^{-iTH}$, $P=P_0+P_1$, and let $M$ be a binary record with values 0 and 1. Initially it has value 0 in both subspaces. Require three properties.

1. At times $jT$, $`1\le j<L`$, the whole image of launch $x$ has $M=x$ with certainty. Each time may be the first inspection.
2. At each such time the only label distinguishing the two **subspaces** is the record. In the post-launch coordinates there is a single identification of the spaces as $|x\rangle_M\otimes K_j$, with the same $K_j$ for both labels. The logical state within $K_j$ can depend on the event. In particular there is no second orthogonal flag recording the event.
3. The apparatus resets reversibly, so $U^L P U^{-L}=P$. The example below even returns each initial vector up to a common phase. It carries the event back to the input. A fresh event would require a new input.

No distinction between the different post-launch times is assumed. Yet all $L$ translates of $P$ must be mutually orthogonal. The translations of $P_1$ at positive lags below $L$ are orthogonal to $P_1$ by the change of $M$. Thus they are pairwise orthogonal as well, by time translation. Property 2 forces the $K_j$ to be mutually orthogonal. At each pair of distinct post-launch times all the corresponding subspaces are therefore orthogonal, including unlike labels. The differences of two members of $`\{1,\ldots,L-1\}`$ cover all nonzero residues modulo $L$ for $L\ge3$. Property 3 and unitarity finish the argument.

Consequently **the entire launch space** pays the orthogonal-time price of [Price](Price.md), with ready projection $P$ itself. The initial ready space and the binary blank need not be the same projection. Dimension is at least $2dL$, energy width times $T$ is at least $2\pi(1-1/L)$ and the dimensionless initial free energy is at least $C_L(\beta/T)$. This last inequality holds for every launch state, including nonuniform event weights. The proof uses the task requirements. A different task allowing a retained spare copy, a nonrecurring mechanism or a transitory answer can avoid the argument.

## 2. One constant Hamiltonian that attains all three bounds

Use only the valid configurations. A two-dimensional input space with basis $|s_0\rangle,|s_1\rangle$ is present in the launch sector. In each of $L-1$ later sectors the sensor is quiet and a two-dimensional record is available. Tensor each allowed configuration with the $d$-dimensional payload. Thus

```math
 \mathcal H=\left(\mathrm{span}\{|s_0\rangle,|s_1\rangle\}
 \ \oplus\ \bigoplus_{j=1}^{L-1} |j\rangle\otimes\mathbb C^2_M\right)
 \otimes\mathbb C^d .
```

$M$ reads 0 on both launch vectors. It reads the stored label later. This is a sector constraint. A separate fully populated tensor product of input, clock, memory and payload has additional states, which must be charged if they are part of the thermal system. The construction never resets a physical qubit by deleting alternatives.

Take $d=2$ for the repair. For each $x$ choose the maps
$$
 W_{0x}=W_{L-1,x}=I,\qquad W_{jx}=X^x \quad(1\le j\le L-2)
$$
where $X$ is a Pauli bit flip. Define a unitary change of coordinates $F$ by
$$
 F|0,x,\psi\rangle=|s_x,\psi\rangle,\qquad
 F|j,x,\psi\rangle=|j,x,W_{jx}\psi\rangle\quad(j>0).
$$
On the auxiliary $L$-dimensional coordinate use the Fourier vectors
$$
 |\phi_l\rangle=L^{-1/2}\sum_j e^{2\pi i jl/L}|j\rangle,\quad
 H_c=\sum_l \frac{2\pi}{LT}(l-(L-1)/2)|\phi_l\rangle\langle\phi_l| .
$$
Install exactly
$$
 H=F(H_c\otimes I_{2d})F^\dagger .
$$
Every tick advances the time coordinate modulo $L$ up to a common phase. At the first tick the cue has moved to $M$ and the payload is $X^x|\psi\rangle$. At the last post-launch tick the payload is $|\psi\rangle$ and the record still reads $x$. The next tick returns the starting configuration. This holds by linearity for every state of the payload. The matrix elements are fixed for both events and every input state. The event is supplied at launch and the device is designed for these two particular transformations. Between ticks the state need not be a classical record. The couplings of this generator can connect distant time sectors.

The normalized tracial state on the launch subspace, with fair independent event and uniformly mixed payload, attains (2) of Price with no unused dimensions. This is also the reduced launch state if the payload is maximally entangled with an untouched external reference. The cost concerns the device alone. It does not charge creating such a reference. For other launch states on this support the price of this implementation increases by $\log(2d)-S(\rho)$. No unknown system state is encoded into the installed Hamiltonian.

## 3. Would any alternative repair work if the record disappeared?

Let the event be fair and independent of the unknown payload. At a time $1\le j\le L-2$ replace the record by a state independent of $x$ and discard its former contents. This is a counterfactual test of necessity. Give a rival recovery all remaining device degrees of freedom, arbitrary new independent ancillas and even the time index. The only remaining information about the unknown payload is the output of
$$
 \mathcal N(\rho)=\tfrac12(\rho+X\rho X).
$$
This is complete dephasing in the $X$ basis. Apply it to one half of a maximally entangled pair. The result is a mixture of two product states. Processing the device side alone cannot turn a mixture of product states into an entangled state. Its overlap with the target maximally entangled state is at most $1/2$, since that bound holds for every pure product state by Cauchy–Schwarz. Doing nothing already attains $1/2$. With the record the same overlap is one. The target is entanglement fidelity, not just the probability of guessing a randomly chosen basis state.

In fact, if the event instead leaves arbitrary side states $\sigma_0,\sigma_1$ in place of the record, independent of the payload conditional on $x$, **the optimal possible entanglement fidelity of any recovery** is

```math
 \boxed{F_{\rm opt}=\tfrac12+\tfrac14\|\sigma_0-\sigma_1\|_1 .} \tag{1}
```

To see this, dilate any candidate recovery to an isometry $V$ from payload and side system into payload and environment. Expand it as $\sum_{P=I,X,Y,Z}P\otimes A_P$ in the Pauli basis. A normalized partial trace on the input qubit in $V^\dagger V=I$ gives $\sum_P A_P^\dagger A_P=I$. The amplitude returning a maximally entangled pair to itself in event $x$ selects only $A_{X^x}$ by trace orthogonality. Thus its success probability is $\mathrm{Tr}(\sigma_x A_{X^x}^\dagger A_{X^x})$. The two effects are part of a measurement. Assigning any remaining effects to one answer makes a bit guess with success at least as high. Conversely measure the side system to guess the bit and undo the guessed flip. Maximizing the success amounts to projecting onto the positive spectrum of $\sigma_0-\sigma_1$, proving (1). This calculation uses the ordinary trace norm. It applies to imperfect side information and does not require a classical readout model for the surviving record.

## 4. Why the earlier simple motion cannot do this job

In the $x=1$ branch a single binary sign changes from blank and stays changed for at least two successive possible inspection times. [Stay](Stay.md) proves that even the best R397 model satisfying (C) for this sign, allowing arbitrary mixtures of hidden blocks, cannot do that perfectly. At three equally spaced times the mean product of the first and last answers with the middle read discarded is $-1$ in this branch and nonnegative in the restricted class. The failed sign is the same physical record used for repair.

This is an exclusion for the specified record as an elementary measurement. [Encoding](Encoding.md) shows how a different set of elementary questions can conceal a writable logical bit. Even the same closed evolution has a description as an independent clock in the $F$ coordinates. Which measurements are cheap, local or implementable cannot be read off from a spectrum alone.

## 5. What the minimum does and does not select

Replace the intermediate $W_{jx}$ with any predetermined unitaries that return the payload at $L-1$. The dimension, spectrum and launch cost stay identical. The identity choice never damages the payload and never needs the record for recovery. It fails the specified damage condition. The flip choice makes the record indispensable. Even with that condition fixed, the transformations during a longer intermediate interval may differ, for example by an event-independent rotation and its reversal. These alone cost nothing extra under the stated price. Restrictions on the available interactions could distinguish these histories.

The example shows that a reusable record can force an internal clock and its optimal energy spacing while leaving much of the physical dynamics unspecified. The model can run cyclically on the same event or accept a fresh launch. There is no claim of autonomous protection against arbitrary new disturbances. [Four](Four.md) treats particular later faults with a finite budget of clean storage.
