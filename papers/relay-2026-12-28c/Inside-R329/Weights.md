# Two clocks that agree at every tick

**R329 · Daniel John Murray · Finite interpolation theorem for review**

[Lean source](Weights.lean) · [Compiler report](Weights-log.txt)

Two three-state clocks follow the same unitary at every whole tick. Their displayed word is 012. Halfway between zero and one, a single read gives

| Choice of continuous motion | Read 0 | Read 1 | Read 2 |
|---|---:|---:|---:|
| Centered frequencies | 4/9 | 4/9 | 1/9 |
| Middle frequency raised by one turn per tick | 0 | 0 | 1 |

With equal prior chances, guess the second clock on reading 2 and the first otherwise. This rule succeeds with probability $17/18$. It needs an independently available half-tick comparison. Whole-tick access alone cannot implement that comparison.

## 1. What the interpolation assumes

Consider a normalized pure launch evolving unitarily without intervening measurements. Use radians per tick for the eigenfrequencies of the generator. Assume its occupied spectrum, after an irrelevant common shift, consists of the following $p$ nodes, with $p\ge1$ and indices starting at zero.

```math
 \theta_\ell=\frac{(2\ell+1-p)\pi}{p},\qquad 0\le\ell<p.
```

Assume the first $p$ translates of the launch are orthonormal. To read a word $w_0,\ldots,w_{p-1}$, assign each translate to the projector for its symbol. Thus on this span the projectors act diagonally. Merely knowing the outcome frequencies of one imperfect detector would supply less information.

The choice of the centered branch is a premise of this calculation. A separate argument must justify any selection by minimum variance. A common shift changes only the phases of the translates and their expansion coefficients, leaving the reading probabilities unchanged. The nodes have common $`p`$th phase power $(-1)^{p-1}$. In particular an even period can return the state vector with a minus sign.

## 2. Coefficients are forced once the branch is fixed

Put $z_\ell=e^{i\theta_\ell}$. Orthogonality against the launch implies that the spectral masses $b_\ell$ obey $\sum_\ell z_\ell^j b_\ell=\delta_{j0}$ for $`0\le j<p`$, after conjugating the overlap. The geometric sum of $(\bar z_k z_\ell)^j$ over those $p$ indices is $p$ for equal nodes and zero otherwise. Hence every mass is $1/p$. This argument combines the entire occupied vector in each eigenspace.

In each occupied eigenspace, the state at time $s$ differs from the launch by $a_\ell=e^{-is\theta_\ell}$. Writing it as a linear combination of the integer-time states therefore amounts to solving

$$
 \sum_{j=0}^{p-1}\bar z_\ell^j c_j=a_\ell.
$$

The same geometric sum provides a right inverse. Equal finite dimensions make it the unique inverse. In particular,

$$
 c_j(s)=\frac1p\sum_{\ell=0}^{p-1} z_\ell^j a_\ell
       =\frac1p\sum_{\ell=0}^{p-1}e^{-i(s-j)\theta_\ell}.
$$

Its squared norm is $\sum_\ell |a_\ell|^2/p=1$. At each of the first $p$ samples the coefficients are the corresponding coordinate vector. For arbitrary real $s$, put $x=(j-s)\pi/p$. The phase sum is geometric with ratio $e^{2ix}$. Using $|e^{2ix}-1|^2=4\sin^2 x$ gives

```math
 |c_j(s)|^2=
 \begin{cases}
  \bigl(\sin(px)/(p\sin x)\bigr)^2 & \sin x\ne0,\\
  1 & \sin x=0 .
 \end{cases}
```

At a vanishing denominator every summand has the same phase, which resolves that case directly. The probability for letter $a$ is $\sum_{j:w_j=a}|c_j(s)|^2$. Orthogonal positions carrying the same letter contribute separate probabilities even when the letters repeat.

## 3. Where uniqueness ends

For three sites the centered frequencies are $-2\pi/3,0,2\pi/3$. At $s=1/2$ the coefficients are $(2/3,2/3,-1/3)$. Raise only the middle frequency to $2\pi$. Its phase at every integer is unchanged. At half a tick the middle spectral phase changes from $1$ to $-1$, subtracting $2/3$ from each coefficient. The result is $(0,0,-1)$, giving the second row of the table. Both choices use the same eigenbasis. The extra turn leaves the entire one-tick unitary unchanged on this space, so any sequence of interventions restricted to tick boundaries has identical statistics for the two candidates.

## 4. Formal scope

[Weights.lean](Weights.lean) contains 34 checked statements. Theorems `gram`, `reconstruct`, `unique`, `normalized` and `flat_masses` work for distinct unit phases with a common $`p`$th power. The centered nodes satisfy those conditions. `interpolation`, `total`, `sinc_sq`, `resonance` and `at_sample` check the transform, summed weights, sine quotient, exceptional case and integer samples. `lifted_tick`, `lifted_samples`, `half_weights` and `raised_weights` establish the explicit phase comparison and both rows of the table.

The translation from a Hamiltonian and a calibrated projective readout to these finite sums is the written argument above. The file does not derive a preferred Hamiltonian, a means of performing a fractional read inside the clock or an experimental result.
