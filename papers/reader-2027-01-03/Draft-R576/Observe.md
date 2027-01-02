# What can four copies reveal without a joint measurement?

**Independent analytical supplement to the five-spin alignment test**  
[Integer check](observe.py) · [Transcript](observe.txt)

A hidden relation between two groups first becomes visible on the fourth preparation. At that threshold an observer can recover **exactly 9/16 of the maximum advantage over guessing** while keeping the four preparations quantum mechanically separate. A collective detector can attain the full advantage. At least one branch of any exact detector must connect all four preparations if the apparatus starts without shared entanglement.

| Readout of four copies | Optimal success or specified baseline | At $a=2/5$ |
|---|---:|---:|
| Original four-product rule, specified baseline | $1/2+a^4/12$ | 50.2133% |
| Single-center Pauli axes with outer flags | $1/2+a^4/8$ | 50.3200% |
| All measurements separable across copies | $1/2+9a^4/64$ | 50.3600% |
| Arbitrary collective measurement | $1/2+a^4/4$ | 50.6400% |

All are probabilities for the ideal mathematical game. No hardware, human recordings or treatment outcomes enter the calculation. The useful comparison for a collective detector at this amplitude is the **0.28 percentage point** margin over the best separable detector.

## 1. Freeze the game

Each preparation has five spins with Pauli matrices $X,Y,Z$. The center is spin 3. For axes $i,j$ in $`\{X,Y,Z\}`$ and independent fair signs $s,t$ use

```math
 \rho=\frac{I+a s X_1X_2\sigma_i^{(3)}+a t \sigma_j^{(3)}X_4X_5}{32},
 \qquad 0<a\le1/2 .
```

Here $\sigma_X=X$ and similarly for the other axes. The state is separable. It is a mixture of the maximally mixed state and two product-basis parity ensembles with weights $1-2a,a,a$. Under S the axes are equal and uniform. Under D they are a uniformly chosen ordered distinct pair. The two hypotheses have equal prior probabilities. The axes and signs persist for the four independent copies in a batch and are hidden from the detector. They are redrawn between batches.

Measure the four outer spins in $X$ on every copy $r$. Keep the left and right products $p_r,q_r$ and the relative flag $z_r=p_rq_r$. The outer outcomes are uniform and their distribution is identical under both hypotheses. The center conditional state is

$$
 [I+a p_r(s\sigma_i+z_r t\sigma_j)]/2 .
$$

These classical flags lose no information. The original density matrices are already block diagonal in the outer $X$ basis. Compressing any detector to the corresponding diagonal blocks gives conditional measurements on the centers. If a detector is separable across copies, compression preserves that property in each block. Thus the local upper bound below includes arbitrary operations inside each copy, adaptive classical communication, and the larger class of separable positive operator valued measurements across copies.

Averaging the two independent signs requires an even number of occurrences of each hidden string. With fewer than four copies any surviving term uses at most one string and its marginal distribution agrees under S and D. Even a collective measurement then has success $1/2$. At four copies the only distinguishing terms use both strings twice. Each has the common factor $`p_*=\prod_r p_r`$.

### The scaled difference

Write $\Delta_z$ for the conditional S minus D matrix including the measured signs. On the four centers define

```math
 \Delta_z=\frac{a^4p_*}{96}D_z,\quad
 Q_{rs}=\sum_{i=X,Y,Z}\sigma_i^{(r)}\sigma_i^{(s)},\quad
 G=\sum_{i=X,Y,Z}\sigma_i^{\otimes4},\quad
 A=Q_{12}Q_{34},\ B=Q_{13}Q_{24},\ C=Q_{14}Q_{23}.
```

For the pairing $12|34$ the two assignments of strings contribute $(z_1z_2+z_3z_4)(3G-A)$. Indeed multiplying the difference of the two axis averages by six gives coefficient 2 for a common axis and $-1$ for distinct axes assigned to these pairs. Sum over the three pairings. If balanced, order the centers so each like-flag pair is together. Then

```math
 \begin{array}{c|c|c}
 z &\text{number of patterns}&D_z\\ \hline
 \text{all equal}&2&2(9G-A-B-C)\\
 \text{three against one}&8&0\\
 \text{two against two}&6&2(-3G-A+B+C)
 \end{array}
```

For any conditional measurement with effects $E_h$ summing to the identity, assign S to positive and D to negative $`p_*\mathrm{tr}(E_h D_z)`$. Ties are arbitrary. With

$$
 L_z=\sum_h |\mathrm{tr}(E_h D_z)|,
$$

the total success is $1/2+(a^4/4)\sum_z L_z/(16\cdot96)$. This follows by adding the larger of the two equally weighted outcome probabilities at each outcome. The unrestricted maximum of $L_z$ is the sum of the absolute eigenvalues of $D_z$, attained by measuring its sign. This also follows by bounding each absolute trace by $\mathrm{tr}(E_h|D_z|)$.

## 2. An exact bound for every separable detector

For a product of normalized one-qubit states let $u_1,\ldots,u_4$ be its Bloch vectors. The expectation of $D_z$ is a real multilinear form on four unit balls. Put $M_z$ equal to its maximum absolute value. Every separable positive effect is a positive combination of such products with total coefficient equal to its trace, or a limit of them. Hence $L_z\le16M_z$. A maximizing product of pure states supplies four measurement axes. Reading the four corresponding spin components yields sixteen outcomes at which the expectation differs only by the product of the outcome signs. Thus $L_z=16M_z$ is attainable.

For the two nonzero patterns the form is symmetric in arguments 1 and 2 and separately symmetric in 3 and 4. In maximizing its absolute value we may put $u_1=u_2=u$ and $u_3=u_4=v$ with unit $u,v$. With the last two inputs fixed the first bilinear form has a real symmetric matrix, whose largest absolute eigenvalue is attained on equal unit inputs. Repeat for the last two. Write

$$
 h=(u\cdot v)^2,\qquad b=\sum_i u_i^2 v_i^2,\qquad
 0\le h\le1,\quad 2b\le1+h .
$$

The inequality follows from $`1+h-2b=\sum_{i<j}(u_i v_j+u_j v_i)^2`$.

* **All equal.** Half the expectation is $9b-1-2h$. It lies between $-3$ and $(7+5h)/2\le6$. Thus $M_z=12$ by taking $u=v=X$.
* **Balanced.** Half the expectation is $-3b-1+2h$. It lies between $(-5+h)/2$ and 1. Thus $M_z=5$ by taking $u=(X+Z)/\sqrt2$ and $v=(X-Z)/\sqrt2$, which give $b=1/2$ and $h=0$.

The notation for axes here also denotes the corresponding Bloch directions. Use the equal-flag rule on all four centers in the first case. Use the two tilted axes on their respective pairs in the second. If the center outcomes have product $m$, guess S for $`p_*m>0`$ in the first case or $`p_*m<0`$ in the second. Guess freely on the zero blocks. This protocol needs the flags before deciding on the center axes.

The resulting fraction of the collective advantage is

$$
 \frac{2(16\cdot12)+6(16\cdot5)}{16\cdot96}=\frac9{16}.
$$

For single-center Pauli readouts the allowed product axes are coordinate directions. A nonzero coefficient uses either the same axis four times or two axes twice each. Its maximal absolute value is 12 on equal flags and 4 on balanced flags, evident from the displayed $D_z$ formulas. The all-$`X`$ choice realizes both values. One can measure every spin in $X$ immediately and use the same flag-aware decision signs. This reaches exactly half the collective advantage. The bound extends to adaptive Pauli choices whose terminal effects are products of Pauli eigenprojectors or positive mixtures of them. It does not restrict arbitrary within-copy circuits to this smaller class.

## 3. An exact collective protocol with at most five CNOTs

Use the pair order $12|34$ above. Label the Bell bases of each pair by two bits in this order,

$$
 00=\Phi^+,\quad 01=\Psi^+,\quad 10=\Phi^-,\quad 11=\Psi^- ,
$$

where $\Phi^\pm=(|00\rangle\pm|11\rangle)/\sqrt2$ and $\Psi^\pm=(|01\rangle\pm|10\rangle)/\sqrt2$. A CNOT from first to second spin followed by a Hadamard on the first maps each Bell vector to its bit label. The two pairs give labels $\ell,r$.

**All equal.** Read both labels and take the positive sign exactly when they agree. Cost 2 CNOTs.

**Three against one.** No center readout is needed. Cost zero.

**Balanced.** Keep the labels coherent. XOR the two first-label bits into the corresponding second-label bits with two CNOTs. Read the resulting second register $d=\ell\oplus r$. The first register remains quantum. Use this table to read the sign of $D_z$.

| $d$ | Exceptional vector in the first register | Sign on this vector | Sign on its orthogonal complement | Additional CNOTs |
|---|---|---:|---:|---:|
| 00 | $(-\lvert00\rangle+\lvert01\rangle+\lvert10\rangle)/\sqrt3$ | + | − | 1 |
| 01 | $\lvert0\rangle\lvert-\rangle$ | − | + | 0 |
| 10 | $\lvert-\rangle\lvert0\rangle$ | − | + | 0 |
| 11 | $\Psi^-$ | − | + | 1 |

Here $\lvert-\rangle=(\lvert0\rangle-\lvert1\rangle)/\sqrt2$. For the first row, a singular value decomposition of the real coefficient matrix $`\left(\begin{smallmatrix}-1&1\\1&0\end{smallmatrix}\right)/\sqrt3`$ gives its two local basis changes and Schmidt amplitudes. The squared amplitudes are $(3\pm\sqrt5)/6$. Prepare these amplitudes on one spin, apply a CNOT to the other initially zero spin, then apply the two local basis changes. Reversing that preparation and testing for 00 measures the indicated projector. The last row uses a Bell decoding.

Multiply the measured sign by $`p_*`$, guessing S for positive and D for negative. Every batch is counted. Conditional on $z$ alone, averaging the independent $p_r$ makes the centers maximally mixed under either hypothesis. Thus the four XOR outcomes in the balanced case are uniform **after this averaging**. The mean CNOT count for the detector is

$$
 \frac{2\cdot 2+6(4+1/2)}{16}=\frac{31}{16}.
$$

The balanced branch costs four or five CNOTs. Counts assume arbitrary noiseless local gates, available pair connectivity, free classical logic and feed-forward, and coherence while awaiting earlier measurement results. They exclude input preparation, routing, resetting, local basis rotations and readout. They are upper bounds for a logical detector, with no claim of minimum gate count or achieved hardware fidelity.

### Verifying the sign measurement

In the basis $(\ell,\ell\oplus d)$ the matrix is block diagonal in $d$. Define $v=(-1,1,1,0)^\top$, $P=\mathrm{diag}(1,1,1,0)$, $H=I-P$. For $d=01,10,11$ respectively put $(j,k)=(0,1),(0,2),(1,2)$ using decimal labels. Let $S_{jk}$ interchange the basis vectors $e_j,e_k$ and fix the other two, and $w=e_j+e_k$.

| Pattern | Block $d=00$ | Each nonzero $d$ |
|---|---|---|
| All equal | $48P-8vv^\top+24H$ | $-8I-8ww^\top$ |
| Balanced | $-16P+8vv^\top-24H$ | $8 S_{jk}$ |

These entries follow by multiplying the Pauli expression for $D_z$ by the Bell basis change on each side. [observe.py](observe.py) performs the full change with integer matrices and verifies every entry. In the equal case the first block is positive and the others negative. In the balanced case only $v$ has positive eigenvalue in the first block. In the three remaining blocks the antisymmetric combination $(e_j-e_k)/\sqrt2$ alone is negative. This proves the protocol. The two trace norms are 288 and 160, giving $(2\cdot288+6\cdot160)/(16\cdot96)=1$.

## 4. Why a detector confined to smaller groups cannot be exact

The stronger question is whether some mixture of pairwise or three-copy measurements could equal the collective answer without any branch coherently connecting all four centers. In the balanced case even such a mixture cannot attain it.

Let $N$ be the negative spectral projector of the balanced $D_z$, using the ordered pairs. All eigenvalues are nonzero. An optimal binary test must have exactly this effect for the negative sign. Indeed saturation forces expectation one on all negative eigenvectors and zero on all positive ones. Positivity of the effect and its complement then fixes their action on a basis. The sign $`p_*`$ merely interchanges the two decision labels.

Write $U=(12)(34)$ and $V=(13)(24)$ for the permutation operators on the four centers. Let $h$ be the normalized product of singlets on $12|34$, and $l$ the product of singlets on $13|24$. The blocks in section 3 give

$$
 UN=N,\qquad Nh=h,\qquad Nl=h/2,\qquad
 \mathrm{tr}(VN)=0 .
$$

To see this directly, the range of $N$ consists of $h$, the two equal-triplet-label combinations perpendicular to $v$, and the three antisymmetric combinations of distinct triplet labels. All are fixed by $U$. The first three are even under $V$ and the other three odd. Expanding the crossed singlets gives $l=h/2-\frac12\sum_{j=0}^2 v_j |j,j\rangle$ in the paired Bell basis.

Consider the Hermitian witness $W=V-|h\rangle\langle h|$. We show $\langle W\rangle\ge0$ on every normalized vector in the range of $N$ which is a product across **any** bipartition.

1. **Cut $12|34$.** For a product $x\otimes y$ the constraint $U=+1$ forces both factors into the singlet spaces or both into the triplet spaces. In the first case the vector is $h$ up to phase and gives zero. In the second its singlet overlap vanishes and $\langle V\rangle=|\langle x,y\rangle|^2$.
2. **Cut $13|24$.** The operator $U$ exchanges these two pairs. Its fixed product vectors are $x\otimes x$ up to phase. Write $t=|\langle h|x\otimes x\rangle|$. Across this cut $h$ has four equal Schmidt amplitudes $1/2$, hence $t\le1/2$. From $Nl=h/2$ the single-pair singlet probability of $x$ is $|\langle l|x\otimes x\rangle|=t/2$. Here $V$ swaps the two spins inside each pair, so $\langle V\rangle=(1-t)^2$. Thus $\langle W\rangle=1-2t\ge0$. The cut $14|23$ follows by exchanging centers 3 and 4. This preserves $N$, sends $h$ to $-h$ and replaces $V$ by $UV$, identical to $V$ on this range.
3. **One against three.** For example a vector product across $1|234$ and fixed by $U$ is also product across $2|134$. The first two spins therefore factor individually and have identical pure reduced states. Grouping them gives a product across $12|34$. The same argument works for the other three singletons.

Every positive decomposition of $N$ into pure terms must use vectors in its range, since its kernel has zero expectation on each positive term. A positive sum of products across possibly varying cuts would therefore have nonnegative witness trace. Instead

$$
 \mathrm{tr}(WN)=0-1=-1 .
$$

Thus this required effect is genuinely four-partite entangled. In particular, if the apparatus starts without shared entanglement and coherent interactions are two-body, at least one branch has to connect all four copies. Otherwise refining the classical outcomes yields only positive products across disconnected components, contradicting the witness. Connecting four inputs requires at least three such links on some branch. This argument allows extra local ancillas but does not price separately supplied entanglement or native multi-spin measurements.

The obstruction belongs to the **measurement**. The prepared states remain separable. The model isolates a distinction between lacking a record, having enough records but restricting how they are read, and committing sufficient coherent resources to extract the full distinguishability.

## Reproduction and scope

Run `python observe.py` with Python 3 and NumPy from this directory. The script enumerates all hidden-axis cases and signs for every flag pattern, checks the Pauli coefficients, the proposed product settings, both collective sign tests and the projector identities in integer arithmetic. The continuous separable bound and witness argument are proofs on paper. The script does not search all possible detectors. This supplement extends the specified model only. It supplies no inference about consciousness or a physical mechanism of perception.
