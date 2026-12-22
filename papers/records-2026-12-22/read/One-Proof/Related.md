[All studies](../../ORDER.md) · [Original source](../../collection/One-Proof/Related.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How long can two sources agree?

**The length bound has precedents.** Li and Qiu prove that two quantum sequential machines of dimensions $n,m$ agree on every input and output sequence if they agree through length $n^2+m^2-1$. They count an input and its output as one step. Their linear representation of word probabilities explains why the dimensions are squared. See [Theorem 5 and Remark 5](https://arxiv.org/pdf/quant-ph/0604085v2#page=12).

Wang, Liu and Ying obtain the same bound for quantum Mealy machines with mixed initial states. They count unitary inputs and scheduled measurements separately. Their proof tracks two blocks of matrices whose combined dimension is at most $n^2+m^2$. See [Theorem 3.3](https://arxiv.org/pdf/1901.02173v3#page=10) and [its proof](https://arxiv.org/pdf/1901.02173v3#page=16).

## Where the observer enters

Here the [exchange law](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) supplies a finite matrix representation. For a nonzero source its dimension is the return $n=W(1)$. [WholeLaw](../../collection/One-Proof/WholeLaw.lean) applies the same linear argument to records with weight $\mathrm{tr}(Q(w)^\dagger Q(w))/n$. This readout starts from $I/n$. Using the weights as probabilities requires the branches of each chosen action to sum to the incoming probability.

Choosing actions in response to earlier outcomes cannot break exact agreement. Each branch of a classical decision tree specifies one fixed sequence of actions and results. Its probability is the word probability times the controller's own choice probabilities, identical for both sources under the same policy. This covers all finite histories. The [two clocks](Counterexample.md) show why adding an instrument changes the question.

The bound limits record length. A finite list of tests also needs a finite menu of action and outcome pairs or a justified finite reduction. Noisy estimates alone cannot certify exact equality.
