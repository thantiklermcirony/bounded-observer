# The first assumption to try to break

**R577 · A failure of finite calibration and an exact repair**  
[Calculation](rangecheck.py) · [Results](rangecheck.txt) · [Finite observer](Five.md) · [Reference projection](Opposite.md)

The previous selections assume a known set of eight displacement marks. Is that assumption harmless? A longer-range walk can agree exactly with the reference on every quarter-turn setting, including as many derivatives as desired, preserve the same record, and have the same first step on the pilot at **all** twists. Yet a single intermediate setting gives return probabilities **0 and 0.728553391…**. This is an alternative model deliberately constructed to test the inference. It is not evidence that such long steps occur.

## 1. An alias that survives derivatives

Use the explicit $U(k)$ from [Partner](Partner.md). Allow a wider but finite integer range in the second mark. For a matrix $D(y)$ put

$$
 V(k)=U(k)\big(P_+\otimes I+P_-\otimes D(y)\big)
$$

with an untouched record identity. All such unitary completions have exactly the same complex launch for every plus input at every twist. Take an integer $n\ge1$, set $\theta=\pi/2^{n-1}$, and put

$$
 A=e^{4iyX},\quad
 D_1=A e^{-4iy(\cos\theta X+\sin\theta Y)},\qquad
 D_{j+1}=A D_j A^\dagger D_j^\dagger .
$$

These are unitary Fourier polynomials. The second mark range of $V$ is at most $1+8(2^n-1)$ by adding ranges. At every $y_0$ a multiple of $\pi/2$, both factors of $D_1$ are identity. Writing $h=y-y_0$, we have $D_j-I=O(h^j)$ by induction. Indeed $D_{j+1}-I=(AD_j-D_jA)A^\dagger D_j^\dagger$, and the commutator is unchanged on subtracting the identity from both inputs. Thus the whole symbol agrees through derivative order $n-1$, including mixed derivatives with the other coordinates. With $n\ge2$ even the first-order generators agree at every such twist.

But at $`y_*=3\pi/8`$, $A=-iX$ and $D_1=e^{i\theta Z}$. Conjugation by $A$ reverses $Z$, so each iteration multiplies the exponent by $-2$. Thus $`D_n(y_*)=-I`$ for every $n$. With that second-mark phase in both ticks on the three-ring, projection onto the original site **and internal launch** gives amplitude $`-(1-z)\sin^2(y_*)/2`$ when $`D_n(y_*)=zI`$, by multiplying the two steps and taking the Bell expectation. The reference has $z=1$, the example has $z=-1$. Their probability difference is

$$
 \sin^4(3\pi/8)=(3+2\sqrt2)/8 .
$$

All prescribed quarter-turn protocols see identical gates when marks are coupled only through their characters at those settings. Resolving the longer displacements directly, or addressing new mark labels individually, would give additional information. This example does not claim invisibility to those experiments. The intermediate setting defeats this family and is not a universal cure for aliasing.

For the [interactive plot](Nine.html), $n=1$ gives $D_1=e^{8iyX}$ and the Bell launch probability $\sin^4(y)\sin^4(4y)$ by taking the trace in the two spin lines. The [calculation](rangecheck.py) reconstructs all 361 plotted points from the matrices.

## 2. How much range information suffices?

Take homogeneous trigonometric-polynomial symbols on the three-torus, with maximum absolute exponent $R_j\ge1$ in coordinate $j$. Require unitarity at every character, the same full record algebra and the exact complex first step on the plus Bell pilot for all characters. These hypotheses are stronger than matching first-step probabilities on a finite grid.

**Theorem.** The completion necessarily has the above form with a unitary $D(k)$ whose maximum exponent in each coordinate is **at most $R_j-1$**. In a coherent comparison of $U$ and $V$ on a minus input with maximally mixed spin, the probability of the difference outcome is

```math
 p(k)=\tfrac18\|I-D(k)\|_{\mathrm{HS}}^2
      =\tfrac12-\tfrac14\mathrm{Re}\,\mathrm{tr}\,D(k).
```

Test this scalar on a product of equally spaced settings with $N_j\ge R_j$ per axis. Its grid mean equals the full uniform torus mean. Exact zero forces $V=U$ everywhere. If the mean is at most $e$, then at every twist

```math
 p(k)\le \min(1,R_1R_2R_3 e),\qquad
 \|V(k)-U(k)\|\le\sqrt{8p(k)} .
```

The unqualified zero test with this number of settings on each axis is sharp for these product grids.

**Proof.** The Bell pilot and conserved record imply equality on the entire plus spin space. Thus $U^\dagger V$ fixes that space pointwise and acts by a unitary polynomial $D(k)$ on its complement. On a minus input the two output branches contain $W_+ D$ and $W_- D$ up to signs and normalization. In coordinate $j$, let $M$ be a highest exponent of $D$. If $M+1>R_j$, stacking the two frequency $+1$ coefficients of $W_\pm$ must annihilate that leading coefficient. The stack has rank two on an open set of other angles. For the first coordinate take $y=\pi/2,z=0$, for the middle take $x=\pi/2,z=0$, and for the last take $x=0,y=\pi/2$. In each case the two blocks are the same rank-one Pauli projection before and after multiplication by an anticommuting Pauli, so their kernels differ. The coefficient vanishes on an open set and hence identically. Apply the same argument to the lowest frequency. This generalizes the R576 completion calculation.

Unitary cancellation makes $p$ linear in the trace of $D$ up to constants. Its degree is therefore at most $R_j-1$ in coordinate $j$. Averaging any translated grid with $N_j\ge R_j$ kills every nonconstant Fourier term. Nonnegativity proves the exact test. To bound the maximum, translate a grid of size $R_1R_2R_3$ to include the desired point. One value cannot exceed the sum of all its nonnegative entries. The operator norm is bounded by the Hilbert–Schmidt norm.

For sharpness on an axis with $`N_j<R_j`$ take $D=\exp(i N_j(k_j-k_{0j})Z)$, with $k_{0j}$ the grid offset. The whole symbol agrees on the grid but the hidden factor equals $-I$ halfway between consecutive settings. Its physical range is at most $N_j+1\le R_j$ there, and one on the other axes.

## 3. What a finite observer can actually conclude

The scalar comparison needs coherent access to both dynamics and a minus input. It is a stronger interface than the original one-port record. If a full comparison is available but the range is unknown, independent uniformly randomized twists still estimate the **mean** discrepancy. For example, $N$ independent trials with no difference outcome bound that mean above by $1-\alpha^{1/N}$ at one-sided confidence $1-\alpha$. The fraction of twists where $p(k)\ge t$ is then at most that upper bound divided by $t$ for $t>0$. Without a bandwidth assumption this argument supplies no pointwise ceiling below one. In this regime a useful target is a coverage guarantee on accessible settings, not a claim to have enumerated every microscopic law.
