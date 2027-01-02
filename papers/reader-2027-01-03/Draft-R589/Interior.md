# Can the records calibrate their own reader?

**Bounded Observer R589 · Written results for an unknown sequential quantum instrument**  
[Calculation](interior.py) · [Transcript](interior.txt) · [Earlier parity experiment](../Draft-R588/Experiment.md)

The earlier experiment assumed a reader that asks whether two bits agree while leaving both ways of agreeing coherent. Here the reader, its disturbance and the object it reads all enter the same **unknown** dynamics. We receive a sequence of ordinary symbols. Nobody chooses the next measurement setting.

Three conclusions have different costs.

* In the example, exact probabilities of words of length at most **six** identify all 43 operations of a four-level device, including the parity measurement and the motion. This uses an independent dimension bound.
* Words of length at most **three**, with a stated nonzero error tolerance, exclude every reader that replaces the entire four-level memory by a state prepared from a classical result at the comparison. This test also uses the bound.
* The full infinite record law excludes that kind of replacement on the even branch in **any finite dimension**. There is no uniform finite-length version without a further bound.

These results concern the persistent memory and its effective operations. They do not identify a unique microscopic Hamiltonian for a device continually receiving fresh blank carriers.

## 1. The only interface

Let an unknown fixed instrument have one completely positive linear map $M_a$ for each output symbol $a$, with $\sum_a M_a$ trace preserving. All memory between uses fits into a complex space of dimension at most $d$ unless explicitly relaxed. A run begins with the same unknown state $\rho$. There is no outside reference entangled across the steps, no unreported tape that controls later operations and no adaptive choice of settings. Write

```math
 M_w=M_{a_m}\cdots M_{a_1},\qquad p(w)=\mathrm{tr}\,M_w(\rho).
```

For a positive-probability past $u$, let $X_u=M_u(\rho)/p(u)$. The probability of seeing future word $v$ immediately afterwards is $h_v(u)=p(uv)/p(u)=\mathrm{tr}(E_v X_u)$, where $`E_v=M_v^*(I)`$. All these numbers concern one classical output stream. We suppose access to the specified probabilities or error intervals. Inferring them from a single long run would need additional sampling assumptions.

## 2. A sufficient certificate for exact identification

Collect finitely many pasts and futures. Use only the following tests on their numbers.

1. The table $H_{vu}=h_v(u)$ has rank $d^2$.
2. Select some pasts. Each selected past belongs to a group of $d$ positive-probability pasts with $d$ witness futures. The resulting square table is diagonal with strictly positive diagonal after ordering. The futures may be rare. They need not exhaust the possible outputs.
3. For each selected past take its column $h(u)$ and list the pair products $h_v(u)h_w(u)$ for $v\le w$. The matrix of these new columns has rank
$$
 m=\left[\frac{d(d+1)}{2}\right]^2.
$$

Measure also the columns for the empty past and the entries $p(uav)/p(u)$ with each single inserted symbol $a$ on a spanning square subtable of $H$. The denominator always conditions on the past alone.

**Theorem.** If a quantum realization exists within the dimension cap, these finite data determine its initial state and all the $M_a$ up to a single common unitary or antiunitary change of coordinates. No purity, projective measurement, dimension of a hidden output environment, invertibility of an operation or ability to reverse the device is assumed.

### Why the guarantee holds

**Linear coordinates.** The record functions are linear on Hermitian matrices. Rank $d^2$ forces dimension $d$ and both the past states and future effects span. In any two realizations the maps from Hermitian matrices to columns of future probabilities are injective with the same range, namely the column space of $H$. Thus an invertible real-linear map $S$ sends the first realization's past states to the corresponding second states. It preserves trace since those states span and each has trace one. The empty past and inserted-letter tables give $\rho'=S\rho$ and $`M'_a=S M_a S^{-1}`$. General linear similarity is much weaker than a change of Hilbert basis.

**Pure states from rare events.** In a diagonal witness table each future effect annihilates every other past's support by positivity. From each support choose a vector with strictly positive expectation of its own effect. These $d$ vectors are independent, by applying the effects one by one to any dependence. They are a basis. Every vector in any one support is annihilated by the other $d-1$ effects, so it is a multiple of that support's chosen vector. All the witnessed states are pure in *every* realization. They need not be orthogonal.

**Extending purity to all rays.** The real span of $X\otimes X$ for pure states $X$ has dimension $m$. Indeed $X\otimes X$ projects onto $z\otimes z$ for a unit vector $z$. On the symmetric two-copy subspace the real dimension of Hermitian operators is $m$. If such an operator has zero expectation in every $z\otimes z$, its polynomial with monomials $\bar z_i\bar z_j z_k z_l$ for ordered index pairs vanishes identically. By homogeneity this holds on all vectors, and the coefficients vanish since the formal variables $z,\bar z$ are an invertible linear replacement for the real and imaginary coordinates over the complex numbers. This proves the span claim.

Injective future coordinates preserve this dimension on taking tensor squares. Dropping duplicate symmetric entries loses nothing. Test 3 therefore says the selected squares already span the squares of **all** pure states. Every two-by-two minor of $S(X)$ is a homogeneous quadratic in $X$. Its real and imaginary parts vanish on the selected states by Test 2, hence on every pure state. With Hermiticity and trace one this forces $S(X)$ to be pure. The same proof applies to $S^{-1}$.

**Resolving the ambiguity.** Both maps are positive by convexity. A positive trace-preserving map contracts the trace norm on Hermitian inputs by applying it to the positive and negative parts. Applying the inverse gives equality. Pure states therefore retain transition probabilities because $`\|X-Y\|_1=2\sqrt{1-\mathrm{tr}(XY)}`$ for rank-one projectors. Wigner's theorem gives the claimed alternatives. Concretely, align one orthonormal basis and the real equal superpositions of its first member with every other member by a unitary and diagonal phases. For a vector with first coordinate positive real, these overlaps fix all magnitudes and real parts. The corresponding superpositions with relative phase $i$ can each be sent only to themselves or their conjugates. Testing overlaps against them fixes the sign convention for each imaginary part. All conventions agree, since opposing choices on indices $j,k$ change the squared overlap between the normalized versions of $(1,1,1)$ and $(1,i,i)$ on coordinates $1,j,k$. Continuity covers zero first coordinate. Pure projectors span, so the same choice applies everywhere. Both choices really preserve every recorded probability.

The certificate is also constructive in principle. Pick independent rows and columns and use the inserted tables for the linear maps. A physical representative can be found by solving the finite real polynomial constraints for positive initial state and positive Choi matrices, normalization and the specified record values, for exact algebraic inputs. Every solution belongs to one orbit. The numerical example checks the certificate and the linear inversion in a supplied representative. It does not implement a general polynomial solver.

## 3. A single machine that passes

Use $d=4$, initially $I/4$. Each symbol below has a single Kraus matrix $K_a$ acting by $X\mapsto K_a X K_a^\dagger$. This specification generates the target probabilities. Rivals are allowed general completely positive maps.

| Symbols | Number | Matrix |
|---|---:|---|
| Product readings | 36 | $P_b/\sqrt{18}$ for the four rays in each of the nine product Pauli bases |
| Even and odd | 2 | $P_e/2,P_o/2$ with $P_e=\mathrm{diag}(1,0,0,1)$ and $P_o=I-P_e$ |
| Rotations and waits | 5 | $V,V^\dagger,D,U_s(t),U_s(\sqrt2 t)$ each divided by $\sqrt{20}$ |

Here $P_b$ is a unit ray projector, $t=\pi/3$, $U_s(t)=\exp[-it(h\otimes I+s I\otimes h)]$ with $h=(\sqrt2 X+Z)/\sqrt3$ and $s=\pm1$. Use

```math
 D=\mathrm{diag}(1,1,1,(3+4i)/5),\qquad
 A=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
```

$$
 V=\mathrm{diag}(5,5,5i,3+4i)(A\otimes A)
 \mathrm{diag}(5,-5i,3+4i,5)/50.
$$

Here the product bases use the eigenvectors of each ordered choice of a Pauli axis at the first and second bit. The three groups contribute $I/2,I/4,I/4$ to $\sum K_a^\dagger K_a$. Hence one isometry $\psi\mapsto\sum_a K_a\psi\otimes|a\rangle$ suffices. Extend it to a unitary on the memory and a blank symbol register. Reuse that coupling with fresh blanks and obtain all records by reading the outgoing registers at the end. A finite run uses finitely many blanks. The supply, timing and final classical interface remain assumptions.

A product symbol $b$ prepares its own ray with initial symbol probability $1/72$. Follow with $|k|$ occurrences of the appropriate rotation symbol for $k=0,1,-1,2,-2$. Each resulting quartet is distinguished without errors on its successful flags by reversing the exponent and requesting the matching product basis symbol. Here “requesting” means counting occurrences in the record. A selected path with $|k|=2$ and its confirming suffix have joint probability $1/(72\cdot20^4\cdot18)$. Exact identification can be experimentally expensive.

Use the 36 one-symbol product futures as coordinates. The product projectors already span 16 real dimensions. The quadratic ranks reach **100** for the 180 columns. [The calculation](interior.py) proves the lower bound by reduction modulo 1009. Use unnormalized Gaussian integer columns with $50V$ and its adjoint in place of $V$ and its inverse steps. This changes only nonzero column and coordinate scales. Form the conjugate factors before reducing $i$ to a square root of $-1$ in the field. A nonzero minor survives, so it was nonzero over the original numbers. The symmetric-square upper bound gives equality. Quartet identities follow exactly from unitarity. Their longest word has six symbols. Insertion on the original product rows and columns takes three.

A sufficient subset consists of **60,372 distinct word probabilities**. Count 36 single symbols, 1,296 product pairs, 55,728 single insertions between product symbols, 144 rotated pasts, 2,592 extra product futures after two rotations and 576 extra quartet tests. The product futures after one rotation are already among single insertions. This is a length bound and one explicit menu, with no minimality claim. Six observations in a single run would be grossly insufficient to estimate these probabilities.

**What the observer learns.** In the identified representation the two parity maps preserve coherence within each reported parity. Resolving the individual strings and forgetting which one occurred is excluded. From 00, count the $t$ wait, a comparison, another $t$ wait and another comparison, summing over the two possible comparison letters each time and conditioning on these groups. The parity changes with probability one for $s=+1$ and zero for $s=-1$ by [R588](../Draft-R588/Experiment.md). The fully resolved control gives one half for either sign. All these operations have been inferred in one frame.

**No unnoticed copy of the two bits.** In the exact target, even a hidden refinement of either comparison outcome cannot say which of its two strings was present. For example the even map has a rank-one Choi matrix, the outer product of the vectorized $P_e/2$ with itself. If a second apparatus has a record that could be read alongside the same surviving memory, each additional event gives a completely positive submap whose Choi matrix is positive and bounded above by that rank-one matrix. It must be a scalar multiple of the whole even map. The extra event probability conditioned on even is therefore independent of the input. This applies to any measurement of a discarded environment compatible with the inferred map. It says nothing about a prior record outside the experiment or a measurement that further disturbs the surviving memory.

If the last two wait symbols really implement a common free Hamiltonian at the two stated durations after division by their state-independent probabilities, that generator is determined up to a scalar and the common coordinate choices. Integer combinations of the two durations are dense in real time. The two inferred adjoint actions are invertible, so agreement propagates to this dense set and then by continuity to all times. Differentiation determines the commutator, whose kernel as a function of the generator is scalar. An antiunitary changes $H$ to $-W\bar H W^\dagger$ for a unitary $W$. This inference requires the clock and common-flow premise. The record alone cannot distinguish deliberate imitation of the two maps from two durations of one drift. Even a known unitary at a single tick leaves logarithm branches and freedom on unused input subspaces.

## 4. A test with a nonzero error budget

One may be able to exclude the most important failure without self-calibrating all 43 operations. Group the two comparison letters into $G=M_e+M_o$. The alternative is that both measure the whole memory and prepare a replacement depending on a classical result. This makes $G$ entanglement breaking, even with hidden randomization of the replacement states.

Let $`\mathrm{Tr}_{\rm lin}`$ denote trace as a linear operator on Hermitian matrices and $r$ spectral radius. For any completely positive map $G$ admitting Kraus matrices of rank at most $k$,

```math
 \boxed{\mathrm{Tr}_{\rm lin}G\le k d\,r(G).}
```

In particular $k=1$ applies to measure and prepare. The bound permits unequal heralding probabilities, loss and a map with no faithful invariant state.

**Proof.** For any $a>r(G)$ the norm-convergent positive series $Y=\sum_{j\ge0}a^{-j} G^j(I)$ gives $Y\ge I$ and $G(Y)=a(Y-I)\le aY$. Conjugate the superoperator by the change $X\mapsto Y^{-1/2}XY^{-1/2}$. The resulting Kraus matrices $B_j=Y^{-1/2}K_j Y^{1/2}$ have unchanged ranks and satisfy $\sum_j B_j B_j^\dagger\le aI$. Its linear trace, unchanged by similarity, is $`\sum_j|\mathrm{tr}\, B_j|^2`$ by complexifying and taking the matrix-unit basis. For a rank-$`k`$ or smaller matrix this squared trace is at most $k\mathrm{tr}(B_j B_j^\dagger)$ by the singular-value bound and Cauchy–Schwarz. Sum and let $a$ decrease to $r(G)$. The bound is attained for pinching into equal blocks of size $k$ when $k$ divides $d$, with any common positive scale.

### From classical records to the inequality

Use the $36\times36$ table $H_{vu}=p(uv)/p(u)$ of product symbols and its inserted table $J_{vu}=[p(uev)+p(uov)]/p(u)$. Construct a **numerical** matrix $F$ with the 36 ideal projector columns in orthonormal two-qubit Pauli coordinates, and let $L=F^+$ be its pseudoinverse. This choice weights the data. It imposes no constraint on the actual preparations or effects. Put

$$
 W=18L^\top H L,\qquad B=18L^\top J L,\qquad T=W^{-1}B .
$$

When $W$ is invertible, the $d=4$ cap and rank force dimension four. If $H=CR$ factors into actual effects and states, then $J=C G R$. Both compressed factors are invertible and $T=(RL)^{-1}G(RL)$. Hence its trace and radius are exactly the required ones, regardless of errors in the physical meaning of the input and output symbols.

In the target $W=I$ and $B=B_0$ is one quarter of the orthogonal projection onto the two parity blocks in operator space. Thus the trace is 2 and the radius $1/4$, giving **8** against the measure-and-prepare ceiling **4**. The resolved control gives **4**. Retaining an unmeasured quantum side channel outside the dimension budget invalidates this test. Even inside the budget, merely exceeding four does not identify the surviving degree of freedom.

### Deterministic tolerance

Suppose each true entry of both tables differs from its ideal entry by at most $\epsilon$. The one-qubit six-projector frame has eigenvalues $3,1,1,1$ for the frame operator, by summing the two signs in each Pauli direction. Tensoring gives $`\|L\|=1`$. Both compressed operator-norm errors are at most $b=18\cdot36\epsilon$ by the Frobenius bound. For $b<1$,

```math
 \|T-B_0\|\le\delta=\frac{5b}{4(1-b)},\quad
 \mathrm{Tr}_{\rm lin}G\ge 2-16\delta,\quad r(G)\le 1/4+\delta .
```

The first estimate uses $T-B_0=W^{-1}(B-W B_0)$. At $\epsilon=1/20000$ the ratio exceeds **4.558**. The error budget must include both sampling error and measured departure from the target. It is a sufficient bound, with no claim about affordable shot count. If independent repetitions conditioned on each prefix are available, $N$ samples per prefix suffice for simultaneous sampling error $\eta$ with risk at most $2\cdot2592\exp(-2N\eta^2)$ by Hoeffding and a union bound. The same three-symbol runs can score both tables. Unsuccessful prefixes still consume trials.

## 5. What survives without a dimension bound?

Look at a particular prefix, the $`X+\,X+`$ product symbol followed by even. The surviving target state is $(|00\rangle+|11\rangle)/\sqrt2$. Now count repetitions of the word “$`D`$, even”. Conditional on the prefix let $a_n$ be the probability of the next $n$ such repetitions, and $b_n$ the joint probability of those repetitions followed immediately by the original product symbol. Direct multiplication gives

$$
 a_n=q^n,\qquad b_n=\frac{q^n}{72}(1+\cos(n\phi)),\qquad
 q=1/80,\qquad e^{i\phi}=(3+4i)/5 .
$$

The phase is not a root of unity. Otherwise its sum with its inverse, $6/5$, would be a rational algebraic integer and hence an integer.

**Claim.** In any fixed finite-dimensional model reproducing these two sequences for all $n$, neither the even symbol nor the $D$ symbol can act by measuring the entire persistent memory and preparing a new state from a classical result.

**Proof.** If either did, their composite $C$ would admit a finite decomposition $C(X)=\sum_j\mathrm{tr}(F_j X)\sigma_j$ with $F_j\ge0$ and states $\sigma_j$. Finiteness follows from finite-dimensional convexity of the separable Choi representation, even for a continuous classical intermediate result. After one repetition the coefficients on these states evolve by the finite nonnegative matrix $A_{ij}=\mathrm{tr}(F_i\sigma_j)$. With the first coefficient vector $x\ge0$, $a_n=\mathbf1^\top A^{n-1}x$ and $b_n=f^\top A^{n-1}x$ for $n\ge1$, where $f$ lists final event probabilities.

Remove coordinates unreachable from $x$. If coordinate $j$ has positive weight $w$ after $l$ applications of $A$, the column sum of $A^m$ at $j$ is at most $q^{m+l+1}/w$. The finite maximum of those constants gives $r(A)\le q$. Yet $b_n$ has three distinct nonzero exponential terms with bases $q,q e^{i\phi},q e^{-i\phi}$. Cayley–Hamilton and Vandermonde independence force all three to be eigenvalues. Peripheral eigenvalues of a finite nonnegative matrix have root-of-unity phases by Perron–Frobenius on its irreducible diagonal blocks. This contradicts the chosen phase.

**How much evidence?** Under a cap $d$, exact agreement of both sequences for $n=0,\ldots,d^2+2$ already forces agreement forever. The differences are matrix elements of a direct sum of the repeated map on at most $d^2$ coordinates and the three target modes, so Cayley–Hamilton applies. With no cap, any finite record tree can instead be reproduced by a finite classical machine storing the entire prefix and using the observed conditional probabilities for the next step, stopping the simulation at the tested depth. Thus a finite data set alone cannot eliminate all such alternatives. In this design $a_n$ also decays exponentially, making high orders expensive.

The argument forces survival somewhere in the persistent memory. A device could route information around the nominally measured pair. It does not follow from this dimension-free argument that the memory consists of the intended spins or that the reader has a unique construction.

## 6. Why full rank alone is insufficient

Consider 14 Bloch directions $n_i$ from the six signed axes and the eight unit vectors through the cube corners. Emit $i$ using effect $(I+f n_i\cdot\sigma)/14$ and replace the qubit by $(I+r n_i\cdot\sigma)/2$. Start with $I/2$. The first letter is uniform and all transitions are

```math
 p(j\mid i)=\frac{1+rf\,n_i\cdot n_j}{14}.
```

The choices $(r,f)=(1,1/2)$ and $(1/2,1)$ therefore agree on **every** word. Their output purities are 1 and $5/8$. No unitary or antiunitary identifies them. Both linear and quadratic ranks reach the qubit targets, 4 and 9. Indeed constants, three coordinates and five traceless quadratics are independent on these directions, by separating odd and even terms, testing the axes and then the off-diagonal terms at the cube corners. All transitions are positive, so the unambiguous witness groups are missing.

## 7. Context and scope

[Monràs, Beige and Wiesner](https://arxiv.org/abs/1002.2337) study classical outputs from repeated quantum operations. [Monràs and Winter](https://arxiv.org/abs/1412.3634) address completely positive realization of classical records. The distinction between a fitted linear model and calibrated physical operations is familiar from [gate set tomography](https://www.nature.com/articles/ncomms14485). Related dimension-bounded certification of preparations is developed in [Self-testing in prepare-and-measure scenarios and a robust version of Wigner's theorem](https://arxiv.org/abs/2306.00730). Rank-limited Kraus decompositions are standard in [partially entanglement-breaking channels](https://arxiv.org/abs/quant-ph/0511244). The earlier rank analysis in R486 motivates the finite memory premise.

The specific results here are the finite unambiguous-word and quadratic-rank criterion, the trace-versus-radius test for an unnormalized branch, and the return-word obstruction applied to one branch inside an otherwise quantum apparatus. No priority claim is made. The example is a constructed probability law, with numerical verification and no hardware data. It assumes complex quantum theory, a fixed repeated coupling and a classical output interface. It does not derive these premises from boundedness.

