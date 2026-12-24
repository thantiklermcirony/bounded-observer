[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Transit/Loop.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# One closing link turns the sign into an energy statistic

[Spatial device](README.md) · [Gravitating cell](../Root/README.md) · [Record statistics](../Copies/README.md) · [Seven-site check](../../../../papers/records-2026-12-25/Inside-R125/Transit/check.txt)

The sign independence of the mechanical response on an open path is exact. It also holds across devices that write **different amounts of information**. Adding one link can invalidate it.

## An open line with a variable comparator

Use the pure zero digit, the two sign inputs and the independent incident wave of the spatial device. At the source link use

```math
 U_g=(I-R)\otimes I+R\otimes(\cos\theta\,I-i\sin\theta\,X).
```

Each later active reporter still flips if the digit is one. For a completed passage, trace out the digit. With $F$ the flip of all active reporters, the two bank laws are

```math
 \rho_+=\rho,\qquad
 \rho_-=\cos^2\theta\,\rho+\sin^2\theta\,F\rho F^\dagger.
```

For a partial traversal replace $F$ by the position-dependent prefix. The formula follows by orthogonality of the two digit states. At $\theta=\pi/2$ the comparator differs from the original controlled flip by a phase on minus. This is immaterial to these two pointer laws. It need not be immaterial to an interference experiment.

The same material protocol can be run at every $\theta$ and with any subset of active reporters. Every position, material, complete bond energy or physical current operator is taken by its corresponding change of frame to the same operator tensored with identity on the internal labels. On the launch space all frame changes are identity. Therefore any common adaptive protocol built from these operators has exactly the same transcript probabilities. Indeed each instrument branch, including external probe memories, becomes the same operator in its device's frame. Products along a transcript preserve this property. Branch norms after tracing agree. This includes probes of noncommuting bonds and feedback, provided they use this same physical coupling rule. A probe of the digit, a pointer, or bare positional phase coherence is outside that rule.

The bank law agrees at completed passage with the two-product mixture at the endpoint of the [homogeneous reader](../Root/README.md) for a product bank and the same angle. Resources differ. The spatial device uses a prepared digit, packet and local sequence. The homogeneous example uses a different generator, helper state and timing law. Equal reduced probabilities do not identify those realizations.

## When the calibration theorem applies

A joint terminal query may include the binary effect $X_{\rm position}\ge d$, commuting with all pointer effects. Conditional on this event the complete bank law above holds exactly, even in the moving model. This query is extra access. The write probability is independent of the sign and of the initial bank distribution. Ignoring the event changes the full output by trace distance at most the incomplete probability $\epsilon$.

For example take 16 active sites, ending at $d=8192$, a full reversal and the [16-reader preparations](../Copies/README.md). The four-reader construction with a sure strict majority after a complete write has unconditional majority-failure probability at most $\epsilon$. A preparation satisfying the five-reader calibration on the **completed** correct-bit law has failure probability at least $(1-\epsilon)/9360$ without conditioning, by counting the completed cases alone. The gap survives the example's $\epsilon<3.3\times10^{-7}$. Exact independence of the unconditioned delivered subsets does not follow. These comparisons require the ready-state correlations specified by the separate calibration theorem.

## Closing the path

For a different experiment, use the original controlled flip, a fixed uniform chain of $M\ge3$ sites, and an identity gate from $M$ back to $1$. Remove the two Dirichlet endpoint terms and replace them by the closing bond. There is one head localized initially at site one in the pure zero digit, and at least one active reporter in a bank diagonal in the computational basis. There is no incoming broad packet in this test.

Any gate assignment on a tree can be removed by choosing the site frames successively along the unique paths from the root. On a cycle the same construction removes every link except the seam, where the residual gate is the ordered product $W$ around the loop. A consistent change of basis eliminating all links exists exactly when $W=I$, since the frame at the starting point must be single-valued.

In each source sector write $C_F=|0\rangle\langle0|\otimes I+|1\rangle\langle1|\otimes F$. With the source link before the active reporters in the forward direction,
$$
 W_+=C_F,\qquad W_-=C_F(X\otimes I).
$$
The plus input is fixed by $W_+$. In the minus sector $W_-^2=I\otimes F$ and $W_-^4=I$. The first and third powers have expectation zero on the input by the digit flip. The second power has expectation zero because $\mathrm{Tr}(\rho F)=0$ for a diagonal bank. These facts hold even when all pointers are maximally mixed.

The kinetic Hamiltonian on the cycle is the sum of positive bonds. Zero energy requires every neighboring amplitude to equal the previous amplitude transported by its gate. Thus the zero eigenspace consists of parallel sections obtained from $W$-fixed vectors. A normalized such section has weight $1/M$ at the launch site. The projection onto the fixed vectors of $W_-$ is $(I+W_-+W_-^2+W_-^3)/4$. Consequently
$$
 \boxed{\Pr(E_{\rm kin}=0\mid+) =1/M,\qquad
        \Pr(E_{\rm kin}=0\mid-) =1/(4M).}
$$
A single spectral event has probability contrast $3/(4M)$. This is a global kinetic energy measurement. A local measurement at the entrance is not assumed to implement it.

The first difference in raw energy moments has an exact order. In a product of fewer than $M$ hopping or diagonal terms, every contribution returning to the launch site has zero winding. The ordered gates cancel and the moments coincide. At power $M$ there are exactly two additional winding walks, one forward and one backward. They contribute $(-J)^M(W+W^\dagger)$. Hence
$$
 \langle H_{\rm kin}^M\rangle_+-\langle H_{\rm kin}^M\rangle_-=2(-J)^M.
$$
The seven-site numerical example gives zero-energy probabilities $1/7$ and $1/28$. The input preparations on a ring already differ in their full kinetic energy distributions. This is a consistency constraint on preparation under strict energy conservation. It does not imply instantaneous remote detection, and it does not establish how a gravitational measurement would resolve the spectral event.
