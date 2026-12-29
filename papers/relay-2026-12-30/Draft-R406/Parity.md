# A test that needs no estimate of the rotation

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Conditional experimental design**

[Near-perfect memory theorem](Return.md) · [Four-call audit](recover.py) · [Log](recover.txt) · [Exact predecessor](../Draft-R405/Release.md)

There is a measurable consequence of the common rotation even when no one knows what it is. Run the four-call trial in [Return](Return.md). Keep outputs one and two, the retained partners of the first two inputs and outputs three and four. Test three disjoint pairs for exchange symmetry. Count success when

1. Outputs one and two form a singlet.
2. The retained partners have **the same exchange parity** as outputs three and four. Both pairs may be singlets or both may lie in their three-dimensional symmetric spaces.

No correcting gates are required. In particular the test does not require fitting a privileged axis.

Let $S$ denote exchange of two qubits. Write $P_\pm=(I\pm S)/2$ and $Q=P_+\otimes P_++P_-\otimes P_-$ on retained partners and late outputs. The two later Bell comparisons at rotation $R$ in the theorem project onto the vector
$$
 \frac12\sum_{a,b=0}^1 |a,b\rangle\otimes(R|a\rangle\otimes R|b\rangle).
$$
Simultaneous exchange on both halves fixes it by renaming $a,b$. The range of $Q$ is precisely that fixed space. Thus the new event contains the original event for **every** $R$. Its probability has the same lower bound. In particular a true first singlet rate of at least 0.999 implies at least 0.9459 joint success in the four-state model.

One can also measure the retained parity before sending the inputs, without announcing the result. Equivalently send a uniformly random member of a Bell basis containing the singlet, record its parity privately and provide two independent mixed qubits next. The average of the first pair is still $I/4$. The equality of probabilities follows from projecting the retained halves of two maximally entangled pairs in a real Bell basis, which prepares the same basis states on the transmitted halves. Only their parity is used. No prior entanglement may reach the device beyond the specified inputs. The separate capacity screen uses independent mixed inputs. A source that leaks a preparation flag, or a memory that changes between the two experiments, invalidates the comparison.

## One predeclared failure region

Assume independent fresh launches from a common preparation with identical operations and perfect calibration. Fix the two sample sizes and both thresholds in advance.

* First measure 4,603 two-call launches. Record whether every one gives a singlet.
* Independently measure 128 four-call launches. Count the joint successes defined above.
* Reject the common closed, four-dimensional, time-independent step model only if the first group has **zero misses** and the second has **114 or fewer successes**.

For any underlying singlet probability $p<0.999$, the first condition has probability below $0.999^{4603}<0.01$. For $p\ge0.999$, the second condition has probability bounded by the binomial lower tail through 114 of 128 at 0.9459, approximately 0.009653. The two cases cover the null. Each uses a necessary condition for the same rejection event, so the larger bound suffices. There is no addition of the two error probabilities. This test can be very inefficient. Even if the true probability is exactly 0.999, the first condition is met only about one time in a hundred. The numerical thresholds are for the stated perfect calibration only. The two-percentage-point example in R405 cannot be imported here.

## What the experiment cannot settle

The larger three-slot shift of R405 gives a perfect first pair. On the return check its third output is a fixed extra state and its fourth is the first input. The retained partner of the second input is independent and mixed after tracing the memory. Thus the expectation of the product of the two exchanges is $1/4$ by tracing this partner and the uncorrelated extra slot, leaving a maximally mixed fourth output. Joint parity success is $5/8$. This device can violate the proposed prediction because its memory has dimension eight.

The converse inference would be wrong. A device might retain just a parity bit and prepare the same parity later. Passing a coarse comparison does not certify transfer of arbitrary quantum states. A failure rules out a conjunction of premises, including the four-state upper bound and control assumptions. It does not establish a unique larger model. No physical sample has been taken.
