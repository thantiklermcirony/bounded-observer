# How few preparations can test an untouched memory?

**R506 · Supplement to [the memory theorem](Draft-R506/Memory.md)**

[Overview](Where-we-stand-R506.md) · [Numerical checks](R506-minimum.py) · [Output](R506-minimum.txt)

The main finite memory test uses basis states and sign combinations to make error accounting easy. In the ideal case there is a smaller set. This supplement gives the exact minimum and a sharp warning about using it with errors. It is a written argument with separate numerical checks, outside the Lean targets.

## 1. Exact answer

The active system and memory each have real dimension $d\ge2$. Assume a common positive trace-preserving linear map on **all** real symmetric joint inputs, including entangled ones. Prepare the active input maximally mixed and test survival of each chosen pure memory state. Connect two tested rays if their inner product is nonzero.

**These survival tests force the product law with an untouched memory precisely when the rays span the memory space and the graph is connected.** Thus exactly $d$ pure preparations suffice and fewer cannot work. One choice is the first coordinate ray and the $d-1$ normalized sums of the first vector with each other coordinate vector. For $d=2$ this is a single basis label and one balanced superposition.

For a proof reduce the joint operation to the memory map $T$ by that fixed active preparation and by ignoring the active output. It is positive and trace preserving on real symmetric matrices. Perfect survival of a pure state forces the output to equal that same state.

Suppose two distinct nonorthogonal pure projectors $P,Q$ are fixed. Their sum dominates every state on their plane up to a finite multiplier, so all these images are supported on the same plane. Diagonalize $P-Q=\lambda(A-B)$ on it with rank-one orthogonal projectors $A,B$ and $\lambda>0$. Since $T(A)-T(B)=A-B$, testing $A$ saturates the largest difference possible for two probabilities. Hence $T(A)=A,T(B)=B$. The real symmetric matrices on this plane are spanned by $A,B,P$ because $P$ and $Q$ do not commute. Therefore the entire plane is fixed.

Build a spanning connected list starting with any ray and adjoining a neighboring ray at each step. If the map fixes every ray of a subspace and the next vector has a nonzero projection onto it, the plane argument applies to all vectors in the subspace with nonzero overlap with the new vector. Those vectors are dense in the subspace. By continuity it fixes every ray of the enlarged span. Induction gives identity on the memory. [The exact product proof](Draft-R506/Memory.md#2-perfect-survival-forces-the-product-law) now applies to the joint map, including products of two skew matrices.

If the rays leave a proper subspace untested, dephase between their span and its complement. If the graph is disconnected, dephase between the orthogonal spans of its components. These channels preserve every tested ray and change other preparations. For an empty test set any nonidentity memory channel suffices. The counterexamples are available even when the active operation does nothing.

## 2. Why the memory dimension matters

Let the active dimension be $d$ and the memory dimension $m$ with $`2\le m<d`$. Even testing **every** pure memory state cannot force the unique identified map on all active matrices to be completely positive. Put
$$
T(X)=\frac{m\mathrm{Tr}(X)I_d-X}{md-1}.
$$
The operation $`T\otimes\mathrm{id}_m`$ is positive and trace preserving. For a pure joint input $\psi$ with memory marginal $\rho$, the unnormalized output is $m I_d\otimes\rho-|\psi\rangle\langle\psi|$. On the support, multiplication by $I_d\otimes\rho^{-1/2}$ sends $\psi$ to a vector of squared length its Schmidt rank, at most $m$. Thus the output is positive. Mixtures follow by linearity.

An equal-dimension maximally entangled input has Schmidt rank $d>m$ and yields a negative direction. No completely positive map on the active system can agree with this entire measured joint action. The symmetric active block is fixed by product inputs, and tensoring any skew active matrix with one nonzero skew memory matrix fixes the skew block as well. This example is the standard distinction between positivity with a fixed auxiliary dimension and complete positivity. It concerns the full identified extension. The visible active marginal by itself is a weaker constraint.

## 3. What two imperfect rays can promise

For a two-level memory use the first coordinate vector and the balanced plus state. Denote their mean failure by $\eta$ and the four-ray mean of the main memory paper by $\epsilon$. Then
$$
\boxed{\epsilon\le\min(1,\eta+2\sqrt\eta).}
$$
The leading coefficient two cannot be reduced. The two-state test is economical under perfect survival. The four-state test is better conditioned for small errors.

Here is the derivation. The positive reduced memory map has a real Kraus representation on symmetric inputs. For clarity, extend first by symmetrization to a positive complex map as in [Records](Draft-R506/Records.md#3-the-representation-supplied-by-the-records), apply [Choi, Theorem 7](https://www.sciencedirect.com/science/article/pii/0024379575900750) on two-by-two symmetric inputs and average that completely positive extension with its conjugate. The real Choi matrix gives real Kraus operators. Trace preservation on real symmetric inputs makes this representation trace preserving on the full algebra. Only this one-system result is used here.

Write each Kraus matrix as $\alpha I+xX+zZ+rR$ with $R=XZ$ and collect each coefficient across the list into real vectors. Put $u=(x-z)/\sqrt2,\ v=(x+z)/\sqrt2$. The two tested transition amplitudes, up to signs, are $x+r,z-r$. Direct expansion gives

```math
\epsilon=(\|u\|^2+\|v\|^2)/2+\|r\|^2,\quad
D=\epsilon-\eta=-\sqrt2\,u\cdot r=\sqrt2\,\alpha\cdot v.
```

The second equality for $D$ follows from trace preservation, which also gives $\alpha\cdot u=r\cdot v$ and $`\|\alpha\|^2+\|u\|^2+\|v\|^2+\|r\|^2=1`$. Hence

```math
D\le \|u\|^2/2+\|r\|^2=\epsilon-\|v\|^2/2,\qquad
D^2\le2\|v\|^2.
```

Thus $\eta\ge D^2/4$, proving the displayed bound. Combining it with the noisy channel estimate from [the memory paper](Draft-R506/Memory.md#4-a-better-bound-and-its-exact-scope) bounds the visible active error.

**Sharp small-error behavior.** Choose $`0<h<1/(3+2\sqrt2)`$. Set $r=(0,\sqrt h),\ u=-\sqrt2 r,\ \alpha=(a,0),\ v=(b,0)$ with $a^2+b^2=1-3h$ and $ab=\sqrt2 h$. Take $a$ the larger root in magnitude and both positive. The inequality on $h$ ensures such a choice exists. The Kraus completeness equations hold. We have $D=2h$ and $\eta=b^2/2=h^2/a^2$. Thus $\epsilon/\sqrt\eta$ tends to two. The example acts on memory alone. It witnesses a limit on certifying memory survival from two tests, without implying an equal disturbance of the active system.

These statements presuppose the joint real state description, the common operation and accurate preparation and readout. They do not supply an undisturbed memory for free.
