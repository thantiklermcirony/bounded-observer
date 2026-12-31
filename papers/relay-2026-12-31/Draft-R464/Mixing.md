# The cost of a common cone in this family

**R464 · Consequence and minimal counterexample**

[Column theorem](Erasure.md) · [Unknown inertia](Paired.md) · [Construction](mixing.py) · [Transcript](mixing.txt)

A common long-wave geometry in the seven-step model has a stronger consequence than equal limiting speeds. **One fixed choice of component axes must separate the whole wave evolution at every wavelength.** Changing the wavelength may change the ordering of the frequencies, including through crossings. It can never require incompatible component axes. One extra displacement suffices to remove this restriction while keeping the same acoustic law.

## 1. Why the seven-step wave system separates

Use kinetic coordinates, so the inertia is the identity. Write $A_s=B_s^\mathsf T B_s$. The common acoustic form is equivalent to
$$
 A_s=a_s I+(-1)^{|s|+1}H,\qquad a_s=\mathrm{tr}(A_s)/d
$$
for one traceless real symmetric $H$. This is the full kernel calculation in [Erasure](Erasure.md). Choose a real orthogonal $O$ diagonalizing $H$. Then $O^\mathsf T A_s O$ is diagonal for every link. Thus the columns of $B_s O$ are pairwise orthogonal. Normalize the nonzero ones and complete the missing directions to obtain an orthogonal $O_s$ with $O_s^\mathsf T B_s O$ nonnegative diagonal. This argument allows zero stiffness in some components.

Use the same $O$ at each vertex and the length-independent $O_s$ on all edges of type $s$. The incidence matrix now takes each component to its own edge component. The entire vertex-edge generator, its unitary at every time and any mixture of its powers split into independent scalar wave systems. Their link weights can differ. A launch in a superposition of these axes can still show changes of label. The claim is about the existence of fixed separating axes. It assumes no other interactions.

In particular every pair of vertex symbols commutes. With uncalibrated coordinates and known positive inertia form $W$, the corresponding observable is
$$
 M(k)W^{-1}M(l)-M(l)W^{-1}M(k)=0.
$$
Indeed the symbols in kinetic coordinates are $W^{-1/2}M(k)W^{-1/2}$. The zero test is unchanged by simultaneous congruence. A single component-resolved detector with common calibration across settings is required. Unordered speeds alone are insufficient.

This implication is one way. Two scalar channels with different acoustic speeds also commute. A commutator by itself cannot certify the common cone.

## 2. How to refute it

At two momenta measure the vertex responses $F_k=\cos\sqrt{M(k)}$ and $F_l$ in kinetic coordinates. A nonzero commutator rules out the joint assumptions of a common acoustic law and this seven-step dynamics. With a band below $\pi$ the converse between commuting responses and commuting symbols also holds by spectral inversion. No band assumption is needed to predict commuting responses from commuting symbols.

With exact acoustic agreement and response errors of operator norm at most $\epsilon_k,\epsilon_l$, an observed response commutator has norm at most $2(\epsilon_k+\epsilon_l+\epsilon_k\epsilon_l)$ because the exact responses have norm at most one. If the column comparisons have finite error, allow also for the following systematic term or use the symbol test directly.

If the displayed tree has traceless column errors at most $\epsilon$ in operator norm, every symbol is within $\delta=36\epsilon$ of a scalar plus a multiple of $T_{123}$. The approximants commute. Expanding their commutator gives

```math
 \|[M(k),M(l)]\|_{\rm op}
 \le 2\delta\big(\|M(k)\|_{\rm op}+\|M(l)\|_{\rm op}+\delta\big).
```

A valid extra allowance for the response test is $\sqrt d/4$ times this upper bound. To see it, diagonalize a positive semidefinite $A$ and compare entries to get $`\|[f(A),B]\|_F\le\frac12\|[A,B]\|_F`$ for $f(x)=\cos\sqrt x$, using its derivative bound. Apply this twice and use $`\|\cdot\|_{\rm op}\le\|\cdot\|_F\le\sqrt d\|\cdot\|_{\rm op}`$. These allowances can be loose.

## 3. One extra step changes the answer

Start with two components, $H=h\mathrm{diag}(1,-1)$ and $`K=h\begin{pmatrix}0&1\\1&0\end{pmatrix}`$ for $h>0$. Use the seven scalar baselines $a_s=n_s/72$ of [Finite](Finite.md). Add a link $2e_1$ with weight $b I+K$ and subtract $4(b I+K)$ from the first singleton, in addition to the alternating $H$ perturbation. Take $h=1/200$, $b=1/100$ and periods divisible by eight. All eight stiffness matrices remain strictly positive. For example the first singleton has smallest eigenvalue $1/12-4b-\sqrt{17}h>0$ and the added link has smallest eigenvalue $b-h>0$.

The new term in the acoustic polynomial cancels exactly, including the scalar part. At finite momentum the change of the traceless part is
$$
 [2(1-\cos 2k_1)-8(1-\cos k_1)]K=-16\sin^4(k_1/2)K .
$$
Consequently at $k=(\pi,\pi,\pi)$ and $l=(\pi,0,0)$ the traceless symbols are $16(H-K)$ and $-16K$. Their commutator is $-256[H,K]$, of operator norm $512h^2=0.0128$. This is nonzero despite exact equality of the entire acoustic law to that of the original scalar network. The six selected columns no longer necessarily report acoustic equality, since their equivalence depended on the seven-step family.

## 4. Why eight is minimal under a rank assumption

Consider any translation-independent model of the same incidence type in three labels with $m$ step types for which the tensors $ss^\mathsf T$ span the six-dimensional symmetric space. The linear map from scalar step weights to the acoustic tensor has kernel dimension $m-6$. For a common cone every independent entry of the traceless weights lies in this kernel. At $m=6$ all weights are scalar. At $m=7$ every traceless part is a multiple of one fixed matrix. Both cases separate. The eight-step example proves sharpness for incompatible axes.

In $n$ labels and full rank the same count is $m-n(n+1)/2$. Two independent hidden directions are necessary for incompatibility. This is a statement about the span of displacement tensors. Dropping full rank, changing the type of dynamics, or introducing position-dependent bases and couplings changes the problem.

The result gives a concrete fork for this attempt at a shared spacetime. If the microscopic model must support genuinely incompatible wave axes while preserving long-wave agreement, the seven-step family is too small. The eighth step shows that a common cone alone does not select the microscopic dynamics. It makes no identification of these components with particular particles.
