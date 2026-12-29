# When noisy readings force a perfect switch

**Daniel John Murray · Bounded Observer R402 · 30 December 2026 · Written theorem**

[Guide](README.md) · [What motion follows](Route.md) · [Finite checks](price.py) · [Report](price.txt)

Two readings need not be perfect for the underlying influence to be perfect. In the finite model below, even two arbitrarily small positive biases force a reversible sign change on the entire state space **if the initial preparation uses the least possible order**. With extra order, a device can give exactly the same readings with no influence. There is a sharp tradeoff in between.

## 1. What is given and what can be measured

Use a finite Hilbert space of dimension $D$, normalized trace $\tau$, and $`\|M\|_2^2=\tau(M^\dagger M)`$. A sign is a Hermitian involution. Alice has two signs $X,Z$ with $XZ=-ZX$. Bob has a sign $B$ commuting initially with both. There is no rank restriction on $B$. These relations define a two-level factor. Indeed $X$ identifies the two equal-dimensional $Z$ spaces and swaps them, so in matched bases $X,Z$ are Pauli matrices and $B=I\otimes B_0$. The remaining factor need not consist of Bob alone.

Write $S(t)=U(t)^\dagger S U(t)$. The theorem here needs only a unitary at one time $T$ and **an intact label** $Z(T)=Z$. The follow-up on motion uses a fixed Hamiltonian. The intact label can be tested at the ideal level by $\tau(Z Z(T))=1$ since the squared distance is twice the deficit. It need not stay fixed in between.

Prepare the same state $\rho$ and estimate on separate trials

```math
 c=\mathrm{Tr}\,\rho X,\qquad
 g=\mathrm{Tr}\,\rho F,\qquad F=Z B(T).
```

Here $c$ tests coherence between the two branches. The other trial reads $Z,B$ together at $T$ and $g$ is the mean product. Equivalently one may read the control $Z$ at launch and $B$ at $T$, since $[Z,B(T)]=0$. These are not simultaneous values of $X,Z$. Orient signs so $c,g\ge0$. No assumption of a fair branch or initial independence of the hidden degrees of freedom is made.

The preparation cost $J=\log D-S(\rho)$ in nats counts the whole initial state relative to the fully mixed state. A bound on $J$ is extra physical information. Two probabilities do not determine it. A hidden clean memory could void an advertised budget.

Write

```math
 B(T)=\begin{pmatrix}B_+&0\\0&B_-\end{pmatrix},
 \quad L=(B_+-B_-)/2,\quad M=(B_++B_-)/2 .
```

Both blocks are unitarily conjugate to $B_0$. Our measure of influence is

```math
 q=\tfrac14\|[X,B(T)]\|_2^2=\tau_{\rm rest}(L^2).
```

It lies in $[0,1]$. At zero the remote sign is the same operator in both arms. At one the two operators are negatives on the entire remaining space. It is a property of this particular sign and control. Zero does not rule out a different route for a different question. A nonzero commutator alone does not promise high decoding success on an arbitrary input.

## 2. Sharp preparation law

Set $j(v)=[(1+v)\log(1+v)+(1-v)\log(1-v)]/2$, using continuous endpoints. For an upper bound $0\le q_0\le1$ on influence, put
$$
 Z_{q_0}(a,b)=(1-q_0)\cosh\sqrt{a^2+b^2}+q_0\cosh a\cosh b .
$$
Then

```math
 \boxed{\quad J\ \ge\ \mathcal J_{q_0}(c,g)
 =\sup_{a,b\ge0}\{ac+bg-\log Z_{q_0}(a,b)\}.\quad}
```

For $0\le c,g\le1$ this is the infimum over finite realizations with $q\le q_0$. A rational $q_0$ suffices for exact attainment when the value is finite. In particular
$$
 \mathcal J_1(c,g)=j(c)+j(g),\qquad
 \mathcal J_0(c,g)=j(\sqrt{c^2+g^2})
$$
with the latter infinite outside the unit disk. The disk alone is a familiar complementarity restriction. **Inside the disk** a known ceiling on $J$ can still exclude every no-influence device.

At $`0<c,g<1`$, equality at the global minimum $j(c)+j(g)$ forces
$$
 B(T)=Z\otimes L,\quad L^2=I,\quad \tau_{\rm rest} L=0,\qquad
 \rho=\frac{I+cX}{2}\otimes\frac{I+gL}{D/2}.
$$
In the first factor $X,Z$ denote the corresponding two by two matrices. Thus the initially measured branch is fair and independent of the rest, although those conditions were never imposed on $\rho$. At this minimum Alice could instead choose either $Z$ state with the same remaining preparation and produce Bob means $+g,-g$. The switch is an exact reversal of the observable. The answers still have noise for $g<1$.

## 3. Proof and the cost of hiding a weak switch

For real fields $a,b$ set $K=aX+bF$. The relative entropy of $\rho$ against $`e^K/\mathrm{Tr}\,e^K`$ gives
$$
 J\ge ac+bg-\log\tau e^K.
$$
For a direct proof, use eigenbases of $\rho$ and $K$, and weight $x\log(x/y)-x+y\ge0$ by squared overlaps with $x$ the first eigenvalue and $y$ the normalized exponential of the second. Equality requires the states to agree.

Here $F=I\otimes L+Z\otimes M$, $`\{L,M\}=0`$, $L^2+M^2=I$. The spectrum of $L$ is symmetric. On a subspace where $L^2=uI$ with $u<1$, the invertible $M$ pairs opposite eigenvalues. At $u=1$ the two multiplicities agree because $`\mathrm{Tr}\, L=0`$. We have
$$
 K^2=(a^2+b^2) I+2ab X\otimes L.
$$
All odd moments of $K$ vanish. In $K(K^2)^n$ traces of terms containing $Z$ vanish on the first factor. The $X$ term can contribute only with an odd power of $L$, and the $L$ term only with an even power followed by one extra $L$. Hence both give zero.

With $u$ distributed as the eigenvalues of $L^2$ with tracial weights,
$$
 \tau e^K=\mathbb E f(u),\quad
 f(u)=\tfrac12\sum_{\pm}\cosh\sqrt{a^2+b^2\pm2ab\sqrt u}.
$$
Expand the two cosines hyperbolically in even powers of the square roots. The odd powers of $\sqrt u$ cancel. Every remaining coefficient of $u$ to any power is nonnegative. The function is increasing and convex on $[0,1]$, strictly so for $ab\ne0$. Its chord gives
$$
 \tau e^K\le (1-q)f(0)+q f(1)=Z_q(a,b)\le Z_{q_0}(a,b).
$$
This proves the bound. Optimizing the two endpoints gives the stated formulae by a scalar derivative or radial optimization. With $`a=\mathrm{artanh}\, c`$, $`b=\mathrm{artanh}\, g`$ positive, $f(1)>f(0)$. Equality at the global minimum requires $q=1$, so $M=0$, and equality in the entropy step gives the product state above. The entire record operation has been inferred from noisy means and an exact order budget.

### Why the intermediate curve is attainable

Give Bob a balanced sign on a qubit, and the remaining system a sector register independent of the control as a tensor factor. On a fraction $q_0$ of the register dimensions implement a controlled flip of Bob's sign in the negative control branch. Leave the rest fixed. The rank fraction is exact when rational. A block diagonal logarithm gives a constant Hamiltonian preserving $Z$. This single device has $L^2$ equal to zero or one with the required proportions. Its log partition function is exactly $\log Z_{q_0}$ for all fields.

When $q_0>0$ and $c,g$ are interior, the objective tends to minus infinity as $|a|+|b|$ grows, since $\log Z_{q_0}\ge |a|+|b|+\log(q_0/4)$. Evenness of the partition function permits optimization over the full plane. At a maximum its derivatives give the required means in the Gibbs state by cyclicity of trace. That state attains the bound. Rational fractions tending up to a positive irrational limit achieve the same infimum by the uniform coercivity estimate on the tail. At $q_0=0$ the inactive device alone admits $\rho=(I+cX+gF)/D$ throughout the disk, including its boundary.

### Endpoint checks

With one mean zero the answer is $j$ of the other, attainable even with the inactive device. For $q_0>0,c=1$ the answer is
$
 \log 2+\sup_{b\ge0}\{bg-\log(1-q_0+q_0\cosh b)\}.
$
For fixed $b$ the objective is nondecreasing in $a$ since the field derivative of log partition is a sign expectation at most one (first for rational proportions and then by continuity). Send $a$ to infinity. In the sector device restrict to $X=+1$ and Gibbs weight the compressed $F$, which is $L$. Its normalized sector partition is exactly $1-q_0+q_0\cosh b$. This gives the optimum also by a limit at $g=1$, where the cost becomes $\log(4/q_0)$. Exchanging the roles gives the other edge. More explicitly the positive $F$ space has half the total dimension, and $X$ compresses there to zero on inactive sectors and a balanced sign on active sectors. Approximation from below in $q_0$ gives the same infima by continuity, including the displayed corner. For interpolation at a pure endpoint use only distinct **positive** nodes because zero eigenvalues already contribute zero.

## 4. An explicit error bar

Put $\delta=J-j(c)-j(g)$ and use the endpoint optimizing fields of section 3. Define
$$
 \lambda=1-\frac{\cosh\sqrt{a^2+b^2}}{\cosh a\cosh b}.
$$
For $`0<c,g<1`$ the proof gives
$$
 \boxed{\quad 1-q \le (1-e^{-\delta})/\lambda .\quad}
$$
In particular $`\|B(T)-Z\otimes L\|_2=\sqrt{1-q}`$. The exact intermediate curve can give a stronger inference. Small means make $\lambda$ small and demanding accuracy necessary. An inequality about an ideal minimum is not a laboratory certificate without uncertainty estimates.

## 5. A finite check of the order budget

The preceding result becomes operationally stronger if the initial entropy can be bounded from above in deficit, without fitting the state to the proposed solution. Here is one sufficient protocol.

Let $R=D\rho$. For specified positive $c,g<1$ list the distinct numbers

```math
 t_i\in\{(1\pm c)(1\pm g)\},
```

taking all four combinations. Write $l$ for their count. Let $H(x)$ be the polynomial of degree below $2l$ whose values and derivatives agree with $\log x$ at the $l$ nodes. It exists by ordinary Hermite interpolation. For every $x>0$,
$$
 H(x)\ge\log x .
$$
For example, subtract a suitable multiple of $\prod_i(x-t_i)^2$ from the interpolation error to make it vanish also at the test point $x$. Repeated Rolle gives the multiple as the $2l$-th derivative of log at some intermediate positive point divided by $(2l)!$, which is negative. At a node the result is exact. Thus, writing $H(x)=\sum_{k=1}^{2l}h_k x^{k-1}$,

```math
 J=\tau(R\log R)\le J_{\rm up}=\sum_{k=1}^{2l} h_k D^{k-1}\mathrm{Tr}\,\rho^k .
```

Zero eigenvalues give zero on both sides by continuity. Equality holds for the minimum-order state because all its relative eigenvalues are nodes. The polynomial is an upper bound for every state, even when the proposed switch is wrong.

Each power sum is the mean of the cyclic permutation on $k$ independent copies, by expanding the trace in an eigenbasis. Its Hermitian part suffices. At most **eight copies at a time**, or six for equal positive biases, suffice for this test. It needs access to the whole charged system, a known dimension or a calibrated full tracial reference (its two-copy swap mean is $1/D$), and independently replicated preparations. A tensor factor outside the exchange can defeat the inference. There is no claim that such access comes for free inside a closed universe.

For absolute errors $\epsilon_k$ on the measured power sums, exact $D$ and fixed coefficients, add $\sum_k |h_k|D^{k-1}\epsilon_k$ to the estimated upper bound. The dimension factors can be severe. Choose the nodes in advance or obtain simultaneous error bounds. Uncertainties in $c,g,D$ and the physical operations must also be propagated. A fixed number of simultaneous copies does not imply a fixed number of repetitions.

## Context

The disk restriction is related to [wave and particle duality](https://arxiv.org/abs/1403.4687). [Uncertainty from effective anticommutators](https://arxiv.org/abs/1402.5722) and [operator correlations in quantum channels](https://arxiv.org/abs/1511.04021) are close background. Here the proposed conclusion concerns the tracial strength of an entire control operation, using the preparation deficit and a conserved label. It differs from the [earlier calibrated local writer](../Draft-R365/Challenge.md), which assumed a bound on a writer instrument and charged the subsequent interaction. [R400](../Draft-R400/Main.md) studied a tracially silent sign channel with a specified launch form. The two-stage construction here does not assume that product launch. See [the route theorem](Route.md) for the consequences when the signal also uses the fewest possible frequencies.
