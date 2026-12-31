# When a signal disappears, compare the survivors

**Daniel John Murray · Bounded Observer R512 · Written result and proposed test**

[Guide](README.md) · [Random stops](Shared.md) · [Proof scope](Kernels.md) · [Code](stops.py) · [Output](stops.txt)

## A small experiment

Prepare the same state twice. Stop both copies on the same random signal. Compare the stopped records directly. A motion invisible to a fixed probe can leave two identical pure states. A process that reduces their purity can change the answer.

Only $I,X$ are available as fixed probe directions in this example, using the Pauli matrices. The source prepares $(I+X)/2$. An independent exponential clock of mean one stops the evolution. No clock reading is stored. Consider two ordinary quantum models.

* A reversible rotation gives $\rho_t=(I+X\cos t+Y\sin t)/2$.
* Dephasing gives $\rho_t=(I+X e^{-t})/2$.

Every fixed probe in this span gives the same mean at the random stop, since $\mathbb E\cos T=\mathbb E e^{-T}=1/2$. This equality holds on the full input span. Now use an ideal swap comparison with plus probability $(1+\mathrm{Tr}(\rho\sigma))/2$.

| Experiment | Rotation | Dephasing |
|---|---:|---:|
| One stopped copy, probability of $+X$ | $3/4$ | $3/4$ |
| Compare two copies with independent stops | $7/8$ | $13/16$ |
| Compare two copies with the same stop | $1$ | $5/6$ |

Independent stops give the purity of the average as the overlap. The mean Bloch vectors are $(1/2,1/2,0)$ and $(1/2,0,0)$. A common stop gives the average purity. The first stays pure and the second gives $(1+\mathbb E e^{-2T})/2=2/3$.

**Decision for these two ideal alternatives.** Call rotation only if every common-stop comparison gives plus. With 17 independent paired trials the probability of missing dephasing is $(5/6)^{17}<0.05$. A perfect rotation gives no false rejection under the stated model. With independent stops the midpoint $27/32$ and Hoeffding's inequality give a sufficient 1,534 trials for at most 5% error on either side. No trials have been performed. Source impurity, detector errors or mismatched stops require a fresh calculation.

Dephasing with coherence factor $\cos t$ is also a valid channel at each time (a mixture of identity and a phase flip), though it generally fails the semigroup rule. It matches the fixed-probe signal of rotation even at every deterministic time. A common-stop comparison can distinguish it if the copies undergo independent channels given time. Shared classical fluctuations can keep them identical.

## A single exponential stop

Write $P$ for the orthogonal projection onto the available span $S$ in a finite-dimensional real record space with positive comparison form $\langle\ ,\ \rangle=G$. Assume a stationary semigroup $U_t=e^{tL}$ for $t\ge0$, contractive for $G$. Thus $\langle Ly,y\rangle\le0$. Even familiar dynamics need not contract a chosen norm.

In units of mean waits of an independent exponential clock, integration of the derivative of $e^{-t}U_t$ gives

```math
R=\mathbb E U_T=(I-L)^{-1},\qquad B=PR|_S.
```

The fixed-probe table and Gram matrix give $B$. For $x\in S$,

```math
\boxed{\ \langle x,Bx\rangle-\|Bx\|^2
=\|(I-P)Rx\|^2-\langle LRx,Rx\rangle.\ }
```

Substitute $x=Rx-LRx$ into the first argument of $\langle x,Rx\rangle=\langle x,Bx\rangle$ on the left and use orthogonal projection. Both terms on the right of the box are nonnegative. The gap can be zero on a basis only if zero everywhere on $S$, by positive semidefiniteness. This is equivalent to
$$
LS\subseteq S,\qquad \langle Ly,y\rangle=0\quad(y\in S).
$$
Indeed $R$ then maps $S$ into itself and onto by injectivity and finite dimension. Conversely the restriction of $I-L$ to $S$ is injective, hence onto, and both terms vanish. Under this zero condition $`L|_S=I_S-B^{-1}`$ and the restriction is skew by polarization. The [formal clock results](Inside.lean) address the gap and equivalence conditional on the resolvent equation.

A unit-speed turn projected onto one axis and decay at rate one give the same $B=1/2$ and gap $1/4$ on that axis. **One more comparison separates the two terms.** For independent stops on fresh copies, the direct mean is $\langle Rx,Rx\rangle$. Subtract $`\|Bx\|^2`$ to obtain the missing squared component of the average. Subtract this direct mean from $\langle x,Bx\rangle$ to obtain the dissipation term. Signed directions require linear combinations of input-pair data. An earlier survivor must be preserved until comparison. This diagnostic alone can be insensitive to rapid motion.

## A common stop gives a uniform bound even with loss

Let $d=\dim S$, and define

```math
A(t)=d-\|P U_t P\|_{\rm HS}^2,\qquad D=\mathbb E A(T).
```

The paired fixed-probe procedure in [Shared](Shared.md) measures $D$. Here $A$ counts both loss and motion beyond the probes. If direct common-stop comparisons are available, take the trace of the inverse Gram matrix times the matrix of common-stop output pairings. This gives $`\mathbb E\|U_T P\|_{\rm HS}^2`$. Its deficit from $d$ measures lost squared norm. Subtracting the visible squared norm from it measures mean squared leakage.

**Extension.** For any independent atomless clock, $D=0$ forces a lossless invariant restriction at every time. For any nonincreasing waiting-time density,
$$
\Pr(T\ge s) A(s)\le2D,\qquad \sup_{0\le s\le \mathrm{median}(T)}A(s)\le4D.
$$
Four is sharp already for the reversible examples in [Shared](Shared.md).

**Proof.** Put $W_t=U_t\otimes U_t$, a contraction on the doubled real inner product space. Use an orthonormal basis $(e_j)$ of $S$ and $\Omega=\sum_j e_j\otimes e_j$. For $t\ge0$, $`F(t)=\langle\Omega,W_t\Omega\rangle=\|P U_t P\|_{\rm HS}^2`$. The even extension of $F$ is positive definite. For sorted sample times build isometries into successively larger orthogonal sums. Start with $J_1=I$. For each increment $\Delta$ put

```math
J_{i+1}v=J_i(W_\Delta v)\oplus(I-W_\Delta^* W_\Delta)^{1/2}v.
```

Embed earlier images by zeros. Then $`J_i^*J_j=W_{t_j-t_i}`$ for $i\le j$ by the semigroup rule. The Gram table of $J_i\Omega$ proves the claim. By [Bochner's theorem](https://sites.math.northwestern.edu/~auffing/XiaoL1.pdf#page=9), the continuous even function $F$ is a cosine integral against a positive measure of mass $d$. Thus $A(t)$ integrates $1-\cos(\omega t)$ against that measure. For an atomless wait the expected integrand is positive at every nonzero frequency. Exact zero leaves only frequency zero. Equality of all $d$ compressed norm contributions implies losslessness and invariance. Integrating the uniform-interval inequality in [Shared](Shared.md) proves both bounds by positive mixing.

## What an observer still needs

This assumes an ordering, a stable evolution rule and an independent random stop. It supplies no absolute time scale. Lossless finite-dimensional forward motion has its inverses in the closure of forward motion by compact recurrence. An unobserved stop alone gives no selectable continuous gates. The [interaction theorem](Interaction.md) requires additional controls.

A separate control in [stops.py](stops.py) uses $`R_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)`$ and generators $I\otimes R_0$ or $R_0\otimes Z$ for a turn by half the phase. Start from $(I/2)\otimes((I+X)/2)$. Both give $\langle X_B\rangle=\cos\theta$. The local case gives $\langle Z_B\rangle=-\sin\theta$, the joint case gives $\langle Y\otimes Y\rangle=\sin\theta$, and the other signal vanishes in each case. Under uniform common phase, independent $Z_B$ outcomes agree with probability $3/4$ versus $1/2$. A midpoint of $5/8$ gives a Hoeffding bound below 5% with 96 paired trials. This uses a calibrated local detector and two specified generators. The comparison-only calculation in [Shared](Shared.md) uses different resources.
