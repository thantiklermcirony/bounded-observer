# A speed limit without spatial distance

**Daniel John Murray · R394 · Written proof**

[Reader theorem](Assembly.md) · [Pairs with an exact curve](Pairs.md) · [Numerical checks](assembly.py) · [Output](assembly.txt)

One cannot reach a rare energy layer just by adding more memory. An observer must also move the source far enough through its possible configurations. The relevant distance here counts changes of excitation number. This argument assumes no graph of spatial neighbours.

## 1. Finite estimate

Let $N$ count negative signs on $n$ source qubits and extend it by the identity on the reader. Suppose the common reference generator has form $H=D+K$, with $[D,N]=0$, $`\|K\|\le\eta`$ and the block of $K$ between distinct excitation numbers $j,k$ zero for $|j-k|>h$, for an integer $h\ge1$. Thus $D$ can contain arbitrary reader dynamics and arbitrary number-preserving terms. Any interaction with at most $h$ source sites has the required bandwidth. The norm bound must hold for the sum allocated to $K$.

For integer-separated levels, $r>0$, $t\ge0$ and $v>0$,

```math
 \|{\bf1}_{N\ge m+r}e^{-itH}{\bf1}_{N\le m}\|
 \le \exp[-vr+\eta t\sinh(hv)]. \tag{1}
```

The same bound holds toward smaller $N$. It allows any degeneracies.

**Proof.** The imaginary part of $e^{vN}K e^{-vN}$ in the operator sense has norm at most $\eta\sinh(hv)$. For a unit vector $z$ the function
$$
 f(\theta)=\langle z,e^{i\theta N}K e^{-i\theta N}z\rangle
$$
is a real trigonometric polynomial of degree at most $h$ bounded by $\eta$ on the real axis. The odd part is $`\sin\theta\,P(\cos\theta)`$ with a real polynomial of degree at most $h-1$, by the sine recurrence. The even part stays real at $\theta=-iv$. Use the interpolation points $\theta_j=(j+1/2)\pi/h$, $j=0,\ldots,h-1$, and $x_j=\cos\theta_j$ in decreasing order. The Lagrange basis polynomials at $x>1$ have signs $(-1)^j$, and $|P(x_j)|\le\eta/\sin\theta_j$. The largest possible absolute interpolated value is therefore bounded by taking $P(x_j)=\eta(-1)^j/\sin\theta_j$. These are exactly the values of the polynomial representing $\eta\sin(h\theta)/\sin\theta$. At $x=\cosh v$ this gives $\eta\sinh(hv)/\sinh v$. Multiply by $\sinh v$ and take the supremum over $z$.

The squared norm of a vector evolving under the conjugated generator has derivative at most $2\eta\sinh(hv)$ times that squared norm. Integration gives growth of the norm by at most $e^{\eta t\sinh(hv)}$. Removing the weights on the two spectral projections supplies $e^{-vr}$. Replacing $N$ by $-N$ proves the other direction.

## 2. What this rules out

Use the reference of [Assembly](Assembly.md) and the rival differing by $`V=G(|n-2N|-a)_+`$ with $`0<a\le n`$. Initialize the source tracial and the reader independently. For any $`0<d<a/2`$ the mass starting outside $|N-n/2|\le d$ is at most $2e^{-2d^2/n}$. Condition on the remainder and purify. Formula (1) bounds the reference amplitude of reaching either exceptional tail. Integrating the effect of $V$ on that reference vector bounds every final measurement discrepancy at $t\le T$ by

```math
 \min\{1,\ 2e^{-2d^2/n}
 +2GnT\exp[-v(a/2-d)+\eta T\sinh(hv)]\}. \tag{2}
```

The bound uses a sum over the two tails. The discarded mass contributes only its initial probability. The rival may have unbounded interaction order in its own sign correction.

Suppose $\eta>0$ fixed, $a/n\to q_0>0$ and $`\limsup\eta T_n/n<q_0/(2h)`$. Take $d$ a sufficiently small positive fraction of $n$, then $v$ a sufficiently small positive constant since $\sinh(hv)/v\to h$. Both terms vanish exponentially. Thus any persistent contrast requires
$$
 \liminf \eta T_n/n\ge q_0/(2h).
$$
Indeed a subsequence below the bound would itself have vanishing contrast. In particular at sublinear time and fixed $h,\eta$ there are passing rivals with vanishing price per site, regardless of memory. Take successively smaller fixed $q_0$ and wait at each stage until its comparison and price errors are uniformly small. The constructive reader in [Assembly](Assembly.md) needs only $h=1$ in its coupling and can attain linear time for a prescribed accuracy, with a large constant. There is no claim that the coefficient $1/(2h)$ is optimal in that class.

This is a statement about propagation in a number grading. [Spread](Spread.md) separately bounds the cost of transport through a physical graph. [Pairs](Pairs.md) gives a strictly more specific deadline law with a disjoint contact pattern. None of the three deduces physical spacetime from the labels.
