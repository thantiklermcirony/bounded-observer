# Every preparation fits. One device cannot fit them all.

**Daniel John Murray · The Bounded Observer · R281 · Research draft**

[Four local preparations](Four.md) · [Overview](README.md) · [Selection theorem](Filter.md) · [Generic input threshold](Inputs.md) · [Numerical replay](witness.txt)

The test here concerns **one operation acting on physical inputs**. The rival is allowed Gaussian precursors, classical randomization, Gaussian branch refinement and a final hard energy cutoff. A lookup table supplied with the preparation label could choose a different operation for each input and evade this test. The source receives only the quantum input. Each superposition is a one-particle state on degenerate rails. Before the cutoff, each refined successful map must take every such state to a subnormalized pure Gaussian amplitude on the four modes. Classical feedforward internal to a fixed instrument can be included in the branch label.

## 1 · A counterexample with absolute rates

Write the normalized input as $x=(x_0,x_1,x_2,x_3)$. Retain the AA probability, the empty probability and the entire AB block as in [the selection theorem](Filter.md). Define a single success map by

$$
 Lx=(x_0,x_1,x_2)/2,\qquad
 Tx=(x_1,x_2+x_0,x_2-x_0,x_3)/2 .
$$

Here $`a=|(Lx)_0|^2`$ is the AA probability, $`c=|(Lx)_1|^2+|(Lx)_2|^2`$ is the empty probability, and $R=(Tx)(Tx)^\dagger$ is the AB block. The empty records can have distinct unobserved flags. Other events are outside the tested blocks. This is a physical quantum subchannel in the abstract sense. $L^\dagger L+T^\dagger T$ is diagonal with entries $3/4,1/2,3/4,1/4$. Append its complementary square root in a failure space for an isometry. [A two-fermion source](Four.md) realizes the decisive three-coordinate restriction below with an energy-preserving interaction.

**Every individual input passes.** Set $X=a+c$ and $`r=\mathrm{tr}\,R`$. Then

$$
 K=|x_0^2+x_1x_3-x_2^2|/4,\qquad
 4K^2\le X,\qquad X+r\le3/4 .
$$

The first bound follows by Cauchy–Schwarz on $(x_0,x_1,x_2)$ and $(x_0,x_3,-x_2)$. Consequently $K^2\le X(1-X-r)$. For every input there is a Gaussian mixture reproducing all the reported data after the cutoff at the **actual** rates. On the only line with $Lx=0$ the middle state is a product. Even the strategy of canceling all lower outcomes misses this example.

**No fixed rival works at any positive common rate.** Restrict to $`E=\{x_0=0\}`$ and write $`t=T|_E`$. Its squared Frobenius norm is one. The AB subchannel has a rank-one Choi matrix, namely the outer product of the vectorized $t$. Every Kraus decomposition of this block therefore uses matrices $F_j=\alpha_j t$. This follows because a sum of positive rank-one matrices vanishes on its kernel term by term. Equality on every input determines the whole subchannel by polarization.

On $E$ the AA probability is zero, so its amplitude vanishes in every branch. The Gaussian equation forces each $\det(F_j x)$, after reshaping the output to two by two, to be a product of two linear forms in the input. Its symmetric coefficient matrix has rank at most two. But for the specified device this quadratic is proportional to $x_1x_3-x_2^2$. In the coordinates of $E$ the actual matrix for $t$ is

```math
 D=\begin{pmatrix}0&0&1/8\\0&-1/4&0\\1/8&0&0\end{pmatrix},
 \qquad \det D=1/256 .
```

Thus all $\alpha_j$ would vanish. This contradicts the observed nonzero AB channel. Three coherent rails on $E$ already demonstrate the inconsistency, because the lower map there has lost rank. The four-rail extension keeps the full three-row lower map and shows that a search for an entangled input with all lower outcomes absent can miss the obstruction.

## 2 · A finite separation even when the reported channel is mixed

Use unnormalized Choi matrices on $E$. Let $J=\sum_j|F_j\rangle\langle F_j|$ denote the AB block in vectorized notation. Define

```math
 \lambda=\langle t|J|t\rangle,\qquad
 \delta=\mathrm{tr}\,J-\lambda,\qquad
 A=\mathrm{tr}\,J_{AA}.
```

These numbers are sums over three orthonormal inputs on the raw scale. The target is $(1,0,0)$.

**With exact AA absence**, every Gaussian branch satisfies

$$
 \lambda\le \tfrac78(\lambda+\delta).
$$

To prove this, any branch image of dimension at most two has a product normal. Its orthogonal complement has dimension at least two, and a complex binary quadratic determinant has a projective root. If the image has dimension three, degeneracy of its restricted determinant gives a nonzero image vector $m$ orthogonal to the image under the symmetric determinant form. In particular $\det m=0$. The Hermitian normal is proportional to the spin flip of $m$, also a product. Thus every image lies in some product-normal hyperplane $n^\perp$.

The matrix $tt^\dagger$ has eigenvalues $1/4,1/4,1/2,0$ on $00,11,\Psi^+,\Psi^-$ respectively. A product unit vector has squared overlap at most $1/2$ with the singlet by Schmidt decomposition. Hence $`\|t^\dagger n\|^2\ge1/8`$. Projecting $t$ into $n^\perp$ and applying Cauchy–Schwarz bounds the squared overlap by $7/8$ times the branch norm squared. Sum over branches. The ratio is attained in this relaxed image problem by projecting $t$ off $|+\rangle\otimes|-\rangle$. Matching all other prescribed effects at that ratio is a stronger problem.

## 3 · A test allowing leakage

Let $H$ be the symmetric matrix for $m^T Hm=\det m$ on the four output entries. Its operator norm is $1/2$. In each branch write $F_j=\alpha_j t+B_j$ with $B_j$ Frobenius-orthogonal to $t$. Then $\sum|\alpha_j|^2=\lambda$ and $`\sum\|B_j\|_F^2=\delta`$. The quadratic matrix $F_j^T H F_j$ is a sum of the symmetrized AA times BB amplitudes and a rank-at-most-two contribution from empty times full. Write $u_j,v_j$ for the AA, BB rows before selection. Its smallest singular value is at most $`\|u_j\|\|v_j\|`$ by bounding its action on a kernel vector of the second contribution.

The least singular value of $t^THt$ is $1/8$, and $`\|t\|_{\rm op}=1/\sqrt2`$. Bounding both cross terms and the quadratic error gives

```math
 |\alpha_j|^2/8\le |\alpha_j|\|B_j\|_F/\sqrt2
 +\|B_j\|_F^2/2+\|u_j\|\|v_j\|.
```

The preselection map is trace nonincreasing, so $`\sum\|v_j\|^2\le3`$ even if no BB event is observed after selection. AA is retained at unit efficiency. Sum and use Cauchy–Schwarz to obtain the necessary inequalities

$$
 \lambda/8 \le \sqrt{\lambda\delta/2}+\delta/2+\sqrt{3A},
 \qquad
 \lambda\le 40\delta+768A+1/4.
$$

The second follows from $\sqrt{\lambda\delta/2}\le\lambda/16+2\delta$ and $\sqrt{3A}\le48A+1/64$. It is deliberately conservative. If AA can be suppressed by an additional unknown filter, the measured AA count cannot bound the preselection row and this test loses its justification.

## 4 · What a measurement would require

[Four local preparations](Four.md) suffice for a direct test. The following two alternatives also reconstruct or probe the full subchannel.

Nine preparations on $E$ suffice to reconstruct the AB subchannel using tomography of each unnormalized AB block. Use the basis vectors and both real and imaginary equal-weight superpositions for each pair. Reconstruct each off-diagonal matrix unit by polarization. The reported AA trace needs only the three basis inputs. The [replay](witness.py) explicitly reconstructs the ideal Choi matrix this way.

A different design uses a trusted reference entangled with the three input rails, then a joint measurement projecting the reference and AB output onto the vectorized $t$. Record the target, orthogonal AB, AA, and all remaining outcomes on every start. Their first three probabilities are $\lambda/3,\delta/3,A/3$ by linearity. The reference and projection are extra experimental resources. The source never receives the reference.

For a fixed number of independent identical trials use one-sided binomial inversion at error $0.05/3$ for each of the three probabilities. Multiply by three and use the lower limit on $\lambda$ and upper limits on $\delta,A$ in the linear inequality. The union bound controls the false rejection probability at 5% under the stated measurement assumptions.

| Synthetic starts | Target | Other AB | AA | Lower margin | Reject rival |
|---:|---:|---:|---:|---:|:---|
| 9,000 | 3,000 | 0 | 0 | −0.3842 | No |
| 30,000 | 10,000 | 0 | 0 | +0.4018 | Yes |
| 30,000 | 10,000 | 1 | 8 | −0.5588 | No |
| 90,000 | 30,000 | 14 | 0 | +0.6027 | Yes |

These are invented count tables for checking the decision rule. The direct-projection confidence statement does not automatically transfer to nine-setting tomography. The measurement must also preserve the stated mode convention and avoid input-label leaks. No experiment has yet established those conditions.

The result changes what is worth retaining. A separate fit to every state, even with its success rate, can erase the inconsistency. A common device must preserve the relations between preparations.
