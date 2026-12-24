# Four settings of the same clock

Daniel John Murray · Bounded Observer programme · R91 · Research manuscript

[Overview](../README.md) · [Recovery](../Certificate/README.md) · [Dynamics](../Control/README.md) · [Lean](Delays.lean) · [Exact enclosures and matrix replay](check.py) · [Output](results.txt)

## What counts as a setting?

A perfect clock takes time $T$ to travel from one end to the other. Choose one of its $d$ positions uniformly, allow a delay $t$, then give the resulting state to a memory. After the memory hands over its output, disclose which delay was used and ask the receiver to guess the original position. Each guessed label is scored once. A practical variant makes the choice *after* handoff by measuring a retained partner. Both methods require trusted preparations, timing and isolation.

How should the delays be chosen so that a failure in **any** quantum direction has a chance to show up? We optimize a particular spectral gap. It controls worst-case recovery from average guessing errors, and it is the **exact** worst-case probability of rejecting a state orthogonal to the desired maximally entangled pair when measuring matched bases. The best possible diamond bound for each error mechanism is a different question.

## The result

Use the cyclic path forced by [R89 at equality](../../R89/Clock/README.md). Write $h=d-1$, and $k=1,\ldots,h$. In the path gauge the couplings are $\pi\hbar\sqrt{k(d-k)}/(2T)$, with a common diagonal offset. Positions here are orthogonal path modes. A coarse reading of a degenerate layer need not grant access to these modes.

Let $\Pi_\theta$ be Hilbert–Schmidt projection onto traceless operators diagonal in the evolved position basis at $\theta=\pi t/T$. Define

```math
g=1-\left\|\mathbb E_\theta\Pi_\theta\right\|_{\rm op}.
```

**Theorem.** Among all distributions of delays, including continuous choices, $g\le1/2$. For every $d\ge4$ the smallest number of settings attaining equality is **four**. One exact solution is

```math
\boxed{\quad t/T\in\{0,\ 1/5,\ 1/2,\ 7/10\},\qquad w_i=1/4.\quad}
```

At $d=2$ use two delays $0,T/2$. At $d=3$ use three delays $0,T/3,2T/3$. Each is minimal. For $d\ge4$ and just two settings, the best gap is approximately $0.313030615$. These statements concern freely delayed versions of the position basis. Two arbitrary mutually unbiased bases can give $1/2$.

| Delay fractions | Gap at 17 positions |
|---|---:|
| 0 and 1 | 0 |
| 0 and 1/2 | 0.250000 |
| 0 and 0.406379 | 0.313031 |
| 0, 1/3, 2/3 | 0.375000 |
| 0, 1/4, 1/2, 3/4 | 0.453125 |
| **0, 1/5, 1/2, 7/10** | **0.500000** |

A full trip simply relabels the positions in reverse. It adds no independent check. The four optimal settings fit into the first 70% of the trip. Uniqueness and shortest duration are separate questions.

## 1 · From the path to scalar polynomials

The spin rotation identity used here is classical. See [Siminovitch on discrete Chebyshev polynomials and spin](https://arxiv.org/abs/2208.12536). Here is a direct derivation with no premise about spin in physical space.

Represent each position as the uniform normalized sum of bit strings with $k$ ones in $h$ places. Summing single-bit flips gives exactly the path coefficients $\sqrt{k(d-k)}$. Free evolution acts, up to phase, as the same one-bit rotation of angle $\theta$ on every slot. This matrix identity requires no physical bits.

The transition matrix $B_{kj}(\theta)$ of squared amplitudes is symmetric, since the Hamiltonian is real symmetric. It maps a diagonal function $f(j)$ to its expectation at input $k$. Let $f_l(k)$ be the expectation of a product of $l$ distinct bit signs, with a one contributing $-1$. Sampling without replacement gives degree $l$ with leading coefficient $`(-2)^l/(h)_l`$, using falling factorials.

Under rotation each sign becomes $`x Z+\sqrt{1-x^2}\,Y`$ up to transverse sign, where $x=\cos\theta$. Only terms with $2m$ flips, half each way, contribute on the diagonal. Their phases multiply to one. For $2m$ specified slots the probability of balance is $`\binom{2m}m(k)_m(h-k)_m/(h)_{2m}`$. The remaining $l-2m$ signs sample $h-2m$ bits with $k-m$ ones. Multiplying the leading coefficients and dividing by that of $f_l$ gives

$$
P_l(x)=\sum_{2m\le l}{l\choose 2m}{2m\choose m}x^{l-2m}\left(\frac{x^2-1}{4}\right)^m .
$$

These Legendre polynomials have generating function $(1-2xz+z^2)^{-1/2}$ by series expansion. Symmetry and invariance of each polynomial degree filtration give a common orthonormal polynomial eigenbasis in the **position index** for every $B$, with eigenvalues $P_l(x)$.

Rotate the normalized diagonal observable of degree $l$ by $\theta$. Its Hilbert–Schmidt overlap with degree $r$ at $\phi$ is $\delta_{lr}P_l(\cos(\theta-\phi))$. Thus the positive eigenvalues of the average projection are precisely those of the separate Gram matrices

```math
G^{(l)}_{ij}=\sqrt{w_iw_j}\,P_l(\cos(\theta_i-\theta_j)),\qquad 1\le l\le h.
```

Vectorize the normalized identity as a maximally entangled pair. Agreement of projective measurements in a basis and its complex conjugate projects onto the vectorized diagonal subspace. The identity contributes eigenvalue one. Its orthogonal complement has exactly the projection spectrum above, proving the operational meaning of $g$.

## 2 · Why three cannot do it

Factor the generating function at $x=\cos\theta$ into $(1-ze^{i\theta})^{-1/2}(1-ze^{-i\theta})^{-1/2}$. The $`l`$th kernel has frequencies $l-2j$ with weights $a_ja_{l-j}$, where $a_j=\binom{2j}j/4^j$. It is the Gram kernel of vectors with components $\sqrt{a_j a_{l-j}}e^{i(l-2j)\theta}$. Their average outer product has the same positive spectrum. This works for continuous distributions too.

Write $\mu_l=\mathbb E e^{2il\theta}$. The two extreme frequencies alone give a principal block of largest eigenvalue $a_l(1+|\mu_l|)$. At degree one this is at least $1/2$. To attain the optimum through degree three we need

$$
\mu_1=0,\qquad |\mu_2|\le1/3,\qquad |\mu_3|\le3/5.
$$

For three or fewer settings, pad with zero weights to give three unit complex numbers $z_i=e^{2i\theta_i}$. Let $s=\sum_i z_i$ and $u=\prod_i z_i$. Each obeys $z^3-sz^2+u\bar s z-u=0$. Divide once by $z$ and average, then average the original equation. Using $\mu_1=0$ gives

$$
\mu_2=-u\bar s,\qquad \mu_3=u(1-|s|^2).
$$

Thus $|\mu_3|\ge8/9$, impossible. The [Lean proof](Delays.lean) checks this obstruction including arbitrary real weights summing to one. At $d=3$ two settings with zero first moment must be opposite on the doubled circle with equal weights, giving $|\mu_2|=1$. Three equally spaced points suffice from the frequency formula. At $d=2$ only the first moment matters.

## 3 · Four suffice in all dimensions

The chosen angles are two perpendicular pairs offset by $\pi/5$, so $\mu_1=0$. Put $c=\cos(\pi/5)=(1+\sqrt5)/4$, $s=\sin(\pi/5)$. At every degree the sum of absolute off-diagonal entries in each row of $4G$ is

$$
R_l=|P_l(0)|+|P_l(c)|+|P_l(s)|.
$$

We need $R_l\le1$ for $l\ge2$ because each diagonal entry is one. At degree two this holds with equality since both $c^2,s^2>1/3$ and their sum is one. At degrees three through seven the bounds are respectively 0.485, 0.979, 0.510, 0.916 and 0.598. The [rational arithmetic replay](check.py) proves the rounded upper bounds by enclosing both radicals between verified rationals and applying the recurrence with interval operations.

For the infinite tail put $a=P_{n-1}(x), b=P_n(x)$ and $r=n/(n+1)$. The next term is $b'=xb+r(xb-a)$. Use

$$
E(a,b)=(a-xb)^2+(1-x^2)b^2,\qquad
E(a,b)-E(b,b')=(1-r^2)(a-xb)^2.
$$

Thus $P_l(x)^2\le E(P_7,P_8)/(1-x^2)$ for every $l\ge8$. The same rational calculation bounds the three absolute values by 0.274, 0.385 and 0.324, summing to 0.983. Lean checks the recurrence bound for all higher degrees. This completes the proof without extrapolating from finite matrix checks.

## 4 · If only two settings are possible

For two settings the largest eigenvalue at degree $l$ is minimized by equal weights, from the trace one and determinant $w(1-w)(1-P_l(x)^2)$ with $x=|\cos(\theta_1-\theta_2)|$. Minimize $\max_{1\le l\le h}|P_l(x)|$. For $h\ge3$ take

```math
x_*=(\sqrt6-1)/5,\qquad M=(1-3x_*^2)/2,\qquad P_2(x_*)=P_3(x_*)=-M.
```

Below $`x_*`$ the second degree exceeds $M$ in magnitude. From $`x_*`$ up to $M$ the magnitude of the third increases since $M<1/\sqrt5$. Beyond $M$ the first degree suffices. At $`x_*`$ degrees four to six have magnitude below 0.35, and the recurrence at degree seven bounds the whole remaining tail by $`0.37<M`$. Thus the exact best gap is $(1-M)/2$.

## 5 · What can be tested?

The free delays require no individual controls on the links. They still require a choice of input position and a measurement after the memory, or a supplied correlated pair. With a matched readout, dephasing the position label in one selected basis will pass that setting every time. In any second setting with transition matrix $B$, the mean success becomes $\sum_{ij}B_{ij}^2/d$. The full curve is predicted by the polynomial spectrum above. If measured transition matrices depart from the ideal path, use their measured and uncertainty-bounded overlaps or a trusted model of the imperfections. The four-setting optimum need not survive changes to the dynamics.

The same $g=1/2$ gives the [retained-pair guarantee](../Inside/README.md). On the subspace orthogonal to the perfect pair the pass eigenvalues are at most $1/2$. With $k$ bad factors, keeping one at random and passing all others contributes at most $(k/N)2^{1-k}\le1/N$ to pass-weighted infidelity. Products of eigenvectors diagonalize the averaged test even for correlated inputs. The four-setting version requires a four-way selector. For ideal clock positions its matched readout is free evolution followed by a position measurement in each arm with the appropriate relative delay, using periodicity for the inverse. The clocks and selector still have to be synchronized and protected against setting leakage.

The mathematical derivation uses a quantum Hilbert space. Its inner product is physical input to this model. The calculation does not assume that spacetime is Euclidean or establish its curvature.
