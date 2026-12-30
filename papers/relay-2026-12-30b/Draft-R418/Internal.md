# Can a finite controller supply its own midpoint?

**Daniel John Murray · Bounded Observer · R418 · 30 December 2026 · Written construction**

[Guide](README.md) · [R417 comparison](../Draft-R417/Echo.md) · [Matrix implementation](internal.py) · [Results](internal.txt)

A static bias can remove the need for a midpoint. Can a physical controller also approximate the original switched comparison without anyone telling it when to switch? This construction uses a single time-independent Hamiltonian per candidate. The unknown spectrum enters only in the physical system term. We still require a timed final inspection.

## 1. Build the controller

Take an odd integer $n$ and clock positions $0,\ldots,n$. For desired total time $T$ couple positions $j-1,j$ with strength
$$
 b_j=\frac{\pi}{2T}\sqrt{j(n+1-j)} .
$$
Let $C$ be the resulting tridiagonal clock Hamiltonian. It is the sum of $n$ identical bit flips of strength $\pi/(2T)$ restricted to normalized equal superpositions of words of each Hamming weight. Counting the flips between successive weights gives $b_j$. From position zero the position at time $s$ is binomial with parameter $\sin^2(\pi s/(2T))$ and the terminal amplitude at $T$ is $(-i)^n$. This is an engineered perfect transfer chain. See [Christandl and collaborators](https://arxiv.org/abs/quant-ph/0309131).

Put the same unknown $H$ at every position. Use identity coupling on the system at each link except the central one, where the hopping in either direction multiplies the state by $R=I-2P$ for the known preparation $P$. All terms are static. Conjugate by a block unitary acting as identity on the left half and $R$ on the right half. This removes the link operation. The generator is now $C$ plus $H$ on the left and $RHR$ on the right. No control input contains the energy list. The coupling generally does not commute with bare $H$.

## 2. An explicit error guarantee

Compare with an ideal generator $C$ plus the same system Hamiltonian at all positions, changing from $H$ to $RHR$ exactly at $T/2$. Undoing the conjugation at the endpoint gives the desired action $e^{-iHT/2} R e^{-iHT/2}$ times the clock phase. Let $B=RHR-H$ and let $p(s)$ be the probability under the **ideal** clock of being on the wrong half at $s$. Then
$$
 p(s)=p(T-s)\le\sin^n(\pi s/T)\le
 e^{-n\pi^2(s-T/2)^2/(2T^2)} .
$$
For a binomial success probability $u\le1/2$, each term with at least $n/2$ successes is at most its binomial coefficient times $[u(1-u)]^{n/2}$. Summing proves the first bound on the first half and symmetry gives the other. The second follows by integrating $\tan x\ge x$ for $0\le x<\pi/2$.

Write $U$ for the real device in the conjugated frame, $V$ for the ideal propagator and $D(s)$ for the generator difference. The difference is $B$ on the wrong half before the midpoint and $-B$ on the wrong half after it. Duhamel expansion through one insertion, leaving the middle propagator in the remainder exact, gives

```math
 U(T,0)-V(T,0)=-i\int V(T,s)D(s)V(s,0)\,ds
 -\int_{0<r<s<T}V(T,s)D(s)U(s,r)D(r)V(r,0)\,dr\,ds.
```

Compress between clock positions $0,n$. In the second integral the norm bound is $`\|B\|^2\sqrt{p(s)p(r)}`$, because backward ideal transfer from the terminal position agrees with forward ideal transfer from launch up to phase. Half the square of the Gaussian integral bounds this contribution by $`2\|B\|^2T^2/(\pi n)`$.

In the first integral the clock factor is the common terminal phase times $\pm p(s)$. Pair times $s,T-s$ about the midpoint. The remaining system factor is $V_S(T,s)B V_S(s,0)$, continuous and Lipschitz with constant $`\|[H,B]\|`$ because on either side the derivative involves the same commutator with $B$. The paired difference costs at most $`2|s-T/2|\|[H,B]\|`$. Integrating gives the total endpoint operator error

```math
 \boxed{\frac{T^2}{n}\left(\frac{2\|[H,B]\|}{\pi^2}
                           +\frac{2\|B\|^2}{\pi}\right).}
```

A joint terminal-and-return probability differs from ideal by at most twice this quantity. This tests actual arrival. It does not discard trials where the clock missed its endpoint.

At $T=6\pi/5$ the amplitude guarantee for the two R417 lists is about $1541.92/n$. It is conservative. At 512 positions the computed joint probabilities are 0.02776 and 0.48077. The ideal values are 0.03232 and 0.56833. Small clocks can distort the comparison substantially. The [numerical calculation](internal.py) checks sparse propagation and compares the smaller clocks against dense diagonalization.

Growing the clock at fixed duration increases the largest coupling proportionally to $n/T$. A special starting position, the engineered interactions and a final inspection time remain supplied resources. This resolves the need for a separate midpoint trigger for this approximation, leaving the origin of that physical control open.
