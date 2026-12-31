# A single binary trial for the hard pair

**R465 · Targeted experiment · [Lower bound](Limit.md) · [Simulation](echo.py) · [Output](echo.txt)**

The general reconstruction algorithm uses sophisticated coherent mean estimation. For one of the hard pairs its power law can be reached by a much simpler experiment. In this comparison the proposed hidden displacement, coupling strength in the alternative, and corresponding port are known. The only unknown is **which of the two worlds is present**.

## Setup

Use the long-link pair from [Limit](Limit.md) with component projector $P$, a scalar incidence amplitude $c>0$ on each coordinate link, and a designated port for $Nq e_1$ of amplitude zero or $b>0$ on the first component. Write $\rho=Nq$. The split in the squared-speed matrix is $\rho^2 b^2P$ in direction $e_1$. Use a physical twist $\pi/q$ on the first boundary and the allowed wave with phase $k=\pi/\rho$ per step along that label. The whole-period link sees a phase of $\pi$. The first component and this momentum sector are invariant.

After a change of edge phases, the only nontrivial block for a vertex launch is

```math
 H=S+V,\qquad
 S=\begin{pmatrix}0&a&0\\a&0&0\\0&0&0\end{pmatrix},
 \qquad
 V=\begin{pmatrix}0&0&g\\0&0&0\\g&0&0\end{pmatrix},
 \qquad a=2c\sin(\pi/(2\rho)),\quad g=2b.
```

Here $g=0$ in the null world. The basis is the vertex, the ordinary first-axis port and the designated port. The other ordinary differences vanish on this wave.

## Reverse the ordinary part

Use a sign flip $R$ on the ordinary edge ports, leaving the vertex and designated port fixed. A pair of ticks is $R e^{-iH}R e^{-iH}=e^{-i(-S+V)}e^{-i(S+V)}$. In the null world this is the identity. In the alternative its distance from $e^{-2iV}$ is at most $ag$.

Indeed for skew-Hermitian $A,B$ compare $e^{(1-t)(A+B)}e^{tA}e^{tB}$ at zero and one. The derivative norm is at most $`\|[e^{tA},B]\|\le t\|[A,B]\|`$, by differentiating the conjugation. Integrating gives $`\|[A,B]\|/2`$. Here the commutator norm is $`2\|[S,V]\|=2ag`$.

Take $m$ to be the nearest integer to $\pi/(4g)$, using the proposed alternative. Launch the vertex. After $m$ pairs, ask whether the excitation is in the designated edge sector. The ideal rotation misses the target angle $\pi/2$ by at most $g$. The actual final vector is within $mag$ of this ideal. Therefore
$$
 \Pr(\text{designated edge}\mid\text{null})=0,\qquad
 \Pr(\text{designated edge}\mid\text{alternative})
 \ge 1-(g+mag)^2 .
$$
A negative lower bound may be replaced by zero.

At $\rho^2 b^2=4\epsilon$ and $\rho$ of order $\epsilon^{-1/\delta}$, the number of wave calls $2m$ has order $\epsilon^{-1/2-1/\delta}$. The lower bound on detection tends to one. The order matches the necessary cost for this pair. The general minimax rate includes the independent nearby-pair obstruction for $\delta>2$.

For contrast, without the phase flips the designated-port probability never exceeds $g^2/(a^2+g^2)$ by diagonalizing the three-state block. At the chosen scaling that ceiling tends to zero. The phase flips are an operative part of the test.

## What would count as evidence

The [numerical example](echo.txt) uses $N=4$, $c=1/8$, $\delta=1$, $b^2=\rho^{-3}$ and $\epsilon=1/(4\rho)$. This holds the long port's third moment exactly at one. It compares exact block evolution, the rigorous lower estimate, no flips and an untwisted negative control. A separate check restricts the full finite incidence to the proposed invariant subspace.

An actual experiment would have to characterize pulse errors, coherent lifetime, port alignment, crossing phases and readout noise. For example, if every implemented pair is within operator norm $\eta$ of its prescribed pair, replace the two probability bounds by an upper bound $(m\eta)^2$ in the null world and a lower bound $1-(g+mag+m\eta)^2$ in the alternative. This includes accumulated coherent pair errors and assumes ideal preparation and measurement. Finding unknown ports in a physical system would be a different experiment.
