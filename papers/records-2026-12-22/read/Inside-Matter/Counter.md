[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Counter.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How large must the observer be to decide?

[The experiment](Calibration.md) · [Lower bound in Lean](../../collection/Inside-Matter/Counter.lean#L75) · [Risk bound](../../collection/Inside-Matter/Counter.lean#L104) · [Combined theorem](../../collection/Inside-Matter/Matter.lean#L68)

An observer gets $N$ bits one at a time and needs one yes-or-no answer. Did at least $k$ of them say yes? The answer itself fits in a bit. What does it take to compute that bit without erasing intermediate distinctions?

**For $1\le k\le N$, exactly $N+1$ distinguishable memory states suffice and are necessary** under the model below. Even an exact quantum memory subject to this rule cannot use fewer. Thus [the three-way experiment](Calibration.md) with 442 trials takes 443 states for its exact decision, or nine qubits if encoded in binary. Statistical errors about the world and computing errors about the string are separate.

## Model

Start with a pure register. At step $t$ apply a unitary determined by $t$ and the current input bit. Leave the bit untouched and never visit it again. Read only the register at the end. No other storage can affect future updates. The readout must answer correctly on every string. The length and threshold may be programmed in advance.

The two properties used in [the proof](../../collection/Inside-Matter/Counter.lean) are that equal next bits preserve overlaps at a common step and that opposite answers have orthogonal terminal states. For a general perfect binary measurement with yes effect $0\le F\le I$, certainty of yes puts a state in the kernel of $I-F$. Certainty of no puts it in the kernel of $F$. The kernels are orthogonal. For context, this model is a special case of a [quantum ordered binary decision diagram](https://arxiv.org/pdf/quant-ph/0302022#page=4). See also [Sauerhoff and Sieling, theorem 6.16](https://arxiv.org/pdf/quant-ph/0403164#page=37) on general comparisons with reversible computation. We give the argument directly for a threshold.

## Proof by changing the future

Pick just one string of each weight $i$. Below the threshold use $1^i0^{N-i}$. At or above it use $0^{N-i}1^i$.

* Strings on opposite sides must have orthogonal final memories.
* For $`i<j<k`$ replace the last $k-j$ zeros of both strings by ones. The new weights are $k-(j-i)$ and $k$. Their answers differ. The old and new suffixes each apply a common sequence of unitaries to the two prefix states. Their overlap is unchanged by the replacement, so the original memories were already orthogonal.
* For $`k\le i<j`$ replace the last $i-(k-1)$ ones of both strings by zeros. The new weights are $k-1$ and $k-1+(j-i)$. The same argument works.

These $N+1$ memories are pairwise orthogonal. For the matching construction, initialize a counter to zero and apply a cyclic shift modulo $N+1$ controlled by each one. No wrap occurs on lengths at most $N$. Reading the count gives any thresholds. Conversely the 442-trial three-way answer determines whether the count reached 63. That one threshold already costs 443 states.

On a quantum stream the unitary for each fresh pair can be $(I-P)\otimes I+P\otimes S$ where $P$ is the singlet projector and $S$ shifts the counter. Leave the spent pairs intact. Distinct nonzero histories are orthogonal in the spent pairs, so the counter frequencies are those of the ordinary sum of independent outcomes for independent preparations. This avoids a separate stored classical copy of every answer. The physical input pairs and their correlations still exist.

A sharper paper observation applies at intermediate times. After step $t>0$ fix the remaining $N-t$ bits to have $\max(0,k-t)$ ones. Exactness requires an induced threshold $\min(k,t)$ on the prefix. Its $t+1$ witnesses must already be orthogonal before the common tail. For an initial mixed memory of rank $r$, perfect correctness holds on each occupied eigenvector. Applying the same suffix argument to any two such eigenvectors gives mutually orthogonal supports for distinct witnesses, hence at least $r(t+1)$ dimensions.

## Where the probability enters

When the [fresh-pair calibration](Reader.md) gives $p=1/n^2$ and trials are independent, the chance of no success is $(1-p)^N$. An exact reversible threshold reader of dimension $D$ obeys

$$
N+1\le D,\qquad (1-1/n^2)^N\ge(1-1/n^2)^{D-1}.
$$

This is a limit on any such reader's chance of **seeing at least one hit**. Equality is achievable at the longest allowed length with a cyclic counter. For $n=3$, getting the chance of a completely empty run below 5% takes at least 26 trials and therefore at least 27 memory states in this model. The bound concerns empty histories. It is not a general lower bound on classification error.

The [main result](../../collection/Inside-Matter/Matter.lean#L68) uses the same $p$ from the quantum contraction in this inequality and in the electric and collider formulas. Lean proves the lower bound and power comparison. The cyclic implementation, probabilistic interpretation and mixed-state extension are paper arguments.

## Limits

Allowing approximate threshold computation, revisiting the tape, consuming and resetting bits or reading extra storage changes the question. The dimension bound is not an entropy or heat cost. It also does not imply that every optimal machine retains the exact weight of every input. With two steps and threshold one, take states 0, 1 and 2 starting at 0. On a one swap 0 with 1 on the first step and 0 with 2 on the second step. A zero acts trivially. Accept 1 and 2. Strings 10 and 11 finish in the same state. The proof requires one orthogonal set of witnesses only.

The cost of sourcing fresh pairs, resetting the counter and obtaining long-lived records remains separate. This is where the finite observer re-enters the physical question.
