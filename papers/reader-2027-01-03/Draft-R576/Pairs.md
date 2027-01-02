# Two fixed gates recover three quarters of the signal

**R576 · A simpler detector for the first MGE comparison**  
[Rules and optimal bounds](Observe.md) · [Integer check](pairs.py) · [All sign tables](pairs.txt) · [OpenQASM detector](pairs.qasm)

The [four-copy test](Observe.md) has a small but exact advantage for joint quantum measurements on separable inputs. Here is an intermediate device. It needs two fixed two-qubit gates with no online choice of pairings, no postselection and no feed-forward to the quantum apparatus. Preparation, reset, single-qubit gates, storage, readout and connectivity have their own costs.

1. Read the four outer spins of each copy in the X basis. Keep the signs $p_r,q_r$ and flags $z_r=p_r q_r$ as in the rules. These flags can instead be sampled as part of a trusted source that prepares the conditional central states. The preparation must conceal the hidden axes, hypothesis and signs from the readout.
2. On central spins 1 and 2 use one CNOT and one Hadamard on the control to decode a Bell label. Repeat on spins 3 and 4. These gates are in parallel. Record the two labels in $\Phi^+,\Psi^+,\Phi^-,\Psi^-$ order, taking the first decoded bit as the high bit. The supplied circuit is just the readout stage, expecting the four prepared centers as input.
3. Take the row and column of the [table](pairs.txt) indexed by the labels. Use the equal table if all flags agree, the three-one table if one differs, the like table if two of each sign occur and $z_1=z_2$, and the crossed table otherwise. Multiply the entry by the product of the four $p_r$. Guess equal hidden axes on positive values and different axes on negative values. Toss a fair coin on zero. Count every batch.

In the conditional notation of [Observe](Observe.md), each table is the diagonal of $D_z$ in this fixed product of Bell bases. The sums of absolute entries are 288, 0, 96 and 96. These occur 2, 8, 2 and 4 times respectively. The accessible fraction of the trace norm is therefore

$$
 (2\cdot288+6\cdot96)/(16\cdot96)=3/4 .
$$

For strength $a$, success is $1/2+3a^4/16$. The optimum keeping copies separate is $1/2+9a^4/64$. The margin is $3a^4/64$. The paired readout has a strict advantage with no need to join all four coherently. Obtaining the entire advantage requires more.

| Strength | Best separate | Two fixed Bell decoders | Full optimum |
|---|---:|---:|---:|
| 0.4 | 50.3600% | 50.4800% | 50.6400% |
| 0.5 | 50.87890625% | 51.171875% | 51.5625% |

## When is it worth the cost?

Suppose each complete Bell label independently survives with probability $v$ and is replaced by an independent uniform label otherwise. Every row and column sums to zero. A replacement therefore erases the distinguishing signal. The surviving advantage over chance is multiplied by $v^2$. It beats the ideal separate benchmark for the same source precisely at $v>\sqrt{3}/2$. The retention parameter describes a specific depolarizing channel and is not the probability of the recorded label being correct. Other error mechanisms need separate tests.

With independent symmetric outer readout flips of probability $\eta$ per spin and identical central depolarization shrinking Bloch vectors by $\kappa$ before detection, condition on the reported flags. Uniform independent true outer signs imply that the two true parities have conditional means equal to their reported values times $(1-2\eta)^2$. Thus every formula holds at effective $a'=a\kappa(1-2\eta)^2$ under these shared errors. The advantage is quartic in $a'$. This replacement is invalid for hidden-label leakage, correlated drift or unequal noise acting on different conditional branches.

## Budget and controls

For a trusted ideal source and equal priors, predeclare the threshold halfway between the separate optimum and the ideal fixed-pair score. With independent trials Hoeffding gives a sufficient batch count $\lceil 2\log(20)/(3a^4/64)^2\rceil$ to bound each one-sided error by 5%. This is 4,160,740 four-copy batches at 0.4 and 698,057 at 0.5. These conservative counts exclude calibration and noise. They illustrate why the first experiment should compare exact probabilities and error models. If labels are redrawn independently for every copy, the correct answer drops to 50% for all readouts. That negative control is essential.
