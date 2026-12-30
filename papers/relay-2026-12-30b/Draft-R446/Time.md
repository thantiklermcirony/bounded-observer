# From a divisible duration to a count of events

**Daniel John Murray · Bounded Observer R446 · Written derivation for review**

[Main result](Main.md) · [Same decay, different histories](Echo.md) · [Bounded interactions in R442](../Draft-R442/Time.md)

The theorem uses a sequence of probabilities $p_N,q_N$. One way to fix them is to require that an interval can be divided without changing the end result when there is no intervening operation. This condition concerns duration alone. No spatial coordinates, metric or velocity occur. Time homogeneity and a scalar notion of duration are assumptions.

## Joining intervals

Let an interval of duration $t$ have probabilities $r(t),p(t),q(t)$ of identity, a sign flip and stopping. Consider the end label with the stopping time forgotten. Assume continuous weights at zero, $r(0)=1$, and that end labels under adjoining intervals compose by independent convolution. Stopping absorbs everything. Two sign flips cancel. Then
$$
 A(t)=r(t)+p(t),\qquad B(t)=r(t)-p(t)
$$
both satisfy $F(t+s)=F(t)F(s)$ and $F(0)=1$. For $A$ this is multiplication of survival weights. For $B$ subtract the odd and even parity terms in the order even minus odd. The same scalar identities follow if only these undisturbed channels compose.

For either function, $F(t)=F(t/2)^2$ is nonnegative. A zero would imply zeros at arbitrarily small positive times. Also $F(t)\le1$. Consequently $-\ln F$ is additive, nonnegative and nondecreasing. Its values on rational durations are fixed by the unit duration, and squeezing by rationals extends that rule to all positive durations. Since $B(t)\le A(t)$, there are unique $\mu,\lambda\ge0$ with
$$
 A(t)=e^{-\mu t},\qquad B(t)=e^{-(\mu+2\lambda)t}.
$$
Conversely these weights define such a family. Thus on the grid of $N$ equal parts of the unit interval,
$$
 q_N=1-e^{-\mu/N},\qquad
 p_N=\tfrac12 e^{-\mu/N}(1-e^{-2\lambda/N}),\qquad
 r_N=1-p_N-q_N.
$$
In particular $Np_N\to\lambda$ and $Nq_N\to\mu$. If time is measured in another unit, the two intensities rescale with the chosen duration. No absolute unit is selected.

## What is still assumed?

Two endpoint readings determine the parameters under this model. Start the port in $|+\rangle$. At duration one the sum of the probabilities of quiet plus and quiet minus is $A(1)$. Their difference is $B(1)$. Hence $\mu=-\ln A(1)$ and $\lambda=-\ln(B(1)/A(1))/2$ when both are positive.

Composition of these readings determines what the uninterrupted curve looks like. **It does not determine the joint experiment across interventions.** [Two processes with the same curve](Echo.md) force very different resource counts. The [degree theorem](Main.md) assumes that each visit uses the stated independent reference probabilities even with controls present. Its simulator may use any coherent internal mechanism.

[R442](../Draft-R442/Time.md) gives a separate check. A fresh pure ancilla, a bounded coupling and interaction time of order $1/N$ can make the exceptional probability only of order $1/N^2$ in that model. Then the positive intensities here would fail. A finite event rate is a substantive physical condition. The cost of supplying increasingly rapid controls must also be justified in any proposed physical application.
