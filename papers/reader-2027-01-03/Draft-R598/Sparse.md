# One frequency hears the total

**R598 · A finite spatial converse, an implementation and a small decoder test**

[Many strings](Many.md) · [Rate theorem](Rate.md) · [Constants](frame.txt) · [Small simulation](small.py) · [Results](small.txt)

The [general lower rate](Rate.md) uses the homogeneous packet. Is there a way to see a cost from a nonzero frequency alone? Yes, for a spaced set of changeable blocks. A wave phased identically at all of them responds to the same total as the uniform motion.

## 1. A sparse array with a small phase bias

Use $N=10^6r$ cells, $M=N/40$, and the same two four-level strings from [Many](Many.md),
$$
 A=(6626,1220,6626,0),\qquad B'=(6622,1229,6622,0),\qquad \delta=B'-A.
$$
Levels here are integers in units $`h_*=17.56406/3200000`$. Start with $(-1)^j A$ at every position $8j$ and zeros in the intervening four slots. This fixed pattern has period 16 and zero mean. Its first possible wave number is 62.5, above the admitted band. The filler is essential to this particular construction and consumes material.

Only the blocks beginning at $40i$ change. The old value there is $(-1)^i A$. Use $A,B'$ for bit 0 or 1 when $i$ is even and $-B',-A$ when odd. Write $a_i=(-1)^i$, $t_i=s_i-1/2$. The change from the fixed pattern is exactly
$$
 \delta(t_i+a_i/2).
$$
Thus the large physical levels do not supply a large phase in the retained bands. The total is $`x=h_* n`$ with $n=\sum t_i$. The only varying entries are the original permitted levels.

In $[4,32]\cup[2,2.001)$ the magnitude of the block difference multiplier at $\theta=2\pi l/1000$ is $9-8\cos\theta\in[1,1.162)$. In the Fourier basis of the $M$ actuators each signed physical wave number adds to the eigenvalues of $H$ and $B$ in [Many](Many.md)

```math
 \frac{h_*^2}{40}(9-8\cos\theta)^2 W_l^2(C_{j,l},\Lambda_{j,l}).
```

Group the original Fourier indices modulo $M$. Each residue receives at most two positive and two negative frequencies because the repetition spacing is 25 in wave number and the interval from 2 to 32 has length 30. The [checked caps](frame.py) give $`\|H\|<0.0131,\ \|B\|<0.000314`$. The mean eigenvalue of $H$ is below 0.0075 by the signed frequency count $56004r$ and $N=40M$. The alternating vector is an eigenvector of $B$, so expanding $(t+a/2)^TB(t+a/2)$ gives the required $q a^T t$ with $`|q|\le\|B\|`$. Its constant term cancels. The displacement difference depends only on $s-s'$.

For $N\ge10^7$ the general common decoder in [Many](Many.md) therefore applies. For $N\ge4\cdot10^9$, using $d=.74$ and $M=N/40$, the [combined nominal entanglement infidelity](charge.txt) is below $445000000/N$.

## 2. A finite converse independent of the arrangement within a total

At $l=25$ the phase at every active block is one. The fixed pattern contributes zero and the alternating correction has zero sum. The Fourier amplitude is thus the block multiplier times $x$. This wave is present for every $N=10^6r$. The [calculated bound](broad.txt) gives $W_{25}^2 C_{j,25}>105000000$ for all six inputs. In the independent isotropic spatial channel, tracing this frequency supplies the factor
$$
 |\langle e(x'),e(x)\rangle|\le
 e^{-210000000(x-x')^2/N}.
$$
Apply the projection inequality of [Rate](Rate.md) to this single inaccessible factor. Other modes, arbitrary extra noise after the write and the uncut homogeneous packet can be placed on the decoder side for this inequality. Any isometric encoding within these actuators and their prescribed total, even a superposition over all arrangements, and any trace-preserving recovery satisfy

```math
 1-F_e \ge
 \begin{cases}
 252000/(N+2540000)&\text{nominal populations},\\
 1260000/(N+2540000)&\text{half on each extreme}.
 \end{cases}
```

These are conservative rational bounds from [frame.py](frame.py). They establish a matching order using a spatial mode by itself. If $l=25$ is excluded, or if other blocks can vary, this particular proof no longer applies. The general homogeneous bound remains available under its own assumptions.

## 3. A direct computation, with no fitted decoder

The [small test](small.py) uses eight bits, explicitly builds all 256 physical strings of length 320 and checks their Fourier amplitudes against the reduced formula. It samples the continuous responses at $l=1000 k/320$ for $2\le k\le10$. This defines a reduced channel test. A 320-site ring does not meet the global R597 length requirement. The states tested are five equally weighted logical integers from $-2$ through 2. The 31-node spectrum only supplies the local building blocks. These integers serve as a test of the sector operations, separate from identifying the six gases.

For each pair of neighboring weights toward the central weight four, build the zero-one matrix for changing one bit. Its polar isometry is computed by singular value decomposition. Use the very same maps for every gas input. For each pair of sectors, contract the physical channel on the two uniform sums with the transported sector maps and trace the common remaining space. A second test uses the first single string in each sector, nesting their ones. Both tests remove the ideal uniform phase and use the spatial model only.

| Check across six inputs | Squared reference overlap |
|---|---:|
| Fixed nested strings, direct inverse | 0.99950042 to 0.99950046 |
| Coherent sector decoder | 0.99983001 to 0.99983002 |
| Ceiling from the actual $l=25$ attenuation | 0.99983372 to 0.99983374 |

The recovered fidelity is within four parts per million of the ceiling in this small test. This is a numerical result for five nearby totals. The large-system proof does not assume such agreement. The [transcript](small.txt) also records the 54 forward-response comparisons and a zero-noise identity test.
