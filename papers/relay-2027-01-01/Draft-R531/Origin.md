# The same final evidence can tell three different histories

**R531 · A limit on the explanation of a shared fact**  
[Enumerate the histories](origin.py) · [What three readers certify](Quantum.md)

Let an event $U$ be uniform on the $N=2^n$ words. For every label $x$ prepare a fixed state $T_x$ of readers and verifier that passes perfectly, for instance three copies of $x$ with positive anchors and the star state $\psi_x$.

| Mechanism | What the readers hold | Chance of matching the event |
|---|---|---:|
| An accurate record | $X=U$ | $1$ |
| Independent programming | $X$ is uniform and independent of $U$ | $1/N$ |
| A systematic change | $X=U+d$ for a fixed $d\ne0$ | $0$ |

The entire terminal state accessible to the four systems is identical in all three cases, $\sum_x T_x/N$. All joint measurements on it have identical distributions, even with perfect access and unlimited computation. This also applies to independent repetitions. Mixtures of the first and third mechanisms realize every correspondence rate in $[0,1]$. There is no nontrivial general lower **or upper** bound on accuracy from that evidence.

## A change in the question

Use an independent source after device preparation, let it write $U$, then remove it. Keep one separate reference. For a uniform nonzero binary mask $H$, retain $H$ and the sign of $H\cdot U$. Hide the audit choice from writer and readers, and require the decoded $X$ to be fixed independently of $H$ given $U$. Open the reference only after readout. Every nonzero difference has exactly $N/2$ masks giving a different sign, paired by toggling a differing bit. Zero is never one of those masks. Thus

```math
\Pr(X\ne U)=2(1-1/N)\,\Pr(H\cdot X\ne H\cdot U).
```

For a cheaper reference, keep a uniform coordinate $J$ and its bit. This costs $2n$ classical states. The mismatch probability equals mean Hamming distance divided by $n$, so $\Pr(X\ne U)\le n\Pr(X_J\ne U_J)$. A systematic one-bit change attains equality. In the noisy case decide on one decoded $X$ in advance, count disagreement among readers separately and add its probability for a joint error bound. Keep disagreement trials.

These tests require a reference route with its own physical storage, a known bit convention, correct trial matching and exclusion of signals around the claimed delay. They assess correspondence to a controlled intervention. A writer that learns the selected coordinate can preserve just that bit and pass the cheaper test. An uncontrolled change of coding convention can look exactly like a systematic error. No final comparison can establish the causal isolation of its own apparatus.

For any proposed derivation of spacetime, dynamics or an observer, specify which histories are experimentally identical at the proposed boundary. Then exhibit the smallest extra comparison that separates them, including the cost of making and keeping that comparison.
