# Can a short preparation be used to turn the partner?

**R264 · Complexity depends on what the controller can reproduce**

[Guide](README.md) · [Turn and Bell scores](Turns.md) · [Implementation check](effort.py) · [Output](effort.txt) · [Unstructured states](Typical.md)

Suppose the controller knows a reversible circuit preparing the pure state of the latest qubit $A$, the held light $S$ and the unheld system $E$ from blank registers. The controller can run that circuit and its inverse on **local model registers**. There is no further interaction with the real $A$ or $E$.

Write $D=D_P$ for the signed matrix in [the turn calculation](Turns.md). Its rank $r$ is at most $2\dim E$, since in the $P$ eigenbasis it is a difference of two matrices with at most $\dim E$ columns in their pure-state factorizations.

**Claim.** A coherent operation on the real $S$ and local work registers can reach overlap amplitude within $2\pi r/(M+1)$ of the optimum, with at most $2(M-1)$ controlled walk steps and the initial and final model preparation. The window length $M$ may be a power of two. This is an upper bound on the cost of a particular construction. It gives no guarantee that the optimum itself is near one.

## A laboratory copy of the preparation

Let $J$ append the model $|\psi\rangle_{A'S'E'}$ to the actual held register. On these wires let $V$ apply $P$ to the model qubit $A'$ and exchange $S$ with $S'$. This is a Hermitian involution. Contracting the model indices gives

$$
J^\dagger VJ=D,\qquad W=(2JJ^\dagger-I)V .
$$

The reflection uses the inverse preparation, a reflection about the model blank state and the forward preparation. A controlled reflection needs only control of the blank-state phase if the preparation and its inverse are applied unconditionally around it. Every controlled step also uses the corresponding controlled exchanges. The model is synthesized from its specification. There is no operation copying an unknown state.

For $D x=\lambda x$, let $a=Jx$, $b=Va$. Then $Wa=2\lambda a-b$ and $Wb=a$. The eigenphases on the span have cosines $\lambda$, including the limiting one-dimensional cases. Spans from orthogonal eigenvectors are orthogonal. This follows directly by taking inner products and using $J^\dagger VJ=D$.

## A finite phase calculation

On a register of size $2M$ prepare amplitudes

```math
w_j=\sqrt{\frac{2}{M+1}}\sin\frac{(j+1)\pi}{M+1},
\qquad 0\le j<M
```

and zero elsewhere. Apply $W^j$ controlled on $j$ on the occupied half, then the inverse Fourier transform. For eigenphase $\theta$ the probability at $\phi_k=\pi k/M$ is

$$
p_k=\frac1{2M}\left|\sum_j w_j e^{ij(\theta-\phi_k)}\right|^2.
$$

Apply a phase $+1$ for $\cos\phi_k\ge0$ and $-1$ otherwise. Undo the Fourier analysis, controlled powers and register preparation. Return the model by applying its inverse preparation. The work-zero block is a function of $D$ with value $h(\lambda)=\sum p_k\mathrm{sign}(\cos\phi_k)$, identical at both eigenphases. There is no postselection. Amplitude outside that block counts against performance.

Fourier orthogonality gives

$$
\sum_k p_k e^{i\phi_k}
=e^{i\theta}\sum_{j=0}^{M-2}w_j w_{j+1}
=e^{i\theta}\cos\frac{\pi}{M+1}.
$$

The final equality follows from the sine recurrence with zero endpoints and unit normalization. The doubled grid prevents a wrap term. Therefore the mean squared chord error equals $\delta^2=2-2\cos(\pi/(M+1))\le\pi^2/(M+1)^2$.

A wrong sign requires chord error at least $|\lambda|$ since the real parts have opposite signs or one vanishes. Its probability $b$ obeys $\lambda^2 b\le\delta^2$ and $b\le1$. The overlap loss from that eigenvalue is $2|\lambda|b\le2\delta$. Summing over nonzero eigenvalues gives

```math
\|D\|_1-\mathrm{Tr}(D h(D))
\le 2\sum_{\lambda\ne0}\min(|\lambda|,\delta^2/|\lambda|)
\le \frac{2\pi r}{M+1}.
```

Binary controlled powers through $M/2$ cost at most $M-1$ walk applications each way. A straightforward state loader for the window costs order $M$ elementary rotations plus preparation overhead. The model reflection and exchanges incur their own circuit cost. The bounds count a controlled walk step as a composite operation, with ideal gates.

## What this buys

For fixed amplitude accuracy, when the number of inaccessible qubits other than $A$ grows at most logarithmically in the system size, the rank bound is polynomial. A known polynomial-size preparation and inverse therefore permit polynomial-size control in this regime. For extensive inaccessible registers the bound can become exponential. Such an upper bound cannot prove a matching lower bound. Unknown input references, difficulty preparing the initial state, noise and spatially separated wires can each change the result.

For the seven old outputs at emission eight, each signed matrix has numerical rank eight. The [spectral calculation](effort.txt) at $M=64$ gives overlaps approximately 0.96605, 0.97323 and 0.96548. They imply a Bell success lower bound of 0.95314 by the four-branch construction in [Turns](Turns.md). The weighted coefficients here are calculated from the specified example. Equal branch amplitudes also exceed 0.95 in this case. Each turn branch uses at most 126 controlled walk steps. This is neither a count of elementary gates nor a claim that 126 steps are necessary. Only smaller examples have their full compressed circuit matrices explicitly multiplied in the replay.

## What the comparison shows

A controller with a short description of the preparation and a small inaccessible remainder has a concrete strategy. For a uniformly random pure state [the separate gate-count calculation](Typical.md) gives very different costs even with the state known. Drawing an unstructured state for free and assuming an efficient preparation circuit are different resource assumptions.

This construction specializes established methods for aligning purifications. See [Utsumi, Nakata, Wang and Takagi, Quantum algorithms for Uhlmann transformation, §§I–II](https://arxiv.org/pdf/2509.03619#page=9) for rank-sensitive complexity and recovery, and [the quantum polar decomposition method](https://arxiv.org/abs/2106.07634) for related algorithms. The relevant feature here is an explicit finite-window bound for a signed correlation with access to a model of the preparation. No optimality or priority is claimed.
