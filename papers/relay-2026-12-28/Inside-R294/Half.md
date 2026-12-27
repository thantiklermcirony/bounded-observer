# A four-position clock cannot always hide the halfway visit

Daniel John Murray · Bounded Observer · R294 · 27 December 2026 UTC

[Guide](README.md) · [Imperfect ticks](Error.md) · [More positions](Bands.md) · [Matrix checks](half.py) · [Results](half.txt)

A clock goes from position zero to one in one tick. Why would anyone look for it at position two halfway there? Because when **all four starting positions** have to advance by one, the square root of that tick is constrained. At limited spectral width it must leave some probability at the opposite position. This conclusion needs no forbidden links.

## What is observed

The whole finite Hilbert space splits into four positions of equal dimension $d$. Write $P_j$ for their projectors. Use the same time-independent Hermitian generator $K=HT/\hbar$ throughout a tick of duration $T$ and write $B$ for an upper bound on its spectral width in radians. Every input advances one position under $W=e^{-iK}$ in this paper. [The next paper](Error.md) relaxes that assumption.

Choose a position uniformly and prepare the maximally mixed internal state there. At half a tick, ask whether the position is the opposite one in the cyclic order. The probability is

```math
 r=\frac1{4d}\sum_j \|P_{j+2}e^{-iK/2}P_j\|_F^2.
```

Use separate runs for full and half times. The intervening measurement would change a full run. No Euclidean distance, direction in space or spatial coupling rule enters this definition.

**Threshold.** If $B<7\pi/2$ then

$$
 \boxed{r\ge r_0=(4-2\sqrt2)/16=0.07322330\ldots}.
$$

Consecutive lifted energies attain the bound whenever the specified tick is feasible at this budget. With eight states at $B=7\pi/2$ a perfect tick can give $r=0$. With only one internal state per position the bound survives every width. This is a probability at one specified time. It need not measure a direct link in the generator.

## Resolving one lap

Let the link unitaries be the restrictions of $W$ from each position to its successor. Their ordered product on position zero is the lap. Its eigenvalues are $e^{-i\phi}$ with multiplicities $d_\phi$. Transport each eigenbasis around the cycle using the links, distributing its phase evenly. This changes basis separately in each position. In sector $\phi$ the tick is a plain shift times $e^{-i\phi/4}$ with $d_\phi$ unchanged internal labels. The positions and observed probabilities are unaffected.

Since $K$ commutes with $W$ and $W^4$, its Fourier blocks in each such sector have the form

$$
 K_j=(\phi/4+j\pi/2)I+2\pi D_j,\qquad j=0,1,2,3,
$$

where each $D_j$ is Hermitian with integer spectrum. There is no reason for different $D_j$ to commute. At half a tick define the Hermitian involutions $F_j=e^{-i\pi D_j}$. The opposite amplitude in that sector is a common phase times $S/4$, with

$$
 S=F_0-e^{-i\pi/4}F_1-iF_2+e^{i\pi/4}F_3.
$$

Use $\tau$ for trace divided by the sector multiplicity. Taking the real and imaginary parts as Hermitian matrices and using cyclicity gives

```math
 16r_\phi=\tau(S^\dagger S)=4-\sqrt2\,\tau[F_0(F_1-F_3)+F_2(F_1+F_3)].
```

This is an internal matrix identity. There is no assumption of separate observers measuring commuting subsystems.

## Why one scalar block changes the answer

If $F_0=I$, the trace in brackets is

$$
 \tau[(I+F_2)F_1+(I-F_2)(-F_3)]\le 2.
$$

Both coefficients are positive and each signed involution is at most the identity. Flipping every sign handles $F_0=-I$. Reindexing cyclically changes the common phase and possibly individual signs when passing the cut. Equivalently collect coefficients of the other two involutions in the trace formula. Any scalar sign gives the same bound.

In each sector choose its lowest energy as the first lift, reindexing the Fourier blocks if necessary. Their lowest possible energies relative to that level are $0,\pi/2,\pi,3\pi/2$. Having both signs in the last block requires at least $3\pi/2+2\pi=7\pi/2$. Below that range its sign is scalar. This proves the threshold. Taking every $D_j=0$ gives equality.

## What remains at arbitrarily high energy

For Hermitian involutions $F_1,F_3$ set $V=F_1F_3$. The bracket trace before normalizing is bounded by the sum of the trace norms of $F_1-F_3$ and $F_1+F_3$. Their squares are $2I\mp(V+V^\dagger)$. Each eigenvalue $e^{i\theta}$ of $V$ contributes at most

$$
 \sqrt{2-2\cos\theta}+\sqrt{2+2\cos\theta}\le2\sqrt2.
$$

For a real eigenvalue the sum is 2. Conjugation by $F_1$ takes $V$ to its adjoint. Thus nonreal eigenvalues come in pairs. Odd multiplicity costs at least one real eigenvalue. Each such unpaired internal dimension contributes at least $r_0/d$ to the total probability.

For two dimensions use the real Pauli matrices $X,Z$. Take

$$
 F_1=Z,\qquad F_3=X,\qquad F_0=(Z-X)/\sqrt2,\qquad F_2=(Z+X)/\sqrt2 .
$$

Anticommutation makes all four involutions. Then $S=0$. Set $D_j=(I-F_j)/2$. The full tick is unchanged and the width is exactly $7\pi/2$. This example has a nonzero direct opposite coupling. Destructive interference at half a tick can conceal it. The [calculation](half.txt) includes that coefficient.

## Exact answer for any prescribed links

Write $A$ for the length in radians of a shortest circular arc containing all lap phases. A solution exists at width budget $B$ exactly when $4B\ge6\pi+A$. Each sector needs at least $3\pi/2$ to contain four residues. Its minimum multiplied by four represents its lap phase modulo $2\pi$. Packing all minima therefore needs the extra arc. Lifting the phases into that arc and using four consecutive energies in every sector suffices.

For a feasible budget give phase $\phi$ weight $2\lfloor d_\phi/2\rfloor$. Let $M(w)$ be the greatest total weight in a closed circular arc of length $w$. Count zero for negative length and every phase for $w\ge2\pi$. Then

$$
 \boxed{r_{\min}(B)=r_0\left(1-\frac{M(4B-14\pi)}d\right)} .
$$

Indeed sectors spanning at least $7\pi/2$ have minima confined to the first $B-7\pi/2$ of the energy band. Multiplying by four places their phases in the stated arc. Other sectors pay the full floor, and unpaired dimensions always do.

For equality when the arc length is nonnegative, start the energy lifts at the left end of a maximizing arc divided by four. Inside the arc use the two-dimensional construction on all pairs. On every remaining dimension take four consecutive lifts. The remaining phase offsets fit in a single turn divided by four and these narrower spectra fit easily. For negative length use the feasibility construction. Undo the position-wise basis changes to obtain the original links.

For the reversible marker of R293 the two lap phases of the symmetric implementation are separated by $`\alpha=\arccos(\mathrm{Re}\, z)`$ and have equal even multiplicity when distinct. At a perfect copy $\alpha=\pi/2$. With unrestricted internal couplings the least halfway probability is $r_0$ below $7\pi/2$, $r_0/2$ from there up to $29\pi/8$, then zero. This optimizes generators for the same tick. Forbidding the opposite block of the generator adds a separate restriction.
