[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R134/Device/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can one packet test both the price and the record?

**Daniel John Murray · R134 · Conditional finite experiment**

[Calculation](../../../../papers/signal-2026-12-25/Inside-R134/Device/check.py) · [Saved checks](../../../../papers/signal-2026-12-25/Inside-R134/Device/check.txt)

Two opposite writers can deliver the same readable memory for every phase of a localized packet. **The same launches measure their prices.** Two packet shapes undo the blur exactly. Conservation still permits unequal prices.

## The writer

Label $x+ju$ by $j$ for $-7\le j\le7$. Matched labels $|\bar j\rangle=|j\rangle_T|j\rangle_S$ have target charge $f_j\in[0,B]$ and supply charge $B-f_j$. Let $U$ advance matched labels cyclically by one and fix unmatched pairs. This unitary preserves total charge. Assume coherent control inside the shell and a source whose phase setting is hidden from the receiver. Prepare

```math
|\psi\rangle=\sqrt p\, e^{i\theta}|\bar0\rangle+
\sqrt{(1-p)/2}(|\overline{-4}\rangle+|\bar4\rangle),
\qquad p\in\{6/7,1/7\}.
```

For orientation $s=\pm1$ write

$$
\tfrac12|0\rangle_M U^{3s}|\psi\rangle+
\tfrac{\sqrt3}{2}|1\rangle_M U^{-s}|\psi\rangle.
$$

Mean displacement is zero. No occupied branch wraps. The paths meet at $3s,-s$. Each contributes a cross term of magnitude $\sqrt{3p(1-p)/32}=3/28$, one with phase $\theta$, the other with $-\theta$. Both orientations and both shapes therefore give the same pointer state

```math
\rho_M(\theta)=\begin{pmatrix}1/4&(3/14)\cos\theta\\(3/14)\cos\theta&3/4\end{pmatrix}.
```

Measuring in the sum and difference basis gives plus with probability $1/2+(3/14)\cos\theta$. For any pair of phases this basis diagonalizes the difference of the states. An effect can extract at most the positive eigenvalue since its diagonal entries lie in $[0,1]$. Thus the optimal equal-prior pointer success is $1/2+(3/28)|\cos\theta_1-\cos\theta_2|$, giving $5/7$ for $0,\pi$ on nonorthogonal inputs. Equal cosines remain indistinguishable. A sharp site alone gives no phase signal.

The site projection commutes with the pointer read. Retaining the site alongside this fixed readout leaves its discrimination unchanged because both interference contributions have the same sign for a given difference of cosines. Changing the pointer basis conditionally on the label could answer a different question. Full coherent access to the source and supply is outside the test.

## The price

Let $C_s(p)$ be the mean target charge increase from the prepared packet. On sharp input $j$ the difference between the two weighted output charges is

$$
D_j=(f_{j+3}-3f_{j+1}+3f_{j-1}-f_{j-3})/4.
$$

The charge is diagonal, so $L_p=C_+(p)-C_-(p)$ satisfies

$$
L_p=pD_0+(1-p)(D_4+D_{-4})/2,\qquad
D_0=(6L_{6/7}-L_{1/7})/5.
$$

Equal fees for equal records in these two comparisons force a zero third difference on four output points spaced by $2u$. A simultaneous error $e$ per difference costs $7e/5$ on $D_0$. The guard requires all fifteen labels.

**If only strict superiority counts**, add a third idle pointer label with probability $r$ and scale the two active probabilities by $1-r$. The idle sites $0,\pm4$ are disjoint from the active sites. The memory is the scaled active block plus the idle scalar. Both the discrimination advantage over guessing and the writing charge scale by $1-r$. For $`0<r<1/2`$ compare one orientation at $r$ with the other at $2r$, then reverse the roles. The former is strictly better for every pair of distinct cosines. Requiring the better record to cost at least as much, with equal auxiliary costs, gives

$$
(1-r)C_+\ge(1-2r)C_-,\qquad (1-r)C_-\ge(1-2r)C_+.
$$

Letting $r$ decrease to zero forces equality. At finite $r$ rearrangement gives $|L_p|\le [r(C_++C_-)+2b]/(2-3r)$ with additive slack $b$ allowed in each comparison. The strict route needs a tunable third label. The binary route assumes equality of fees for identical records.

## Pay for controls and keep the waste

Start at matched site zero. Use seven ticks. Prepare the packet, prepare a degenerate three-level pointer, perform three controlled unit steps, rotate the active pointer basis, then archive. The short branch moves on the first step alone with opposite sign to the long branch. Idle never moves. Settings reside in an inaccessible degenerate program register. Each tick transfers one charge unit from a fresh battery token into an empty spent register by a swap. A degenerate cyclic clock can advance one label while applying each prescribed unitary, a unitary permutation of clock sectors. The read occurs at tick seven. This supplies controls explicitly as assumptions.

Give one archive cell a blank of zero charge and 45 occupied words each of charge one. With an additional occupied token transfer the pointer and copy the site by swapping

$$
|m,\bar j,\mathrm{blank},1\rangle\longleftrightarrow|0,\bar j,(m,j),0\rangle.
$$

These disjoint swaps preserve charge and reset the pointer. The archive is retained. Measuring its words gives the joint statistics. The total mean draw from the matched supply and battery is $\langle f\rangle_{\rm in}-f_0+(1-r)C_s(p)+8$. All of it reappears in the target, spent register and archive. Preparation costs cancel between orientations at fixed shape. This is one specified gross draw. Net change of the entire closed system is always zero. Additional asymmetric control expenses can mimic a fee difference and must be bounded independently. There is no erasure, indefinitely renewable blank, optimal gate price or thermodynamic claim here.

## Reading the charge

A calibrated affine meter can read mean target charge on these same runs. A degenerate bit rotated conditionally on target level $j$ to click with probability $f_j/B$ suffices for $B>0$. This assumes access to the target. An unknown increasing response on individual draws cannot in general compare means.

There is a second option for the binary writes. Retain each matched pair after the archive read. The output probabilities at sites $s(3,-1,7,-5)$ are respectively $(15,37,1,3)/56$ for $p=6/7$ and $(20,12,6,18)/56$ for $p=1/7$, by summing the two branch contributions. With four independent launches per orientation at the higher central weight, ask whether both arms have one $3s$ and three $-s$ labels. This happens with probability $[4(15/56)(37/56)^3]^2>0.095$. Seventy independent blocks miss with probability below 0.001.

For a qualifying block swap targets alone between the two four-pair boxes. One box now holds the plus targets and minus supplies, with total $4B+4D_0$. The other has $4B-4D_0$. The swap preserves global charge. A common strictly increasing local meter therefore detects the sign in its mean response.

To compare the actual $L_p$ instead, collect 448 independent outputs for each of the four shape and orientation combinations. Take the first available copies in each category up to the exact 56-copy proportions above. For a quota $k$ the shortage probability is $`P(\mathrm{Bin}(448,k/56)<k)`$. Summing over all sixteen quotas gives less than 0.000625. Exchanging targets now gives local totals $56B\pm56L_p$. Both schemes require addressable matched labels, separate boxes and stable meter access. Control the permutations by archived labels, keep the selection flags, and pad the comparison operations and meter archives to the same budget on both sides. Shortage means no charge comparison. Keep **every** pointer outcome in the discrimination estimate. The shortage bound gives no sampling precision for a meter with unknown gain.

## A finite failure

Take $B=1200$, $f_j=16+16j^2+j^3$. The two packet shapes both give $C_+=54$ and $C_-=42$. The mirror contrast is 12 and the four-pair totals are 4848 and 4752. The memory states agree exactly. With idle probability $1/16$ on minus and $1/8$ on plus, minus gives success $157/224$ against $11/16$ for plus. Its writing fee is $315/8$ against $189/4$. The common launch expense and eight battery units leave the ordering intact. The proposed price rule can fail even on a finite charge-conserving apparatus.

Run **python -B check.py**. The script uses rational arithmetic for interference weights, all fifteen charge-table basis vectors, finite bank bounds and the counterexample. The control implementation and measurement arguments are written mathematics. No physical test was performed.
