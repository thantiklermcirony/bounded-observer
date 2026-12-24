# A finite experiment that cannot give the exact law

[Map](../README.md) · [Lean](Limit.lean) · [Log](Lean-log.txt) · [Sweep algebra](../Sweep/README.md) · [A conditioned solution](../Clock/README.md) · [Finite aliases](../Alias/README.md) · [Checks](check.py) · [Replay](results.txt)

**Where the observer matters.** One unconditional, bounded, entire response cannot reproduce the exact strength cross ratio across a sweep. Two finite records can reproduce it when one asks a conditional question. The distinction is between protocols and the information they retain.

## 1 · Statement

Fix any $`0<x_0<x_1<x_2<x_3`$. Let $h$ be entire, real and bounded on the real axis. At scale $t$ read the four values $h(t\sqrt{x_i})$. Define the cross ratio of a list as
$$
C(x)=\frac{(x_3-x_1)(x_2-x_0)}{(x_3-x_2)(x_1-x_0)} .
$$
**Impossibility.** The defined equality $C(h(t\sqrt{x_i}))=C(x)$ cannot hold on any set of distinct real scales with a finite accumulation point. A common nonconstant affine change of the four readings at any scale does not affect the conclusion. The four input strengths need no rectangle relation.

**Example covered.** An observer has a finite-dimensional system and memory, fixed initial state, fixed measurement effects and a finite sequence of evolutions with Hamiltonians $H_j(z)$ polynomial in a scalar amplitude $z$, Hermitian for real $z$. The times are fixed and the same procedure is used for all strengths, whose only entry into the response is $z=t\sqrt{x_i}$. Each matrix exponential is entire. Continue the adjoint on the real line by the inverse exponential at complex $z$. The trace giving an unconditional probability is entire and bounded on the real line. Fixed quantum operations and finite adaptive trees of unnormalized branches preserve the argument by finite sums and products. Compactly supported common random durations also work with bounded degree, coefficients and number of steps, by uniform convergence on compact subsets. The R96 bare, occupation-only, fixed-time experiment is included.

## 2 · Proof by four columns

For a column $w$ with entries $w_i$ let $xw$ denote entrywise multiplication. Equality of defined cross ratios implies
$$
\det[1,x,w,xw]=0 .
$$
This follows by expanding the determinant, or by writing the unique fractional-linear map matching three distinct points and imposing the fourth. For $w_i=h(t\sqrt{x_i})$ the determinant is entire in $t$, so its vanishing continues to all $t$ by the identity theorem.

Four columns of distinct real powers of $x$ are independent on any four distinct positive nodes. Indeed a nonzero sum of $k$ distinct powers has at most $k-1$ distinct positive roots. Divide by the lowest power, differentiate and use Rolle's theorem inductively, starting with one term.

A constant $h$ cannot give defined readings. Subtract $h(0)$ and let the leading term be $c z^n$ with integer $n>0$. The coefficient of $t^{2n}$ in the determinant is
$$
c^2 \det[1,x,x^{n/2},x^{1+n/2}].
$$
Independence forces $n=2$. Normalize by $c$ to get $w(z)=z^2+\cdots$. Let $b$ be its fourth-order coefficient, even if a cubic term is present. Make one more fractional-linear change near zero,
$$
u(z)=w(z)/(1+bw(z)).
$$
It preserves the zero determinant, as multiplying each row by its denominator merely adds multiples of the third and fourth columns to the first and second. The fourth-order term now vanishes. If $d z^m$ is the first remaining term after $z^2$, then $m>2$, $m\ne4$. Subtract $t^2x$ from the third column. The leading coefficient at order $t^{m+2}$ becomes
$$
d\det[1,x,x^{m/2},x^2]\ne 0 .
$$
Contradiction. Thus $u=z^2$ locally. This proof has not required parity of the response.

It follows that $(1-bz^2)(h(z)-h(0))=cz^2$ identically. For $b\ne0$ evaluate at a complex root of $1-bz^2$ to get a contradiction. For $b=0$ the quadratic grows without bound on the real axis. This proves impossibility.

## 3 · Exact classification with two records

Suppose instead that two entire responses give the probability $P$ of a positive and accepted record and the probability $Q$ of any accepted record. On real inputs assume $0\le P\le Q\le1$ with $Q$ nonzero somewhere. Form the conditional response $P/Q$ only at positive yields. At a real zero of $Q$, boundedness implies a removable singularity since the quotient is meromorphic. In particular this holds at zero. Multiply the cross-ratio determinant by the product of the four acceptance probabilities to get an entire identity. The same local proof shows that a successful response must satisfy
$$
\boxed{P(z)=(a z^2+b_0)J(z),\quad Q(z)=(c z^2+d)J(z),\quad ad-b_0c\ne0}
$$
for an entire common factor $J$. In detail the quotient near zero is fractional linear in $z^2$ with nonzero determinant. The cross product identity therefore holds globally. Then $J=(aQ-cP)/(ad-b_0 c)$ works everywhere. Conversely these factors suffice at every scale with all four yields positive and $t\ne0$.

A bounded conditional probability on the entire real axis allows normalization to $d=1$, $c>0$, $0\le b_0\le1$, $0\le a/c\le1$, with distinct endpoints. There can be no real pole even at an isolated zero of the acceptance probability. The scalar factor contains all dependence on how often a usable record arrives.

## 4 · Every allowed response has a small realization

A converse with an explicit apparatus is useful. Use a launch state, a signal and a reference with Hamiltonian, in units $\hbar=1$,

```math
H(z)=
\begin{pmatrix}
0&\sqrt c\,z&1\\
\sqrt c\,z&0&0\\
1&0&0
\end{pmatrix}.
```

Both output ports count as accepted. Send the reference to a positive report with probability $b_0$ and the signal with probability $a/c$. Starting in the launch state and querying after duration $\tau$, the two outputs are proportional to $c z^2$ and $1$ with common factor
$$
J(z)=\frac{\sin^2(\tau\sqrt{1+c z^2})}{1+c z^2}.
$$
The power series makes this entire, including at the two apparent complex singularities. All three raw probabilities are bounded. Their conditional combination realizes exactly the required function.

To avoid every nontrivial simultaneous blank, supply a binary register in an equal mixture and use the block diagonal Hamiltonian $H\oplus\sqrt2 H$. Ignore the register at readout. The mean acceptance is
$$
Q=\tfrac12(\sin^2 u+\sin^2(\sqrt2 u)),\qquad u=\tau\sqrt{1+c z^2}.
$$
For $\tau>0$ a simultaneous zero would make $\sqrt2$ rational. Hence the conditional result exists for **every positive query time** and real $z$. The same choice of two speeds can be applied to [Label](../Label/README.md) by scaling the entire centered Hamiltonian on a second block. It assumes exact settings. The modified device has two spectra, so use a selected block for spectroscopy. A finite fixed-duration bound on success still needs care.

For a quantitative bound write $v=u/\pi$ and choose nearest nonnegative integers $n,m$ to $v,\sqrt2v$. Since $|\sin \pi w|\ge2\mathrm{dist}(w,\mathbb Z)$, when both integers are zero $Q\ge6v^2$. Otherwise
$$
1\le|2n^2-m^2|
\le(2\sqrt2 v+(\sqrt2+1)/2)
 \sqrt{3[(n-v)^2+(m-\sqrt2 v)^2]} ,
$$
and hence
$$
Q\ge \frac{2}{3[2\sqrt2 v+(\sqrt2+1)/2]^2}.
$$
The two cases give a positive lower bound on any compact positive range of $v$. No uniform positive minimum over all time follows. At $v=n$ with $m+n\sqrt2=(1+\sqrt2)^j$, the second sine tends to zero as well. A rational speed ratio permits exact returns. Log retained yields and check the actual speed stability.

## 5 · Boundaries of the result

* A finite list of isolated scales can be matched [exactly](../Alias/README.md). A finite experiment may also approximate a desired curve over a bounded interval. The impossibility concerns exact equality over a set with an accumulation point.
* This argument assumes a **single scalar input** and a common procedure. The richer tag in [Label](../Label/README.md) resolves structure inside that input. [Twin](../Twin/README.md) has two inputs. [Still](../Still/README.md) uses strength-dependent eigenstates. None is ruled out.
* The [exponential stopping experiment](../Sweep/README.md) has unbounded durations. The [reservoir](../Bath/README.md) allows indefinite monitoring. A compact-time assumption is substantive.
* This is a written analytic proof. The accompanying Lean statements check the algebraic factorization and real probability construction. The numerical checks illustrate the obstruction and the two-speed control. The theorem classifies response functions in this class. Many different Hamiltonians could implement them.
