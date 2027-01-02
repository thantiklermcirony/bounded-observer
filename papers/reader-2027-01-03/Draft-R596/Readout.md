# What one cell cannot learn on its own

**R596 · An operational separation in the nonlinear model**

[Finite dynamics bound](Nonlinear.md) · [Integer calculations](local.py) · [Transcript](local.txt) · [Lean inequalities](Readout.lean)

Could a cleverer measurement of a single cell remove the apparent benefit of correcting the phase? We can exclude that explanation for a fixed preparation and a specified range of sizes.

## 1. Statement

Use [the uncut joint unitary](Limit.md), the isotropic packet $R=I$ and the nominal R595 symmetric register. The task is to **name the gas preparation**, with one measurement procedure chosen before the gas is selected. Failure includes abstentions. The score is the worst of the six conditional errors.

* For $N\ge10^6$, **every unassisted one-cell measurement** has worst error greater than $289/N$. This includes measurements with an independent ancilla, internal randomization, a different basis or an arbitrary positive operator valued measure (POVM).
* For $10^6\le N\le 10^{20}$, **one cell with a classical message from the others** achieves worst error below $93/N$.

Thus there is more than a threefold gain in worst error against the best isolated-cell decoder, even with a rounded phase coefficient. For a million cells the guaranteed comparison is over 289 versus under 93 errors per million trials. These numbers are probability bounds on separate repetitions in the model. They are not counts of independent trials from one evolving system.

The sender measures the other cells in the level basis and reports the sum $Y_0$ of their centered offsets. No joint measurement is needed. The receiver applies

```math
 \exp[-i\,51034(x^2+2Y_0x)/N]
```

to its remaining cell before the fixed R595 polar measurement. The discarded phase $`51034\,Y_0^2/N`$ is constant within each reported outcome. This implements exactly the same single-cell channel as the collective correction followed by discarding the others, for any input density matrix including an entangled input. The level probabilities are unchanged by the full write, since each level operator commutes with the Hamiltonian. **The distribution of the message is independent of the correct label.** It carries information about the error, which can still be used with the retained cell. With the R595 lattice a sum between $-10000(N-1)$ and $10000(N-1)$ in integer units suffices. At a million cells 35 bits suffice for the final total. The measurements, communication, arithmetic and phase control are additional resources. Their energy, delay and possible disturbance are outside the model.

The upper bound follows immediately from [the nonlinear calculation](Nonlinear.md) since $(9.6+3\cdot10^{-12}\sqrt N)^2<93$ in the indicated range. Here is the lower bound.

## 2. Two components a local measurement must distinguish

For each label $j$ let $E_j$ be its success effect and $B_j=\sqrt{I-E_j}$. Assume for contradiction that every nonlinear error is at most $289/N$. The full-state norm comparison less than $8/\sqrt N$ implies every quadratic error amplitude is at most $(17+8)/\sqrt N$. The map $B_j$ on the chosen cell is a contraction, including on a purification. No restriction on the choice of $E_j$ other than $\sum E_j\le I$, $E_j\ge0$ enters this step.

For one case suppress the subscript. Let $r$ be the ideal classical waveform, $\nu=\mathbb E x^2$, $w=xr/\sqrt\nu$ componentwise. Both are unit vectors. From [the partial trace formula](Limit.md), the uncorrected tangent density is the average of pure vectors

```math
 \psi(T)_x=r_x\exp(i\Lambda x^2/N+iTx),\qquad
 T=\sqrt{2C/N}\,G+2\Lambda Y_0/N ,
```

where $G$ is a standard normal independent of the centered sum. This is just an ensemble representation of the reduced density. Access to $T$ is excluded. Write $s^2=\mathbb E T^2=2C/N+4\Lambda^2(N-1)\nu/N^2$. The centered symmetric level law obeys $m_4=\mathbb E x^4<3\nu^2$, so addition of independent variables gives $\mathbb E T^4\le3s^4$.

Project the ensemble vector onto the two orthonormal functions $1,T/s$ in probability space. This produces vectors $a=\mathbb E\psi(T)$, $b=\mathbb E[(T/s)\psi(T)]$. Each of $`\|Ba\|,\|Bb\|`$ is at most $25/\sqrt N$ by Cauchy–Schwarz. By symmetry, $1-\cos u\le u^2/2$, $|\sin u-u|\le |u|^3/6$ and the fourth moment bound,

```math
 \|a-r\|\le(s^2/2+|\Lambda|/N)\sqrt{m_4}<3000/N ,
```

```math
 \|b/(is\sqrt\nu)-w\|\le(s^2/2+|\Lambda|/N)\sqrt{m_6/\nu}<7000/N .
```

In the second estimate the term $T\cos(Tx)$ averages to zero, and the error in $\mathbb E[T\sin(Tx)]/s^2$ is bounded by $s^2|x|^3/2$. The [rational bounds](local.txt) give $s\sqrt{\nu N}>61.5$ in all six cases. Thus

```math
 \|B_j r_j\|\le0.028,\qquad
 \|B_j w_j\|\le25/61.5+0.007.
```

## 3. The conflict between three labels

Take $j=-1/3$. Two *other* waveforms overlap strongly with its second component. Using the R595 action intervals, sine bounds and exact nominal weights gives
$$
 |\langle r_{-1/2},w_j\rangle|>0.32196,\qquad
 |\langle r_{+1},w_j\rangle|>0.33795 .
$$
The overlap magnitude is the absolute weighted sum of the positive offsets times their sine of the phase difference, divided by $\sqrt\nu$, using the combined probabilities of both signs.

For $i\ne j$, split the inner product with $I=E_i+(I-E_i)$ and apply Cauchy–Schwarz. Then $`\|\sqrt{E_i}w_j\|\ge|\langle r_i,w_j\rangle|-\|B_i r_i\|`$. Both effects contribute to the error for $j$. Even rounding the overlaps down gives

```math
 (0.321-0.028)^2+(0.337-0.028)^2
 \le\|B_j w_j\|^2
 \le(25/61.5+0.007)^2 .
```

The left side is 0.18133 and the right side is below 0.171. This contradiction proves the finite lower bound. Compactness of the finite-dimensional POVM set gives an attained minimum. The argument also allows the instrument to know $N$ and the calibrated dynamics.

## 4. Asymptotic refinement

The lower limit of $N$ times the optimal unassisted worst error exceeds 820. To see this, take any subsequence with bounded scaled errors. The preceding argument gives $`\|B_jr_j\|=O(N^{-1/2})`$ with a changed constant. In [the cubic packet expansion](Limit.md#3-why-the-leading-error-survives-the-full-square-root), the cubic correction vector for each level string can replace $d_x$ by $d_0$ omitting the chosen cell, at root mean square cost $O(N^{-1/2})$ before the prefactor $\sqrt h$. The derivative and moment bounds give this directly. The replacement factors out the one-cell vector $r_j$. Applying $B_j$ then costs another $O(N^{-1/2})$ factor on the factored term. Including $\sqrt h$, the full and quadratic error amplitudes differ by $O(1/N)$. Hence the lower limit of scaled error for $j$ is at least
$$
 (61.5)^2(0.32196^2+0.33795^2)>820
$$
from the second component alone. This argument does not require assuming the ideal waveforms are exactly orthogonal. For the nominal apparatus an extremely small fixed overlap could by itself prevent bounded scaled errors at sufficiently large $N$. The finite comparison in section 1 avoids that issue.
