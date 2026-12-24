# A random stopping test for a closed quantum memory

[Guide](../README.md) · [Exact horizon](../Horizon/README.md) · [Controller](trial.py) · [Entropy bounds](check.py) · [Output](results.txt) · [Controller replay](trial.txt)

**Prediction.** Under the conditions below a device with at most 16 orthogonal dimensions in total, equivalent in size to four qubits, has mean accuracy **below 88.006%** on the specified test. A two-state irreversible device with an ordinary clear operation can score 100%. This comparison concerns the physical resources used to reset a bit. It follows from standard quantum information theory. No physical device has been measured.

## 1 · Rules that prevent the controller from giving away the answer

Draw a length-17 binary string $X_0,\ldots,X_{16}$ uniformly among the 4,181 strings with no consecutive ones. Independently select an index $t$ uniformly from 0 to 16. Prepare the device using only $X_0$. For $j=1,\ldots,t$, apply clear if $X_j=0$ and flip if $X_j=1$. Then stop and ask for the current bit. Score a hit if it equals $X_t$. Count missing, rejected or unrecognized outcomes as misses. The [controller](trial.py) separates the scoring data from the intended interface. It cannot enforce physical isolation.

* The starting density matrix depends only on the first bit. Each update is a unitary on the same $d$-dimensional space. It may depend on the tick and current command. No environment, measurement, hidden writable controller, bath or replacement blank can carry information away. Extra unitaries independent of the history can be folded into the update.
* The readout is a fixed measurement for the chosen tick. It has no access to commands, initial bit, word, past outcomes or stopping plan. It may use a fresh independent ancilla at the terminal measurement only. Any no-answer outcome can be assigned a binary guess in the proof, which can only improve its score.
* The earlier updates cannot know where the test will stop. No intermediate observation occurs on a scored run. A reset between independent trials is permitted.

**Why isolation matters.** The last command gives away the target on this test distribution. The challenge is to retain that latest distinction while preserving reversibility for every prefix. A controller forwarding the latest command to the reader would win trivially. A channel that erases previous distinctions can also beat the bound. Timing, leaked modes, command-dependent terminal pulses or retained measurement records must be audited.

## 2 · Reversing a suffix without doing it in the laboratory

Use a general horizon $h$ and write $n=h+1$, $M=F_{h+3}$. Imagine continuing every word to the end. Let $Q$ be this final quantum register correlated with the classical string $X$. Its mutual information with $X$ is the entropy of the average state minus the average entropy of the individual states. Hence $I(X:Q)\le\log_2 d$.

A decoder given $Q$ and the suffix $X_{t+1},\ldots,X_h$ can undo precisely those later gates, since the suffix and time determine them. The state it recovers is the state at the earlier stopping point. It can reproduce the device's terminal measurement there. The decoder need not know the initial bit or prefix commands. We allow a separate decoder per question. No simultaneous readout from one copy is required.

The entropy chain rule in reverse gives

$$
\log_2 M-I(X:Q)=\sum_{t=0}^h H(X_t\mid Q,X_{>t}).
$$

For each fixed suffix the conditional entropy cannot decrease on replacing $Q$ with the decoder's classical guess. Knowing the guess and whether it was wrong determines the true bit. Thus the conditional entropy is at most $H_2(e)$ for conditional error probability $e$, where $H_2$ is binary entropy. Jensen's inequality gives $\log_2 M\le\log_2 d+nH_2(\bar e)$ for binary answers and uniform average error $\bar e$.

This follows the serial-encoding arguments in [Ambainis, Nayak, Ta-Shma and Vazirani](https://arxiv.org/abs/quant-ph/9804043) and [Nayak, theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093#page=2). We apply the method to a restricted set of strings and an average over stopping points. The information inequality is the usual [quantum data-processing principle](https://arxiv.org/abs/quant-ph/9907081).

## 3 · A stronger bound by excluding forced answers

When $`t<h`$ and $X_{t+1}=1$ the bit $X_t$ must be zero. Its conditional entropy is zero even when the decoder gets it wrong. The fraction of string and time pairs remaining is

$$
q=1-\frac{\sum_{j=1}^h F_{j+1}F_{h-j+1}}{nM}.
$$

A one in position $j$ forces both neighbors, when present, to zero. The free pieces on either side give the two Fibonacci factors. The final position counts as unforced. The average error on the unforced pairs is at most $\bar e/q$. Concavity on that group and monotonicity up to one half yield

```math
\boxed{\log_2 M\le\log_2 d+nqH_2(\min\{1/2,\bar e/q\}).}
```

At zero error this recovers the [exact state count](../Sharp/Sharp.lean). Permutation matrices attain it. At positive error this is a lower bound with no assertion of attainability.

For $h=d=16$, $q=52390/71077$. The root for the bound is between 11.994% and 11.995% error. The [rational check](check.py) bounds both endpoints using the convergent odd-power series of the logarithm with an explicit geometric tail. It counts the possible pairs independently. The [controller check](trial.txt) runs the irreversible control on all 71,077 cases.

| Dimension ceiling | Commands | Necessary mean error above |
|---:|---:|---:|
| 16 | 8 | 5.26% |
| 16 | 16 | 11.994% |
| 16 | 32 | 17.46% |
| $10^{60}$ | 400 | 1% |

The last row compares scales with the [optional spectral cutoff](../Room/README.md). Even that large finite space cannot support these commands exactly for more than 285 updates without other resources. The R86 apparatus was designed to make a scattering comparison. We have no demonstrated implementation of the command set on it. This extrapolation applies if the entire encoded space is used as a closed controller with no further dimensions.

## 4 · What a failed prediction would mean

One prospective rule is to lock the dimension, protocol and primary endpoint in advance. With 10,000 independent trials under the stated model, scoring at least 90% has probability at most $\exp[-2(10000)(0.9-0.88006)^2]<1/2000$ by [Hoeffding's bound](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf). The code checks this inequality using a positive Taylor partial sum. Repeated testing or optional stopping would require a different analysis.

An excess should first prompt an audit of every possible store and side channel. A real device may only be approximately closed. If the total variation distance of the full random trial from an allowed implementation is independently bounded by $\eta$, its success ceiling rises by at most $\eta$. Recompute the threshold before collecting data. Without these controls the experiment cannot certify dimension or identify a unique mechanism. A low score is consistent with many ordinary faults.
