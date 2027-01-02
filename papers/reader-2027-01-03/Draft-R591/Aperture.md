# How much of the wave must the reader collect?

**R591 · A single-use receiver bound for the three-quantum code**

[The code](Signs.md) · [Partial trace](aperture.py) · [Numerical checks](aperture.txt)

A perfectly readable global sign need not be available to a local observer. In the following experiment **half the collected intensity gives only 65.09% correct** even for the best possible final measurement. We give the assumptions because changing the reference changes the prediction.

## A specified optical channel

Take one equally likely sign in the entangled four-mode block of [Signs](Signs.md), with one signal quantum and two reference quanta. Average the common phase uniformly. The input for either sign is now the equal mixture of its two orthogonal sector states. There is no extra timing reference correlated with this phase, no access to other blocks and no second copy. Pass each signal mode through an independent vacuum loss channel of intensity transmission $u$ and each reference mode through one of transmission $v$. Trace over the four lost ports. The transmitted modes can be measured jointly, including counting how many particles arrived in each pair.

The optimal binary success is

```math
 \boxed{\displaystyle P_{\rm hit}(u,v)=\frac12+\frac{u}{2}
                 [v^2+\sqrt2\,v(1-v)].}
```

The convention for trace distance is half the trace norm of the difference. For equal priors the positive spectral subspace of that difference maximizes the success and achieves one half plus half the trace distance.

**Proof.** The output splits by the numbers arriving in each pair. These sectors have the same probabilities for either sign. If the signal quantum is lost the reference state does not reveal the sign. If both reference quanta are lost, the unknown common phase removes the signal coherence. Keeping all three gives trace distance one. The remaining event has probability $2uv(1-v)$ and retains one quantum per pair.

In that event the conditional map on the reference is $(a_r\rho a_r^\dagger+a_s\rho a_s^\dagger)/2$ on the two-particle input. The initial sign difference has one off-diagonal of magnitude $1/2$ in each of the two incident sectors, and their conjugates. Removing a low reference quantum from the first or a high reference quantum from the second takes both off-diagonals to the same final pair of states $|0,1\rangle,|1,0\rangle$. Both terms have the same phase and coefficient $\sqrt2/2$ times their original value. The resulting Hermitian difference has eigenvalues $\pm1/\sqrt2$, plus zeros. Summing the weighted distances gives the formula. A measurement in relative Y bases in the surviving nontrivial sectors attains it. A positive trace distance does not imply error-free single-trial identification.

At equal capture $f$, the benefit over guessing begins at $f^2/\sqrt2$. It takes both a signal and a reference particle to retain any information. The uniform thresholds for 90% and 99% are approximately 0.87154 and 0.98737. The [independent check](aperture.py) explicitly enumerates every lost occupation pattern and diagonalizes the partial-trace differences for 441 settings, including the endpoints.

## What the aperture assumption means

Here is a spatial realization in a **passive single-particle mode model**. Use normalized plane waves on the torus of [Beams](Beams.md) with physical side $2\pi M$ and physical wavevectors $M k$. Take $M$ divisible by 45045, so each wavevector is integral. Give the receiver access to the restriction of the single-particle amplitudes to a cube of side $2\pi L$, for integer $1\le L\le M$. The four restricted functions remain orthogonal by integration and each has squared norm $f=(L/M)^3$. Their complements are orthogonal as well. Splitting into these two orthogonal subspaces and tracing over the outside is exactly the four vacuum losses with $u=v=f$. The optimal advantage for fixed $L$ decays as $M^{-6}$.

For an arbitrary collection region of the same fraction, let $C$ restrict those four modes. Its largest squared singular value is at most $\tau=\min(1,4f)$ by the trace of $C^\dagger C$. Since $C=(C/\sqrt\tau)\sqrt\tau I$ for $\tau>0$, this channel can be realized by uniform loss $\tau$ followed by a further passive contraction with inaccessible vacuum ports. No subsequent operation increases trace distance. Hence $P_{\rm hit}(\tau,\tau)$ is a universal upper bound for this family of four-mode passive collectors. For zero area the answer is one half.

A relativistic local algebra, a detector integrating a field for many periods, a supplied phase standard and a network sharing observations are different access models. A positive-frequency wavefunction restriction is an explicit modelling choice. In particular, common phase information carried by other code blocks cannot be discarded when assessing an observer who actually has those blocks. No general limit on local quantum field measurement is claimed.

## A falsifiable preparation test

Prepare one heralded signal excitation and two reference excitations in the indicated entangled states, choose the sign with equal priors and scramble the common phase uniformly once per trial. Vary the two independently calibrated transmissions. Count all trials, including empty detections, and choose the best relative sign measurement in each surviving sector. With no signal loss and exactly one reference excitation retained, the conditional optimum is $(1+1/\sqrt2)/2$. Independently scrambling the two phases instead predicts one half at all transmissions. Above-bound performance would challenge the stated isolation, preparation or channel assumptions. Below-bound performance could be receiver inefficiency. This tests the code and access model. It cannot by itself establish a gravitational field equation.
