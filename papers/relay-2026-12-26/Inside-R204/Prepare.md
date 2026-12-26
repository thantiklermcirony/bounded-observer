# Can weak preparations separate everything in a room?

**Daniel John Murray · The Bounded Observer · R204 · 26 December 2026**

[Guide](README.md) · [Comparison theorem](Laboratory.md) · [Finite precision](Precision.md)

The comparison theorem asks that the preparation labels be rich enough to separate local observables. It does not assume that a detector is capable of preparing every state with high probability. Here is a sufficient family. Even an arbitrarily small **positive** mean energy budget above the vacuum allows separation in the ideal continuum, with arbitrarily bad conditioning.

## 1 · Near the vacuum

Assume the vacuum is cyclic for a bounded open preparation room. Use Hermitian or non-Hermitian bounded operators $B$ localized there, starting with the complex family of contractions. For small real $h>0$ compare the vacuum with the two normalized vectors proportional to

$$
 (I+hB)\Omega,\qquad (I-hB)\Omega.
$$

A successful filter can use $K_\pm=(I\pm hB)/(1+h)$. It is a contraction, so the other outcome can be represented by $`(I-K_\pm^*K_\pm)^{1/2}`$ in the same algebra. The success probability is at least $(1-h)^2/(1+h)^2$. The normalized vector differs from the vacuum by at most $2h/(1-h)$ in norm. No resource bound for realizing an arbitrary such filter is assumed.

Let $A$ be the self-adjoint difference between two candidate effects. Suppose both normalized expectations and the vacuum expectation of $A$ vanish. They then vanish on the corresponding unnormalized vectors as well. Adding the two readings and subtracting twice the vacuum reading gives

$$
 2 h^2 \langle B\Omega,A B\Omega\rangle=0 .
$$

Thus if these tests agree for every $B$, the quadratic form vanishes on a dense linear subspace by cyclicity and rescaling. Polarization and continuity give $A=0$. This works even for arbitrary bounded observables as targets. In a separable Hilbert space a countable set of directions $B\Omega$ dense up to rescaling suffices. The $h$ values can depend on the operators. Separation is a property of each description on its own. **Nothing in this lemma pairs the preparations across two observers.**

## 2 · A fixed energy budget

For a stable clock $e$, put $H=H_e$. Choose operators originally localized in a strictly smaller room and smooth each by averaging over short clock translations with a smooth compactly supported nonnegative kernel of integral one. The shifted supports fit in the larger room. The weak operator integral is a contraction and its vacuum vector is the original vector multiplied by the Fourier transform of the kernel evaluated at $H$. This vector belongs to the domain of every power of $H$ by rapid decay. Shrinking the kernel approximates each original vector in norm by strong continuity. The smoothed directions still span densely and can approximate every vector up to rescaling.

For each such $B$, with $`E_B=\|H^{1/2}B\Omega\|^2`$, the energy of the successful normalized state is at most

$$
 \frac{h^2 E_B}{(1-h)^2}.
$$

The cross terms vanish since $H\Omega=0$. Choose $h>0$ individually small enough to meet any common positive bound. The bound concerns prepared states. It excludes the cost of building the apparatus and the cost of a failed trial. It is a constraint on a mean, **not** a sharp frequency cutoff. Since both labels can be displaced and translations commute, translation of the prepared state does not change its mean energy along this clock.

If normalized probabilities have error at most $\epsilon$ and the normalization factors are known exactly, the inferred quadratic form in §1 can have error up to

```math
 \epsilon\,\frac{(1+h)^2+1}{h^2}.
```

Simply reducing the energy used by each probe can make the number of required repetitions diverge. This explains why the exact theorem does not imply finite experimental access.

## 3 · An alternative using a distant preparation room

For a target in a bounded buffer, take a fixed open preparation room spacelike to the entire buffer. Such a room can be chosen using the original commutation bound. With Hermitian contractions $B$ there, the positive filter effect $(I+hB)/(1+h)$ has strictly positive probability for $`0<h<1`$. Conditioning with its square root gives, for any buffer effect $A$,

```math
 \frac{\omega(A)+h\,\omega(AB)}{1+h\,\omega(B)} .
```

The commutation of the two rooms gives the formula. If the difference of two effects has zero vacuum expectation and zero conditional expectations for all these filters, that difference acting on the vacuum is orthogonal to all $B\Omega$. Their complex span is dense by cyclicity. Separation of the vacuum in the buffer then gives equality of the effects. A **single remote preparation room** can suffice. Combining the records requires ordinary communication of the filter outcome. Averaging both outcomes without conditioning leaves the buffer probabilities unchanged by commutativity. This is not a faster-than-signal communication scheme.

## 4 · The remaining comparison premise

For two candidate descriptions we may label pairs of preparation programs independently of any choice of detector. Having ample separating programs in both rooms makes the inference from a successful comparison meaningful. It never forces the optimum scores for paired programs to be equal. A single bounded preparation dictionary that succeeds across all tasks is the additional physical hypothesis in [Laboratory](Laboratory.md).
