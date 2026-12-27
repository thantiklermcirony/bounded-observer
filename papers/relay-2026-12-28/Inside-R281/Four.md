# Four preparations suffice, and three can be imitated at some efficiency

**Daniel John Murray · The Bounded Observer · R281 · Research draft**

[Overview](README.md) · [Full channel argument](Joint.md) · [Lean](Record.lean) · [Source calculation](realize.py) · [Local test](local.py)

A fixed source receives a single fermion in a superposition of three equally energetic paths. It is never told which preparation was chosen. A receiver need only distinguish occupancies and measure two local qubits when the event is AB. Can those measurements exclude a Gaussian instrument followed by a hard energy cutoff, even when every individual preparation admits that explanation?

**Four pure preparations suffice for this source.** With an unknown common attenuation they are minimal among unassisted pure preparations on these three paths, even if the rival has to match the full reported blocks. The preparations must be phase controlled. A setting label sent to the source would invalidate the result.

## 1 · The four instructions

Use the three-coordinate restriction of [the common-device example](Joint.md). For input $x=(x_1,x_2,x_3)$ the reported empty probability is $(|x_1|^2+|x_2|^2)/4$, AA is absent, and the unnormalized AB amplitude is

$$
 t x=(x_1,x_2,x_2,x_3)^T/2 .
$$

The detector basis for AB is $00,01,10,11$ in the two doublets. Each side can rotate its own two degenerate modes before counting. The table specifies the ideal probabilities and the only allowed ray on an AB event.

| Input | AB probability | Required AB ray | Local test on AB |
|---|---:|---|---|
| First path | 1/4 | 00 | Both zero in the occupation basis |
| Second path | 1/2 | Symmetric Bell state | Uniform choice of XX, YY or minus ZZ. Require positive sign product. |
| Third path | 1/4 | 11 | Both one in the occupation basis |
| Equal coherent sum | 1/3 | ++ | Both plus in the X basis |

Here the equal sum has three positive amplitudes $1/\sqrt3$. The symmetric Bell state is $(|01\rangle+|10\rangle)/\sqrt2$. The fourth output is a product. It tests whether the source preserved the relation between all three preparations. On the second input the wrong-sign operator is $2/3$ times the projector off the Bell ray, since its projector is $(I+XX+YY-ZZ)/4$.

The rival may use any fixed operation with the [refined Gaussian branch property](Joint.md), followed by removal of BB and full. AB, AA and empty must have their prescribed efficiencies. Count all starts. The exact contradiction needs only the zeros in the wrong channels, zero AA on the basis inputs and a nonzero first-path AB event rate.

## 2 · The contradiction

Zero wrong probability in a sum of branches forces zero wrong amplitude in each branch. Hence the first three columns of a refined AB transfer matrix have the form

$$
 (a,0,0,0)^T,\qquad (0,b,b,0)^T,\qquad (0,0,0,d)^T .
$$

The fourth test forces $a=b=d$. The AA row vanishes on the basis, so it vanishes on the entire input space. The Gaussian identity now requires that empty times full, a product of two linear forms, equal $-a^2(x_1x_3-x_2^2)$ for all inputs. This is impossible for $a\ne0$. The symmetric matrix on the right has rank three while any product of two linear forms has rank at most two. Thus every branch has $a=0$. The first path actually gives AB with probability $1/4$.

[Lean](Record.lean) proves this finite-branch implication in **four_settings**. It assumes linear complex amplitude rows and the Gaussian identity on every superposition. The hypotheses are the corresponding zero sums of squared moduli. The proof uses direct polynomial evaluations, including **no_binary_product**. The physical reduction from the Pauli measurements to the zero sums is the argument above. For an integral mixture, a finite list of zero nonnegative integrals imposes the same equalities almost everywhere.

## 3 · Why fewer pure inputs cannot do this at arbitrary attenuation

With three linearly independent test states, a rival can use the dual basis to identify each without error on a small fraction of starts. In detail, scale the inverse of the matrix of tested unit columns by a common positive constant to make it a contraction. Implement its singular values by passive coupling to empty modes and monitoring losses. On success measure the occupied output path. Each tested state gives its own label at the same success probability. Conditional on this internally generated label prepare the appropriate Gaussian mixture from the [single-input completion](Filter.md). That mixture exists at the original rates for all these inputs by [the pointwise bound](Joint.md). The new device reproduces the reported data up to the common multiplier. It needs no external preparation label.

If the tested inputs span at most two dimensions, restrict the map to that span. When the two empty rows are injective there, [the common construction](Inputs.md) applies. If their restriction has rank one on a plane, the plane contains the third basis vector. The restricted quadratic $x_1x_3-x_2^2$ vanishes on the line where both empty rows vanish. In coordinates adapted to the line it therefore has the nonzero empty coordinate as a linear factor. Choose the first empty row along that factor by a two-row unitary rotation. Set the full row to the signed complementary factor including the scale $1/4$, with AA and BB zero. Put any leftover empty probability into the second branch. This gives the same isotropic-frame construction as in [Inputs](Inputs.md). A one-dimensional span uses the single-state completion directly.

Thus **four is minimal in this comparison**. The argument allows arbitrary untested failures, external preparation work and an arbitrarily small but common positive efficiency. Known absolute rates, restricted controls, entangled auxiliary probes, mixed-state labels or different sources pose different minimization problems.

## 4 · Build the source with two particles

Use eight fermion modes. Give $P_1,P_2,P_3,A_0,A_1$ energy one and $H,B_0,B_1$ energy three. The three input basis states $s_i=P_i^\dagger H^\dagger|0\rangle$ have energy four. Below a pair of mode names denotes the correspondingly ordered two-particle ket. Order the low mode before the high mode. On the three columns prescribe

```math
 \begin{aligned}
 y_1&=s_1/2+A_0B_0/2+A_0H/\sqrt2,\\
 y_2&=s_2/2+(A_0B_1+A_1B_0)/2+A_1H/2,\\
 y_3&=A_1B_1/2+\sqrt3\,P_3 B_0/2 .
 \end{aligned}
```

All terms have the same number and energy. The three columns are orthonormal. The first terms $s_1/2,s_2/2$ give distinct unread residual states with empty detector. AB leaves the same residual vacuum. The three remaining alternatives each leave one particle in the detector and one outside. Record these as untested odd outcomes. The source needs no cutoff to make its AB state. The rival is allowed one. Two filled passive spectators of energy five would shift all total energies by ten.

The overlaps $\langle s_i,y_j\rangle$ are diagonal with entries $1/2,1/2,0$. Define $\theta_i=\pi/3,\pi/3,\pi/2$ respectively and $`v_i=(y_i-\cos\theta_i\,s_i)/\sin\theta_i`$. The three orthogonal two-planes give a Hermitian generator

$$
 G=i\sum_i\theta_i(|v_i\rangle\langle s_i|-|s_i\rangle\langle v_i|).
$$

Then $\exp(-iG)s_i=y_i$. Replace each pair matrix unit by the corresponding pair creation times pair annihilation to obtain one quartic Hamiltonian. It commutes with the additive energy and particle number. The constructed two-particle operator norm is $\pi/2$, with no claim of optimality. [The source replay](realize.txt) checks the full 256-dimensional Fock lift, the complex AB transfer and 500 independent input superpositions. Lean checks the real coefficient matrix in **source_columns**. This construction grants the Hamiltonian and access to its modes. It does not derive a natural emitter.

## 5 · A local test with finite counts

Choose each preparation independently with probability $1/4$. On a basis input count AB and AA separately. On any input record a wrong AB outcome according to the table. Write $r,s,a$ for the unconditional probabilities of basis-and-AB, any wrong AB, and basis-and-AA. A wrong event can also be in the first count. The [channel inequality](Joint.md) implies the following conservative necessary condition for the fixed rival.

$$
 4r\le1353s+3072a+1/4.
$$

**Derivation.** In the notation of that paper $4r=\lambda+\delta$ and $4a=A$. For each refined AB map $F$, let $D$ be its columnwise orthogonal projection onto the three correct basis rays and $B=F-D$. Write $D=\alpha t+D_0$ with $D_0$ orthogonal to $t$ in Frobenius inner product. Let $u$ be the fourth input and $Q$ the orthogonal projector off its correct ray. Set $`b=\|B\|_F`$ and $`c=\|QFu\|`$. The columns of $D_0$ are mutually orthogonal, so $`\|D_0u\|=\|D_0\|_F/\sqrt3`$. This vector is perpendicular to $tu$ by Frobenius orthogonality.

For any unit output vector $v$ the Frobenius projection of $vu^\dagger$ onto the three correct column rays has norm squared equal to one third of its squared projection onto their three-dimensional output span. For $v$ in this span that norm squared is $1/3$. In particular, testing along $D_0u$ shows that $Bu$ contributes at most $`\sqrt{2/3}\,b`$ in this direction, by Cauchy–Schwarz in the complementary column space. If $D_0u=0$ the bound is immediate. Thus

```math
 \|D_0\|_F\le\sqrt3\,c+\sqrt2\,b,\qquad
 \|F-\alpha t\|_F^2\le(3+\sqrt6)(b^2+c^2).
```

The Bell test detects at least two thirds of its wrong population, and the other three tests detect all of theirs. Summing over branches gives $\delta\le6(3+\sqrt6)s\le33s$. Insert this in $\lambda\le40\delta+768A+1/4$. The coefficient 1353 comes from $41\cdot33$. The final scalar implication is **local_leakage** in Lean.

Use independent identical starts and a fixed horizon. Take a lower one-sided binomial confidence limit for $r$ and upper limits for $s,a$, each at error $0.05/3$. Subtract the entire right side from the lower left side. The union bound needs no independence between the three counts within a trial.

| Synthetic starts | Basis AB | Wrong | Basis AA | Lower margin at 95% |
|---:|---:|---:|---:|---:|
| 20,000 | 5,000 | 0 | 0 | −0.1818 |
| 30,000 | 7,500 | 0 | 0 | +0.1249 |
| 30,000 | 7,500 | 1 | 2 | −0.3378 |
| 100,000 | 25,000 | 3 | 2 | +0.3738 |

[Full calculation](local.txt) includes a numerical spectral check and perturbations. Positive margins reject the specified rival assuming trusted preparations, stable local axes, no setting leaks and complete counting. Negative margins are inconclusive. Coefficients are large, and even small preparation errors need independent bounds. A physical demonstration would require testing those assumptions and measuring the four preparations on one device.
