# What it costs to keep both answers

**R80 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Local study**

[Balanced meter](../../R79/Echo.md) · [Stationary source](../Source/README.md) · [Replay](check.py) · [Numbers](results.txt) · [Lean steps](Tape.lean) · [Compiler report](Lean-log.txt)

Each run of the balanced R79 device writes four signs. Give the writer all three spent qubits, all the hidden machinery and even the key used to dephase the notebook. Can it prepare a clean blank bit for the next run while leaving every answer readable?

**No, for a minimally supplied conserving writer with the exact output specified below.** The obstruction already occurs in one possible record, four plus signs. For a block of any length the record consisting entirely of plus signs still blocks perfect recycling. A rare event can decide whether a device works *every time*. It says little by itself about a device allowed to fail occasionally.

| Task for $n$ independent pairs | Sharp finite result |
|---|---:|
| Keep all ordered records exactly recoverable | At least $16^n$ distinguishable memory states |
| Write the specified conditional quantum outputs and the records, conserving energy | $4n$ initial clean bits beyond the supplied phase references |
| Same output specification with arbitrary global unitary gates | $3n$ initial clean bits beyond the supplied phase references |
| Reclaim exact clean degenerate bits from spent wires and hidden machinery while keeping the records, after the first writer above at minimum supply | Zero under conservation, $n$ with unrestricted recovery |

A clean bit here measures a factor of two in available dimension divided by occupied dimension. At minimum supply the bounds are attained by actual blank cells. A unit of thermal work, the Shannon entropy of a sign and a unit of phase coherence are different resources. Four bits is **not** a lower bound for every apparatus passing R79's six response tests. No experiments are reported here.

## 1. Specify the physical output

Measure energies in qubit gaps. Use [the two Kraus maps in R79, section 3](../../R79/Echo.md) at the balanced point. For signal $i$, ladder $h$ and signs $s,r$ use

```math
K_{sr}|i,h\rangle
=\sum_{k=0,1}\frac{\sqrt{1+s(-1)^k m}}{2}
 A_{ih,k}\,(r e^{-is\pi/4})^i|k,i+h-k\rangle .
```

Here $A_{00}=(1,0)$, $A_{01}=(\cos\alpha,\sin\alpha)$, $A_{10}=(\sin\alpha,\cos\alpha)$, $A_{11}=(0,1)$. Omit forbidden outputs. Use $(\alpha,m)=(\pi/6,\sqrt6/6)$ then $(\pi/4,\sqrt6/4)$. Pass the returned ladder to the second meter, with fresh signal $j$. Call the product map for $y=(s,r,t,u)$, in input order $i,h,j$ and output order $k,l,h+i+j-k-l$, $V_y$. Write

$$
J_v |i,j\rangle=|i,v,j\rangle,\qquad
F_y=V_y^\dagger V_y,\qquad W_y=V_yJ_+,\qquad E_y=W_y^\dagger W_y
$$

with $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. Each $V_y$ conserves excitation and $\sum_y F_y=I$. For **every** pair input $\rho$ require the unnormalized three-wire state $W_y\rho W_y^\dagger$ on outcome $y$. The test includes both spent signals and the final ladder. Extend by tensor products to $n$ pairs, including entangled inputs. Bold indices denote entire words.

Allow a global finite unitary on these $3n$ wires, a degenerate notebook $M$ of dimension $16^n$, and finite hidden apparatus $B$ of dimension $b$. Collect all environments in $B$. The initial state $\sigma_{MB}$ may contain arbitrary internal correlations and is independent of the signals and supplied $|+\rangle^{\otimes n}$. In the conserving case require $[\sigma_{MB},H_B]=0$ and conservation of the additive energy operator $H_{\rm wires}+H_B$ (the bare Hamiltonian). No fresh coherent drive. A longer tape, hidden register or bath used during the unitary belongs in $B$. The notebook is read in its fixed word basis. An independent degenerate maximally mixed phase key can realize exact dephasing in the reduced output. After writing, a disconnected degenerate memory preserves its labels. Engineering an automatic stop or protecting against noise is a further task.

For occupied dimension $`d=\mathrm{rank}\,\sigma_{MB}`$ count the blank space in bits by

$$
P_0=\log_2(16^n b/d).
$$

The entropy deficit $\log_2(16^n b)-S(\sigma_{MB})$ is at least $P_0$. Both minima below are achieved simultaneously by uniform mixtures on their supports. The resource is additional to the source. The [joint stationary preparation](../Source/README.md) has a different physical input and can reproduce the measured records without supplying this pure reduced ladder.

## 2. Extract a hidden isometry from one outcome

Take an orthonormal spectral basis $|a\rangle$ of the occupied input space, with positive weights. For each word the target completely positive map has a single Kraus operator. Vectorizing its Kraus operators gives a positive sum of outer products with one-dimensional support. Thus every Kraus component in every positive-weight sector is proportional to that same operator. Resolve the hidden output basis and collect the coefficients into vectors $v_{\mathbf y,a}\in B$. For every input $\psi$,

$$
U(J_+^{\otimes n}\psi\otimes |a\rangle)=
\sum_{\mathbf y}|\mathbf y\rangle_M
 \otimes W_{\mathbf y}\psi\otimes v_{\mathbf y,a}.
\tag{1}
$$

Let $G_{\mathbf y}(a,c)=\langle v_{\mathbf y,a}|v_{\mathbf y,c}\rangle$. The input Gram identity is

$$
\sum_{\mathbf y}G_{\mathbf y}(a,c)\bigotimes_i E_{y_i}
=\delta_{ac} I.
\tag{2}
$$

**What conservation adds.** Choose $|a\rangle$ at definite energy $\lambda_a$. With all signals in the ground state the input energies range from $\lambda_a$ to $\lambda_a+n$. Every word on the right has a nonzero wire component at both 0 and $n$. Keeping the excitation in each ladder supplies the upper endpoint. Equation (1) factors by word, so $v_{\mathbf y,a}$ can have energy only $\lambda_a$. Otherwise an extreme energy lies outside the input range.

For a fixed signal basis string of weight $w$, project (1) onto total energy $\lambda_a+w+j$. This isolates the reference strings of weight $j$ on both sides. Any common replacement vector $z^{\otimes n}$ weights the strings only by $j$. Resumming and extending linearly proves (1) with both $J_+$ and $W_y$ replaced by $J_z$ and $V_y J_z$, **with the same hidden vectors**. This step uses the shared total-energy sectors. It does not assume separate conservation per pair.

Take the bra vector $z=(1+\sqrt6,1-\sqrt6)/\sqrt2$ and the original ket $+$. This is an algebraic linear combination with $\langle z|+\rangle=1$. Equation (2) now holds with $C_y=J_z^\dagger F_y J_+$ in place of $E_y$.

Two exact linear selectors finish the argument. In [check.py](check.py), the matrices $D,L$ in `exact()` specify coefficientwise sums $\ell_A(X)=\sum_{ij} A_{ij}X_{ij}$ in order $00,01,10,11$, without conjugation. Direct substitution for the sixteen words gives

$$
\ell_D(I)=1,\qquad \ell_D(C_y)=\mathbf1_{y=(+,+,+,+)},
$$

$$
\ell_L(I)=2,\qquad \ell_L(E_y)=\mathbf1_{(s,r,t)=(+,+,+)}.
$$

These functionals need not be positive. They extract coefficients from exact matrix identities. Apply $\ell_D^{\otimes n}$ to the cross identity. **The hidden vectors of the all-plus word are orthonormal**, so $d\le b$. Hence $P_0\ge4n$. This holds even if the hidden degrees of freedom are initially correlated with the notebook. To attain the bound, prepare the notebook blank and perform each conserving isometry $\sum_{s,r}|s,r\rangle K_{sr}$. Complete its columns to a unitary separately in each energy sector. The first notebook can be isolated before the second launch.

**Relax conservation.** Apply $\ell_L^{\otimes n}$ to (2). Summing $G$ over the $2^n$ selected words yields $2^n I_d$. Stack those hidden vectors and divide by $2^{n/2}$. This embeds the occupied space into $2^n$ copies of $B$, giving $P_0\ge3n$. To attain the bound use one maximally mixed bit $a=0,1$ and three blank bits per pair. On the occupied columns set

$$
J_+\psi\otimes |a\rangle\longmapsto
\sum_y |y\rangle\otimes \chi(y)^a W_y\psi,\qquad
\chi(y)=ru(1+s+t-st)/2.
$$

The signs obey $\sum_y\chi(y)E_y=0$, checked exactly. The two sets of columns are therefore mutually orthogonal isometries. Complete them to one unitary, dephase and tensor the construction. It gives the same conditional outputs. This comparison allows global access to the two signals. It imposes no intermediate isolation or timing test on the unrestricted writer.

## 3. Keep the record, attempt the next cycle

Give the conserving writer the minimum supply $d=b$. Take maximally mixed independent signals. Require a deterministic recovery that leaves every archived word intact, including an observer's isolated check copy if one exists. Recovery may be controlled by the word, with access to all remaining wires and machinery. It must act within each recorded branch. Any extra blanks count as a new resource.

**A full lowest sector.** In the all-plus branch, (1) and the extracted isometry imply a product of the conditional wire state with a hidden state of rank $b$. The wire state has rank $4^n$. Indeed every $4E_y$ has determinant $14025/16777216>0$. Its ground-state population is positive. The projection of the remaining system onto its lowest total energy therefore occupies the *entire* subspace of the wire ground state times the lowest eigenspace of $B$. A conserving recovery preserves this projected rank. Producing even one exact pure degenerate bit as a tensor factor would at least halve that sector's occupied dimension. This is impossible. Adding a full-rank stationary bath leaves the same obstruction. A previously supplied clean check copy or another phase source cannot be treated as free workspace.

Even under unrestricted recovery the total conditional rank $4^n b$ in dimension $8^n b$ leaves at most $n$ exact pure bits. The bound is attained. For each word rotate the support of its conditional wire state into a $4^n$-dimensional subspace with $n$ output bits fixed. The support depends only on the word and includes the outputs for every input. This operation spends the quantum outputs. Preserving the full instrument for later retesting would forbid such changes.

**Even the phase reference has a measurable recovery cost.** For one pair fix input energies $i,j$ and tell the recovery both labels. Define $f_h=\langle i,h,j|F_y|i,h,j\rangle$ for each word. The chance of that word is $(f_0+f_1)/2$. Within a recorded branch the two components have adjacent total energies and norms $\sqrt{f_h/2}$. For a returned qubit of gap one, the Pauli $X$ has zero diagonal within each total energy and operator norm one. The unnormalized $X$ expectation is at most $\sqrt{f_0f_1}$ by Cauchy–Schwarz, also after appending a stationary auxiliary. Consequently the smallest average failure probability for a test of the recovered $|+\rangle$ is

$$
\varepsilon_{ij}=\frac14\sum_y(\sqrt{f_0}-\sqrt{f_1})^2
=\frac12\left(1-\sum_y\sqrt{f_0 f_1}\right).
$$

The bound is sharp. Separately in each occupied energy sector rotate the normalized component to $|i,j\rangle|h\rangle$, aligning the two phases. The replay constructs all 64 controlled unitaries. The losses are **1.98189%** for equal input energies and **1.84803%** for unequal ones. With uniformly random tags the mean **1.91496%** is a lower bound even if the tags are concealed. This measures the lost probability of passing a specified reference test. The test itself needs an independent phase standard. Collective recovery across many pairs need not have the same per-pair loss.

## 4. A durable record, a hidden history and heat

For the unlabelled input $I/4$, $`\mathrm{tr}\, E_y=1/4`$ for all words. Each is equally likely. For $n$ independent pairs any archive with accessible dimension $D$ has exact-word decoding success at most $\min(1,D/16^n)$. Sum $`\mathrm{tr}(\rho_w M_w)\le\mathrm{tr}\,M_w`$ over the decoder POVM. This bound is attained by encoding $D$ selected words when $D\le16^n$ and sacrificing the rest. It is stable under small average error. The exact purity and ground-sector arguments above need not be.

Call the four signs $Y$ and all three outgoing qubits $O$. Each conditional wire state is $4W_yW_y^\dagger$. Its nonzero eigenvalues are the roots of

$$
x^4-x^3+\frac{575}{2048}x^2-\frac{225}{8192}x+\frac{14025}{16777216}.
$$

The signs carry four bits even though the hidden preparation labels explain very little of them. The first and second notebooks are independent after averaging. Sorting by the first energy tag recovers the R79 echo, a shift from $0.5382733$ to $0.4617267$ in the second positive sign. That sign alone carries $0.00423078$ bits about the first tag.

| One unlabelled pair, base-two entropies | Bits |
|---|---:|
| $H(Y)$ | 4 |
| $H(Y\mid i,j)$ given the two uniform preparation energy tags | 3.857391849 |
| $S(O\mid Y)$ | 1.497939536 |
| $S(O)$ | 2.089311590 |
| $I(Y;O)$ | 0.591372055 |
| $S(Y\mid O)$ | 3.408627945 |

**Where the discarded history went.** For the clean notebook isometry use a maximally mixed 16-state key $C$. Apply the diagonal phase $(-1)^{c\cdot y}$ using the four-bit encodings. Averaging the key dephases the notebook by Walsh orthogonality. The key still has entropy four. The joint entropy $S(YOC)$ is still six, two signal bits plus four key bits. Yet $S(YO)=5.497939536$ and $I(YO;C)=3.497939536$ bits. The entropy increase of the accessible joint output is exactly its mutual information with the forgotten key. It would be wrong to charge four bits for the word and another 3.49794 for an independent lost history. With the key, wires and coherent notebook one can undo both unitaries and restore the blanks **by unmaking the record**. A retained copy blocks that reversal. Erasing just a redundant copy by controlled XOR preserves the other copy and releases the duplicate's cell.

**Reset cost depends on access.** For an initially independent Gibbs bath $R$ at inverse temperature $\beta=1/(k_BT)$, unitary reset on $A,R$, and heat $Q_R$ gained by the bath, the [Reeb–Wolf identity](https://arxiv.org/abs/1306.4352) in bits is

```math
\frac{\beta Q_R}{\ln 2}=S(A)-S(A')+I(A';R')+
D_2(\rho'_R\Vert \tau_R).
```

Here $D_2$ denotes ordinary relative entropy using base-two logarithms. For a blank reset with access to $Y$ alone the entropy term is four bits. With $A=YO$ and the marginal of $O$ retained the term is 3.408627945 bits. With only the two retained energy tags as side information it is 3.857391849 bits. Multiply by $n$ for independent copies. These are entropy terms and lower bounds on heat for the specified reset, with no claim of attainability. A finite full-rank bath alone cannot perform an exact pure reset of this full-rank notebook. Even with $O$ the initial rank per pair is $16\times4$ against a final capacity of eight, before multiplying both by the bath dimension. The pure-ancilla problem in physical measurement is discussed more generally by [Mohammady and Miyadera](https://arxiv.org/abs/2209.06024).

This is one precise meaning of the earlier negentropy question. A repeatable observer needs unoccupied physical states to receive the next answers. Conservation can prevent their recovery even when a global dimension count seems to leave room. The calculation does not select a universal law for creating that supply.

## 5. Reproduce and audit

Run `python check.py` with NumPy and SymPy, and `lean -DwarningAsError=true Tape.lean` in the project Mathlib environment. The Python replay checks the two selector matrices, determinants, completeness and phase cancellation symbolically. Floating-point checks independently compose the meters, extend the two 128-dimensional writers, dephase with the key and test the 64 recovery gates. Rounded entropies and recovery percentages are numerical. [Tape.lean](Tape.lean) proves the general selector-to-rank implication, the stacked rank bound, and scalar inequalities for decoding, reference recovery and heat under their displayed hypotheses. The physical reduction to (1), the tensor argument, the lowest-sector obstruction and the entropy calculation are given here in ordinary mathematics. They are outside the Lean formalization.
