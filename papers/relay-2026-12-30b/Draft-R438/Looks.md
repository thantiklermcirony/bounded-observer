# One visitor or a queue of visitors?

**Daniel John Murray · Bounded Observer R438 · Written comparison for review**

[Guide](README.md) · [Model and lower bounds](Main.md) · [Integer certificate](clock.py) · [Output](clock.txt) · [Prior work](Context.md)

Take a quiet launch line spanned by a unit vector $x$, and all remaining directions red. Require first red with certainty. Compare two promises for the **same** autonomous unitary.

1. Choose any one tick up to $N$, leave the device alone until then and see red with probability at least $1-\eta$.
2. Inspect every tick through $N$, obtaining red throughout with probability at least $1-\eta$.

For every fixed $0<\eta<1$ the minimum total dimension grows as $\Theta(\log N)$ for the first promise and $\Theta(N)$ for the second. In the exact case $\eta=0$ both require $N+1$ dimensions. With a pure launch the corresponding initial entropy deficits at fixed nonzero error grow as $\log_2\log N+O_\eta(1)$ and $\log_2 N+O_\eta(1)$ respectively.

## First red and a single later look

Choose $m$ independent uniform phases on the circle. Include each eigenvalue $z_a$ and its opposite $-z_a$ in a diagonal unitary of dimension $2m$. Launch in the uniform superposition of the eigenbasis. Odd ticks give zero quiet amplitude. At each even tick $j>0$ the amplitude is $m^{-1}\sum_a z_a^j$ with independent uniform terms. Applying the bounded-variable tail inequality to each real and imaginary part gives
$$
 \Pr(|\langle x,U^j x\rangle|^2>\epsilon)
 \le4\exp(-m\epsilon/4).
$$
Indeed each component is in $[-1,1]$ with mean zero. Its exponential moment is at most $\cosh t\le e^{t^2/2}$ by convexity, and one component must exceed $\sqrt{\epsilon/2}$ in magnitude. A union bound shows that $m>4\ln(4N)/\epsilon$ suffices for existence of a **fixed** device meeting every one-look requirement with error $\epsilon$. No randomness is required during operation. A first-tick read is harmless because the outcome is certain.

Conversely let $D$ be the total dimension. Choose an integer $L\ge5$ with $\cos^2(2\pi/L)>\eta$. Remove one common eigenphase. Partition the remaining $D-1$ phases into $L$ equal arcs each. Of the $L^{D-1}+1$ phase tuples at times zero through $L^{D-1}$ two must occupy the same cell. At their positive difference all relative phases are within $2\pi/L$ of zero, giving squared return amplitude at least $\cos^2(2\pi/L)$. Thus $`N<L^{D-1}`$. This bound counts total dimension, even if additional quiet directions are allowed. Exact single-look retention forces all $U^j x$ for $1\le j\le N$ to lie in red, so [the orthogonality proof](Main.md) applies.

## Inspecting every tick

By [the monitored bound](Main.md), $D\ge1+N(1-\eta)$. A cyclic shift of $N+1$ basis states works exactly. A quiet line followed by $N$ orthogonal red positions retains its warning until it returns to the launch line.

For an intermediate contract permit up to $k$ distinct looks in any schedule. A sufficient dimension is $`O(\min\{N+1,k\ln(4N)/\eta\})`$. Use the exact shift or the phase construction with $\epsilon=\eta/(4k)$. For a fixed list of times, pull the red projections back to time zero, obtaining $P_i$. Write $x_0=x$, $x_i=P_ix_{i-1}$, $b_i=x_{i-1}-x_i$. The joint failure probability $`F=1-\|x_k\|^2`$ equals $`\sum_i\|b_i\|^2`$. Also

```math
 F\le2\mathrm{Re}\,\langle x,x-x_k\rangle
 \le 2\sum_i\|(I-P_i)x\|\|b_i\|\le2\sqrt{k\epsilon F} .
```

Thus $F\le4k\epsilon$, the [quantum union bound of Gao](https://arxiv.org/abs/1410.5688). The all-red path fixes the times even for an adaptive deterministic choice based only on these bits. Randomized schedules independent of the device follow by conditioning. The first $k$ consecutive reads and the one-look lower bounds both apply. No claim of a sharp intermediate scaling is made.

## A finite separation that can be checked without a simulation of the measurements

For $N=65535$ take $m=256$ pairs with $z_a=\exp(2\pi i l_a/65536)$. The reproducible integer labels are chosen in [clock.py](clock.py). Even ticks give the 32,767 nonconstant Fourier averages on a grid of length 32,768. For **all** of these the squared amplitude is below $0.039204$. At tick 21,612 it exceeds $0.038809$. All odd ticks have zero quiet probability.

The certificate starts at cosine zero for $\pi/2$ and uses thirteen half-angle steps with outward integer square-root bounds at scale $S=2^{60}$. The resulting approximate root differs by at most $e/S$, with $e$ the sum of both coordinate interval widths in integer units. Each multiply adds at most $(2e+2)/S$ to the complex error because the running approximate magnitude is checked to be at most two and the exact root has modulus one. Rounding to grid $2^{34}$ adds at most two grid units. The total error bound is less than $10^{-6}$, also after averaging any selected entries. Integer sums fit signed 64 bits and the final squares use arbitrary-precision integers. The script brackets the maximum amplitude between $0.197$ and $0.198$ with the error already charged.

| What the observer does | Rigorous consequence for this device |
|---|---|
| Look once at any chosen tick from 1 to 65,535 | More than 96.0796% chance of seeing red |
| Check every tick, requiring red throughout | At most $511/65535$, less than 0.8% chance of success |
| Leave it alone until tick 65,536 | Return to quiet with certainty |

For 95% joint retention any such device needs at least 62,260 total dimensions. The one-look device uses 512. This compares two experimental contracts. The second probability concerns an uninterrupted sequence of red readings. It is not the chance of red on the final tick after earlier failures.
