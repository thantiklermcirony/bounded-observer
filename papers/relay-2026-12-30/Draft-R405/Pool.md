# One preliminary yes or no can test the entire hidden orbit

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Written theorem for review**

[Short-time identity](Root.md) · [Shared inputs](Ports.md) · [Synthetic checks](pool.py) · [Results](pool.txt)

The observer can prepare superpositions of labelled roots but cannot read the final root label. A launch can pass the fourth-order test while its hidden state later travels into a sector with different dynamics. One extra comparison at a randomly chosen earlier time addresses this problem. The observer needs the **pooled** short-time coefficients after that comparison. The result is exact for population data. It gives no uniform accuracy guarantee for finite samples.

## 1. The measurement

Use the finite, lossless, time-independent setting of [Root](Root.md). Identify the space of available hidden preparations with a subspace of the hidden space and denote its projector by $P$. As in [Ports](Ports.md), the second-order measurements on superpositions determine the positive matrix $M=PSP$ on $P$, where $S=\sum_i V_i^2$. For example, the launch $x$ gives $\mu_x=\langle x,Mx\rangle$ for every preparable unit vector. Polarization recovers complex off-diagonal entries. Let $P_\lambda$ denote the eigenspace projector for a distinct eigenvalue $\lambda$ of $M$ on $P$, including zero if present. We require the ability to prepare an orthonormal basis of each such space.

Write $\Phi$ for the maximally entangled test pair and

```math
 B(s)=\mathrm{Tr}_A(e^{-isH})/d .
```

This is the hidden amplitude of agreement with the initial pair. For each $\lambda$ independently do the following.

1. Start uniformly over an orthonormal basis of $P_\lambda$ with the same initial test pair. Choose a time $s$ independently with a density positive on a nonempty interval. A uniform wait on $[0,h]$ for any $h>0$ suffices in exact arithmetic.
2. Evolve for $s$ and ask whether the pair agrees with $\Phi$. Record both outcomes. On agreement the pair is available again in $\Phi$ and the hidden vector from launch $x$ is $B(s)x$ before normalization. On disagreement end the trial.
3. Pool the agreeing launches for this eigenvalue, forgetting their waits and starting vectors. On independent such preparations run the ordinary short experiments of [Root](Root.md) and form the coefficients $\mu',\gamma'$ from the pooled conditional probabilities. Use the same time law and conditioning for every arm. Report the frequency of reaching the short test too.

These instructions use a calibrated binary projection and isolated reference. The agreement operation must leave the corresponding hidden amplitude intact. No time label, launch label or separate test flag may reach the device through the controls. No hidden label is measured. The wait need never be stored in the observer's output record. Repeatable launches, an independent random waiting law and access to short times are additional resources.

## 2. The conclusion

For every eigenvalue require
$$
 \mu'=\lambda,\qquad \gamma'=(1-1/m)\lambda^2,
 \qquad m=d^2-1 .
$$
Equivalently require zero for the single nonnegative number
$$
 D_\lambda=2(\mu')^2-\gamma'
 -2(1+1/m)\lambda\mu'+(1+1/m)\lambda^2 .
$$

**Theorem.** If all these pooled tests pass, then at every real time
$$
 B(t)P=e^{-itK}P\cos(t\sqrt M),\qquad
 \boxed{P B(t)^\dagger B(t)P=\cos^2(t\sqrt M)}
$$
as maps from the preparation space, with $P$ on the right-hand side of the first equation understood as the inclusion. In particular every launch $x$ in this space has pair agreement $\langle x,\cos^2(t\sqrt M)x\rangle$. The hidden generator $K$ may move a launch outside the original preparation space. The proof identifies what it must do on the larger space reached from these preparations.

## 3. Why pooling works

Let $\nu$ be the waiting law. The unnormalized hidden state entering the pool is

```math
 \omega_\lambda=\frac{1}{\mathrm{rank}\,P_\lambda}
    \int B(s)P_\lambda B(s)^\dagger\,d\nu(s).
```

Its trace is the probability of reaching the test. It is positive because $B(0)=I$ and $B$ is analytic. Its support $L_\lambda$ is the span of all $B(s)x$ for $x\in P_\lambda$ and all real $s$. Indeed a vector in the kernel has zero integrated squared overlap with those columns. The overlaps vanish on the waiting interval by continuity and hence at all times by analyticity. In particular $L_\lambda$ contains every $B^{(n)}(0)x$.

Use $`\rho'=\omega_\lambda/\mathrm{Tr}\,\omega_\lambda`$. The identity in [Root section 3](Root.md) gives

```math
 \begin{split}
 D_\lambda={}&\sum_{ij}\|V_jV_i-\delta_{ij}S/m\|_{\rho'}^2\\
 &+(1+1/m)\|S-\lambda I\|_{\rho'}^2
 +\tfrac12\sum_i\|J_i\|_{\rho'}^2 .
 \end{split}
```

In particular the test is linear in $\rho'$ even though its expression in measured coefficients contains a square. There is no need to estimate derivatives at each earlier wait separately. Multiplication by $`\mathrm{Tr}\,\omega_\lambda`$ gives the corresponding sum for the unnormalized pool.

Zero forces the following identities throughout $L_\lambda$,
$$
 Sx=\lambda x,\qquad V_jV_i x=\delta_{ij}\lambda x/m,\qquad [K,V_i]x=0.
$$
For the last identity the quadratic part of $J_i$ cancels because $\sum_i F_i^2=mI$ and the $F_i$ are traceless. These statements include the dark case $\lambda=0$.

### Why the entire orbit is covered

Include the isolated reference in the Hamiltonian by tensoring with identity. Let $A x=\Phi\otimes x$ and let $T x=\sum_i (F_i\otimes I)\Phi\otimes V_i x$. Then $A^\dagger T=0$, $T^\dagger T=S$ and
$$
 HA x=AKx+Tx,\qquad HTx=\lambda A x+TKx\quad (x\in L_\lambda).
$$
The second formula follows by expanding $H$ on the traceless directions and using the identities above. We have yet to prove that $Kx$ remains in this space.

Fix a starting $x\in P_\lambda$. Suppose that $K^j x$ belongs to $L_\lambda$ for $`j<n`$. Expand $H^n A x$ using the two displayed formulas. Each step either introduces one $K$ or crosses from $A$ to $T$ or back. Only an even number of crossings returns to $A$, with weight $\lambda$ for each pair. The formulas are applied only to powers below $n$, so the induction hypothesis suffices. Thus
$$
 i^n B^{(n)}(0)x
 =K^n x+\sum_{j=1}^{\lfloor n/2\rfloor}
   \binom n{2j}\lambda^j K^{n-2j}x .
$$
The left side and every lower power belong to $L_\lambda$. This proves inclusion of $K^n x$. The base case follows from $B(0)=I$. Summing the series now gives
$$
 B(t)x=\cos(t\sqrt\lambda)e^{-itK}x.
$$
Consequently $L_\lambda$ is exactly the $K$-orbit span of $P_\lambda$. Linearity over the distinct eigenspaces and cancellation of the common unitary in the squared norm give the theorem. When $\lambda>0$ the full scalar and vector structure of [Root section 4](Root.md) holds on this enlarged invariant space. At $\lambda=0$ all the $V_i$ annihilate it.

The proof does not require prior fourth-order equalities at the individual roots. On an eigenlaunch one obtains $\gamma=(1-1/m)\lambda^2$. On a normalized superposition $x$ the pooled identities and Root (3) give

```math
 \gamma_x=(1-1/m)\mu_x^2-(1+1/m)(\|Mx\|^2-\mu_x^2).
```

Thus a basis port obeys the shared equality of [Ports](Ports.md). The procedure is sufficient to certify the structure. A failure of this stronger test alone need not imply that any particular later agreement probability is wrong.

## 4. An obstruction to any fixed order at the initial launch

Consider a single eigenlaunch with $\lambda=g^2>0$. Take $L+1$ banks numbered $0,\ldots,L$ with $L\ge2$. Each bank has a root and $m$ vector labels. Start in bank zero at its root. Let $T_0$ be the unit nearest-neighbour hopping matrix on the chain of banks and set
$$
 K=T_0\otimes I,\qquad
 V_i=G\otimes\frac{|i\rangle\langle0|+|0\rangle\langle i|}{\sqrt m},
 \qquad G=gI+\epsilon |L\rangle\langle L|.
$$
Here $|0\rangle$ in the second factor denotes the root. With $\epsilon=0$ the agreement law holds even though $K$ moves the prepared bank. With a defect at the far end the initial short-time identities still hold. In a larger preparation space one can use this example on one positive eigenlaunch and take independent copies for the others.

More generally, for any fixed sequence of visible and reference controls interspersed with short evolutions, the joint, unconditioned probabilities agree through total derivative order $2L$ at zero between the two devices. In the power series a difference requires an insertion of the defect at bank $L$. The ket and bra start at bank zero and end at a common bank when hidden memory is traced. Together they must cross at least $2L$ chain edges in addition to that insertion. Visible controls do not move the bank. This includes intermediate sign reversals and branches with recorded outcomes. It concerns raw probabilities before dividing by any vanishing success probability. Increasing the distance defeats any proposed fixed initial derivative order with no hidden-size bound.

The future agreement can differ. On the root and active vector copies, diagonalize the coupling between the two copies. The bank amplitude of agreement is
$$
 z(s)=\tfrac12(e^{-is(T_0+G)}+e^{-is(T_0-G)})|0\rangle.
$$
At $`t_*=\pi/(2g)`$ this vector vanishes for $\epsilon=0$. Differentiating the two exponentials at zero defect gives

```math
 \left.\langle0|e^{it_*T_0}\partial_\epsilon z(t_*)\right|_{\epsilon=0}
 =-\int_0^{t_*}|\langle L|e^{-isT_0}|0\rangle|^2\,ds<0 .
```

The amplitude under the integral starts at order $s^L/L!$ in magnitude. Hence for sufficiently small nonzero $\epsilon$ the agreement $`\|z(t_*)\|^2`$ is positive where the ideal prediction is zero.

### The price of the pooled test

Write $`p_{\rm pass}=\int\|z(s)\|^2\,d\nu(s)`$. In the chain the unnormalized pool deficit is exactly
$$
 p_{\rm pass}D_{g^2}=\epsilon^2\int
 \left[
 (1+1/m)(2g+\epsilon)^2|z_L(s)|^2+
 \tfrac12(|z_{L-1}(s)|^2+|z_L(s)|^2)
 \right]d\nu(s).
$$
Indeed $S$ on the roots is $G^2$, the product anisotropy vanishes there and the commutator is controlled by $[T_0,G]$. Any nonzero defect gives positive deficit on a waiting interval. For a uniform wait on $[0,h]$, at fixed $L$ and nonzero $\epsilon$, the leading term as $h\downarrow0$ is
$$
 \frac{\epsilon^2 h^{2L-2}}{2(2L-1)((L-1)!)^2}.
$$
The earlier wait carries information of unbounded order into the pooled short-time test. Exact detectability can therefore coexist with a very large practical trial cost. No finite collection of noisy observations proves an exact zero. The [calculations](pool.py) check the formulas on synthetic devices. A physical test would also require control of the clock, the intervention, preparation drift and derivative errors.
