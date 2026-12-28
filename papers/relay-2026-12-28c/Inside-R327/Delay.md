# How much order must a hidden clock start with?

**R327 · Daniel John Murray · Proposed finite theorem and proof for review**

[Guide](README.md) · [Dimension increments](Grow.lean) · [Scalar inequalities](Delay.lean) · [Noise and error](Noise.md) · [Numerical checks](delay.txt)

An unseen device can imitate an ideal law and then intervene on the sixth tick. What must have been prepared before the observer started looking? [R323](https://github.com/thantiklermcirony/bounded-observer/blob/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/relay-2026-12-28b/Inside-R323/Future.md) counted how many hidden states a perfect counter needs. Here the amount of initial order also matters.

## Experiment

Let the visible system have finite dimension $d\ge2$. The target tick is a unitary $U$. The actual tick is one fixed unitary $W$ on visible system and hidden memory of finite dimension $D$. Launch the memory in the same state $\rho$ independently of the visible input. There is no hidden reset or external scheduled intervention during the run.

Each duration is tested from a fresh, identical launch with a normalized maximally entangled visible pair, one half isolated. At tick $j$, project the pair onto the state predicted by $U^j$. Write $f_j$ for the probability of failing this test. For zero error this single input witnesses the whole channel. One marginal outcome on one unentangled input would not do.

Suppose $n\ge2$, $f_1=\cdots=f_{n-1}=0$, and $q=f_n$. In bits, write the entropy deficit from uniform as $\Delta=\log_2 D-S(\rho)$, where $S$ is the von Neumann entropy in bits.

## The result

Let $r$ be the rank of the launch and $\lambda_1\ge\cdots\ge\lambda_r>0$ its positive eigenvalues. Set

$$
h=\min\left(r,\left\lfloor\frac{D-r}{n-1}\right\rfloor\right).
$$

Then

$$
q\le\sum_{i=1}^h\lambda_i,\qquad
\Delta\ge q\log_2 n,\qquad
D\mathrm{tr}(\rho^2)\ge [1+q(\sqrt n-1)]^2.
$$

The first bound is attained at every fixed spectrum. The same sharp upper bound on $q$ holds for the maximum change of an outcome probability over visible inputs, references and final measurements. This maximum is half the diamond distance of the two channels. The entropy and purity bounds can also be attained, generally with different spectra.

For a certain delayed failure, the memory needs at least $\log_2 n$ bits of initial order relative to its full dimension, however large the memory. A full-rank launch cannot first fail at a later tick after exact first-tick agreement. A noisy experiment needs the [finite-error bound](Noise.md).

## Proof of the rank cost

Define the contraction $`L=d^{-1}\mathrm{Tr}_{V}[(U^\dagger\otimes I)W]`$ on the hidden space. This is the Bell amplitude of the visible operation. Let $S$ denote the support subspace of $\rho$.

At each successful time the visible pair is pure. Every positive-weight launch eigenvector must give that same pure pair. Comparing coefficients in the reference basis gives, for each $e$ in $S$,

$$
W^j(x\otimes e)=U^j x\otimes e_j .
$$

Here the hidden output is linear in $e$, independent of $x$. At the first step it is $Le$. Comparing consecutive times, using that the previous visible unitary is onto, gives $e_j=L^j e$ by induction. In particular $W=U\otimes L$ on the visible space tensored with

$$
K_{n-1},\qquad K_k=S+LS+\cdots+L^{k-1}S,\qquad K_0=0.
$$

The increments $a_k=\dim K_{k+1}-\dim K_k$ are nonincreasing. The map induced by $L$ from $K_{k+1}/K_k$ onto $K_{k+2}/K_{k+1}$ is surjective. Since $a_0=r$, we have $D\ge r+(n-1)a_{n-1}$ and $a_{n-1}\le h$. [Grow.lean](Grow.lean) formalizes the subspace growth and the rank of the newest image.

Let $G$ be the kernel on $S$ of $L^{n-1}$ followed by quotient by $K_{n-1}$. Its codimension in $S$ is $a_{n-1}$. On the visible space tensored with $G$, $W^n$ acts as $U^n\otimes L^n$. Its image is the full visible space tensored with $L^nG$. By unitarity, vectors from the complementary launch subspace go to the orthogonal hidden sector. Tracing out the memory kills cross terms even when $G$ does not diagonalize $\rho$.

Consequently the reduced channel is a mixture of the target and another channel whose weight is at most the mass of $G^\perp\cap S$. In the launch eigenbasis the diagonal of a projector onto that complement has entries between zero and one with sum at most $h$. Its weighted sum cannot exceed the sum of the largest $h$ eigenvalues. This argument also works when the input has a reference. It concerns unconditional outcome probabilities. Conditioning on a rare success can change a normalized score.

## Sharp example

Give each of the first $h$ occupied launch vectors its own cycle of length $n$, using $n-1$ additional blank directions per cycle. Apply $U$ on all transitions except the last of each cycle, where the device applies $VU$ with $V$ a traceless unitary. Every remaining occupied direction simply implements $U$. Unused dimensions can be spectators. The Bell output turns orthogonal to the prediction on the returning cycles. This realizes the full top mass.

For six ticks, one cycle and two spectators require eight hidden levels. Launch with weights $6/8,1/8,1/8$ on the cycle start and spectators. The first five ticks agree exactly. Tick six fails with probability $3/4$. The initial deficit is exactly $(3/4)\log_2 6$, approximately **1.939 bits**.

## Proof of the order and purity costs

Charge $c_i=n$ for the largest $h$ eigenvalues and one for the rest. Then $\sum c_i\le D$. Using $\ln t\le t-1$ with $t=c_i/(D\lambda_i)$ gives

$$
\sum_i \lambda_i\ln(D\lambda_i)\ge
\sum_i\lambda_i\ln c_i+1-\sum_i c_i/D\ge q\ln n.
$$

Divide by $\ln2$ for bits. Cauchy–Schwarz gives $D\sum\lambda_i^2\ge(\sum\sqrt{c_i}\lambda_i)^2$, yielding the second witness. [Delay.lean](Delay.lean) checks the scalar budgets. With no unused directions and the cyclic construction, weights proportional to $c_i$ attain the entropy bound. Weights proportional to $\sqrt{c_i}$ attain the purity bound. In particular if $q=1$ and $D=nr$ a uniform launch over the cycle starts attains both.

## What has been learned about the world?

The cost is a **necessary property of the preparation** in this finite model. It does not supply a universal law of evolution. The count refers to the dimension on which the tick and the preparation are defined. Unreachable spectators can make an inferred cost loose. Correlations with a reference, timed external control, fresh inputs to memory or access to only a few visible observables require separate tests. No Hamiltonian, energy zero or temperature has been inferred. Without them an entropy deficit is not a work bill. The unresolved step is to show how an observer inside a proposed dynamics can prepare the reference, obtain the required launch repeatedly and keep the result.
