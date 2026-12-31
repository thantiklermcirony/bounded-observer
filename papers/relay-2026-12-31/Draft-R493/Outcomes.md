# What the returned qubit remembers

[Guide](README.md) · [The optimum](Qubit.md) · [Outcome calculation](branch.py) · [Output](branch.txt) · [Inverse calculation](frontier.py) · [Output](frontier.txt)

## Ask the question in reverse

How much must the returned reference differ from the one supplied? In the [four-site experiment](Qubit.md), let $D=2P-1$ for target accuracy $P\ge1/2$. Solving the smaller quadratic root for $h(1-h)$ and then for $h$ gives
$$
 h_{\min}(P)=\frac{1-\sqrt{3/5+(2/5)\sqrt{1-5D^2}}}{2},
 \qquad 0\le D\le1/\sqrt5.
$$
Beyond this interval no single qubit suffices. At 60 percent accuracy one needs distance at least approximately 0.010671. At 70 percent one needs approximately 0.058728. These numbers are trace distances. A missing-projection probability alone does not supply the upper bound on distance needed for this test.

For the attaining example the returned state on each message has the form $(I+(1-2h)X)/2$, with $X$ the Pauli matrix interchanging the two reference levels. The initial state is $(I+X)/2$. The distance equals the mean missing-projection probability for this particular device since the states commute. [R492](../Draft-R492/Sharp.md) optimizes over other designs under the weaker projection requirement. Its power law is different.

## Once the answer is known

Consider this attaining construction only, with effective distance $`h\le e_*`$, $c=1-2h$ and achieved contrast $D$. Label the inputs and answers by $`x,y\in\{-1,1\}`$. Let $X_R$ and $X_P$ swap the energy states of the reference and the pointer basis states respectively. The pointer has degenerate energy. We have
$$
 \langle X_R\rangle=c,\qquad \langle X_P\rangle=xD,\qquad
 \langle X_R X_P\rangle=xD/c .
$$
For the third identity, in each matched pair the simultaneous swap connects an unrotated endpoint with a rotated component in the same signal energy. The expectation is $x\sqrt{pq}(\sin\alpha+\sin\beta)$ after adding both pairs. The phases from [the attaining angles](Qubit.md) give $\sin\alpha=q\sin s/c$ and $\sin\beta=p\sin s/c$ for the first pair. These yield the stated value.

All amplitudes are real. Simultaneously reversing the signal energies and swapping the two reference levels exchanges the two rotation pairs. It leaves the output unchanged up to the input sign, even after selecting a pointer answer. Thus the conditional reference has equal diagonal entries and no imaginary part. The probability of answer $y$ is $(1+xyD)/2$. Its conditional $X_R$ expectation is $(c+xyD/c)/(1+xyD)$. Therefore its distance from the initial reference, given the true label and the answer, is
$$
 h_{xy}=h\frac{1-xyD/c}{1+xyD}.
$$

For $h=0.1$ the accuracy is about 72.25 percent. On a correct answer the distance is about 0.03071. On an incorrect answer it is about 0.28038. Their probability-weighted mean is 0.1. This does not allow the reader to know if it was correct without the input label. These are conditional states defined by sorting trials by both pieces of information. This example warns against using the average promise as a guarantee on every branch. Optimality under a separate bound for every answer remains a different problem.

## Experimental interpretation

Prepare independent trials with calibrated reference states, randomly selected input signs and an invariant readout. Estimate the two Bloch vectors for the initial and average returned qubit by separate tomography, with calibration systems inaccessible during reading. The trace distance is half their Euclidean separation, by the eigenvalues of the two-by-two difference. Check the lower confidence limit on accuracy against the envelope at an upper confidence limit on distance, budgeting uncertainty across the entire comparison. Record the two conditioning labels if testing the proposed device. No postselection is allowed in the main score.

The proof requires an exact conservation law and the specified spectrum, a two-dimensional reference, and no additional unaccounted phase source. A discrepancy would challenge that set of assumptions jointly. [R492's stability estimate](../Draft-R492/Robust.md) permits some error in conservation for pure references. There is no such allowance in this exact optimization. No experimental observations are reported here.
