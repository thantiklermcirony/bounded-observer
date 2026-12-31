# Two comparisons with the same first sign and different consequences

**R509 · Proposed experiment · No hardware results**

[How records combine](Motion.md) · [Circuit calculation](transfer.py) · [Predictions](transfer.txt)

One can ask whether two pairs agree without keeping any information about which half disagreed. One can also compare the halves separately and multiply their replies. The two procedures give exactly the same answer frequencies on every input. They can leave different records behind.

## 1. Instruments and first test

Give the apparatus two independent copies of a two-qubit carrier, labeled $A_1 B_1,A_2 B_2$. Here and below independent preparations may be different states. Let $S_A,S_B$ exchange the two $A$ and the two $B$ systems respectively. Compare two specified implementations, with fresh resources each time.

* **Whole pair.** Project onto the $\pm1$ eigenspaces of $S_A S_B$, retaining coherence inside each eigenspace. Discard the second carrier.
* **Local signs.** Project onto both individual swap signs, multiply the two reported signs, ignore the individual results and discard the second carrier.

The sum of the two local projectors giving each parity equals the corresponding whole-pair projector. Thus even on correlated four-qubit inputs the sign probabilities coincide. The whole-pair procedure retains the cross terms between those alternatives. The local procedure removes them.

**Direct discriminator.** Prepare $00$ and $11$. Either sign has probability $1/2$ under both models. For either sign the whole-pair retained state is the equal mixture of $00,11$. The local retained state is $I_4/4$. Compare that output with a fresh $00$ using the same sign effect.

| Prediction | Whole pair | Local signs |
|---|---:|---:|
| First plus | $1/2$ | $1/2$ |
| Second plus | $3/4$ | $5/8$ |

The second step uses $`\Pr(+\mid X,Y)=(1+\mathrm{Tr}\,XY)/2`$. All first signs may be kept. A decision at $11/16$ with 512 independent repetitions has one-sided Hoeffding error at most $\exp(-4)<0.019$ under either specified model. A useful analysis reports the two conditional frequencies and the unconditional frequency with intervals. A discrepancy from both models should prompt a check of the instrument, its stability and the inputs. The discrimination calculation assumes the two hypotheses exactly. It does not certify unmodeled apparatus.

## 2. Can the comparison generate entanglement?

Use the four product preparations $00,11,++ ,--$, with $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$. Choose independently and uniformly for each source. Write $X,Z$ for Pauli matrices. The mixture
$$
K=\frac{I_4+(X\otimes X+Z\otimes Z)/2}{4}
$$
is separable by construction. Let $A=X\otimes X+Z\otimes Z$.

Supply two independent $K$ inputs. Keep only a plus response. Both implementations give this response with probability $11/16$. Compare the retained pair $W$ against an independent fresh $K$. The model predicts

| Quantity after one accepted plus | Whole pair | Local signs |
|---|---:|---:|
| $\mathrm{Tr}(AW)$ | $12/11$ | $8/11$ |
| Probability of plus against $K$ | $61/88$ | $59/88$ |

For any product state $\mathrm{Tr}(AW)\le1$ by the two Bloch-vector length bounds and Cauchy–Schwarz. Mixtures preserve the inequality. Thus the whole-pair outcome is entangled. The local protocol, which has no shared entangling resource between $A$ and $B$, preserves separability. Under a verified overlap readout the second plus probability above $11/16$ is itself a witness. The whole-pair prediction exceeds it by only $1/176$. This requires far more precision than the direct discriminator. In particular, a sign bias of that size can erase the inference.

To check the arithmetic, the whole-pair result is $`(K+K^2)/(1+\mathrm{Tr}\,K^2)`$. The local result is $(I_4+(4/11)A)/4$. Expand the four local projector products to obtain it. For $K_c=(I_4+cA)/4$, $0\le c\le1/2$, the whole-pair value of $\mathrm{Tr}(AW)$ is $12c/(5+2c^2)$ and exceeds one when $c>3-\sqrt{26}/2$. This gives a threshold for the input mixture on this one-parameter family. The reproduction script constructs the two measurements as sixteen-dimensional matrices and explicitly traces out the second carrier.

Four successive successful rounds on freshly produced, independent outputs starting at $K$ give Bell fidelity $0.74291028$ for the whole-pair procedure, versus $0.33424440$ locally. Under independent restarts the first procedure costs an average of about 61.4 initial pairs for one such output. This estimate omits storage, device errors and the final measurement. It is a calculation for these procedures. No Bell experiment was run.

## 3. What supplies the resource?

A coherent measurement of the product parity can itself couple the two sides. Simply throwing away the two individual sign records after they were made cannot restore that coherence. This is compatible with [entanglement by parity measurement](https://www.nature.com/articles/nature12513) and [recursive swap-based purification](https://arxiv.org/abs/2503.22644).

This is a distinction between instruments within ordinary quantum mechanics. It is not a different prediction from quantum mechanics. For the Bounded Observer programme its use is unusually direct. A law of agreement between observers can hold on **every** first reading and still leave undecided what future observations are possible. A theory about repeated observation must account for the state left behind.
